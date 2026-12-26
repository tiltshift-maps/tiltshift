"""Measured sections of a shared roof have distinct heights and record IDs."""

from collections import Counter
from types import SimpleNamespace
from unittest import TestCase
from unittest.mock import Mock
import json

import shapely as sh

from city_survey import ingest


class WingSections(TestCase):
    def setUp(self):
        self.tower = dict(name="tower", height=59.7, ring=self.ring(-6, 3, 15, 30))
        self.base = dict(name="base", ring=self.ring(0, 0, 38, 20))
        self.cfg = dict(
            retainedWings={"27": "arena"},
            worldReplacements=["arena"],
            wingSections={"27": [self.tower, self.base]},
            unit="ft",
        )
        self.city = SimpleNamespace(
            config=self.cfg,
            xy=lambda x, y: (x * 100000, y * 100000),
            contains=lambda x, y: True,
        )
        self.mask = sh.box(18, -5, 24, 30)
        self.model = dict(id="arena", masks=[dict(layers=["building"], ring=list(self.mask.exterior.coords))])
        self.source = dict(
            properties=dict(id=27, height=50),
            geometry=json.loads(sh.to_geojson(sh.box(0, 0, 0.0004, 0.0002))),
        )

    @staticmethod
    def ring(x, y, u, v):
        return list(sh.box(x / 100000, y / 100000, u / 100000, v / 100000).exterior.coords)

    def build(self):
        db, counts = Mock(), Counter()
        ingest(self.city, db, [self.source], counts, models=[self.model])
        return [call.args[1:] for call in db.add.call_args_list], counts

    def test_windows_never_extend_geometry_or_duplicate_the_tower(self):
        rows, counts = self.build()
        self.assertEqual(counts["input"], 1)
        self.assertEqual(counts["shared_roofs"], 1)
        self.assertEqual(counts["with_height"], 3)
        self.assertEqual(sorted(r[:2] for _, r in rows), [["27/base", 15.24]] * 2 + [["27/tower", 59.7]])
        shapes = [poly for poly, _ in rows]
        self.assertAlmostEqual(sh.union_all(shapes).area, sum(poly.area for poly in shapes))
        self.assertAlmostEqual(sum(poly.area for poly in shapes), (38 - 6 - 1.2) * 20)
        self.assertAlmostEqual(sh.union_all(shapes).distance(self.mask), 0.6)
        self.assertAlmostEqual(next(p for p, r in rows if r[0] == "27/tower").area, 15 * 17)

    def test_unreviewed_source_cannot_silently_enable_sections(self):
        del self.cfg["retainedWings"]
        with self.assertRaisesRegex(ValueError, "reviewed shared roof"):
            self.build()

    def test_stale_empty_bad_and_duplicate_sections_stop_the_build(self):
        for change, message in [
            (dict(height=1), "section height"),
            (dict(height=float("nan")), "finite number"),
            (dict(ring=self.ring(2, 5, 8, 10)), "misses"),
            (dict(ring=self.ring(0, 0, 0, 1)), "WGS84"),
            (dict(name="tower"), "duplicate"),
        ]:
            with self.subTest(change=change), self.assertRaisesRegex(ValueError, message):
                self.cfg["wingSections"]["27"] = [self.tower, {**self.base, **change}]
                self.build()
        self.cfg["wingSections"]["27"] = []
        with self.assertRaisesRegex(ValueError, "empty roof section"):
            self.build()
