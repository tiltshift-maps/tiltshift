"""Los Angeles County eGIS LARIAC 2020 in metres, clipped by municipal boundaries."""

import argparse
import math
import sys
import shapely
from shapely.geometry import shape

if __package__:
    from .arcgis import check_bbox, features, inventory, query, save
else:
    from arcgis import check_bbox, features, inventory, query, save

BASE = "https://services.arcgis.com/RmCCgQtiZLDCtblq/arcgis/rest/services/"
BUILDINGS = BASE + "Countywide_Building_Outlines_(2020)/FeatureServer/0"
CITIES = BASE + "eGIS_Boundaries_Political/FeatureServer/4"
NAMES = ("Los Angeles", "Beverly Hills", "West Hollywood")
FILTER = "CODE = 'Building'"
FIELDS = "OBJECTID,HEIGHT"
# In this release these three distant sites have nearly identical inferred
# terrain at 553.18–553.19 ft. Adjacent surveys put grade 63–279 m higher.
# Pair the ID with its observed value so a later correction can be used.
BAD_READINGS_FT = {1644934: 923.62, 1652899: 631.73, 1623186: 214.7}


def height_m(oid, feet):
    if not feet or BAD_READINGS_FT.get(oid) == feet:
        return 0
    height = feet * 1200 / 3937
    return round(height, 2) if 0.5 <= height <= 620 else 0


def city_boundary(receipt):
    where = (
        "CITY_NAME IN ("
        + ",".join("'" + name + "'" for name in NAMES)
        + ") AND FEAT_TYPE IN ('Land','Pier')"
    )
    data, fingerprint = query(
        CITIES,
        dict(
            where=where,
            outSR=4326,
            outFields="OBJECTID,CITY_NAME",
            f="geojson",
            orderByFields="OBJECTID ASC",
            returnGeometry="true",
        ),
    )
    if data.get("exceededTransferLimit") or {r["properties"]["CITY_NAME"] for r in data["features"]} != set(
        NAMES
    ):
        raise ValueError("Missing cities or clipped municipal boundaries")
    receipt.update(boundary=CITIES, boundary_sha256=fingerprint, cities=NAMES)
    region = shapely.union_all([shapely.make_valid(shape(r["geometry"])) for r in data["features"]])
    shapely.prepare(region)
    return region


def outlines(receipt, bbox):
    boundary = city_boundary(receipt)
    w, s, e, n = bbox or boundary.bounds
    seen = set()
    for x in range(math.floor(w * 20), math.ceil(e * 20)):
        for y in range(math.floor(s * 20), math.ceil(n * 20)):
            cell = [max(w, x / 20), max(s, y / 20), min(e, (x + 1) / 20), min(n, (y + 1) / 20)]
            if not shapely.intersects(boundary, shapely.box(*cell)):
                continue
            full = shapely.covers(boundary, shapely.box(*cell))
            for feature in features(receipt, cell, FILTER, FIELDS):
                props = feature["properties"]
                oid = props["OBJECTID"]
                if oid in seen:
                    continue
                geom = feature["geometry"]
                if not geom or geom["type"] not in ("Polygon", "MultiPolygon"):
                    raise ValueError(f"Missing polygon {oid}")
                if not full and not shapely.intersects(boundary, shape(geom)):
                    continue
                seen.add(oid)
                attrs = dict(id=oid, height=height_m(oid, props["HEIGHT"]))
                yield dict(type="Feature", properties=attrs, geometry=geom)
            print(cell, len(seen), file=sys.stderr, flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out")
    parser.add_argument("--bbox", type=float, nargs=4, metavar=("W", "S", "E", "N"))
    args = parser.parse_args()
    check_bbox(args.bbox)
    receipt = inventory(BUILDINGS)
    receipt.update(filter=FILTER, fields=FIELDS, bbox=args.bbox, excluded_heights_ft=BAD_READINGS_FT)
    save(args.out, receipt, outlines(receipt, args.bbox))


if __name__ == "__main__":
    main()
