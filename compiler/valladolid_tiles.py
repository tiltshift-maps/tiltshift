"""District-by-district regional map and source archive writer for Valladolid."""

import json
import math
from collections import defaultdict
from hashlib import sha256

import buildings
import numpy as np
import pack
import records
import shapely as sh
import tile
from monterrey import trim_retained_footprint
from provenance import data_source, digest, require
from rasterio import Affine
from rasterio.features import shapes
from shapely.geometry import shape
from store import lines, polygons
from valladolid_inputs import BASE, CITY, EXTENT, ROAD, TILES, connect, nearby, register

S = 2048
OUTPUT = CITY.out
DIRECTORY = BASE / "sources"


def load(p):
    return json.loads(p.read_text())


def setup():
    global bdb, context, treecover, habitat, masktree, cut, datasets, checked
    datasets = register(CITY.path)
    checked = load(CITY.path / "source.json")["checked"]
    bdb = connect(TILES)
    context = connect(ROAD)
    cover = np.load(BASE / "cover.npz")
    treecover = cover["tree"]
    habitat = cover["land"]
    import runpy

    from art import rectangle
    from landmarks import provenance, recipes

    rings = []
    for path in recipes(CITY):
        provenance(path.parent, datasets)
        item = runpy.run_path(str(path))["PLACE"]
        x, y = CITY.xy(*item["at"])
        angle = math.radians(item.get("angle", 0))
        u, v = math.cos(angle), math.sin(angle)
        for ring in item.get("replace", []):
            if len(ring) == 4 and isinstance(ring[0], (int, float)):
                ring = rectangle(*ring)
            rings.append(
                sh.Polygon([(round(x + i * u - j * v, 3), round(y + i * v + j * u, 3)) for i, j in ring])
            )
    cut = sh.union_all(rings)
    sh.prepare(cut)
    masktree = sh.STRtree(rings)
    DIRECTORY.mkdir(exist_ok=True, parents=True)
    pack.decks = {}


def realname(s):
    return (
        s
        if s and s not in ("N/D", "S/N", "Ninguno", "Sin Nombre", "Ninguna", "Sin Referencia", "No Aplica")
        else ""
    )


def clip_areas(x, y):
    # This is the source region's independent classification, simplified per district.
    i, j = (x - EXTENT[0]) // 8, (y - EXTENT[1]) // 8
    a = habitat[j : j + 256, i : i + 256]
    cover = []
    transform = Affine.translation(x, y) * Affine.scale(8, 8)
    for p, k in shapes(a, mask=a > 0, transform=transform):
        q = shape(p)
        if q.area < 3600:
            continue
        for poly in polygons(q.simplify(3, preserve_topology=True)):
            if poly.area > 3500:
                cover.append(("wood" if k == 1 else "lawn", ["", ""], poly))
    return cover


