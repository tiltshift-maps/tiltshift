"""Join Open Buildings v3 outlines to 2023 Temporal model heights using city registry settings."""

from functools import partial
import gzip
from hashlib import sha256
import json
from pathlib import Path
from urllib.parse import urlsplit

import numpy as np
import requests
import shapely as sh

if __package__:
    from .raster import extract, group, options, read_grid, verify
else:
    from raster import extract, group, options, read_grid, verify

TEMPORAL = "https://storage.googleapis.com/open-buildings-temporal-data/v1"
URA = "https://api-open.data.gov.sg/v1/public/api/datasets/d_8594ae9ff96d0c708bc2af633048edfb/poll-download"


def reference(path, url, expected, audit):
    if not path.exists():
        if url == URA:
            r = requests.get(url, timeout=60)
            r.raise_for_status()
            url = r.json()["data"]["url"]
            parts = urlsplit(url)
            if (
                parts.scheme != "https"
                or parts.netloc != "s3.ap-southeast-1.amazonaws.com"
                or parts.path != "/blobs.data.gov.sg/d_8594ae9ff96d0c708bc2af633048edfb.geojson"
            ):
                raise ValueError("Unexpected URA download host")
        r = requests.get(url, timeout=120)
        r.raise_for_status()
        if sha256(r.content).hexdigest() != expected:
            raise ValueError(f"Unexpected bytes for {path.name}")
        path.write_bytes(r.content)
    verify(path, expected, audit)
    return json.loads(path.read_bytes())


def manifest(catalog):
    if [b["id"] for b in catalog["bands"]][1:3] != ["building_height", "building_presence"]:
        raise ValueError("Unexpected Google Temporal band order")
    for t in catalog["tilesets"][0]["sources"]:
        a = t["affineTransform"]
        x, y = a["translateX"], a["translateY"]
        w, h = t["dimensions"]["width"], t["dimensions"]["height"]
        if (a["scaleX"], a["scaleY"]) != (0.5, -0.5):
            raise ValueError("Unexpected Google Temporal grid resolution")
        # The prefix is part of the S2 token. A slash would point to a different object.
        url = catalog["uriPrefix"].replace("gs://", "https://storage.googleapis.com/") + t["uris"][0]
        if not url.startswith(TEMPORAL + "/geotiffs/"):
            raise ValueError("Unexpected Google Temporal host")
        yield url, (x, y - h * 0.5, x + w * 0.5, y)


def candidates(file, bbox, token, counts):
    west, south, east, north = bbox
    header = b"latitude,longitude,area_in_meters,confidence,geometry,full_plus_code"
    if file.readline().strip() != header:
        raise ValueError("Unexpected Open Buildings CSV schema")
    for n, line in enumerate(file, 2):
        # Skip nonlocal rows before decoding WKT from multi-gigabyte CSVs.
        y, x, other = line.split(b",", 2)
        if not (south <= float(y) <= north and west <= float(x) <= east):
            continue
        area, score, other = other.split(b",", 2)
        if float(area) < 15 or float(score) < 0.70:
            counts["small_or_low_confidence"] += 1
            continue
        geom, _ = other.rsplit(b",", 1)
        if geom[:1] != b'"' or geom[-1:] != b'"':
            raise ValueError(f"Expected quoted WKT at line {n}")
        yield geom[1:-1], f"{token}:{n}", float(score)


def outlines(args, cfg, token, transform, audit):
    verify(args.archive, cfg["sources"][0]["sha256"], audit)
    region = None
    if cfg["openBuildings"].get("boundary") == "ura":
        data = reference(args.cache / "singapore-mask.geojson", URA, cfg["sources"][2]["sha256"], audit)
        region = sh.union_all([sh.from_geojson(json.dumps(f["geometry"])) for f in data["features"]])
        sh.prepare(region)
    counts = audit["counts"]

    def batch(rows):
        geo = sh.from_wkt([row[0] for row in rows], on_invalid="fix")
        if region is not None:
            centroids = sh.centroid(geo)
            mask = sh.intersects_xy(region, sh.get_x(centroids), sh.get_y(centroids))
            geo = geo[mask]
            counts["outside_ura"] += len(rows) - len(geo)
            rows = [row for row, keep in zip(rows, mask, strict=True) if keep]
        geo = sh.transform(geo, transform.transform, interleaved=False)
        if grid := cfg["openBuildings"].get("gridMetres"):
            geo = sh.set_precision(sh.make_valid(geo), grid)
        return geo, [r[1] for r in rows], [r[2] for r in rows], f"open-buildings-{token}+temporal-2023"

    with gzip.open(args.archive, "rb") as f:
        rows = []
        for row in candidates(f, args.bbox, token, counts):
            rows.append(row)
            if len(rows) >= 20000:
                yield batch(rows)
                rows = []
        if rows:
            yield batch(rows)


def deduplicate(groups, counts):
    # Coarse snapping can merge tiny neighbors. Retain the best
    # detection for each shape and record how many were removed.
    for k, rows in groups.items():
        unique = {}
        for row in rows:
            shape = sh.normalize(row[0]).wkb
            if shape not in unique or unique[shape][2] < row[2]:
                unique[shape] = row
        counts["duplicate_after_snapping"] += len(rows) - len(unique)
        groups[k] = list(unique.values())


def raster(crs, sources, i, j, bounds):
    x0, y0, x1, y1 = bounds
    shape = (int((y1 - y0) / 2), int((x1 - x0) / 2))
    heights = np.full(shape, np.nan, dtype=np.float32)
    presence = np.full(shape, -1.0, dtype=np.float32)
    grids = []
    for url, (west, south, east, north) in sources:
        left, bottom, right, top = max(x0, west), max(y0, south), min(x1, east), min(y1, north)
        if left >= right or bottom >= top:
            continue
        data, grid = read_grid(url, crs, (left, bottom, right, top), [2, 3], 0.5)
        grids.append(grid)
        where = np.s_[
            int((y1 - top) // 2) : int((y1 - bottom) // 2), int((left - x0) // 2) : int((right - x0) // 2)
        ]
        # Adjacent S2 images overlap. Prefer the stronger building signal.
        mask = (data[1] > presence[where]) & (data[0] >= 0) & (data[0] <= 100)
        np.copyto(heights[where], data[0], where=mask)
        np.copyto(presence[where], data[1], where=mask)
    if not grids:
        raise ValueError(f"No raster sources cover populated grid {i},{j}")
    return heights, presence, x0, y1, grids


def prepare(args, cfg, forward, audit):
    args.cache.mkdir(exist_ok=True, parents=True)
    spec = cfg["openBuildings"]
    crs, token = spec["epsg"], spec["token"]
    rows = outlines(args, cfg, token, forward, audit)
    groups = group(rows, forward.transform_bounds(*args.bbox), audit["counts"])
    if spec.get("gridMetres"):
        deduplicate(groups, audit["counts"])
    name = f"{token[:2]}_EPSG_{crs}"
    url = f"{TEMPORAL}/manifests/{name}_2023_06_30.json"
    catalog = reference(args.cache / (name + ".json"), url, cfg["sources"][1]["sha256"], audit)
    return groups, partial(raster, crs, list(manifest(catalog)))


if __name__ == "__main__":
    from city_survey import config_for

    cli = options(__doc__)
    cli.add_argument("--city", required=True)
    cli.add_argument("--cache", type=Path, default=Path(".cache/city-surveys"))
    args = cli.parse_args()
    spec = config_for(args.city)["openBuildings"]
    extract(args, args.city, spec["epsg"], spec["bounds"], prepare, height_step=spec.get("heightStepMetres"))
