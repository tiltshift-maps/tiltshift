"""Assemble the BA01 low roof, tower and street overview."""

import gzip
import math
import struct
from collections import defaultdict

import atlas
import numpy as np
import shapely as sh
import valladolid_tiles as p
from rasterio import Affine
from rasterio.features import shapes
from store import lines, polygons
from valladolid_inputs import BASE, EXTENT, ROAD, connect, nearby


def prepare():
    db = connect(ROAD)
    strips = defaultdict(list)
    loops = []
    surface = atlas.Packet()
    bounds = sh.box(*EXTENT)
    # Generalize the broad land cover. Source class is 10 m. The overview only loads at city scale.
    z = np.load(BASE / "cover.npz")["land"]
    a = z[3::6, 3::6] == 1
    for feat, val in shapes(
        a.astype("u1"), mask=a, transform=Affine.translation(*EXTENT[:2]) * Affine.scale(48, 48)
    ):
        q = p.shape(feat)
        if q.area > 76000:
            surface.poly(4, q, tolerance=63, minimum=62000)
    for _, _, op, k, name, w, g in nearby(db, EXTENT, "road", "land", "regional"):
        if op == "land":
            if k in ("park", "water", "garden") and g.area > 16000:
                surface.poly(31 if k == "water" else 3, g.intersection(bounds), minimum=12000)
            continue
        if k not in ("residential", "secondary", "primary", "motorway", "trunk", "tertiary"):
            continue
        x, y = g.coords[0] if g.geom_type == "LineString" else g.centroid.coords[0]
        central = abs(x) < 4800 and abs(y) < 4800
        for seg in lines(g):
            if seg.length < 1:
                continue
            if central:
                if k not in ("trunk", "motorway"):
                    loops.append(seg)
            if (
                k in ("motorway", "primary", "trunk")
                or (k == "secondary" and (-14000 < x < 12400 and -10100 < y < 9000))
                or central
            ):
                width = 17 if k in ("trunk", "motorway") else 12 if k in ("primary", "secondary") else 8
                strips[(width, name)].append(seg)
    for (width, name), v in strips.items():
        for seg in lines(sh.line_merge(sh.MultiLineString(v))):
            if seg.length >= max(36, width * 3.5):
                surface.shape(19, width, [atlas.paths(seg.simplify(9))])
    print("skeleton", surface.count, len(loops), flush=True)
    grid = sh.set_precision(sh.multilinestrings(loops), 1)
    area = sh.get_parts(sh.polygonize(sh.get_parts(sh.node(grid))))
    regions = area[(sh.area(area) >= 3700) & (sh.area(area) < 130000)]
    return surface, regions


def build(surface, regions):
    bodies = connect(p.TILES)
    hits = sh.STRtree(regions)
    towers = bytearray()
    summary = np.zeros((len(regions), 3))
    query = "SELECT id,x,y,z FROM b WHERE z>3.9 AND src<=4 AND z<66 ORDER BY id"
    db = bodies.execute(query)
    while q := db.fetchmany(25000):
        uid, x, y, z = np.asarray(q, dtype=float).T
        allowed = ~sh.intersects_xy(p.cut, x, y)
        ix, k = hits.query(sh.points(x[allowed], y[allowed]), predicate="within")
        elev = z[allowed][ix]
        np.add.at(summary[:, 0], k, 1)
        np.add.at(summary[:, 1], k, elev)
        np.maximum.at(summary[:, 2], k, elev)
    low = atlas.Packet()
    for q, (count, total, peak) in zip(regions, summary):
        if count < 1:
            continue
        height = max(5, round(0.24 * peak + 0.76 * total / count))
        for part in polygons(q.buffer(-10.4, join_style=2)):
            low.poly(32, part, height, 5.8, 1500)
    seen = set()
    for rowid, z, g in bodies.execute(
        "SELECT id,z,geom FROM b WHERE src<4 AND z>=38 AND area BETWEEN 72 AND 14000 ORDER BY id"
    ):
        q = sh.from_wkb(g)
        rect = q.minimum_rotated_rectangle
        if rect.geom_type != "Polygon":
            continue
        a, b, c, d, _ = rect.exterior.coords
        x, y = rect.centroid.coords[0]
        if sh.intersects_xy(p.cut, x, y):
            continue
        x, y = round(x / 2), round(y / 2)
        if (x, y) in seen:
            continue
        seen.add((x, y))
        ratio = math.sqrt(q.area / rect.area)
        yaw = math.atan2(b[1] - a[1], b[0] - a[0]) % math.pi
        span = lambda a, b: max(2, min(96, round(math.dist(a, b) * 0.49 * ratio)))
        towers += struct.pack(
            "<hhBBBB", x, y, min(255, round(z * 0.5)), span(a, b), span(b, c), round(yaw * 255 / math.pi)
        )
    raw = struct.pack("<4sIII", b"BA01", surface.count, low.count, len(towers) // 8)
    data = gzip.compress(raw + surface.ops + low.ops + towers, compresslevel=9, mtime=0)
    dst = p.OUTPUT / "overview.bka"
    dst.write_bytes(data)
    print(dst.name, low.count, len(towers) // 8, len(data), flush=True)


if __name__ == "__main__":
    p.setup()
    build(*prepare())
