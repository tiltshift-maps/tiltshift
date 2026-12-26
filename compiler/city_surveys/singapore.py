"""Add site-constrained CBD tower estimates to the verified Singapore Open Buildings extract."""

import argparse
from collections import defaultdict
import csv
import gzip
from hashlib import sha256
import json
import math
from pathlib import Path
import tempfile
from urllib.parse import urlsplit

import numpy as np
import pyogrio
from pyproj import Transformer
import requests
import shapely as sh

if __package__:
    from .raster import file_hash, verify
else:
    from raster import file_hash, verify

ROOT = Path(__file__).parent
REVIEW = ROOT / "singapore-towers.csv"
FORWARD = Transformer.from_crs(4326, 32648, always_xy=True)
INVERSE = Transformer.from_crs(32648, 4326, always_xy=True)


def cached(source, suffix, cache, audit):
    name = source["dataset"]
    path = cache / (name + suffix)
    if not path.exists():
        api = f"https://api-open.data.gov.sg/v1/public/api/datasets/{name}/poll-download"
        result = requests.get(api, timeout=60)
        result.raise_for_status()
        url = result.json()["data"]["url"]
        parts = urlsplit(url)
        if (
            parts.scheme != "https"
            or parts.netloc != "s3.ap-southeast-1.amazonaws.com"
            or not (
                parts.path == f"/blobs.data.gov.sg/{name}.geojson"
                or (
                    parts.path.startswith(f"/table-downloads-ingest.data.gov.sg/{name}/")
                    and parts.path.endswith(".csv")
                )
            )
        ):
            raise ValueError("Unexpected Singapore data download")
        result = requests.get(url, timeout=240, allow_redirects=False)
        if result.status_code != 200 or sha256(result.content).hexdigest() != source["sha256"]:
            raise ValueError(f"Review the latest Singapore release for {name} before changing the pin")
        path.write_bytes(result.content)
    verify(path, source["sha256"], audit)
    return path


def fit(site, point, area, ratio, cut):
    """Align a chamfered floor plate with the long side of the site's bounding rectangle."""
    if not site.covers(point) or not 150 <= area <= 4000 or not 1 <= ratio <= 3 or not 0 <= cut <= 0.3:
        raise ValueError("Unsupported site or tower dimensions")
    edges = np.diff(sh.get_coordinates(site.minimum_rotated_rectangle), axis=0)
    axis = edges[np.argmax(np.linalg.norm(edges, axis=1))]
    axis = axis / np.linalg.norm(axis)
    along = math.sqrt(area * ratio / (1 - 2 * cut**2)) / 2
    across = along / ratio
    a = 1 - 2 * cut
    coords = np.array([(-a, -1), (a, -1), (1, -a), (1, a), (a, 1), (-a, 1), (-1, a), (-1, -a)])
    plate = (coords * (along, across)) @ np.array([axis, [-axis[1], axis[0]]])
    boundary = site.buffer(-0.8)
    if boundary.is_empty:
        raise ValueError("Site too narrow")
    best = None
    # Prefer the reference point. Stay inside the site when an address marks its edge.
    for radius in range(0, 25, 3):
        for k in range(16 if radius else 1):
            angle = k * math.pi / 8
            centre = (point.x + radius * math.cos(angle), point.y + radius * math.sin(angle))
            g = sh.Polygon(plate + centre).intersection(boundary)
            if g.geom_type != "Polygon" or g.is_empty or not g.is_valid:
                continue
            score = g.area / area - 0.003 * radius
            if best is None or score > best[0]:
                best = (score, g)
        if best and best[0] >= 0.999 - 0.003 * radius:
            break
    if best is None or best[1].area < 0.9 * area or best[1].centroid.distance(point) > 27:
        raise ValueError("Insufficient site support for this tower")
    return best[1].simplify(0.12)


