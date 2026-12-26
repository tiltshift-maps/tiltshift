"""Offline tests for selective retrieval, deterministic IDs and field handling."""

import gzip
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from city_surveys import usa_structures as us


def ring(lo, hi):
    return [[lo, lo], [lo, hi], [hi, hi], [hi, lo], [lo, lo]]


def footprint(oid):
    heights = {1: 21.05, 2: None, 3: 4500, 4: 14}
    return dict(
        type="Feature",
        geometry=dict(type="Polygon", coordinates=[ring(oid, oid + 0.5)]),
        properties=dict(HEIGHT=heights[oid], OBJECTID=oid, OCC_CLS="Commercial", PROP_ADDR="Private"),
    )


def fake(url, log, **params):
    if url == us.ITEM:
        return dict(
            licenseInfo=us.LICENSE + "legalcode",
            url=us.LAYER[:-2],
            accessInformation="ORNL and FEMA",
            modified=0,
        )
    if url == us.LAYER:
        return dict(
            fields=[dict(name="HEIGHT", alias="Height (meters)")],
            objectIdField="OBJECTID",
            maxRecordCount=2,
            editingInfo={"lastEditDate": 1},
        )
    if url == us.PLACES + "/query":
        log.append({"response_sha256": us.register("philadelphia")["sources"][1]["sha256"]})
        return dict(
            features=[
                dict(
                    properties={"GEOID": "4260000"},
                    geometry=dict(type="Polygon", coordinates=[ring(0, 7), ring(4, 5)]),
                )
            ]
        )
    if params.get("returnIdsOnly"):
        return {"objectIds": [2, 3, 1, 4]}
    assert params["outFields"] == "OBJECTID,HEIGHT,OCC_CLS"
    assert params["post"] and len(params["objectIds"].split(",")) <= 2
    return {"features": [footprint(int(i)) for i in reversed(params["objectIds"].split(","))]}


class Tests(unittest.TestCase):
    def test_mask(self):
        mask = us.municipal_area(
            dict(type="MultiPolygon", coordinates=[[ring(1, 4), ring(2, 3)], [ring(5, 7)]])
        )
        self.assertEqual(
            [mask(x, x) for x in (0.5, 1.5, 2.5, 3.5, 4.5, 5.5, 7.5)],
            [False, True, False, True, False, True, False],
        )

    def test_export(self):
        with tempfile.TemporaryDirectory() as d, patch.object(us, "fetch", side_effect=fake):
            file = Path(d) / "city.gz"
            first = us.extract("philadelphia", file, bbox=(0, 0, 7, 7))
            with gzip.open(file, "rt") as f:
                rows = [json.loads(line)["properties"] for line in f]
            self.assertEqual(first["candidates"], 4)
            self.assertEqual(first["with_height"], 1)
            self.assertEqual([p["id"] for p in rows], ["1", "2", "3"])
            self.assertEqual([p["height"] for p in rows], [21.05, 0, 0])
            self.assertTrue(all(set(p) == {"id", "role", "source", "height"} for p in rows))
            second = us.extract("philadelphia", file, bbox=(0, 0, 7, 7), batch=1)
            self.assertEqual(first["sha256"], second["sha256"])

    def test_pin_and_wrong_city(self):
        with tempfile.TemporaryDirectory() as d, patch.object(us, "fetch", side_effect=fake):
            file = Path(d) / "survey.gz"
            with self.assertRaisesRegex(ValueError, "reviewed snapshot"):
                us.extract("philadelphia", file)
            self.assertFalse(file.exists())
            with self.assertRaisesRegex(ValueError, "USA Structures"):
                us.extract("toronto", file)

    def test_fail_closed(self):
        for kind in ["terms", "schema", "missing-page", "repeat", "edit"]:
            count = 0

            def changed(url, log, **params):
                nonlocal count
                d = fake(url, log, **params)
                if url == us.ITEM and kind == "terms":
                    d["licenseInfo"] = "unreviewed"
                if url == us.LAYER:
                    count += 1
                    if kind == "schema":
                        d["fields"][0]["alias"] = "Height (feet)"
                    if kind == "edit":
                        d["editingInfo"]["lastEditDate"] = count
                if params.get("post") and kind == "missing-page":
                    d["features"].pop()
                if params.get("returnIdsOnly") and kind == "repeat":
                    d["objectIds"].append(3)
                return d

            with self.subTest(kind), tempfile.TemporaryDirectory() as d, patch.object(
                us, "fetch", side_effect=changed
            ):
                file = Path(d) / "city.gz"
                file.write_bytes(b"previous")
                with self.assertRaises(ValueError):
                    us.extract("philadelphia", file, bbox=(0, 0, 7, 7))
                self.assertEqual(file.read_bytes(), b"previous")


if __name__ == "__main__":
    unittest.main()
