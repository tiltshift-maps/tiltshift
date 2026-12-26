"""Offline tests for survey pagination and output integrity."""

import gzip
from hashlib import sha256
import json
from pathlib import Path
import tempfile
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "compiler"))
from city_surveys import arcgis


class ArcGISTest(unittest.TestCase):
    def test_envelope_rejects_reversed_and_non_geographic_bounds(self):
        for bounds in [[10, 0, -10, 1], [120, 0, 121, 91], [0, 0, float("nan"), 1]]:
            with self.assertRaises(ValueError):
                arcgis.check_bbox(bounds)

    def test_noncontiguous_source_ids_cross_page_limit(self):
        ids = list(range(7, 6011, 3))
        receipt = dict(layer="example", pages={})

        def query(layer, params):
            self.assertEqual(layer, "example")
            if params["where"] == "1=1":
                return {"objectIds": ids[::-1]}, "inventory"
            self.assertEqual(params["orderByFields"], "OBJECTID ASC")
            left, right = map(int, params["where"].split("BETWEEN ")[1].split(" AND "))
            return {
                "features": [{"properties": {"OBJECTID": i}} for i in ids if left <= i <= right]
            }, "hash"

        with patch.object(arcgis, "query", query):
            found = list(arcgis.features(receipt, None, "1=1", "OBJECTID"))
        self.assertEqual([row["properties"]["OBJECTID"] for row in found], ids)
        self.assertEqual(receipt["pages"]["None"]["pages"], [[7, 6004, "hash"], [6007, 6010, "hash"]])

    def test_reject_incomplete_response(self):
        receipt = dict(layer="example", pages={})
        with patch.object(
            arcgis, "query", side_effect=[({"objectIds": [1, 3]}, ""), ({"features": []}, "")]
        ):
            with self.assertRaisesRegex(ValueError, "truncated"):
                list(arcgis.features(receipt, None, "1=1", "OBJECTID"))

    def test_same_bytes_on_replay_and_stale_output_protection(self):
        rows = [dict(properties=dict(id=1, height=13.2)), dict(properties=dict(id=2, height=0))]
        with tempfile.TemporaryDirectory() as root:
            dst = Path(root) / "out.geojsonl.gz"
            receipt = dict(layer="example", edited=1)
            with patch.object(arcgis, "inventory", return_value={"edited": 1}):
                arcgis.save(dst, receipt, rows)
                snapshot = dst.read_bytes()
                arcgis.save(dst, receipt, rows)
            self.assertEqual(snapshot, dst.read_bytes())
            self.assertEqual(receipt["measured"], 1)
            self.assertEqual(receipt["file_sha256"], sha256(snapshot).hexdigest())
            self.assertEqual([json.loads(line) for line in gzip.decompress(snapshot).splitlines()], rows)
            with patch.object(arcgis, "inventory", return_value={"edited": 2}):
                with self.assertRaisesRegex(ValueError, "upstream edit"):
                    arcgis.save(dst, receipt, rows[::-1])
            self.assertEqual(snapshot, dst.read_bytes())


if __name__ == "__main__":
    unittest.main()
