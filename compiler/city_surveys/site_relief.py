"""Keep a local depression from a released model region on a flat city map."""

import gzip
import json
import math
from hashlib import file_digest
import re
import struct

import numpy as np


def depression(grid, x, y, step, position, radius, fade):
    """Retain the original drop around the landmark, with a zero-height border.

    The SDK clamps samples outside the grid to the nearest edge. A flat
    last row and column on each edge therefore extend city grade everywhere.
    Heights cannot increase the existing per-tile visibility ceilings.
    """
    if not all(math.isfinite(m) and m >= step for m in (radius, fade)):
        raise ValueError("The preserved radius and transition must span whole terrain cells")
    ax, ay = position[:2]
    h, w = grid.shape
    inset = min(ax - x, ay - y, x + (w - 1) * step - ax, y + (h - 1) * step - ay)
    if not radius + fade <= inset:
        raise ValueError("Terrain patch extends outside the source grid")
    cols, rows = x + step * np.arange(w), y + step * np.arange(h)
    distance = np.hypot(cols - ax, rows[:, None] - ay)
    weight = np.clip((radius + fade - distance) / fade, 0, 1)
    reference = grid[round((ay - y) / step), round((ax - x) / step)]
    profile = np.rint(np.minimum(grid - reference, 0) * weight * 4).astype(int)
    if profile.min() >= 0 or profile.min() < -32767:
        raise ValueError("Expected a below-grade terrain patch")
    return profile


def terrain_bytes(profile, step, x, y):
    """Encode signed quarter-metre heights in the existing BH01 format."""
    h, w = profile.shape
    data = bytearray(struct.pack("<4sHHHii", b"BH01", step, w, h, x, y))
    for delta in np.diff(profile, axis=1, prepend=0).ravel():
        if -127 <= delta <= 127:
            data.append(int(delta) & 255)
        else:
            data.extend(struct.pack("<bh", -128, int(delta)))
    return gzip.compress(data, compresslevel=9, mtime=0)


def verified(assets, index, path):
    with (assets / path).open("rb") as f:
        if file_digest(f, "sha256").hexdigest() != index["files"].get(path):
            raise ValueError("Changed elevation input " + path)
    return assets / path


def local_relief(config, assets, models):
    """Translate the local grid by the same offset used for the model."""
    from relief import read_grid

    spec = config["localDepression"]
    region, landmark = spec["region"], spec["landmark"]
    if not re.fullmatch(r"[a-z0-9-]+", region) or region not in config["regions"] or not assets:
        raise ValueError("Elevation requires an existing source region")
    index = json.loads((assets / "assets.json").read_bytes())
    old = json.loads(verified(assets, index, region + "/city.json").read_bytes())
    if old["id"] != region or old.get("terrain") != "terrain.bkh":
        raise ValueError("Expected a local terrain grid")
    path = verified(assets, index, region + "/terrain.bkh")
    step, x, y, grid, _, patches = read_grid(path)
    if patches:
        raise ValueError("Local depressions require a single-resolution grid")
    (source,) = [m for m in old["landmarks"] if m["id"] == landmark]
    (target,) = [m for m in models if m["id"] == landmark]
    origin = source["position"]
    dx, dy = [round(a - b) for a, b in zip(target["position"][:2], origin[:2], strict=True)]
    values = depression(grid, x, y, step, origin, spec["radius"], spec["fade"])
    return terrain_bytes(values, step, x + dx, y + dy)
