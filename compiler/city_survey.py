"""Compile a reviewed city survey and its existing landmarks into an isolated SDK tile root."""

import argparse
from base64 import b64encode
from collections import Counter
from contextlib import closing
import gzip
from hashlib import file_digest
import json
from math import ceil, floor, isfinite
from pathlib import Path
import struct
import re
import shutil
import tempfile

import numpy as np
from scipy.ndimage import distance_transform_edt
import shapely as sh

import buildings
from city_surveys import vegetation
from common import City, compact_json, place_links
from store import Index, polygons, project
from tile import Tile, SIZE
from wire import MAX_BYTES

CONFIG = Path(__file__).with_name("city_surveys")


def sha(path):
    with path.open("rb") as f:
        return file_digest(f, "sha256").hexdigest()


def config_for(name):
    if not re.fullmatch("[a-z0-9]+(-[a-z0-9]+)*", name):
        raise ValueError("Invalid city id")
    config = json.loads((CONFIG / (name + ".json")).read_text())
    if config["id"] != name or not config["sources"]:
        raise ValueError("Survey identity or credits missing")
    for source in config["sources"]:
        if not all(source.get(k) for k in ("name", "credit", "terms", "url", "termsUrl")):
            raise ValueError("Missing source details")
    if not re.fullmatch("[0-9a-f]{64}", config["sha256"]):
        raise ValueError("Missing survey fingerprint")
    return config


def world_replacements(city, models):
    """Keep explicit masks for open-air sites with little roof coverage.

    The host can merge unrelated roofs of equal height into one feature.
    Its existing lot splitter needs geographic rings at catalog load time
    to separate just the footprints covered by these models.
    """
    sites = {m["id"]: m for m in models}
    result = []
    for key in city.config["worldReplacements"]:
        if key not in sites:
            raise ValueError("Missing replacement landmark " + key)
        rings = [m["ring"] for m in sites[key]["masks"] if "building" in m["layers"]]
        if not rings:
            raise ValueError("No building masks for " + key)
        for ring in rings:
            result.append([[round(v, 8) for v in city.ll(x, y)] for x, y in ring])
    return result


def number(value):
    if value is None or value == "":
        return 0
    if isinstance(value, bool) or not isfinite(float(value)):
        raise ValueError("Expected a finite number")
    return float(value)


def features(path):
    # One WGS84 GeoJSON feature per line, with optional gzip and RS framing.
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rb") as f:
        for n, line in enumerate(f, 1):
            if not line.strip():
                continue
            row = json.loads(line.removeprefix(b"\x1e"))
            if row.get("type") != "Feature" or not row.get("properties"):
                raise ValueError(f"{path}:{n}: expected GeoJSON Feature with properties")
            yield row


def wing_masks(config, models, field="retainedWings"):
    """Select building masks only for explicitly reviewed pairs of IDs."""
    by_id = {m["id"]: m for m in models}
    cuts = {}
    for key, site in config.get(field, {}).items():
        if site not in by_id or site not in config.get("worldReplacements", []):
            raise ValueError(f"{key}: unknown shared roof landmark {site}")
        mask = sh.union_all(
            [sh.Polygon(m["ring"]).buffer(0) for m in by_id[site]["masks"] if "building" in m["layers"]]
        )
        if mask.is_empty:
            raise ValueError(f"{key}: no building masks for {site}")
        cuts[key] = mask
    return cuts


def check_fragment(key, shape, mask):
    # Some surveys divide a stadium into individual strips. A tall edge
    # strip can have its centroid outside the authored roof. Do not apply
    # a more aggressive overlap rule to unrelated buildings nearby.
    if shape.area < 5 or shape.area > mask.area / 2 or shape.intersection(mask).area < shape.area * 0.1:
        raise ValueError(f"{key}: footprint no longer matches the reviewed landmark fragment")


