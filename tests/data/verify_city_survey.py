"""Read every high-detail building command back against its normalized survey and record index."""

import argparse
from base64 import b64decode
from collections import Counter
from functools import lru_cache
import gzip
import json
from pathlib import Path
import struct
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "compiler"))
from city_survey import config_for, features, number, sha
from tile import SIZE
from wire import decode


def audit(survey, path, output, assets=None):
    config = config_for(survey)
    name = config.get("packId", survey)
    city = output / name
    source = json.loads((city / "source.json").read_bytes())
    counts = source["counts"]
    record = output.with_name(output.name + ".records.jsonl.gz")
    if source["survey"] != survey or source["pack"] != name:
        raise ValueError("Wrong pack identity")
    if source["sha256"] != sha(path) or source["sha256"] != config.get("sha256", source["sha256"]):
        raise ValueError("Unexpected normalized survey")
    if sha(record) != source["recordsSha256"]:
        raise ValueError("Changed record archive")
    if assets and sha(assets / "assets.json") != source["assets"]:
        raise ValueError("Changed landmark inventory")

    if config["sources"] != source["sources"]:
        raise ValueError("Source credits changed")
    manifest = json.loads((city / "city.json").read_bytes())
    (region,) = json.loads((output / "catalog.json").read_bytes())["cities"]
    if manifest["id"] != name or region["id"] != name or not region["surveyContext"]:
        raise ValueError("Invalid catalog")
    if [r["id"] for r in region["places"]] != [
        r["id"] for r in sorted(manifest["landmarks"], key=lambda r: r["group"] == "detail")
    ]:
        raise ValueError("Landmark directory differs")
    if len(region["places"]) != counts["landmarks"]:
        raise ValueError("Landmark count differs")
    if assets:
        index = json.loads((assets / "assets.json").read_bytes())
        files = {
            path.split("/", 1)[1]: fingerprint
            for path, fingerprint in index["files"].items()
            if path.endswith(".bkm")
        }
        for model in manifest["landmarks"]:
            for field in ("file", "overview"):
                if field in model and files[model[field]] != sha(city / model[field]):
                    raise ValueError("Changed landmark " + model["id"])
    if "localDepression" in config:
        from city_surveys.site_relief import local_relief

        if region.get("terrain") != "terrain.bkh" or manifest.get("terrain") != "terrain.bkh":
            raise ValueError("Missing local terrain")
        if (city / "terrain.bkh").read_bytes() != local_relief(config, assets, manifest["landmarks"]):
            raise ValueError("Changed local terrain")
    west, south, east, north = manifest["bounds"]
    w, h = (east - west) // 256, (north - south) // 256
    coverage = region["coverage"]
    if (
        (coverage["width"], coverage["height"]) != (w, h)
        or len(b64decode(coverage["values"])) != w * h
        or len(b64decode(coverage["occupied"])) != (w * h + 31) // 32
        or len(b64decode(manifest["ceilings"])) != w * h // 2
    ):
        raise ValueError("Coverage dimensions differ")

    fields = {"height": "height", "levels": "levels", "id": "id", **config.get("fields", {})}
    factor = {"m": 1, "ft": 0.3048, "us-ft": 1200 / 3937}[config.get("unit", "m")]
    expected = {}
    sections = config.get("wingSections", {})
    parents = {}
    for row in features(path):
        props = row["properties"]
        key = props[fields["id"]]
        if sections and str(key) in sections:
            parents[str(key)] = key
        if key in expected:
            raise ValueError(f"Duplicate survey ID {key}")
        h = number(props[fields["height"]]) * factor
        floors = int(number(props.get(fields["levels"])))
        if 1.5 <= h <= 620:
            expected[key] = round(round(h, 2) * 10)
        elif 0 < floors < 150:
            expected[key] = round(floors * 3.1 * 10)
        else:
            expected[key] = None
    if len(expected) != counts["input"]:
        raise ValueError("Survey count differs")
    fragments = config.get("landmarkFragments", {})
    if fragments:
        excluded = [key for key in expected if str(key) in fragments]
        if len(excluded) != len(fragments) or counts.get("landmark_fragments") != len(fragments):
            raise ValueError("Landmark fragment count differs")
        for key in excluded:
            del expected[key]
    missing = set()
    for parent, parts in sections.items():
        if parent not in parents or parent not in config.get("retainedWings", {}) or not parts:
            raise ValueError(f"Unmatched shared roof {parent}")
        original = expected.pop(parents[parent])
        for part in parts:
            key = f"{parent}/{part['name']}"
            if key in expected:
                raise ValueError(f"Duplicate roof section {key}")
            expected[key] = round(round(number(part["height"]), 2) * 10) if "height" in part else original
            missing.add(key)

    sizes = Counter()
    seen = Counter()
    styles = Counter()
    methods = Counter()

    if [entry["region"] for entry in source.get("vegetation", [])] != config.get("vegetationRegions", []):
        raise ValueError("Vegetation sources differ")
    trees = Counter()

    def check_points(level, points):
        for point in points:
            _, kind, x, y, h, _, _ = struct.unpack("<BBhhBBB", point)
            if level < 2 or kind > 2 or not h or max(abs(x), abs(y)) > 4096:
                raise ValueError("Invalid survey tree")
        trees[level] += len(points)

    @lru_cache(maxsize=16)
    def commands(x, y):
        tile = city / "3" / f"{x}_{y}.bkt"
        data = gzip.decompress(tile.read_bytes())
        parts, points = [], []
        raw = decode(data, building_commands=parts, point_commands=points)
        if (x, y) not in sizes:
            check_points(3, points)
        if struct.unpack_from("<4sBhh", raw) != (b"BK01", 3, x, y):
            raise ValueError(f"Wrong address in {tile}")
        sizes[x, y] = len(parts)
        return parts

    with gzip.open(record) as rows:
        for line in rows:
            x, y, index, key, method = json.loads(line)
            if missing:
                missing.discard(key)
            if index != seen[x, y]:
                raise ValueError(f"Repeated or missing command in {x}_{y}")
            command = commands(x, y)[index]
            op, style, _, levels, height, ax, ay, roofs = struct.unpack_from("<BBBBHhhH", command)
            if op != 3 or not 0 <= style <= 7 or not levels or not roofs or max(abs(ax), abs(ay)) > 4096:
                raise ValueError(f"Invalid building command at {x}_{y}/{index}")
            if expected[key] is None:
                if method != "assumed" or height not in (42, 95):
                    raise ValueError(f"Unexpected fallback at {key}")
            elif method != "flat" or height != expected[key]:
                raise ValueError(f"Wrong height at {key}")
            seen[x, y] += 1
            styles[style] += 1
            methods[method] += 1

    if missing:
        raise ValueError(f"Missing roof sections {sorted(missing)}")
    # Check the complete grid, including empty tiles near the edge. A
    # missing empty tile otherwise turns into a late 404 while panning.
    total = storage = 0
    for level, step in enumerate(SIZE):
        for x in range(west // step, -(-east // step)):
            for y in range(south // step, -(-north // step)):
                tile = city / str(level) / f"{x}_{y}.bkt"
                total += 1
                storage += tile.stat().st_size
                if level == 3:
                    if (x, y) not in sizes and commands(x, y):
                        raise ValueError(f"Missing all records for {tile}")
                else:
                    points = []
                    raw = decode(gzip.decompress(tile.read_bytes()), building_commands=[], point_commands=points)
                    check_points(level, points)
                    if struct.unpack_from("<4sBhh", raw) != (b"BK01", level, x, y):
                        raise ValueError(f"Wrong address in {tile}")
    if trees[3] != counts.get("trees", 0) or trees[2] != counts.get("trees_medium", 0):
        raise ValueError("Vegetation counts differ")
    if total != counts["tiles"] or storage != counts["tile_bytes"]:
        raise ValueError("Grid count or size differs")
    if seen != sizes or seen.total() != counts["buildings"]:
        raise ValueError("Tile and record counts differ")
    if any(counts.get("height_" + key, 0) != value for key, value in methods.items()):
        raise ValueError("Height counts differ")
    results = dict(
        pack=name, commands=seen.total(), tiles=total, detailTiles=len(sizes), styles=styles, heights=methods
    )
    if source.get("vegetation"):
        results.update(trees=trees[3], treesMedium=trees[2])
    return results


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("survey")
    cli.add_argument("input", type=Path)
    cli.add_argument("pack", type=Path)
    cli.add_argument("--assets", type=Path)
    args = cli.parse_args()
    result = audit(args.survey, args.input, args.pack, args.assets)
    print(json.dumps(result, sort_keys=True))
