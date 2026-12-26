"""Fetch USA Structures as gzip GeoJSON Lines within a Census place or subdivision.

Select the complete set of ArcGIS object IDs first. Page those exact IDs
in sorted order and verify every page. No addresses or population data.
"""

import argparse
import collections
import gzip
import hashlib
import http.client
import json
import math
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import time
import urllib.error
import urllib.parse
import urllib.request

from city_survey import config_for

ITEM = "https://www.arcgis.com/sharing/rest/content/items/0ec8512ad21e4bb987d7e848d14e7e24"
LAYER = (
    "https://services2.arcgis.com/FiaPA4ga0iQKduv3/arcgis/rest/services/USA_Structures_View/FeatureServer/0"
)
PLACES = (
    "https://tigerweb.geo.census.gov/arcgis/rest/services/TIGERweb/Places_CouSub_ConCity_SubMCD/MapServer/4"
)
SUBDIVISIONS = PLACES.rsplit("/", 1)[0] + "/1"
DESIGNATED = PLACES.rsplit("/", 1)[0] + "/5"
GEOID_LENGTH = {PLACES: 7, DESIGNATED: 7, SUBDIVISIONS: 10}
LICENSE = "https://creativecommons.org/licenses/by/4.0/"
SOURCE = "usa-structures"


def register(city):
    cfg = config_for(city)
    if cfg["sources"][0]["name"] != "USA Structures" or cfg["sources"][1]["url"] not in GEOID_LENGTH:
        raise ValueError("Expected a USA Structures survey with a TIGERweb boundary")
    return cfg


def fetch(url, log, *, post=False, **params):
    query = urllib.parse.urlencode(params).encode()
    request = urllib.request.Request(
        url if post else url + "?" + query.decode(),
        data=query if post else None,
        headers={"Accept-Encoding": "gzip"},
    )
    for attempt in range(5):
        try:
            with urllib.request.urlopen(request, timeout=100) as r:
                raw = r.read()
                if r.headers.get("Content-Encoding") == "gzip":
                    raw = gzip.decompress(raw)
            data = json.loads(raw)
            if "error" in data:
                raise ValueError(data["error"])
            break
        except (OSError, json.JSONDecodeError, http.client.HTTPException, ValueError) as e:
            if attempt == 4 or (
                isinstance(e, urllib.error.HTTPError) and 400 <= e.code < 500 and e.code not in (408, 429)
            ):
                raise
            print(f"Retrying {url}: {e}", file=sys.stderr, flush=True)
            time.sleep(2**attempt)
    log.append(
        {
            "url": url,
            "query_sha256": hashlib.sha256(query).hexdigest(),
            "response_sha256": hashlib.sha256(raw).hexdigest(),
        }
    )
    return data


def polygons(geom):
    if geom["type"] == "MultiPolygon":
        return geom["coordinates"]
    if geom["type"] == "Polygon":
        return [geom["coordinates"]]
    raise ValueError(f"Unexpected geometry {geom['type']}")


def municipal_area(geom):
    # Index boundary edges in latitude strips. Crossing parity handles
    # holes and detached islands in a valid municipality multipolygon.
    strips = collections.defaultdict(list)
    for polygon in polygons(geom):
        for ring in polygon:
            if ring[0] != ring[-1]:
                raise ValueError("Census ring not closed")
            for a, b in zip(ring, ring[1:]):
                (x0, y0), (x1, y1) = sorted((a, b), key=lambda pt: pt[1])
                if y1 != y0:
                    for row in range(math.floor(y0 * 1000), math.floor(y1 * 1000) + 1):
                        strips[row].append((x0, y0, (x1 - x0) / (y1 - y0), y1))

    def contains(x, y):
        inside = False
        for x0, y0, m, y1 in strips.get(math.floor(y * 1000), ()):
            if y0 <= y < y1 and x < x0 + (y - y0) * m:
                inside = not inside
        return inside

    return contains


def extent(geom):
    points = (point for poly in polygons(geom) for point in poly[0])
    x, y = zip(*points)
    return min(x), min(y), max(x), max(y)


# ArcGIS caps returnIdsOnly at one million, independently of maxRecordCount.
ID_LIMIT = 1_000_000
MAX_SPLIT_DEPTH = 8