def retain_wings(key, shape, mask):
    # Inputs are projected in metres. A small setback keeps the quantized
    # wall from coinciding with a custom wall. Preserve existing courtyards.
    if shape.intersection(mask).area < 0.1 * mask.area:
        raise ValueError(f"{key}: landmark no longer occupies the shared roof")
    result = shape.difference(mask.buffer(0.6, join_style="mitre"))
    if result.area < max(100, 0.1 * shape.area):
        raise ValueError(f"{key}: no substantial building wings remain")
    return result


def roof_parts(city, key, shape, height, sections):
    """Clip reviewed roof sections in order, after subtracting the landmark.

    The windows only select existing survey geometry. A tower wins over its
    podium and omitted areas (such as a road between wings) stay clear.
    """
    if sections is None:
        for poly in polygons(shape):
            yield key, poly, height
        return
    if not sections:
        raise ValueError(f"{key}: empty roof section list")
    names = set()
    for section in sections:
        name = section["name"]
        if not re.fullmatch("[a-z0-9]+(-[a-z0-9]+)*", name) or name in names:
            raise ValueError(f"{key}: invalid or duplicate roof section {name}")
        names.add(name)
        # Section heights are in metres, independent of the source's unit.
        h = number(section.get("height", height))
        if not 1.5 <= h <= 620:
            raise ValueError(f"{key}/{name}: invalid roof section height")
        window = sh.Polygon(section["ring"])
        if not window.is_valid or window.is_empty or not sh.box(-180, -90, 180, 90).covers(window):
            raise ValueError(f"{key}/{name}: invalid WGS84 roof section")
        clip = project(city, window)
        parts = [p for p in polygons(shape.intersection(clip)) if p.area >= 5]
        if not parts:
            raise ValueError(f"{key}/{name}: roof section misses the remaining footprint")
        for poly in parts:
            yield f"{key}/{name}", poly, h
        shape = shape.difference(clip)


def ingest(city, db, rows, stats, window=None, models=()):
    """Write the same municipal record read by buildings.match and pack.py."""
    fields = dict(id="id", height="height", levels="levels", year="year", role="role")
    fields.update(city.config.get("fields", {}))
    factor = {"m": 1, "ft": 0.3048, "us-ft": 1200 / 3937}[city.config.get("unit", "m")]
    cuts = wing_masks(city.config, models)
    fragments = wing_masks(city.config, models, "landmarkFragments")
    if fragments.keys() & cuts.keys():
        raise ValueError("A landmark fragment cannot also have retained wings")
    sections = city.config.get("wingSections", {})
    if not sections.keys() <= cuts.keys():
        raise ValueError("Roof sections require a reviewed shared roof")
    for row in rows:
        stats["input"] += 1
        props = row["properties"]
        key = props[fields["id"]]
        if not isinstance(key, (str, int)) or isinstance(key, bool) or key == "":
            raise ValueError("Missing building identifier")
        g = row.get("geometry")
        if not g or g["type"] not in ("Polygon", "MultiPolygon"):
            raise ValueError(f"{key}: expected polygonal footprint")
        outline = sh.force_2d(sh.from_geojson(json.dumps(g)))
        if outline.is_empty:
            stats["empty"] += 1
            continue
        w, s, e, n = outline.bounds
        if not np.isfinite(sh.get_coordinates(outline)).all() or not (
            -180 <= w <= e <= 180 and -90 <= s <= n <= 90
        ):
            raise ValueError(f"{key}: expected WGS84 longitude, latitude")
        if window and (e < window[0] or n < window[1] or w > window[2] or s > window[3]):
            continue
        shape = project(city, outline)
        if not shape.is_valid:
            stats["repaired"] += 1
            shape = sh.make_valid(shape)
        if fragments and str(key) in fragments:
            check_fragment(key, shape, fragments.pop(str(key)))
            stats["landmark_fragments"] += 1
            continue
        reviewed = None
        if cuts and str(key) in cuts:
            shape = retain_wings(key, shape, cuts.pop(str(key)))
            reviewed = sections.get(str(key))
            stats["shared_roofs"] += 1
        height = number(props[fields["height"]]) * factor
        levels = int(number(props.get(fields["levels"])))
        year = int(number(props.get(fields["year"])))
        role = str(props.get(fields["role"]) or "")
        if not 1.5 <= height <= 620:
            height = 0
        for ref, poly, h in roof_parts(city, key, shape, height, reviewed):
            if window:
                lng, lat = city.ll(*poly.centroid.coords[0])
                if not window[0] <= lng < window[2] or not window[1] <= lat < window[3]:
                    continue
            if poly.area < 5:
                stats["tiny"] += 1
                continue
            if not city.contains(*poly.centroid.coords[0]):
                raise ValueError(f"{key}: outside the city frame, check CRS and bounds")
            db.add("building", poly, [ref, round(h, 2), year, levels, role, []])
            stats["indexed"] += 1
            stats["with_height" if h else "without_height"] += 1
    if cuts and window is None:
        raise ValueError("Missing shared survey roof: " + ", ".join(sorted(cuts)))
    if fragments and window is None:
        raise ValueError("Missing reviewed landmark fragment: " + ", ".join(sorted(fragments)))
    if not stats["indexed"]:
        raise ValueError("No usable buildings in the requested area")


