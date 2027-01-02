"""Local survey pack. Run the source gate before executing trusted SDK recipes."""

import argparse
import base64

import bounds
import cancun_overview as overview
import cancun_tiles as tiles
from cancun_inputs import BASE, CITY, verify_inputs
from common import compact_json, place_links
from landmarks import recipes, run
from provenance import provenance, read, register, require
from world import territory


def gate():
    records = register(CITY.path)
    models = list(recipes(CITY))
    for p in models:
        provenance(p.parent, records)
    print(len(models), "checked recipes", len(records), "registered sources", flush=True)


def finalize():
    from object_cli import validate_item
    from provenance import receipt

    path = CITY.out / "city.json"
    scene = read(path)
    for m in scene["landmarks"]:
        validate_item(m)
        p = CITY.path / "landmarks" / m["id"] / "model.py"
        require(
            receipt(p, provenance(p.parent), CITY.out, m)
            == read(CITY.out / "landmarks" / m["id"] / "source.json"),
            "Stale model receipt",
        )
    for k in ["terrain", "overview", "ceilings"]:
        scene.pop(k, None)
    scene.update(
        terrain="terrain.bkh",
        overview="overview.bka",
        ceilings=base64.b64encode((CITY.out / "bounds.bki").read_bytes()).decode(),
        home=dict(center=[-86.77, 21.133], zoom=14.2, bearing=19, pitch=52, altitude=10),
    )
    path.write_bytes(compact_json(scene) + b"\n")
    entry = {
        k: scene[k]
        for k in ["id", "name", "origin", "bounds", "scale", "terrain", "overview", "home", "attribution"]
    }
    entry.update(places=place_links(scene["landmarks"]), coverage=territory(CITY, inland=True))
    # The terrain and mapped sea cover the same footprint.
    catalog = CITY.out.parent / "catalog.json"
    data = read(catalog) if catalog.exists() else dict(version=1, cities=[])
    data["cities"] = [v for v in data["cities"] if v["id"] != CITY.id] + [entry]
    catalog.write_bytes(compact_json(data) + b"\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_mutually_exclusive_group()
    actions.add_argument(
        "--check", action="store_true", help="Check all source records without executing models"
    )
    actions.add_argument(
        "--audit", action="store_true", help="Check all generated roof records against the pack"
    )
    actions.add_argument(
        "--fresh", action="store_true", help="Rebuild intermediate files from pinned inputs"
    )
    args = parser.parse_args()
    gate()
    if args.check:
        raise SystemExit()
    if args.audit:
        from records import audit_archives

        print("Verified building records", audit_archives(CITY.path, CITY.out, BASE / "sources", deep=True))
        raise SystemExit()
    if args.fresh:
        from cancun_coast import build
        from cancun_inputs import roofs, store

        print(verify_inputs(CITY), "verified files")
        store()
        roofs()
        build()
    run(CITY)
    tiles.run()
    overview.build(*overview.prepare())
    from cancun_coast import grade

    grade()
    bounds.run(CITY)
    finalize()
