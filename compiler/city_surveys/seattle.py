"""Seattle 2023 roof outlines and USGS 2021 King County lidar-derived heights."""

import argparse
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
import hashlib
import io
import json
import sys

import laspy
import numpy as np
from pyproj import Transformer
from scipy.spatial import cKDTree
import shapely
from shapely.geometry import shape

if __package__:
    from .arcgis import check_bbox, download, features, inventory, save
else:
    from arcgis import check_bbox, download, features, inventory, save

OUTLINES = "https://services.arcgis.com/ZOyb2t4B0UYuYNYH/arcgis/rest/services/Building_Outlines_2023/FeatureServer/0"
EPT = "https://usgs-lidar-public.s3.amazonaws.com/WA_KingCo_1_2021/"
PROJ = Transformer.from_crs(4326, 3857, always_xy=True)
FIELDS = "OBJECTID"


def supported_height(polygon, points, ground_z, height):
    """Check the spread of tall returns. A mast or crane can dominate the sample count."""
    if height < 45:
        return height
    dz = points[:, 2] - ground_z
    high = (dz >= height / 2) & (dz < 330)

    def area(mask):
        return shapely.convex_hull(shapely.multipoints(points[mask, :2])).area

    # Keep towers on podiums. Only reconsider a peak when even the convex
    # hull of the full upper half spans less than an eighth of the outline.
    if area(high) >= polygon.area / 8:
        return height
    low = (dz >= 2) & (dz <= min(20, height / 3))
    if low.sum() >= 12 and area(low) >= 0.6 * polygon.area:
        return round(float(np.quantile(dz[low], 0.62, method="lower")), 2)
    return 0


class Elevation:
    def __init__(self, receipt, depth):
        self.depth = depth
        self.digests = {}
        receipt.update(ept=EPT, depth=depth, lidar_sha256=self.digests)
        data = json.loads(self.read("ept.json"))
        if data["srs"]["horizontal"] != "3857" or data["dataType"] != "laszip":
            raise ValueError("Unexpected EPT source encoding")
        self.origin = np.array(data["bounds"][:3])
        self.span = data["bounds"][3] - self.origin[0]
        self.index = json.loads(self.read("ept-hierarchy/0-0-0-0.json"))

    def read(self, path):
        data = download(EPT + path)
        sha = hashlib.sha256(data).hexdigest()
        if self.digests.setdefault(path, sha) != sha:
            raise ValueError("Lidar node changed during extraction")
        return data

    def nodes(self, bounds):
        x0, y0, x1, y1 = bounds
        low = np.array([x0 - 120, y0 - 120, -30])
        high = np.array([x1 + 120, y1 + 120, 500])
        for level in range(self.depth + 1):
            scale = self.span / 2**level
            x, y, z = np.floor((low - self.origin) / scale).astype(int)
            u, v, w = np.floor((high - self.origin) / scale).astype(int)
            for i in range(x, u + 1):
                for j in range(y, v + 1):
                    for k in range(z, w + 1):
                        key = f"{level}-{i}-{j}-{k}"
                        if self.index.get(key) == -1:
                            self.index.update(json.loads(self.read(f"ept-hierarchy/{key}.json")))
                        if self.index.get(key, 0) > 0:
                            yield key

    @lru_cache(maxsize=160)
    def cloud(self, key):
        cloud = laspy.read(io.BytesIO(self.read(f"ept-data/{key}.laz")), laz_backend=laspy.LazBackend.Lazrs)
        if len(cloud) != self.index[key]:
            raise ValueError(f"Incomplete EPT node {key}")
        # Retain bare earth and above-ground returns, never bridges, noise or water.
        kind = np.asarray(cloud.classification)
        keep = np.isin(kind, (1, 2, 6)) & (np.asarray(cloud.withheld) == 0)
        return np.stack(
            [np.asarray(cloud.x)[keep], np.asarray(cloud.y)[keep], np.asarray(cloud.z)[keep], kind[keep]],
            axis=1,
        )

    def heights(self, polygons, pool):
        x0, y0, x1, y1 = shapely.total_bounds(polygons)
        samples = []
        for points in pool.map(self.cloud, self.nodes((x0, y0, x1, y1))):
            near = (
                (points[:, 0] > x0 - 120)
                & (points[:, 0] < x1 + 120)
                & (points[:, 1] > y0 - 120)
                & (points[:, 1] < y1 + 120)
            )
            if near.any():
                samples.append(points[near])
        if not samples:
            raise ValueError("No lidar in outline region")
        data = np.concatenate(samples)
        ground = data[data[:, 3] == 2, :3]
        roof = data[data[:, 3] != 2, :3]
        if not len(ground) or not len(roof):
            raise ValueError("Incomplete lidar in outline region")
        if len(ground) < 12:
            yield from (0 for _ in polygons)
            return
        gtree = cKDTree(ground[:, :2])
        rtree = cKDTree(roof[:, :2])
        bounds = shapely.bounds(polygons)
        centers = (bounds[:, :2] + bounds[:, 2:]) / 2
        radius = np.linalg.norm(bounds[:, 2:] - centers, axis=1)
        distances, neighbors = gtree.query(centers, k=12)
        ground_z = np.median(ground[neighbors, 2], axis=1)
        for i, polygon in enumerate(polygons):
            # 180 Web Mercator metres corresponds to about 121 m in Seattle.
            if distances[i, -1] > 180:
                yield 0
                continue
            candidates = rtree.query_ball_point(centers[i], radius[i])
            if len(candidates) < 4:
                yield 0
                continue
            pts = roof[candidates]
            inside = shapely.contains_xy(polygon, pts[:, 0], pts[:, 1])
            roof_points = pts[inside]
            values = roof_points[:, 2] - ground_z[i]
            values = values[(values >= 2) & (values < 330)]
            if len(values) < 4:
                yield 0
                continue
            # EPT samples are stratified vertically. On a tower most samples
            # can be on walls, so use the upper roof band. On small buildings
            # a few trees can tower over the roof, so stay nearer the middle.
            idx = int((len(values) - 1) * 0.62)
            height = float(np.partition(values, idx)[idx])
            if len(values) >= 100 and height >= 20:
                quantile = 0.78 + 0.17 * min(1, (height - 20) / 20)
                rank = int((len(values) - 1) * quantile)
                height = float(np.partition(values, rank)[rank])
            yield supported_height(polygon, roof_points, ground_z[i], round(height, 2))