def roof_hull(path, position):
    """Project elevated BM02–05 vertices like src/decode.ts, for older venue
    models whose building masks are missing or cover only a single wing.
    """
    with gzip.open(path) as f:
        header = f.read(22)
        magic, step, size, triangles, c, s = struct.unpack("<4sHIIff", header)
        if (
            magic not in (b"BM02", b"BM03", b"BM04", b"BM05")
            or not 3 <= size <= 300000
            or not 5 <= step <= 1000
            or not 1 <= triangles <= 100000
            or not abs(c * c + s * s - 1) < 0.0001
        ):
            raise ValueError("Unexpected landmark header")
        axes = np.frombuffer(f.read(size * 6), dtype="<i2").reshape(3, size)
    x, y, z = np.cumsum(axes, dtype=np.int16, axis=1) * (step / 1000)
    above = z >= 3
    points = np.column_stack(
        (c * x[above] - s * y[above] + position[0], s * x[above] + c * y[above] + position[1])
    )
    return sh.convex_hull(sh.multipoints(points)).simplify(0.5)


def replacements(model, path, lot):
    masks = model["masks"]
    if lot:
        # lot.replace is the full footprint the live map removes. Some
        # standalone landmark masks describe just the center of the roof.
        keep = [
            dict(ring=m["ring"], layers=[k for k in m["layers"] if k != "building"])
            for m in masks
            if any(k != "building" for k in m["layers"])
        ]
        return keep + [dict(ring=ring, layers=["building"]) for ring in lot["replace"]]
    if not masks and model.get("area"):
        return [dict(ring=model["area"], layers=["building"])]
    hull = roof_hull(path, model["position"])
    if not hull.area:
        return masks
    old = sh.union_all([sh.Polygon(m["ring"]).buffer(0) for m in masks if "building" in m["layers"]])
    if old.intersection(hull).area < 0.4 * hull.area:
        ring = [[round(x, 3), round(y, 3)] for x, y in list(hull.exterior.coords)[:-1]]
        return masks + [dict(ring=ring, layers=["building"])]
    return masks