def add_trees(x, y, structures, rawfeatures):
    # Retain individual WorldCover tree cells inside courtyards as well
    # as continuous woodland. Remove sites too close to roofs and roads.
    i, j = (x - EXTENT[0]) // 8, (y - EXTENT[1]) // 8
    v, u = np.where(treecover[j : j + 256, i : i + 256])
    if not len(v):
        return []
    xx = x + u * 8 + 4
    yy = y + v * 8 + 4
    density = np.where((abs(xx) < 2100) & (abs(yy) < 2100), 12, 4)
    choice = ((xx // 8 * 49279) ^ (yy // 8 * 18749)) % 89 < density
    q = sh.points(xx[choice], yy[choice])
    if not len(q):
        return []
    exclusions = [
        g
        for role, m, g in rawfeatures
        if role in ("sea", "beach", "water", "pond", "plaza", "road", "rail", "court")
    ]
    extras = [t[0] for t in structures]
    exclusions.extend(extras)
    if exclusions:
        k = sh.STRtree(exclusions).query(q, predicate="dwithin", distance=4.5)[0]
        q = np.delete(q, np.unique(k))
    if len(q):
        m = masktree.query(q, predicate="dwithin", distance=6)[0]
        q = np.delete(q, np.unique(m))
    trees = []
    for a, b in sh.get_coordinates(q):
        v = buildings.seed(a, b)
        trees.append((a, b, "tree", 5.4 + (v % 16) * 0.26, v, 0))
    return trees


def avenue_lights(x, y, roads, structures, water):
    """Indicative street lighting at level 3, in the spirit of pack.features."""
    avoid = sh.STRtree([g[0] for g in structures] + [p for k, m, p in water])
    lamps = []
    points = []
    angles = []
    for k, (kind, width, _, _, flags, rowid), g in roads:
        if flags or kind not in ("primary", "secondary", "tertiary", "residential", "pedestrian"):
            continue
        if kind == "residential" and (abs(x + 2048) > 7700 or abs(y + 2048) > 5600):
            continue
        if g.length < 28:
            continue
        for dist in np.arange(17, g.length - 6, 47 if kind == "residential" else 38):
            p = g.interpolate(dist)
            if not (x - 9 < p.x < x + S + 9 and y - 9 < p.y < y + S + 9):
                continue
            q = g.interpolate(dist + 1)
            angle = math.atan2(q.y - p.y, q.x - p.x)
            sign = -1 if (rowid + round(dist / 38)) % 2 else 1
            offset = sign * (0.55 * width + 0.9)
            a = p.x - math.sin(angle) * offset
            b = p.y + math.cos(angle) * offset
            if x <= a < x + S and y <= b < y + S:
                points.append(sh.Point(a, b))
                angles.append(angle)
    if not points:
        return lamps
    allowed = np.ones(len(points), dtype=bool)
    for tree, d in ((avoid, 1.75), (masktree, 3.5)):
        allowed[tree.query(points, predicate="dwithin", distance=d)[0]] = False
    for i in np.flatnonzero(allowed):
        lamps.append(("light", [angles[i]], points[i]))
    return lamps


# These five 31e segments form the continuous diagonal alignment. Other
# records with the same street number continue onto a different branch.
FRAILES = {123662, 123682, 123683, 124229, 123684}


# Complete park blocks verified against the 31sip park points and the
# historic F16C66b aerial. Do not expand points into mixed-use blocks.
PARKS = {44867: "San Juan", 45346: "La Candelaria", 45274: "Santa Lucía"}


def plaza_context(x, y, region, structures):
    """Approximate interior beds and seats. Leave a clear perimeter walk."""
    pieces = []
    trees = []
    for layer, idx, op, kind, name, width, block in nearby(context, region.bounds, "block"):
        if layer != "m" or idx not in PARKS:
            continue
        lawn = block.buffer(-3.5)
        centre = lawn.centroid
        corners = list(lawn.minimum_rotated_rectangle.exterior.coords)
        paths = sh.union_all([sh.LineString([q, centre]) for q in corners[:4]])
        edges = lawn.difference(paths.buffer(1.55)).difference(centre.buffer(5.2))
        for bed in polygons(edges):
            pieces.append(("garden", [PARKS[idx], ""], bed))
        # Garden courts are holes within the surrounding paving.
        for p in polygons(block.buffer(-0.7).difference(edges)):
            pieces.append(("plaza", ["", ""], p))
        for n, d in enumerate(np.arange(4, lawn.length, 11)):
            pt = lawn.exterior.interpolate(d)
            if not (x <= pt.x < x + S and y <= pt.y < y + S):
                continue
            if paths.distance(pt) < 3 or any(g[0].distance(pt) < 3 for g in structures):
                continue
            seed = buildings.seed(pt.x, pt.y)
            trees.append((pt.x, pt.y, "palm" if n % 5 == 0 else "tree", 6.1 + seed % 11 * 0.3, seed, 0))
        for a in [0, math.pi / 2, math.pi, math.pi * 1.5]:
            pt = sh.Point(centre.x + 4.7 * math.cos(a), centre.y + 4.7 * math.sin(a))
            pieces.append(("bench", [buildings.seed(pt.x, pt.y), a + math.pi / 2], pt))
    return pieces, trees


def paint_context(x, y, structures):
    region = sh.box(x - 72, y - 72, x + S + 72, y + S + 72)
    land = clip_areas(x, y)
    src = []
    water = []
    roads = []
    extras = []
    bridges = []
    for layer, idx, op, k, name, width, g in nearby(
        context, region.bounds, "land", "road", "stream", "bridge", "regional"
    ):
        if op == "land":
            if k in ("grass", "island"):
                k = "lawn" if k == "grass" else "curb"
            if k in ("lawn", "curb") and g.area < 50:
                continue
            for p in polygons(g):
                if not p.is_valid:
                    p = p.buffer(0)
                label = (
                    name
                    if name not in ("Parque", "Jardín", "Plaza", "Área Verde", "Ninguno", "Sin Nombre")
                    and layer != "m"
                    else ""
                )
                (water if k == "water" else land).append((k, [label, ""], p))
            continue
        for q in lines(g):
            if op == "stream":
                src.append(("stream", [width], q))
            elif op == "bridge":
                if k == "footway":
                    bridges.append(("road", [k, 3, 0, "", 1, 3_000_000 + idx], q))
                # Vehicular lines are not always complete decks. Do not fabricate a deck height.
                else:
                    extras.append(("road", [k, width, 0, "", 0, 2_000_000 + idx], q))
            elif op == "regional":
                extras.append(("road", [k, width, 0, realname(name), 0, 1_000_000 + idx], q))
            elif k == "rail":
                src.append(("rail", [width], q))
            else:
                label = "Calzada de los Frailes" if layer == "e" and idx in FRAILES else realname(name)
                roads.append(("road", [k, width, 0, label, 0, idx], q))
    roadtree = sh.STRtree([r[2] for r in roads])
    for row in extras:
        if not roadtree.query(
            row[2].interpolate(0.5, normalized=True), predicate="dwithin", distance=5.0
        ).size:
            roads.append(row)
    land += water
    features = land + src + roads + bridges
    trees = add_trees(x, y, structures, features)
    courts, plantings = plaza_context(x, y, region, structures)
    features += courts
    trees += plantings
    features += avenue_lights(x, y, [r for r in roads if r[1][-1] not in FRAILES], structures, water)
    return features, trees


def select_buildings(i, j):
    query = "select id,code,x,y,z,src,area,geom,scene from b where ix=? and iy=? order by id"
    result = []
    for row, code, x, y, h, src, area, wkb, scene in bdb.execute(query, (i, j)):
        poly = sh.from_wkb(wkb)
        if sh.intersects_xy(cut, x, y):
            continue
        clipped = cut.intersects(poly)
        pieces = [poly]
        if clipped:
            if poly.intersection(cut).area > min(area * 0.18, 30):
                continue
            # Preserve the remainder of an adjoining roof at every detail
            # level. Keep the surveyed origin for deterministic tile ownership.
            local = sh.union_all(
                [masktree.geometries[k] for k in masktree.query(poly, predicate="dwithin", distance=5)]
            )
            pieces, _ = trim_retained_footprint(poly, local)
        seed = buildings.seed(x, y)
        style = buildings.skin(h, 0, "warehouse" if area > 2300 and h < 16 else "", "", seed, "valladolid")
        levels = max(1, round(h / (3.8 if style in (3, 4, 5) else 3.15)))
        for piece in pieces:
            result.append(
                (
                    (piece, (x, y), h, style, seed, levels, [], "assumed" if src == 4 else "flat", True),
                    (row, code, src, scene, clipped),
                )
            )
    return result


def record(key, ordinal, ref):
    row, code, src, scene, clipped = ref
    refid = f"Plus Code {code}, row {row} in polygon tile 8f5"
    if clipped:
        refid += " (trimmed at landmark boundary)"
    sources = [data_source(datasets, "open-buildings-8f5", refid, "Footprint, confidence and area.")]
    if scene:
        sources.append(data_source(datasets, scene, refid, "June 2023 height and presence samples."))
    reason = {
        2: "Temporal height estimate.",
        4: "Estimated height from footprint area.",
    }[src]
    require(src == 4 or scene, "Missing elevation source")
    return dict(
        version=1,
        id=f"valladolid/3/{key}/{ordinal}",
        license="MIT",
        origin="survey",
        checked=checked,
        description=reason + " Facade and lights are illustrative.",
        sources=sources,
    )


def district(i, j):
    x, y = i * S, j * S
    pairs = select_buildings(i, j)
    bodies = [b for b, _ in pairs]
    features, trees = paint_context(x, y, bodies)
    index = sh.STRtree([p for _, _, p in features])
    detail = defaultdict(list)
    for value, ref in pairs:
        a, b = (math.floor(v / tile.SIZE[3]) for v in value[1])
        detail[a, b].append((value, ref))
    for level in range(3):
        size = min(S, tile.SIZE[level])
        for a, b in pack.sections((x, y, x + S, y + S), size):
            t = tile.Tile(level, a if level else a // 4, b if level else b // 4)
            pack.draw_block(t, a * size, b * size, size, features, bodies, trees, index, None)
            if level:
                t.save(OUTPUT / f"{level}/{a}_{b}.bkt")
            else:
                if bodies:
                    pack.blocks.fill(t, x, y, bodies, features)
                t.save(BASE / f"far/{a}_{b}.bkt")
    packed = {}
    archive = DIRECTORY / f"{i}_{j}.tar.gz"
    tmp = archive.with_suffix(".partial")
    with records.writer(tmp) as tar:
        for a, b in sorted(pack.sections((x, y, x + S, y + S), 512), key=lambda q: f"{q[0]}_{q[1]}"):
            key = f"{a}_{b}"
            t = tile.Tile(3, a, b)
            pack.draw_block(t, a * 512, b * 512, 512, features, [], trees, index, None)
            matches = []
            for value, ref in detail.pop((a, b), []):
                start = len(t.data)
                if buildings.write(t, value):
                    matches.append((t.data[start:], ref))
            path = OUTPUT / f"3/{key}.bkt"
            t.save(path)
            payload = path.read_bytes()
            rows = records.commands(payload, key)
            for n, (command, (original, ref)) in enumerate(zip(rows, matches, strict=True)):
                require(command == original, f"Building command mismatch {key}/{n}")
                records.append(tar, key, n, record(key, n, ref))
            packed[key] = dict(count=len(rows), sha256=sha256(payload).hexdigest())
    require(not detail, "Unassigned roof")
    tmp.replace(archive)
    return dict(sha256=digest(archive), tiles=packed)


def run():
    setup()
    archives = {}
    total = 0
    for n, (i, j) in enumerate(pack.sections(EXTENT, S)):
        entry = district(i, j)
        archives[f"{i}_{j}"] = entry
        total += sum(row["count"] for row in entry["tiles"].values())
        if n % 10 == 0:
            print(n + 1, len(archives), total, flush=True)
    pack.join_far(CITY, EXTENT)
    index = dict(
        version=1,
        city=CITY.id,
        registerSha256=digest(CITY.path / "source.json"),
        count=total,
        archives=archives,
    )
    (DIRECTORY / "index.json").write_text(json.dumps(index, sort_keys=True, indent=2) + "\n")
    (BASE / "coverage.json").write_text(
        json.dumps(
            dict(footprints=total, fine_tiles=sum(len(v["tiles"]) for v in archives.values())), indent=2
        )
        + "\n"
    )
    print("Generated", total, "records")


if __name__ == "__main__":
    run()