def ids_for(county, bbox, log, windows=None):
    """Return one sorted ID set across overlapping envelope intersections."""
    if county and not (len(county) == 5 and county.isdecimal()):
        raise ValueError("Invalid FIPS")
    where = f"FIPS='{county}'" if county else "1=1"

    def collect(bounds, depth):
        opts = dict(
            f="json",
            where=where,
            geometry=",".join(map(str, bounds)),
            geometryType="esriGeometryEnvelope",
            inSR=4326,
            spatialRel="esriSpatialRelIntersects",
        )
        result = fetch(LAYER + "/query", log, returnCountOnly="true", **opts)
        count = result.get("count")
        if type(count) is not int or count < 0 or result.get("exceededTransferLimit"):
            raise ValueError("Invalid object count")
        entry = dict(bbox=bounds, count=count)
        if windows is not None:
            windows.append(entry)
        if not count:
            return set()
        if count <= ID_LIMIT:
            data = fetch(LAYER + "/query", log, returnIdsOnly="true", **opts)
            if not data.get("exceededTransferLimit"):
                ids = data.get("objectIds")
                if not isinstance(ids, list) or len(ids) != count or any(type(i) is not int for i in ids):
                    raise ValueError("Incomplete or invalid object IDs")
                unique = set(ids)
                if len(unique) != count:
                    raise ValueError("Repeated object IDs in a single envelope")
                return unique

        if depth >= MAX_SPLIT_DEPTH:
            raise ValueError("Object ID subdivision limit reached")
        w, s, e, n = bounds
        axis = 0 if e - w >= n - s else 1
        low, high = bounds[axis], bounds[axis + 2]
        middle = (low + high) / 2
        if not low < middle < high:
            raise ValueError("Cannot subdivide object ID envelope")
        left, right = list(bounds), list(bounds)
        left[axis + 2] = right[axis] = middle
        a, b = collect(left, depth + 1), collect(right, depth + 1)
        # A footprint crossing the seam legitimately appears in both children.
        # The parent count checks the union independently of either child.
        entry["overlap"] = len(a) + len(b) - count
        a.update(b)
        if len(a) != count:
            raise ValueError("Object ID union differs from parent count")
        return a

    ids = collect(bbox, 0)
    if not ids:
        raise ValueError("Empty object ID selection")
    return sorted(ids)


def extract(city, output, bbox=None, batch=2000):
    cfg = register(city)
    with TemporaryDirectory(dir=output.parent) as temp:
        return request_rows(city, cfg, output, bbox, batch, Path(temp) / "extract.gz")


def boundary(source, log):
    """A Census-designated place is not necessarily an incorporated city."""
    endpoint = source["url"]
    geoid = source["geoid"]
    if (
        endpoint not in GEOID_LENGTH
        or len(geoid) != GEOID_LENGTH[endpoint]
        or not geoid.isascii()
        or not geoid.isdecimal()
    ):
        raise ValueError("Invalid TIGERweb layer or GEOID")
    (place,) = fetch(
        endpoint + "/query",
        log,
        f="geojson",
        where=f"GEOID='{geoid}'",
        outFields="GEOID,NAME",
        returnGeometry="true",
        outSR=4326,
        geometryPrecision=7,
    )["features"]
    if place["properties"]["GEOID"] != geoid:
        raise ValueError("Wrong Census area")
    return place


