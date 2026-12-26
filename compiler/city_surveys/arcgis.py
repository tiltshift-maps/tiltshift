"""Read an ArcGIS polygon layer in OBJECTID order. No URLs require credentials."""

from concurrent.futures import ThreadPoolExecutor
import gzip
import hashlib
from http.client import IncompleteRead
import json
from pathlib import Path
import sys
import tempfile
import time
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen


def download(url):
    for attempt in range(6):
        try:
            request = Request(
                url,
                headers={"Accept-Encoding": "gzip", "User-Agent": "Tiltshift/0.1 offline city compiler"},
            )
            with urlopen(request, timeout=65) as r:
                raw = r.read()
                return gzip.decompress(raw) if r.getheader("Content-Encoding") == "gzip" else raw
        except (OSError, EOFError, IncompleteRead) as error:
            if isinstance(error, HTTPError) and error.code < 500 and error.code not in (408, 429):
                raise
            if attempt == 5:
                raise
            time.sleep(2**attempt)


def query(layer, params):
    url = layer + "/query?" + urlencode(params)
    for attempt in range(5):
        raw = download(url)
        try:
            data = json.loads(raw)
            if "error" in data:
                raise ValueError((url, data["error"]))
            return data, hashlib.sha256(raw).hexdigest()
        except ValueError:
            if attempt == 4:
                raise
            time.sleep(2**attempt)


def inventory(layer):
    raw = download(layer + "?f=json")
    metadata = json.loads(raw)
    if metadata["objectIdField"] != "OBJECTID" or metadata["maxRecordCount"] < 2000:
        raise ValueError("Unexpected ID type or record limit")
    return dict(
        layer=layer,
        edited=metadata["editingInfo"]["dataLastEditDate"],
        metadata_sha256=hashlib.sha256(raw).hexdigest(),
        pages={},
    )


def check_bbox(bbox):
    if bbox is None:
        return
    west, south, east, north = bbox
    if not (-180 <= west < east <= 180 and -90 <= south < north <= 90):
        raise ValueError("Need WGS84 west south east north bounds")


def features(receipt, bbox, where, fields):
    """Check every page against its expected ID list. Bounds are in WGS84."""
    layer = receipt["layer"]
    params = dict(where=where)
    if bbox:
        check_bbox(bbox)
        params.update(
            geometry=",".join(map(str, bbox)),
            inSR=4326,
            geometryType="esriGeometryEnvelope",
            spatialRel="esriSpatialRelIntersects",
        )
    ids, fingerprint = query(layer, dict(params, returnIdsOnly="true", f="json"))
    if ids.get("exceededTransferLimit"):
        raise ValueError("Truncated OBJECTID list")
    ids = sorted(ids["objectIds"])
    if any(x >= y for x, y in zip(ids, ids[1:])):
        raise ValueError("Duplicate IDs")
    receipt["pages"][str(bbox)] = record = dict(ids_sha256=fingerprint, count=len(ids), pages=[])

    def page(start):
        expected = ids[start : start + 2000]
        condition = f"({where}) AND OBJECTID BETWEEN {expected[0]} AND {expected[-1]}"
        p = dict(
            params,
            where=condition,
            f="geojson",
            outSR=4326,
            geometryPrecision=7,
            outFields=fields,
            orderByFields="OBJECTID ASC",
            returnGeometry="true",
        )
        data, digest = query(layer, p)
        rows = data["features"]
        if [r["properties"]["OBJECTID"] for r in rows] != expected:
            raise ValueError(("Query truncated or survey changed", p))
        return rows, [expected[0], expected[-1], digest]

    with ThreadPoolExecutor(max_workers=3) as pool:
        for start in range(0, len(ids), 12000):
            for rows, receipt_entry in pool.map(page, range(start, min(start + 12000, len(ids)), 2000)):
                record["pages"].append(receipt_entry)
                yield from rows


def save(path, receipt, rows):
    """Publish only complete, stable extracts with an adjacent source digest record."""
    path = Path(path)
    if path.suffix != ".gz":
        raise ValueError("Use a .geojsonl.gz output filename")
    with tempfile.TemporaryDirectory(dir=path.parent) as tmp:
        output = Path(tmp) / path.name
        _encode(output, receipt, rows)
        index = output.with_suffix(".json")
        index.write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n")
        output.replace(path)
        index.replace(path.with_suffix(".json"))
    print(
        f"{path}: {receipt['features']} features, {receipt['measured']} heights, "
        f"sha256 {receipt['file_sha256']}",
        file=sys.stderr,
    )


def _encode(output, receipt, rows):
    h = hashlib.sha256()
    n, valid = 0, 0
    with output.open("wb") as fd, gzip.GzipFile(
        filename="", mode="wb", fileobj=fd, mtime=0, compresslevel=6
    ) as stream:
        for feature in rows:
            line = (json.dumps(feature, separators=(",", ":"), allow_nan=False) + "\n").encode()
            stream.write(line)
            h.update(line)
            n += 1
            valid += feature["properties"]["height"] > 0
    if not n or inventory(receipt["layer"])["edited"] != receipt["edited"]:
        raise ValueError("Empty extraction or upstream edit while downloading")
    with output.open("rb") as f:
        receipt.update(
            features=n,
            measured=valid,
            content_sha256=h.hexdigest(),
            file_sha256=hashlib.file_digest(f, "sha256").hexdigest(),
        )