def records(cache, cfg, audit):
    verify(REVIEW, cfg["towerReviewSha256"], audit)
    sources = {s["dataset"]: s for s in cfg["sources"] if "dataset" in s}
    land = cached(sources["d_a8c3546b26712e35021f3a681d0353ae"], ".geojson", cache, audit)
    green = cached(sources["d_da116ef216e3fb501846e1c9faf7e683"], ".geojson", cache, audit)
    energy = cached(sources["d_16e7a5921aef24f610f808b16d1480ce"], ".csv", cache, audit)
    meta, _, wkb, fields = pyogrio.raw.read(
        land, columns=["OBJECTID", "LU_DESC"], bbox=(103.84, 1.27, 103.86, 1.29)
    )
    if meta["crs"] != "EPSG:4326" or list(meta["fields"]) != ["OBJECTID", "LU_DESC"]:
        raise ValueError("Unexpected URA land use schema")
    sites = {
        str(i): g
        for i, g, kind in zip(fields[0], wkb, fields[1], strict=True)
        if kind in {"WHITE", "COMMERCIAL"}
    }
    labels = {str(r["properties"]["OBJECTID"]): r for r in json.loads(green.read_bytes())["features"]}
    with energy.open(newline="") as f:
        totals = defaultdict(list)
        for r in csv.DictReader(f):
            area = r["grossfloorarea"].replace(",", "")
            if r["buildingaddress"] != "NA" and area.isdigit():
                totals[r["buildingaddress"][-6:]].append(int(area))
    with REVIEW.open(newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        g = sh.transform(sh.from_wkb(sites[r["site"]]), FORWARD.transform, interleaved=False)
        if r["greenMark"]:
            label = labels[r["greenMark"]]
            if label["properties"]["ADDRESSPOSTALCODE"].zfill(6) != r["postal"]:
                raise ValueError(f"Postcode changed for {r['name']}")
            x, y = label["geometry"]["coordinates"]
        else:
            if not r["wikidata"] or not r["revision"]:
                raise ValueError("Missing location evidence")
            x, y = float(r["longitude"]), float(r["latitude"])
        point = sh.Point(*FORWARD.transform(x, y))
        levels = int(r["levels"])
        if not 20 <= levels <= 90 or not (r["wikidata"] or r["reference"]):
            raise ValueError("Missing tower evidence")
        if r["plateSqFt"]:
            area = float(r["plateSqFt"]) * 0.09290304
        else:
            if len(totals[r["postal"]]) != 1:
                raise ValueError(f"Expected a single gross floor area for {r['name']}")
            area = totals[r["postal"]][0] / int(r["totalLevels"] or levels)
        fitted = fit(g, point, area, float(r["aspect"]), float(r["cut"]))
        geo = sh.transform(fitted, INVERSE.transform, interleaved=False)
        geo = sh.transform(geo, lambda a: a.round(7))
        if not sh.is_valid(geo):
            raise ValueError("Rounding damaged the fitted tower")
        key = f"sg-site:{r['site']}:{r['greenMark'] or r['wikidata']}"
        props = dict(
            id=key,
            height=float(r["height"]) if r["height"] else levels * 4,
            levels=levels,
            role="office",
            source="illustrative-tower+reported-height"
            if r["height"]
            else "illustrative-tower+estimated-height",
            confidence=None,
        )
        audit["towers"].append(
            {
                **r,
                "id": key,
                "areaM2": round(fitted.area, 1),
                "targetM2": round(area, 1),
                "offsetM": round(point.distance(fitted.centroid), 1),
                "heightM": props["height"],
            }
        )
        yield geo, props


def merge(base, out, additions, audit):
    sites = [g for g, p in additions]
    tree = sh.STRtree(sites)
    ids = {p["id"] for g, p in additions}
    if len(ids) != len(additions) or any(len(tree.query(g, predicate="intersects")) != 1 for g in sites):
        raise ValueError("Duplicate or intersecting reviewed towers")
    replaced = audit["replaced"]
    with gzip.open(base, "rb") as src:
        while lines := src.readlines(2**20):
            gs = sh.from_geojson(lines)
            # Reject an ambiguous edge contact instead of deleting a neighboring building.
            pairs = tree.query(gs, predicate="intersects").T
            drop = set()
            for i, j in pairs:
                if gs[i].intersection(sites[j]).area < 0.05 * min(gs[i].area, sites[j].area):
                    raise ValueError("Review marginal overlap before replacing an outline")
                drop.add(i)
            for idx, row in enumerate(lines):
                if idx in drop:
                    replaced.append(json.loads(row)["properties"]["id"])
                else:
                    out.write(row)
    for g, props in additions:
        rec = dict(type="Feature", geometry=json.loads(sh.to_geojson(g)), properties=props)
        out.write((json.dumps(rec, allow_nan=False, separators=(",", ":")) + "\n").encode())


def build(base, target, cache):
    cfg = json.loads((ROOT / "singapore.json").read_bytes())
    if cfg["id"] != "singapore" or file_hash(base) != cfg["baseSha256"]:
        raise ValueError("Expected the reviewed Singapore base")
    audit = json.loads(base.with_suffix(".audit.json").read_bytes())
    windows = json.dumps(audit["height_windows"], sort_keys=True, separators=(",", ":")).encode()
    if (
        audit["city"] != "singapore"
        or audit["output_sha256"] != cfg["baseSha256"]
        or sha256(windows).hexdigest() != cfg["windowsSha256"]
        or set(audit["archives"].values()) != {r["sha256"] for r in cfg["sources"][:3]}
    ):
        raise ValueError("Expected the matching base audit")
    receipt = target.with_suffix(".audit.json")
    if target.suffix != ".gz" or target.exists() or receipt.exists():
        raise ValueError("Choose an unused .geojsonl.gz output path")
    cache.mkdir(parents=True, exist_ok=True)
    audit.update(base_sha256=cfg["baseSha256"], towers=[], replaced=[])
    additions = list(records(cache, cfg, audit))
    with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
        path = Path(tmp) / "sg.gz"
        with path.open("wb") as raw, gzip.GzipFile(
            filename="", mode="wb", fileobj=raw, compresslevel=6, mtime=0
        ) as out:
            merge(base, out, additions, audit)
        counts = audit["counts"]
        counts["base_emitted"] = counts["emitted"]
        counts["tower_estimates"] = len(additions)
        counts["replaced"] = len(audit["replaced"])
        counts["emitted"] += counts["tower_estimates"] - counts["replaced"]
        audit["output_sha256"] = file_hash(path)
        if audit["output_sha256"] != cfg["sha256"]:
            raise ValueError("Singapore extract differs from reviewed release")
        receipt.write_text(json.dumps(audit, indent=2) + "\n")
        path.rename(target)
    print(json.dumps(counts, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--cache", type=Path, default=Path(".cache/city-surveys"))
    args = parser.parse_args()
    build(args.base, args.output, args.cache)