def request_rows(city, cfg, output, bbox, batch, partial):
    full = bbox is None
    audit = {"city": city, "source": SOURCE, "license": LICENSE, "requests": []}
    log = audit["requests"]
    item = fetch(ITEM, log, f="json")
    if (
        LICENSE + "legalcode" not in item["licenseInfo"]
        or item["url"] + "/0" != LAYER
        or "FEMA" not in item["accessInformation"]
        or "ORNL" not in item["accessInformation"]
    ):
        raise ValueError("Review source or terms change")
    layer = fetch(LAYER, log, f="json")
    fields = {f["name"]: f["alias"] for f in layer["fields"]}
    if fields.get("HEIGHT") != "Height (meters)" or layer["objectIdField"] != "OBJECTID":
        raise ValueError("Unexpected height or ID field")
    batch = min(batch, layer["maxRecordCount"])
    if batch < 1:
        raise ValueError("Batch size must be positive")
    place = boundary(cfg["sources"][1], log)
    if full and log[-1]["response_sha256"] != cfg["sources"][1]["sha256"]:
        raise ValueError("Census boundary differs from reviewed snapshot")
    inside = municipal_area(place["geometry"])
    bbox = bbox or extent(place["geometry"])
    if not (-180 <= bbox[0] < bbox[2] <= 180 and -90 <= bbox[1] < bbox[3] <= 90):
        raise ValueError("Invalid bounds")
    audit["id_windows"] = []
    ids = ids_for(cfg.get("countyFips"), bbox, log, audit["id_windows"])
    print(city, len(ids), "candidate footprints", file=sys.stderr, flush=True)
    audit.update(
        place=place["properties"],
        bbox=bbox,
        credit=item["accessInformation"],
        modified=item["modified"],
        edit=layer.get("editingInfo"),
        fields="OBJECTID,HEIGHT,OCC_CLS",
        candidates=len(ids),
        batch_size=batch,
    )
    roles = collections.Counter()
    included = measured = missing_geometry = 0
    tallest = 0
    with partial.open("wb") as raw, gzip.GzipFile(
        fileobj=raw, filename="", mode="wb", mtime=0, compresslevel=6
    ) as gz:
        for start in range(0, len(ids), batch):
            want = ids[start : start + batch]
            page = fetch(
                LAYER + "/query",
                log,
                post=True,
                f="geojson",
                objectIds=",".join(map(str, want)),
                outSR=4326,
                geometryPrecision=7,
                returnGeometry="true",
                outFields=audit["fields"],
            )
            rows = sorted(page["features"], key=lambda f: f["properties"]["OBJECTID"])
            if want != [f["properties"]["OBJECTID"] for f in rows]:
                raise ValueError(f"Incomplete page at {start}")
            for feat in rows:
                props, geom = feat["properties"], feat["geometry"]
                if not geom or not geom["coordinates"]:
                    missing_geometry += 1
                    continue
                # Assign each footprint to just one municipality based on
                # its bounding-box center. Leave the full outline intact.
                x0, y0, x1, y1 = extent(geom)
                x, y = (x0 + x1) * 0.5, (y0 + y1) * 0.5
                if not (bbox[0] <= x < bbox[2] and bbox[1] <= y < bbox[3] and inside(x, y)):
                    continue
                h = props["HEIGHT"] or 0
                h = round(h, 2) if 1.5 <= h <= 620 else 0
                role = (props["OCC_CLS"] or "").lower()
                # The existing shader selection treats values starting
                # with g as garages, which does not fit government use.
                if role in ("unclassified", "unknown", "government"):
                    role = ""
                properties = {"id": str(props["OBJECTID"]), "height": h, "role": role, "source": SOURCE}
                out = {"type": "Feature", "properties": properties, "geometry": geom}
                gz.write((json.dumps(out, separators=(",", ":"), allow_nan=False) + "\n").encode())
                roles[role] += 1
                included += 1
                measured += bool(h)
                tallest = max(tallest, h)
            if start % (10 * batch) == 0:
                print(city, start + len(want), "/", len(ids), included, file=sys.stderr, flush=True)
    after = fetch(LAYER, log, f="json")
    if after.get("editingInfo") != audit["edit"]:
        raise ValueError("Source edited during extraction")
    if not included:
        raise ValueError("Empty municipal selection")
    audit.update(
        features=included,
        with_height=measured,
        max_height=tallest,
        roles=roles,
        missing_geometry=missing_geometry,
    )
    with partial.open("rb") as f:
        audit["sha256"] = hashlib.file_digest(f, "sha256").hexdigest()
    if full and audit["sha256"] != cfg["sources"][0]["extractSha256"]:
        raise ValueError("Municipal extract differs from reviewed snapshot")
    partial.replace(output)
    output.with_suffix(".audit.json").write_text(json.dumps(audit, indent=2) + "\n")
    print(city, included, measured, audit["sha256"], flush=True)
    return audit


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("city")
    parser.add_argument("output", type=Path)
    parser.add_argument("--bbox", nargs=4, type=float, metavar=("W", "S", "E", "N"))
    parser.add_argument("--batch", type=int, default=2000)
    options = parser.parse_args()
    extract(options.city, options.output, options.bbox, options.batch)
