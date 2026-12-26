"""Fill missing USA Structures heights from pinned USGS or NOAA EPT surveys.

Read only octree blocks near unmeasured roofs. A local cache can be shared
between replays. Verify the source, point blocks and normalized output before
publishing an extract. Existing usable heights always win.
"""

import argparse
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
import gzip
from hashlib import file_digest, sha256
from io import BytesIO
import json
import math
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory

import laspy
import numpy as np
from pyproj import Transformer
from scipy.spatial import cKDTree
import shapely as sh

from lidar import HOST, ROOT, mercator, request

if __package__:
    from .usa_structures import register
else:
    from usa_structures import register


NOAA = "https://noaa-nos-coastal-lidar-pds.s3.amazonaws.com/entwine/geoid18"
NOAA_12B = "https://noaa-nos-coastal-lidar-pds.s3.amazonaws.com/entwine/geoid12b"
HAWAII_CRS = {
    NOAA_12B + "/5017/ept.json": "3712",
}


def fingerprint(path):
    with path.open("rb") as src:
        return file_digest(src, "sha256").hexdigest()


def block_range(lo, hi, root, step):
    return range(math.floor((lo - root) / step), math.floor((hi - root) / step) + 1)


def occupied(bounds, origin, step, margin):
    """Select horizontal cells, including ground just outside each roof."""
    x0, y0 = origin
    return {
        (i, j)
        for w, s, e, n in bounds
        for i in block_range(w - margin, e + margin, x0, step)
        for j in block_range(s - margin, n + margin, y0, step)
    }