def outlines(receipt, bbox, depth):
    ept = Elevation(receipt, depth)
    groups = defaultdict(list)
    for row in features(receipt, bbox, "1=1", FIELDS):
        geom = row["geometry"]
        if not geom or geom["type"] not in ("Polygon", "MultiPolygon"):
            raise ValueError(f"Missing polygon {row['id']}")
        polygon = shapely.transform(shape(geom), PROJ.transform, interleaved=False)
        center = polygon.centroid
        x, y = np.floor((np.array([center.x, center.y]) - ept.origin[:2]) / (ept.span / 32)).astype(int)
        groups[(int(x), int(y))].append((row["properties"]["OBJECTID"], polygon, geom))
    with ThreadPoolExecutor(max_workers=4) as pool:
        for n, cell in enumerate(sorted(groups)):
            rows = groups.pop(cell)
            heights = ept.heights([r[1] for r in rows], pool)
            known = 0
            for (oid, polygon, geom), height in zip(rows, heights, strict=True):
                known += height > 0
                yield dict(type="Feature", properties=dict(id=oid, height=height), geometry=geom)
            print(n, cell, known, len(rows), len(ept.digests), file=sys.stderr, flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out")
    parser.add_argument("--bbox", type=float, nargs=4, metavar=("W", "S", "E", "N"))
    parser.add_argument("--depth", type=int, default=8, choices=(7, 8))
    args = parser.parse_args()
    check_bbox(args.bbox)
    receipt = inventory(OUTLINES)
    receipt.update(fields=FIELDS, bbox=args.bbox)
    save(args.out, receipt, outlines(receipt, args.bbox, args.depth))


if __name__ == "__main__":
    main()