def regions(city, assets):
    """Move source site coordinates into a common frame. Mesh vertices stay model-local."""
    index = json.loads((assets / "assets.json").read_text())
    if index["survey"] != city.key:
        raise ValueError("Wrong asset directory")
    lots = {r["lot"]["id"]: r["lot"] for r in index["lots"]}
    if len(lots) != len(index["lots"]) or {lot["name"].split(",")[0] for lot in lots.values()} != set(
        city.config["lots"]
    ):
        raise ValueError("Mismatched standalone sites")
    if sorted(c["id"] for c in index["cities"]) != sorted(city.config["regions"]):
        raise ValueError("Mismatched source regions")
    folders = [c["id"] for c in index["cities"]] + list(lots)
    seen = set()
    for folder in folders:

        def verified(name):
            key = folder + "/" + name
            if not re.fullmatch(r"[a-z0-9-]+/(city\.json|landmarks/[a-z0-9-]+\.bkm)", key):
                raise ValueError("Invalid asset path")
            path = assets / key
            if sha(path) != index["files"][key]:
                raise ValueError("Changed asset " + key)
            return path

        data = json.loads(verified("city.json").read_text())
        if data["id"] != folder or (
            folder in lots and [m["id"] for m in data["landmarks"]] != [lots[folder]["place"]["id"]]
        ):
            raise ValueError("Wrong landmark manifest " + folder)
        dx, dy = city.xy(*data["origin"])

        def move(pt):
            return [round(pt[0] + dx, 3), round(pt[1] + dy, 3), *pt[2:]]

        for model in data["landmarks"]:
            if model["id"] in seen:
                raise ValueError("Repeated landmark id " + model["id"])
            seen.add(model["id"])
            model["masks"] = replacements(model, verified(model["file"]), lots.get(folder))
            for field in ("position", "anchor"):
                if field in model:
                    model[field] = move(model[field])
            if "area" in model:
                model["area"] = list(map(move, model["area"]))
            if "reflect" in model:
                model["reflect"] = [[move(a), move(b)] for a, b in model["reflect"]]
            if not city.contains(*model["position"][:2]):
                raise ValueError("Landmark outside survey frame")
            for mask in model["masks"]:
                mask["ring"] = list(map(move, mask["ring"]))
            if model.get("motion") or model.get("consist"):
                raise ValueError("Moving models need a transformed path")
            for field in ("file", "overview"):
                if field in model:
                    path = verified(model[field])
                    target = city.out / model[field]
                    target.parent.mkdir(exist_ok=True)
                    if target.exists():
                        raise ValueError("Conflicting mesh " + model[field])
                    shutil.copyfile(path, target)
            yield model, data["attribution"]


def landmark_masks(models):
    """A broad surveyed podium can contain a custom tower but miss its centroid.
    Keep the world map beneath a replaced complex instead of hiding the tower.
    """
    rings = [
        sh.Polygon(mask["ring"]).buffer(0)
        for m in models
        for mask in m["masks"]
        if "building" in mask["layers"]
    ]
    return sh.STRtree([ring for ring in rings if not ring.is_empty])


def replaced(poly, masks):
    for i in masks.query(poly):
        mask = masks.geometries[i]
        if mask.covers(poly.centroid):
            return True
        overlap = mask.intersection(poly).area
        if (
            overlap > 0.5 * poly.area
            or overlap > max(20, 0.5 * mask.area)
            or (overlap >= 0.2 * poly.area and mask.distance(poly.centroid) <= 2)
        ):
            return True
    return False


def district(db, city, i, j):
    # Assign by centroid, including roofs straddling a district or tile edge.
    size = SIZE[1]
    bounds = (i * size, j * size, (i + 1) * size, (j + 1) * size)
    rows = []
    for row in db.nearby(bounds):
        x, y = row[2].centroid.coords[0]
        if floor(x / size) == i and floor(y / size) == j:
            rows.append(row)
    rows.sort(key=lambda r: (str(r[1][0]), r[2].bounds))
    refs = []
    return zip(buildings.match(rows, city, references=refs), refs, strict=True)