class Survey:
    def __init__(self, spec, latitude, cache):
        url = spec["url"]
        hawaii = HAWAII_CRS.get(url)
        noaa = hawaii or re.fullmatch(re.escape(NOAA) + r"/[0-9]+/ept\.json", url)
        if not noaa and not re.fullmatch(re.escape(HOST) + r"/[A-Za-z0-9_.-]+/ept\.json", url):
            raise ValueError("Expected a USGS or NOAA EPT URL")
        self.base = url.removesuffix("ept.json")
        name = url.split("/")[-2]
        if name.startswith("."):
            raise ValueError("Invalid survey name")
        namespace = "noaa-geoid12b" if hawaii else "noaa-geoid18"
        self.cache = cache / namespace / name if noaa else cache / name
        self.hashes = {}
        self.depth = spec["depth"]
        if type(self.depth) is not int or not 1 <= self.depth <= 12:
            raise ValueError("Invalid sampling depth")
        self.windows = spec.get("windows", [])
        for w, s, e, n in self.windows:
            if not (-180 <= w < e <= 180 and -90 <= s < n <= 90):
                raise ValueError("Invalid sampling window")
        info = json.loads(self.fetch("ept.json"))
        srs = info["srs"]
        horizontal = str(srs["horizontal"])
        if info["dataType"] != "laszip":
            raise ValueError("Expected LAZ tiles")
        if noaa:
            # Reviewed NOAA clouds use UTM with horizontal and vertical units in metres.
            reviewed = {hawaii} if hawaii else {"3717", "3740", "6339", "6346"}
            if (
                srs.get("authority") != "EPSG"
                or horizontal not in reviewed
                or str(srs.get("vertical")) != "5703"
            ):
                raise ValueError("Expected a reviewed NOAA UTM and NAVD88 CRS")
            self.transformer = Transformer.from_crs(4326, int(horizontal), always_xy=True)
            self.scale = 1.0
        else:
            if horizontal != "3857":
                raise ValueError("Expected Web Mercator LAZ tiles")
            self.transformer = mercator
            self.scale = math.cos(math.radians(latitude))
        self.origin = tuple(info["bounds"][:2])
        self.step = (info["bounds"][3] - self.origin[0]) / (1 << self.depth)
        self.margin = 130 / self.scale
        self.nodes = defaultdict(list)
        self.counts = {}

    def fetch(self, path):
        file = self.cache / path
        if not file.exists():
            content = request(self.base + path)
            file.parent.mkdir(parents=True, exist_ok=True)
            with TemporaryDirectory(dir=file.parent) as tmp:
                part = Path(tmp) / "part"
                part.write_bytes(content)
                part.replace(file)
        else:
            content = file.read_bytes()
        self.hashes[path] = sha256(content).hexdigest()
        return content

    def plan(self, bounds):
        wanted = [occupied(bounds, self.origin, self.step, self.margin)]
        for _ in range(self.depth):
            wanted.append({(i // 2, j // 2) for i, j in wanted[-1]})
        pages = [ROOT]
        while pages:
            page = pages.pop()
            tree = json.loads(self.fetch(f"ept-hierarchy/{page}.json"))
            for key, count in tree.items():
                level, x, y, z = map(int, key.split("-"))
                if level > self.depth or (x, y) not in wanted[self.depth - level]:
                    continue
                name = f"{level}-{x}-{y}-{z}"
                if name != key or not 0 <= z < 1 << level:
                    raise ValueError("Invalid octree address")
                if count == -1:
                    if name == page:
                        raise ValueError("Invalid hierarchy link")
                    pages.append(name)
                elif count > 0:
                    self.nodes[level, x, y].append(name)
                    self.counts[name] = count
        if not self.counts:
            raise ValueError("No lidar near source outlines")

    def keys(self, bounds):
        cells = occupied(bounds, self.origin, self.step, self.margin)
        keys = set()
        for d in range(self.depth, -1, -1):
            for x, y in cells:
                keys.update(self.nodes.get((d, x, y), ()))
            cells = {(x // 2, y // 2) for x, y in cells}
        return sorted(keys)

    def project(self, x, y):
        xx, yy = self.transformer.transform(x, y)
        return (xx - self.origin[0]) * self.scale, (yy - self.origin[1]) * self.scale

    def checksum(self):
        raw = json.dumps(self.hashes, sort_keys=True, separators=(",", ":")).encode()
        return sha256(raw).hexdigest()


def groups(survey, source, filled=()):
    """Group missing roofs into local batches, retaining earlier measurements."""
    records = defaultdict(list)
    width = max(700 / survey.scale, 3 * survey.step)
    with gzip.open(source, "rb") as src:
        for line in src:
            feat = json.loads(line)
            props = feat["properties"]
            if props["height"] or props["id"] in filled:
                continue
            poly = sh.geometry.shape(feat["geometry"])
            if poly.is_empty:
                continue
            w, s, e, n = poly.bounds
            if survey.windows and not any(
                west <= (w + e) / 2 < east and south <= (s + n) / 2 < north
                for west, south, east, north in survey.windows
            ):
                continue
            # In UTM the west and east extrema can be on either diagonal.
            bounds = survey.transformer.transform_bounds(w, s, e, n, densify_pts=2)
            x = math.floor((bounds[0] + bounds[2]) / (2 * width))
            y = math.floor((bounds[1] + bounds[3]) / (2 * width))
            records[x, y].append((props["id"], bounds, poly))
    return records


def read_cloud(survey, key):
    raw = survey.fetch(f"ept-data/{key}.laz")
    cloud = laspy.read(BytesIO(raw), laz_backend=laspy.LazBackend.Lazrs)
    if len(cloud.points) != survey.counts[key]:
        raise ValueError("Incomplete EPT node " + key)
    kind = np.asarray(cloud.classification)
    keep = np.isin(kind, [1, 2, 6]) & (np.asarray(cloud.withheld) == 0)
    # XY in Web Mercator needs a local scale correction. Z is already in metres.
    points = np.column_stack([np.asarray(axis)[keep] for axis in (cloud.x, cloud.y, cloud.z)] + [kind[keep]])
    points[:, :2] = (points[:, :2] - survey.origin) * survey.scale
    return points


def fit(poly, ground, terrain, roof, surfaces):
    """Estimate the main roof above nearby grade, ignoring isolated peaks."""
    w, s, e, n = poly.bounds
    x, y = (w + e) / 2, (s + n) / 2
    radius = math.hypot(e - w, n - s) / 2
    points = roof[surfaces.query_ball_point((x, y), radius)]
    interior = poly.buffer(-0.55) if poly.area > 80 else poly
    points = points[sh.contains_xy(interior, points[:, 0], points[:, 1])]
    if len(points) < 4:
        return 0
    # Many passes explicitly classify buildings. If they do, avoid treating a
    # tree above the roof as part of the building. Otherwise use class 1.
    marked = points[points[:, 3] == 6]
    if len(marked) >= 4:
        points = marked
    # Limit one sample per square metre, even for dense walls on towers.
    if len(points) > 16:
        order = np.argsort(-points[:, 2], kind="stable")
        _, keep = np.unique(np.floor(points[order, :2]), axis=0, return_index=True)
        points = points[order[keep]]
    if len(points) < 4:
        return 0
    if len(points) > 1200:
        points = points[np.linspace(0, len(points) - 1, 1200, dtype=int)]
    # Slopes in mountain and coastal areas make a single grade for the
    # entire district unreliable. Use a separate local median for each return.
    distance, nearest = terrain.query(points[:, :2], k=8)
    dz = points[:, 2] - np.median(ground[nearest, 2], axis=1)
    keep = (distance[:, -1] < 115) & (dz >= 2) & (dz <= 600)
    samples = points[keep, :2]
    heights = dz[keep]
    if len(heights) < 4:
        return 0
    level = np.quantile(heights, 0.60, method="lower")
    if level >= 20 and len(heights) > 20:
        top = np.quantile(heights, 0.91, method="lower")
        if (abs(heights - top) < 3).sum() >= max(6, 0.1 * len(heights)):
            level = top
    # A narrow group of returns cannot set the height of a whole tower.
    if level >= 35:
        high = samples[heights >= level * 0.55]
        if sh.convex_hull(sh.multipoints(high)).area < 0.14 * poly.area:
            return 0
    if level > 12 and (abs(heights - level) < 3).sum() < max(4, len(heights) * 0.12):
        return 0
    return round(float(level), 2)


def fill(survey, records, jobs):
    survey.plan([bounds for group in records.values() for _, bounds, _ in group])
    heights = {}
    cached = lru_cache(maxsize=22)(lambda key: read_cloud(survey, key))
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        for number, cell in enumerate(sorted(records)):
            batch = records.pop(cell)
            bounds = [b for _, b, _ in batch]
            w, s = np.min(bounds, axis=0)[:2] - survey.margin
            e, n = np.max(bounds, axis=0)[2:] + survey.margin
            x0, y0 = (np.array([w, s]) - survey.origin) * survey.scale
            x1, y1 = (np.array([e, n]) - survey.origin) * survey.scale
            blocks = []
            for pts in pool.map(cached, survey.keys(bounds)):
                use = (pts[:, 0] >= x0) & (pts[:, 0] <= x1) & (pts[:, 1] >= y0) & (pts[:, 1] <= y1)
                if use.any():
                    blocks.append(pts[use])
            if not blocks:
                continue
            data = np.concatenate(blocks)
            ground = data[data[:, 3] == 2]
            roof = data[data[:, 3] != 2]
            if len(ground) < 8 or len(roof) < 4:
                continue
            dtm, dsm = cKDTree(ground[:, :2]), cKDTree(roof[:, :2])
            for key, _, poly in batch:
                local = sh.transform(poly, survey.project, interleaved=False)
                if not local.is_valid:
                    local = sh.make_valid(local)
                h = fit(local, ground, dtm, roof, dsm)
                if h:
                    heights[key] = h
            if number % 20 == 0:
                print(number, len(records), len(heights), file=sys.stderr, flush=True)
    cached.cache_clear()
    return heights


def write_heights(source, target, heights):
    written = 0
    with gzip.open(source, "rb") as src, target.open("wb") as raw, gzip.GzipFile(
        fileobj=raw, filename="", mode="wb", mtime=0, compresslevel=6
    ) as dst:
        for line in src:
            feature = json.loads(line)
            props = feature["properties"]
            if props["id"] in heights:
                if props["height"]:
                    raise ValueError("Cannot overwrite existing heights")
                props["height"] = heights[props["id"]]
                line = (json.dumps(feature, separators=(",", ":"), allow_nan=False) + "\n").encode()
                written += 1
            dst.write(line)
    if written != len(heights):
        raise ValueError("Mismatched height IDs")


def refine(city, source, target, jobs=4, cache=None):
    if source.resolve() == target.resolve() or not 1 <= jobs <= 8:
        raise ValueError("Use separate files and one to eight workers")
    cfg = register(city)
    if fingerprint(source) != cfg["sources"][0]["extractSha256"]:
        raise ValueError("The USA Structures input changed")
    if len(cfg["sources"]) < 3:
        raise ValueError("Missing EPT survey")
    heights = {}
    receipts = []
    with TemporaryDirectory(dir=target.parent) as tmp:
        for spec in cfg["sources"][2:]:
            survey = Survey(spec, cfg["origin"][1], cache or Path(tmp))
            if survey.hashes["ept.json"] != spec["sha256"]:
                raise ValueError("EPT metadata changed")
            extra = fill(survey, groups(survey, source, heights), jobs)
            if not extra or survey.checksum() != spec["nodesSha256"]:
                raise ValueError("EPT lidar changed")
            heights.update(extra)
            receipts.append(dict(url=spec["url"], nodes=survey.hashes, added=len(extra)))
        path = Path(tmp) / "filled.gz"
        write_heights(source, path, heights)
        if fingerprint(path) != cfg["sha256"]:
            raise ValueError("Refined heights differ from reviewed extract")
        path.replace(target)
        audit = dict(city=city, surveys=receipts, heights=heights)
        target.with_suffix(".lidar.json").write_text(json.dumps(audit, sort_keys=True) + "\n")
    print(city, len(heights), "additional heights")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("city")
    parser.add_argument("source", type=Path)
    parser.add_argument("target", type=Path)
    parser.add_argument("--jobs", type=int, default=4)
    parser.add_argument("--cache", type=Path)
    args = parser.parse_args()
    refine(args.city, args.source, args.target, args.jobs, args.cache)
