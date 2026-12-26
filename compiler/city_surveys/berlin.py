"""Read the Berlin Senate LoD2 CityGML tiles into a WGS84 building survey."""

import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
import gzip
from hashlib import file_digest, sha256
from http.client import IncompleteRead
from io import BytesIO
import json
from math import isfinite
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory
import time
from urllib.error import HTTPError
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET
from zipfile import ZipFile

from pyproj import Transformer
import shapely as sh

BASE = "https://gdi.berlin.de/data/a_lod2/atom/"
CATALOG = BASE + "0.atom"
TERMS = "https://www.govdata.de/dl-de/zero-2-0"
B = "{http://www.opengis.net/citygml/building/1.0}"
G = "{http://www.opengis.net/gml}"
CRS = "urn:adv:crs:ETRS89_UTM33*DE_DHHN2016_NH"
TO_WGS84 = Transformer.from_crs(25833, 4326, always_xy=True)
LIMIT = 32 << 20
# Berlin ALKIS AX_Gebaeude (31001), building function (GFK).
ROLES = {
    **{f"31001_{n}": "industrial" for n in (2100, 2110, 2111, 2112, 2113, 2114, 2120, 2121)},
    **{f"31001_{n}": "warehouse" for n in (2140, 2141, 2142, 2143)},
    **{f"31001_{n}": "parking" for n in (2460, 2461, 2462)},
    "31001_2463": "garage",
    "31001_2464": "garage",
}


def download(url):
    for attempt in range(6):
        try:
            req = Request(url, headers={"User-Agent": "Tiltshift/0.1 offline city compiler"})
            with urlopen(req, timeout=90) as f:
                blob = f.read(LIMIT + 1)
                if f.length and len(blob) <= LIMIT:
                    raise IncompleteRead(blob, f.length)
            if len(blob) > LIMIT:
                raise ValueError("Unexpected archive size")
            return blob
        except (OSError, IncompleteRead) as error:
            if isinstance(error, HTTPError) and error.code < 500 and error.code not in (408, 429):
                raise
            if attempt == 5:
                raise
            time.sleep(2**attempt)


def tile_names(feed):
    root = ET.fromstring(feed)
    if TERMS not in root.findtext("{*}rights", "") or root.findtext("{*}id") != CATALOG:
        raise ValueError("Review changed Berlin license or dataset")
    names = set()
    for el in root.findall("{*}entry/{*}link"):
        if el.get("rel") != "section":
            continue
        name = el.get("title", "")
        if (
            not re.fullmatch(r"LoD2_[0-9]{3}_[0-9]{4}\.zip", name)
            or el.get("href") != BASE + name
            or name in names
        ):
            raise ValueError("Unexpected or repeated Berlin tile")
        names.add(name)
    if not names:
        raise ValueError("Empty Berlin tile inventory")
    return sorted(names)


def ring(element):
    points = element.find(G + "LinearRing/" + G + "posList")
    if points is None or points.get("srsDimension") != "3":
        raise ValueError("Expected an inline 3D linear ring")
    coords = list(map(float, points.text.split()))
    if len(coords) < 12 or len(coords) % 3 or coords[:2] != coords[-3:-1]:
        raise ValueError("Unclosed or truncated ground ring")
    # The third ordinate is absolute DHHN2016 elevation. measuredHeight is already relative.
    lon, lat = TO_WGS84.transform(coords[::3], coords[1::3], errcheck=True)
    return [[round(x, 8), round(y, 8)] for x, y in zip(lon, lat, strict=True)]


def volumes(building, stats):
    """Select unsplit buildings or the child volumes of a compound site."""
    stats["buildings"] += 1
    parent = building.attrib[G + "id"]
    function = building.findtext(B + "function", "")
    parts = building.findall(B + "consistsOfBuildingPart/" + B + "BuildingPart")
    if parts:
        stats["groups"] += 1
        stats["parts"] += len(parts)
    for obj in parts or [building]:
        if obj.find(B + "consistsOfBuildingPart") is not None:
            raise ValueError("Unexpected nested or externally referenced building part")
        key = parent if obj is building else parent + "/" + obj.attrib[G + "id"]
        code = obj.findtext(B + "function") or function
        # Keep cadastral buildings. Other object classes include memorial stones,
        # canopies, antennae and transport structures such as bridge decks.
        if not code.startswith("31001_"):
            stats["other_objects"] += 1
            continue
        if code == "31001_2465":
            stats["underground"] += 1
            continue
        h = obj.find(B + "measuredHeight")
        if h is None or h.get("uom") != "urn:adv:uom:m":
            raise ValueError(f"{key}: missing measured height or wrong unit")
        height = float(h.text)
        if not isfinite(height) or height < 0 or height > 620:
            raise ValueError(f"{key}: unexpected height")
        if height < 1.5:
            stats["low"] += 1
            continue
        # The Solid contains XLinks to these same inline boundary surfaces.
        # Following both streams would duplicate every referenced polygon.
        ground_path = B + "boundedBy/" + B + "GroundSurface"
        ground = obj.findall(ground_path + "//" + G + "Polygon")
        if not ground:
            if obj.find(ground_path) is not None:
                raise ValueError(f"{key}: missing inline ground polygon")
            # A few survey fragments consist solely of a vertical seam.
            stats["without_ground"] += 1
            continue
        polygons = []
        for p in ground:
            exterior = p.find(G + "exterior")
            if exterior is None:
                raise ValueError(f"{key}: missing exterior")
            holes = p.findall(G + "interior")
            stats["holes"] += len(holes)
            polygons.append([ring(exterior), *map(ring, holes)])
        if len(polygons) == 1:
            geometry = dict(type="Polygon", coordinates=polygons[0])
        else:
            geometry = dict(type="MultiPolygon", coordinates=polygons)
        props = dict(id=key, height=round(height, 2))
        if code in ROLES:
            props["role"] = ROLES[code]
            stats[ROLES[code]] += 1
        stats["volumes"] += 1
        yield dict(type="Feature", properties=props, geometry=geometry)


