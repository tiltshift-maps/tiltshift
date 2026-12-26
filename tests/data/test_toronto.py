"""Synthetic 3D multipatches for the Toronto roof-tier reader."""

import gzip
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

import shapely as sh

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "compiler"))
from city_surveys.toronto import convert, prepare, roofs


def patch(source="City Planning", height=70):
    def square(width, z):
        return [
            [
                [-79.38 + x / 80600, 43.7 + y / 111100, z]
                for x, y in [(0, 0), (width, 0), (width, width), (0, width), (0, 0)]
            ]
        ]

    return dict(
        type="Feature",
        properties=dict(source=source, bldheight=height, buildingid=87, tile="23Q"),
        geometry=dict(type="MultiPolygon", coordinates=[square(60, 90), square(60, 112), square(20, 170)]),
    )


class TorontoTest(unittest.TestCase):
    def test_planning_tower_does_not_extrude_the_entire_podium(self):
        top, base = list(roofs(patch()))
        self.assertEqual([top[0], base[0]], [70, 12])
        tower, podium = [sh.from_geojson(json.dumps(row[1])) for row in (top, base)]
        self.assertAlmostEqual(tower.area * 80600 * 111100, 400, places=3)
        self.assertAlmostEqual(podium.area * 80600 * 111100, 3200, places=3)
        self.assertAlmostEqual(tower.intersection(podium).area, 0)

    def test_survey_uses_true_lowest_vertex_and_merges_close_planes(self):
        row = patch("Geospatial Competency Centre")
        self.assertEqual([h for h, _ in roofs(row)], [80, 22])
        extra = row["geometry"]["coordinates"][1]
        row["geometry"]["coordinates"].append([[[x, y, z + 0.2] for x, y, z in extra[0]]])
        self.assertEqual([h for h, _ in roofs(row)], [80, 22.2])

    def test_require_z_and_reviewed_sources(self):
        row = patch()
        row["geometry"]["coordinates"][0][0] = [p[:2] for p in row["geometry"]["coordinates"][0][0]]
        with self.assertRaises(ValueError):
            list(roofs(row))
        with TemporaryDirectory() as folder:
            path = Path(folder) / "Multipatch_23Q.gz"
            path.write_bytes(gzip.compress(json.dumps(patch("Unknown")).encode()))
            with self.assertRaisesRegex(ValueError, "Unreviewed contributor"):
                convert(path)
            with self.assertRaisesRegex(ValueError, "archive"):
                prepare(path, Path(folder))
            path.write_bytes(
                gzip.compress(
                    b"\n".join(json.dumps(patch(source)).encode() for source in [None, "City Planning"])
                )
            )
            rows = [json.loads(line) for line in gzip.open(convert(path))]
            self.assertEqual(
                [r["properties"]["id"] for r in rows], ["Multipatch_23Q/87/1/0", "Multipatch_23Q/87/1/1"]
            )


if __name__ == "__main__":
    unittest.main()
