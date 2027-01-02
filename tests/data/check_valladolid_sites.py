"""Check the staged Valladolid scene against the registered geography."""

import json
import sys
from pathlib import Path

import shapely as sh

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "compiler"))
from monterrey import verify_inputs
from provenance import read, require
from valladolid_inputs import BASE, CITY, ROAD, connect


def run():
    print("Checked inputs", verify_inputs(CITY))
    db = connect(ROAD)
    doc = read(CITY.out / "city.json")
    buildings = []
    for item in doc["landmarks"]:
        rings = [sh.Polygon(m["ring"]) for m in item["masks"] if "building" in m["layers"]]
        site = sh.union_all(rings)
        if not site.is_empty:
            for other, outline in buildings:
                require(site.intersection(outline).area < 0.1, f"Overlap with {other} at {item['id']}")
            buildings.append((item["id"], site))
    source_ids = {p.parent.name for p in (CITY.path / "landmarks").glob("*/model.py")}
    built_ids = [item["id"] for item in doc["landmarks"]]
    require(len(source_ids) == len(built_ids) and set(built_ids) == source_ids, "Stale landmark inventory")
    require(
        {p.name for p in (CITY.out / "landmarks").iterdir() if p.is_dir()} == source_ids,
        "Stale model receipts",
    )
    files = {item[k] for item in doc["landmarks"] for k in ("file", "overview") if k in item}
    require(
        {p.relative_to(CITY.out).as_posix() for p in (CITY.out / "landmarks").glob("*.bkm")} == files,
        "Stale model geometry",
    )
    # Ensure no accidental excavation in the unverified cenote block.
    block = sh.from_wkb(db.execute("select geom from features where layer='m' and fid=45489").fetchone()[0])
    for item in doc["landmarks"]:
        for mask in item["masks"]:
            if "cut" in mask["layers"]:
                require(sh.Polygon(mask["ring"]).disjoint(block), "Review any cut in the cenote block")
    route = sh.line_merge(
        sh.union_all(
            [
                sh.from_wkb(r[0])
                for r in db.execute(
                    "select geom from features where layer='e' and fid in (123662,123682,123683,123684,124229)"
                )
            ]
        )
    )
    require(
        route.geom_type == "LineString" and 600 < route.length < 660,
        "Check the five linked street sections",
    )
    print("Calzada length in metres", round(route.length, 2))
    require(
        json.loads((BASE / "levels.json").read_text())["grade"]["seam_max_m"] == 0, "Check terrain seams"
    )
    print("Checked sites", len(doc["landmarks"]))


if __name__ == "__main__":
    run()
