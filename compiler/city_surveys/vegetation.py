"""Carry the two existing campus tree levels into a municipal survey."""

from collections import defaultdict
import gzip
from hashlib import sha256
from io import BytesIO
import json
from math import ceil, floor, pi
import re
import struct

import numpy as np
import shapely as sh

from tile import SIZE, UNIT
from wire import decode, MAX_BYTES

TYPES = ("tree", "pine", "palm")


def tree_points(data, level, i, j):
    """Read only tree instances. Roads, labels, furniture and old roofs stay out."""
    commands = []
    with gzip.GzipFile(fileobj=BytesIO(data)) as src:
        raw = decode(src.read(MAX_BYTES + 1), point_commands=commands)
    if struct.unpack_from("<4sBhh", raw) != (b"BK01", level, i, j):
        raise ValueError("Wrong vegetation tile address")
    for command in commands:
        _, kind, x, y, height, seed, variant = struct.unpack("<BBhhBBB", command)
        if kind >= len(TYPES):
            continue
        if not height or max(abs(x), abs(y)) > 4096:
            raise ValueError("Invalid regional tree")
        x = (i + 0.5) * SIZE[level] + x / UNIT[level]
        y = (j + 0.5) * SIZE[level] + y / UNIT[level]
        yield x, y, kind, height, seed, variant


def regional_trees(read, bounds):
    # The source decides which trees appear at the middle zoom. Decimetre
    # heights in the full-detail layer have already been rounded.
    w, s, e, n = bounds
    medium = set()
    for level in (2, 3):
        size = SIZE[level]
        for i in range(floor(w / size), ceil(e / size)):
            for j in range(floor(s / size), ceil(n / size)):
                packet = read(f"{level}/{i}_{j}.bkt")
                for x, y, *attrs in tree_points(packet, level, i, j):
                    key = (round(x * UNIT[2]), round(y * UNIT[2]), *attrs)
                    if level == 2:
                        medium.add(key)
                    else:
                        yield x, y, *attrs, key in medium
                        medium.discard(key)
    if medium:
        raise ValueError("Regional tree levels disagree")


def model_trees(city, models):
    """Reserve the authored stems already embedded in the verified model meshes."""
    for model in models:
        with gzip.open(city.out / model["file"]) as f:
            data = f.read(MAX_BYTES + 1)
        tag, step, vertices, faces, c, s = struct.unpack_from("<4sHIIff", data)
        if tag == b"BM02":
            continue
        if tag not in (b"BM03", b"BM04", b"BM05") or not faces or len(data) > MAX_BYTES:
            raise ValueError("Unexpected model tree format")
        # Three variable-width indices per face, then lights and trees.
        offset = 22 + vertices * 6 + faces * 4
        ends = np.flatnonzero(np.frombuffer(data, dtype=np.uint8, offset=offset) < 128)
        offset += int(ends[3 * faces - 1]) + 1
        offset += 2 + 12 * struct.unpack_from("<H", data, offset)[0]
        count = struct.unpack_from("<H", data, offset)[0]
        if count > 8192 or offset + 2 + 11 * count > len(data):
            raise ValueError("Invalid model tree list")
        a, b = model["position"][:2]
        for i in range(count):
            x, y = struct.unpack_from("<hh", data, offset + 2 + 11 * i)
            yield a + (c * x - s * y) * step / 1000, b + (s * x + c * y) * step / 1000


def load(city, assets, db, models, stats, window):
    groups, sources = defaultdict(list), []
    regions = city.config.get("vegetationRegions", [])
    if not regions:
        return groups, sources
    if not assets or len(set(regions)) != len(regions) or not set(regions) <= set(city.config["regions"]):
        raise ValueError("Vegetation requires distinct staged regions")
    index = json.loads((assets / "assets.json").read_bytes())
    masks = [
        sh.Polygon(mask["ring"]).buffer(0)
        for model in models
        for mask in model["masks"]
        if "tree" in mask["layers"] or "building" in mask["layers"]
    ]
    planted = list(model_trees(city, models))
    for region in regions:
        if not re.fullmatch("[a-z0-9-]+", region):
            raise ValueError("Invalid vegetation region")

        def read(name):
            key = region + "/" + name
            if key not in index["files"]:
                raise ValueError("Missing vegetation asset " + key)
            data = (assets / key).read_bytes()
            if sha256(data).hexdigest() != index["files"][key]:
                raise ValueError("Changed vegetation asset " + key)
            return data

        cfg = json.loads(read("city.json"))
        receipt = json.loads(read("source.json"))
        if cfg["id"] != region or receipt["city"] != region:
            raise ValueError("Mismatched vegetation source")
        sources.append(dict(region=region, release=index["release"], datasets=receipt["datasets"]))
        rows = list(regional_trees(read, cfg["bounds"]))
        stats["trees_input"] += len(rows)
        if not rows:
            continue
        # Convert each site's own local metre grid through geographic coordinates.
        ll = np.array([r[:2] for r in rows]) / cfg["scale"] + cfg["origin"]
        xy = (ll - city.origin) * city.scale
        if not np.isfinite(xy).all() or np.abs(xy).max() >= 100000:
            raise ValueError("Tree outside survey frame")
        points = sh.points(xy)
        w, s, e, n = sh.total_bounds(points)
        roofs = [p for _, _, p in db.nearby((w - 3, s - 3, e + 3, n + 3), ("building",))]
        blocked = sh.STRtree(roofs + masks).query(points, predicate="dwithin", distance=2.1)[0]
        # The original peaks use a 2 m raster. Match neighboring surveys
        # within one pixel diagonal plus tile rounding. Keep each site's own spacing.
        conflict = sh.STRtree([sh.Point(p) for p in planted]).query(
            points, predicate="dwithin", distance=3.2
        )[0]
        keep = np.ones(len(rows), dtype=bool)
        if window:
            keep &= ((ll >= window[:2]) & (ll < window[2:])).all(axis=1)
            stats["trees_outside"] += int((~keep).sum())
        for name, rejected in (("trees_blocked", blocked), ("trees_overlap", conflict)):
            before = keep.sum()
            keep[rejected] = False
            stats[name] += int(before - keep.sum())
        for i in np.flatnonzero(keep):
            x, y = xy[i].tolist()
            planted.append((x, y))
            groups[floor(x / SIZE[1]), floor(y / SIZE[1])].append((x, y, *rows[i][2:]))
    return groups, sources


def write(tiles, trees, cells, stats):
    for x, y, kind, h, seed, variant, medium in trees:
        height = h / 10
        for level in (2, 3) if medium else (3,):
            tile = tiles[level, floor(x / SIZE[level]), floor(y / SIZE[level])]
            tile.point(TYPES[kind], x, y, height, seed, variant * pi / 128, form=variant)
            stats["trees" if level == 3 else "trees_medium"] += 1
        key = floor(x / SIZE[3]), floor(y / SIZE[3])
        ceiling, reach = cells.get(key, (0, 0))
        cells[key] = max(ceiling, height), max(reach, height * 0.52)