def indices(city, cells, models):
    # Survey context leaves streets and unsurveyed footprints to the base map.
    # Pad the occupied mask to keep boundary buildings visible in a tilted view.
    left, bottom, right, top = (v // 512 for v in city.bounds)
    extent = np.zeros((top - bottom, right - left, 2), dtype="uint8")
    for (x, y), (height, pad) in cells.items():
        extent[y - bottom, x - left] = min(255, ceil(height / 4)), min(255, ceil(pad / 8))
    covered = extent[:, :, 0] > 0
    for m in models:
        x, y = m["position"][:2]
        covered[floor(y / 512) - bottom, floor(x / 512) - left] = True
    mask = distance_transform_edt(~covered.repeat(2, 0).repeat(2, 1))
    codes = np.clip((6 - mask) * 255 / 3, 0, 255).astype("uint8")
    return b64encode(extent.tobytes()).decode(), dict(
        width=codes.shape[1],
        height=codes.shape[0],
        values=b64encode(codes.tobytes()).decode(),
        # Overlapping fringes must yield to the city with an actual roof.
        occupied=b64encode(np.packbits(covered, bitorder="little").tobytes()).decode(),
    )


def bake(city, db, stats, models, record, trees):
    z = SIZE[1]
    left, bottom, right, top = (v // z for v in city.bounds)
    cells = {}
    masks = landmark_masks(models)

    def save(tile, i, j):
        if len(tile.data) > MAX_BYTES:
            raise ValueError("Tile exceeds the SDK size limit")
        size = tile.save(city.out / str(tile.level) / f"{i}_{j}.bkt")[0]
        stats["tile_bytes"] += size
        stats["tiles"] += 1
        stats["max_tile_bytes"] = max(stats["max_tile_bytes"], size)

    for u in range(left // 4, ceil(right / 4)):
        for v in range(bottom // 4, ceil(top / 4)):
            far = Tile(0, u, v)
            for i in range(max(u * 4, left), min(u * 4 + 4, right)):
                for j in range(max(v * 4, bottom), min(v * 4 + 4, top)):
                    tiles = {
                        (d, x, y): Tile(d, x, y)
                        for d in (1, 2, 3)
                        for scale in [2 ** (d - 1)]
                        for x in range(i * scale, (i + 1) * scale)
                        for y in range(j * scale, (j + 1) * scale)
                    }
                    for building, ref in district(db, city, i, j):
                        poly, (x, y), h = building[:3]
                        if len(masks) and replaced(poly, masks):
                            stats["replaced"] += 1
                            continue
                        a, c = floor(x / 512), floor(y / 512)
                        west, south, east, north = poly.bounds
                        pad = max(
                            a * 512 - west, c * 512 - south, east - (a + 1) * 512, north - (c + 1) * 512
                        )
                        ceiling, reach = cells.get((a, c), (0, 0))
                        cells[a, c] = max(ceiling, h), max(reach, pad)
                        buildings.write(far, building)
                        for level in (1, 2, 3):
                            tile = tiles[level, floor(x / SIZE[level]), floor(y / SIZE[level])]
                            if not buildings.write(tile, building) and level == 3:
                                raise ValueError("Unwritten survey building")
                        record.write(compact_json([a, c, tile.counts[2] - 1, ref, building[7]]) + b"\n")
                        stats["buildings"] += 1
                        stats["height_" + building[7]] += 1
                    vegetation.write(tiles, trees.get((i, j), ()), cells, stats)
                    for (_, a, c), tile in tiles.items():
                        save(tile, a, c)
            save(far, u, v)
    if stats["buildings"] + stats["replaced"] != stats["indexed"]:
        raise ValueError("Building count changed during compilation")
    if stats["trees_input"] != sum(stats[k] for k in ("trees", "trees_blocked", "trees_overlap", "trees_outside")):
        raise ValueError("Regional tree count changed during compilation")
    return indices(city, cells, models)


def compile_pack(config, path, assets, output, window=None):
    name = config.get("packId", config["id"])
    if not re.fullmatch("[a-z0-9]+(-[a-z0-9]+)*", name):
        raise ValueError("Invalid pack id")
    if window is not None:
        w, s, e, n = window
        if not (-180 <= w < e <= 180 and -90 <= s < n <= 90):
            raise ValueError("Invalid survey window")
    archive = output.parent / (output.name + ".records.jsonl.gz")
    if output.exists() or archive.exists():
        raise FileExistsError("Use a fresh output directory")
    fingerprint = sha(path)
    if fingerprint != config["sha256"]:
        raise ValueError("Survey input differs from reviewed extract")
    stats = Counter()
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as tmp:
        root = Path(tmp) / "output"
        city = City(
            name,
            config={**config, "id": name, "survey": config["id"], "bounds": [-100000] * 2 + [100000] * 2},
            cache=Path(tmp),
            output=root,
        )
        # One provider may contribute multiple lidar windows. Keep each
        # receipt in source.json, but show the same credit and URL only once.
        attribution = []
        for source in config["sources"]:
            credit = {"name": source["credit"], "href": source["termsUrl"]}
            if credit not in attribution:
                attribution.append(credit)
        models = []
        if assets:
            for model, credits in regions(city, assets):
                models.append(model)
                for c in credits:
                    if c not in attribution:
                        attribution.append(c)
        stats["landmarks"] = len(models)
        db = Index(city, "survey", write=True)
        with closing(db.cx):
            ingest(city, db, features(path), stats, window, models)
            db.cx.commit()
            bounds = db.cx.execute("SELECT min(west),min(south),max(east),max(north) FROM boxes").fetchone()
            trees, tree_sources = vegetation.load(city, assets, db, models, stats, window)
            for group in trees.values():
                xy = np.array([r[:2] for r in group])
                bounds = [*np.minimum(bounds[:2], xy.min(axis=0)), *np.maximum(bounds[2:], xy.max(axis=0))]
            # Include the full reaches of models near waterfronts and parks.
            for m in models:
                x, y = m["position"][:2]
                radius = m["radius"]
                bounds = [
                    min(bounds[0], x - radius),
                    min(bounds[1], y - radius),
                    max(bounds[2], x + radius),
                    max(bounds[3], y + radius),
                ]
            city.bounds = [
                (floor if i < 2 else ceil)((p + (-768 if i < 2 else 768)) / 2048) * 2048
                for i, p in enumerate(bounds)
            ]
            with (Path(tmp) / "records.gz").open("wb") as f, gzip.GzipFile(
                fileobj=f, filename="", mode="wb", mtime=0
            ) as record:
                ceilings, coverage = bake(city, db, stats, models, record, trees)
        common = dict(
            id=name,
            name=config["name"],
            origin=city.origin,
            scale=city.scale,
            bounds=city.bounds,
            attribution=attribution,
            home=config["home"],
            surveyContext=True,
        )
        if "localDepression" in config:
            from city_surveys.site_relief import local_relief

            grid = local_relief(config, assets, models)
            common["terrain"] = "terrain.bkh"
            (city.out / common["terrain"]).write_bytes(grid)
        manifest = dict(common, version=1, ceilings=ceilings, landmarks=models)
        catalog = dict(version=1, cities=[dict(common, coverage=coverage, places=place_links(models))])
        if assets and config.get("worldReplacements"):
            catalog["cities"][0]["replace"] = world_replacements(city, models)
        (city.out / "city.json").write_bytes(compact_json(manifest))
        (root / "catalog.json").write_bytes(compact_json(catalog))
        audit = dict(
            survey=config["id"],
            pack=name,
            sources=config["sources"],
            sha256=fingerprint,
            window=window,
            counts=stats,
            recordsSha256=sha(Path(tmp) / "records.gz"),
            assets=sha(assets / "assets.json") if assets else None,
        )
        if tree_sources:
            audit["vegetation"] = tree_sources
        (city.out / "source.json").write_bytes(compact_json(audit))
        (Path(tmp) / "records.gz").rename(archive)
        root.rename(output)
    return audit


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("city")
    cli.add_argument("input", type=Path)
    cli.add_argument("output", type=Path)
    cli.add_argument("--assets", type=Path, help="Staged releases from city_surveys/assets.mjs")
    cli.add_argument("--window", nargs=4, type=float, metavar=("W", "S", "E", "N"))
    args = cli.parse_args()
    result = compile_pack(config_for(args.city), args.input, args.assets, args.output, args.window)
    print(json.dumps(result["counts"], indent=2))
