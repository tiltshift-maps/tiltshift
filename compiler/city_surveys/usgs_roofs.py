"""Refine broad, tall roof estimates using local USGS 3DEP point samples.

Run after USA Structures ingestion. Only a matching footprint's height can
change. The unmodified survey remains available for comparisons.
"""

import argparse
from concurrent.futures import ThreadPoolExecutor
import gzip
from hashlib import file_digest, sha256
import io
import json
from math import ceil, cos, radians
from pathlib import Path
import tempfile

import laspy
import numpy as np
from scipy.spatial import cKDTree
import shapely as sh

from lidar import HOST, ROOT, mercator, request

if __package__:
    from .usa_structures import register
else:
    from usa_structures import register


def survey(spec, audit):
    depth, bounds = spec["depth"], spec["bounds"]
    base = spec["url"].removesuffix("/ept.json")
    if not base.startswith(HOST + "/") or not 0 < depth <= 12:
        raise ValueError("Expected a USGS EPT survey")
    meta = request(base + "/ept.json")
    data = json.loads(meta)
    if str(data["srs"]["horizontal"]) != "3857" or data["dataType"] != "laszip":
        raise ValueError("Expected Web Mercator EPT with LAZ data")
    audit.update(ept=base + "/ept.json", ept_sha256=sha256(meta).hexdigest(), bounds=bounds, depth=depth)
    w, s, e, n = bounds
    start = np.array([*mercator.transform(w, s), -8])
    stop = np.array([*mercator.transform(e, n), 500])
    root = np.array(data["bounds"][:3])
    width = data["bounds"][3] - root[0]
    scale = cos(radians((s + n) / 2))

    def project(lon, lat):
        x, y = mercator.transform(lon, lat)
        return (x - start[0]) * scale, (y - start[1]) * scale

    def hierarchy(key):
        return json.loads(request(f"{base}/ept-hierarchy/{key}.json"))

    def points(key):
        raw = request(f"{base}/ept-data/{key}.laz")
        pts = laspy.read(io.BytesIO(raw), laz_backend=laspy.LazBackend.Lazrs)
        if len(pts.points) != counts[key]:
            raise ValueError(f"Incomplete USGS node {key}")
        # Retain classified ground, unclassified surfaces and roofs only.
        xyz = np.rint(np.column_stack((pts.x, pts.y, pts.z)) * 100)
        kind = np.asarray(pts.classification)
        keep = (np.asarray(pts.withheld) == 0) & np.isin(kind, [1, 2, 6])
        keep &= ((xyz[:, :2] > start[:2] * 100) & (xyz[:, :2] < stop[:2] * 100)).all(axis=1)
        xyz = xyz[keep] / 100
        xyz[:, :2] = (xyz[:, :2] - start[:2]) * scale
        ground = kind[keep] == 2
        return (
            sha256(raw).hexdigest(),
            xyz[ground & (xyz[:, 2] > -5) & (xyz[:, 2] < 120)],
            xyz[~ground & (xyz[:, 2] > 14) & (xyz[:, 2] < 390)],
        )

    counts, hashes = {}, {}
    ground, high = [], []
    with ThreadPoolExecutor(5) as pool:
        pages = [ROOT]
        while pages:
            pending = []
            for page in pool.map(hierarchy, pages):
                for key, count in page.items():
                    d, x, y, z = map(int, key.split("-"))
                    if d > depth:
                        continue
                    step = width / (1 << d)
                    lo = root + np.array([x, y, z]) * step
                    if (lo >= stop).any() or (lo + step <= start).any():
                        continue
                    if count < 0:
                        pending.append(key)
                    elif count:
                        counts[key] = count
            pages = pending
        for key, (digest, low, tall) in zip(sorted(counts), pool.map(points, sorted(counts))):
            hashes[key] = digest
            ground.append(low)
            high.append(tall)
    audit["nodes_sha256"] = sha256(
        json.dumps(hashes, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()
    if audit["ept_sha256"] != spec["sha256"] or audit["nodes_sha256"] != spec["nodesSha256"]:
        raise ValueError("USGS point data changed")
    low, tall = np.concatenate(ground), np.concatenate(high)
    if len(low) < 48 or not len(tall):
        raise ValueError("Insufficient 3DEP returns")
    return project, (cKDTree(low[:, :2]), low, cKDTree(tall[:, :2]), tall)


def estimate(poly, data):
    """Infer a substantial upper roof, rejecting narrow, mixed and noisy results."""
    low_tree, low, high_tree, high = data
    area = poly.area
    if not 160 < area < 15000:
        return
    center = np.array(poly.centroid.coords[0])
    dist, nearest = low_tree.query(center, k=48)
    grades = low[nearest, 2]
    if dist[-1] > 105 or np.ptp(np.percentile(grades, [10, 90])) > 4:
        return
    x0, y0, x1, y1 = poly.bounds
    radius = np.hypot(x1 - x0, y1 - y0) * 0.51
    pts = high[high_tree.query_ball_point([(x0 + x1) / 2, (y0 + y1) / 2], radius)]
    # Inset street edges to keep sidewalks and neighboring buildings out.
    interior = poly.buffer(-1.7, join_style="mitre")
    pts = pts[sh.contains_xy(interior, pts[:, 0], pts[:, 1])]

    # Count the highest return per 2.5 m cell to suppress dense vertical walls.
    grid = np.floor(pts[:, :2] / 2.5).astype(int)
    desc = np.argsort(-pts[:, 2])
    _, i = np.unique(grid[desc, 0] * 100000 + grid[desc, 1], return_index=True)
    pts = pts[desc[i]]
    size = len(pts)
    z = pts[:, 2] - np.median(grades)
    tall = np.sort(z[z >= 21])
    if len(tall) < 15:
        return

    # Select the highest 3 m band with broad support. Require a real roof
    # area to rule out poles, spires, vents and single extreme points.
    minimum = max(14, ceil(size * 0.09), ceil(area / 110))
    stops = np.searchsorted(tall, tall + 3, side="right")
    peaks = np.flatnonzero(stops - np.arange(len(tall)) >= minimum)
    if not len(peaks):
        return
    j = peaks[-1]
    target = np.median(tall[j : stops[j]])
    band = np.abs(z - target) <= 1.6
    if band.sum() < minimum:
        return
    height = np.median(z[band])
    if not 23 <= height <= 350:
        return
    support = sh.MultiPoint(pts[band, :2]).convex_hull
    if support.area < max(85, 0.085 * area) or np.count_nonzero(z >= 0.78 * height) * 10 < area * 0.15:
        return

    # Multiple buildings sometimes share one source outline. Avoid assigning
    # a small tower's full height to an entire neighboring block or podium.
    order = np.argsort(np.linalg.norm(pts[:, :2] - center, axis=1))
    central = round(float(np.median(z[order[: max(10, int(0.08 * size))]])), 1)
    upper = round(float(np.count_nonzero(z >= 0.75 * height) / size), 3)
    h = round(float(height), 2)
    if upper >= 0.45 or (upper >= 0.35 and central >= 0.65 * h):
        return h, upper


def revised(feature, preserve_below, bounds, project, data):
    geom = feature["geometry"]
    start = geom["coordinates"][0] if geom["type"] == "Polygon" else geom["coordinates"][0][0]
    x, y = start[0]
    w, s, e, n = bounds
    if not (w <= x <= e and s <= y <= n):
        return
    poly = sh.transform(sh.geometry.shape(geom), project, interleaved=False)
    result = estimate(poly, data)
    if not result:
        return
    old = feature["properties"]["height"]
    # The Delaware Valley scan predates the contemporary inventory by
    # over a decade. Preserve its measured one- and two-story sites.
    if 0 < old < preserve_below:
        return
    height, upper = result
    if height < max(old + 6, old * 1.20) or (old and height > 8 * old):
        return
    if not old and height > 60 and (upper < 0.65 or poly.area < 800):
        return
    return height


def refine(city, source, target):
    if source.resolve() == target.resolve():
        raise ValueError("Keep the original survey intact")
    with source.open("rb") as src:
        audit = {"city": city, "input_sha256": file_digest(src, "sha256").hexdigest()}
    cfg = register(city)
    if audit["input_sha256"] != cfg["sources"][0]["extractSha256"]:
        raise ValueError("Expected a verified municipal extract")
    project, data = survey(cfg["sources"][2], audit)
    heights = {}
    with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
        partial = Path(tmp) / "heights.gz"
        with gzip.open(source, "rb") as src, partial.open("wb") as raw, gzip.GzipFile(
            fileobj=raw, mode="wb", filename="", mtime=0, compresslevel=6
        ) as dst:
            for line in src:
                feature = json.loads(line)
                height = revised(feature, cfg.get("preserveBelowMetres", 0), audit["bounds"], project, data)
                if height:
                    p = feature["properties"]
                    heights[p["id"]] = [p["height"], height]
                    p["height"] = height
                    line = (json.dumps(feature, separators=(",", ":")) + "\n").encode()
                dst.write(line)
        audit["heights"] = heights
        with partial.open("rb") as f:
            if file_digest(f, "sha256").hexdigest() != cfg["sha256"]:
                raise ValueError("Refined heights differ from reviewed snapshot")
        partial.replace(target)
    target.with_suffix(".roofs.json").write_text(json.dumps(audit, indent=1) + "\n")
    print(f"{city} · {len(heights)} revised heights")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("city")
    p.add_argument("source", type=Path)
    p.add_argument("target", type=Path)
    args = p.parse_args()
    refine(args.city, args.source, args.target)