def read_tile(name, blob):
    stats = Counter()
    out = BytesIO()
    with ZipFile(BytesIO(blob)) as z:
        files = z.infolist()
        expected = "LoD2_33_" + name.removeprefix("LoD2_").removesuffix(".zip") + "_1_BE.xml"
        if len(files) != 1 or files[0].filename != expected or files[0].file_size > 256 << 20:
            raise ValueError(f"{name}: expected one bounded CityGML file")
        with z.open(files[0]) as xml:
            declared = False
            for _, item in ET.iterparse(xml):
                if item.tag == G + "Envelope":
                    if item.get("srsName") != CRS:
                        raise ValueError(f"{name}: unexpected CRS")
                    declared = True
                elif item.tag == B + "Building":
                    if not declared:
                        raise ValueError(f"{name}: missing projection")
                    for row in volumes(item, stats):
                        out.write((json.dumps(row, separators=(",", ":"), allow_nan=False) + "\n").encode())
                    item.clear()
            if not declared:
                raise ValueError(f"{name}: no CityGML envelope")
    info = dict(tile=name, bytes=len(blob), sha256=sha256(blob).hexdigest(), counts=dict(stats))
    return info, out.getvalue()


def fetch_tile(name):
    return read_tile(name, download(BASE + name))


def tiles(names, jobs):
    # Bound the number of completed pages buffered behind one slow response.
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        for start in range(0, len(names), 2 * jobs):
            yield from pool.map(fetch_tile, names[start : start + 2 * jobs])


def unique_volumes(results, names, pages, spool):
    """Mark coincident footprints before writing. All ordinary walls start at grade."""
    seen = set()
    highest = {}
    drop = set()
    for n, (name, (info, rows)) in enumerate(zip(names, results, strict=True), 1):
        lines = rows.splitlines()
        if info["tile"] != name or len(lines) != info["counts"].get("volumes", 0):
            raise ValueError(f"Wrong or partial page {name}")
        if lines:
            shapes = sh.to_wkb(sh.normalize(sh.from_geojson(lines)), byte_order=1)
            for raw, geometry in zip(lines, shapes, strict=True):
                props = json.loads(raw)["properties"]
                key, height = props["id"], props["height"]
                if key in seen:
                    raise ValueError(f"Repeated volume {key}")
                index = len(seen)
                seen.add(key)
                footprint = sha256(geometry).digest()
                previous = highest.get(footprint)
                if previous:
                    if previous[0] >= height:
                        drop.add(index)
                        continue
                    drop.add(previous[1])
                highest[footprint] = height, index
        spool.write(rows)
        pages.append(info)
        if n % 25 == 0 or n == len(names):
            print(
                f"Berlin {n}/{len(names)} tiles, {len(highest):,} unique volumes",
                file=sys.stderr,
                flush=True,
            )
    if not seen:
        raise ValueError("Empty Berlin extract")
    return drop


def save(path, feed, names, results):
    """Check every sheet and volume before replacing a previous extract."""
    if path.suffix != ".gz" or not names:
        raise ValueError("Use a .geojsonl.gz destination and a nonempty tile list")
    counts = Counter()
    data_sha = sha256()
    tile_sha = sha256()
    entries = []
    with TemporaryDirectory(dir=path.parent) as tmp:
        target = Path(tmp) / path.name
        scratch = Path(tmp) / "volumes.tmp"
        with gzip.open(scratch, "wb", compresslevel=1) as spool:
            drop = unique_volumes(results, names, entries, spool)
        if download(CATALOG) != feed:
            raise ValueError("Changed Berlin tile inventory")
        for info in entries:
            counts.update(info["counts"])
            tile_sha.update(f"{info['sha256']}  {info['tile']}\n".encode())
        counts["coincident"] = len(drop)
        volumes = 0
        with gzip.open(scratch, "rb") as rows, target.open("wb") as raw, gzip.GzipFile(
            filename="", mode="wb", fileobj=raw, mtime=0, compresslevel=6
        ) as output:
            for n, line in enumerate(rows):
                if n in drop:
                    continue
                output.write(line)
                data_sha.update(line)
                volumes += 1
        if volumes + len(drop) != counts["volumes"]:
            raise ValueError("Incomplete Berlin output")
        with target.open("rb") as f:
            digest = file_digest(f, "sha256").hexdigest()
        audit = dict(
            feed=CATALOG,
            feed_sha256=sha256(feed).hexdigest(),
            tiles=entries,
            tiles_sha256=tile_sha.hexdigest(),
            features=volumes,
            measured=volumes,
            counts=dict(counts),
            content_sha256=data_sha.hexdigest(),
            file_sha256=digest,
        )
        receipt = target.with_suffix(".json")
        receipt.write_text(json.dumps(audit, indent=2, sort_keys=True) + "\n")
        target.replace(path)
        receipt.replace(path.with_suffix(".json"))
    return audit


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("output", type=Path)
    cli.add_argument("--jobs", type=int, choices=range(1, 9), default=4)
    cli.add_argument(
        "--tile", action="append", help="Optional filename from the official feed. Repeat for previews."
    )
    args = cli.parse_args()
    feed = download(CATALOG)
    inventory = tile_names(feed)
    names = sorted(set(args.tile)) if args.tile else inventory
    if not set(names).issubset(inventory):
        cli.error("Unknown tile name")
    audit = save(args.output, feed, names, tiles(names, args.jobs))
    print(audit["features"], audit["file_sha256"])


if __name__ == "__main__":
    main()
