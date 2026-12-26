"""Offline geometry, source provenance and base-release checks for Singapore."""

import csv
import gzip
from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import shapely as sh
from shapely.affinity import rotate

from city_surveys import singapore as sg


class SingaporeTest(unittest.TestCase):
    def test_floor_plate_inside_rotated_site(self):
        site = rotate(sh.box(0, 0, 110, 55), 32)
        plate = sg.fit(site, site.centroid, 1500, 1.55, 0.1)
        self.assertTrue(site.contains(plate))
        self.assertTrue(plate.is_valid)
        self.assertAlmostEqual(plate.area, 1500)
        self.assertAlmostEqual(site.centroid.distance(plate.centroid), 0)
        edge = rotate(sh.Point(5, 23), 32, origin=site.centroid)
        adjusted = sg.fit(site, edge, 1100, 1.2, 0.03)
        self.assertTrue(site.contains(adjusted))
        self.assertLessEqual(adjusted.centroid.distance(edge), 27)

    def test_reject_unsupported_tower(self):
        site = sh.box(0, 0, 20, 20)
        with self.assertRaisesRegex(ValueError, "Unsupported"):
            sg.fit(site, sh.Point(100, 100), 1500, 1.55, 0.1)
        with self.assertRaisesRegex(ValueError, "Insufficient"):
            sg.fit(site, site.centroid, 1500, 1.55, 0.1)

    def test_no_intersections_or_silent_neighbor_loss(self):
        with TemporaryDirectory() as tmp:
            base = Path(tmp) / "base.gz"
            with gzip.open(base, "wt") as fp:
                for key, shape in [("replace", sh.box(5, 5, 14, 14)), ("keep", sh.box(30, 30, 40, 40))]:
                    data = dict(
                        type="Feature", geometry=json.loads(sh.to_geojson(shape)), properties={"id": key}
                    )
                    fp.write(json.dumps(data) + "\n")
            tower = (sh.box(0, 0, 15, 15), {"id": "tower"})
            out = BytesIO()
            audit = {"replaced": []}
            sg.merge(base, out, [tower], audit)
            self.assertEqual(audit["replaced"], ["replace"])
            self.assertEqual(
                [json.loads(line)["properties"]["id"] for line in out.getvalue().splitlines()],
                ["keep", "tower"],
            )
            with self.assertRaisesRegex(ValueError, "Duplicate or intersecting"):
                sg.merge(base, BytesIO(), [tower, (tower[0], {"id": "other"})], {"replaced": []})
            with self.assertRaisesRegex(ValueError, "marginal"):
                sg.merge(base, BytesIO(), [(sh.box(0, 0, 5.05, 5.05), {"id": "touch"})], {"replaced": []})

    def test_release_and_source_guards(self):
        cfg = json.loads((sg.ROOT / "singapore.json").read_bytes())
        self.assertEqual(sg.file_hash(sg.REVIEW), cfg["towerReviewSha256"])
        with sg.REVIEW.open(newline="") as f:
            for row in csv.DictReader(f):
                self.assertTrue(row["reference"].startswith("https://") or row["wikidata"])
                if row["wikidata"]:
                    self.assertTrue(row["revision"].isdigit())
                if not row["greenMark"]:
                    self.assertTrue(row["wikidata"] and row["longitude"] and row["latitude"])
        with TemporaryDirectory() as tmp:
            cache = Path(tmp)
            bad = cache / "bad.gz"
            bad.write_bytes(b"changed")
            with self.assertRaisesRegex(ValueError, "base"):
                sg.build(bad, cache / "result.gz", cache)
            with patch.object(sg.requests, "get") as get:
                get.return_value.json.return_value = {
                    "data": {"url": "https://example.org/replacement.geojson"}
                }
                with self.assertRaisesRegex(ValueError, "Unexpected Singapore"):
                    sg.cached(cfg["sources"][3], ".geojson", cache, {"archives": {}})
                self.assertEqual(get.call_count, 1)


if __name__ == "__main__":
    unittest.main()
