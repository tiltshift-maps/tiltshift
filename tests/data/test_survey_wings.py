"""Allow a custom landmark and adjoining surveyed wings to share a footprint."""

from collections import Counter
import json
from types import SimpleNamespace
import unittest
from unittest.mock import Mock

import shapely as sh

from city_survey import ingest, retain_wings, wing_masks


class SurveyWings(unittest.TestCase):
    def setUp(self):
        self.cfg = dict(retainedWings={"27": "church"}, worldReplacements=["church"])
        self.model = dict(
            id="church",
            masks=[
                dict(layers=["building"], ring=list(sh.box(18, -5, 24, 30).exterior.coords)),
                dict(layers=["tree"], ring=list(sh.box(0, 0, 30, 30).exterior.coords)),
            ],
        )
        self.city = SimpleNamespace(
            config=self.cfg,
            xy=lambda x, y: (x * 100000, y * 100000),
            ll=lambda x, y: (x / 100000, y / 100000),
            contains=lambda x, y: True,
        )
        self.site = dict(
            properties=dict(id=27, height=13.2),
            geometry=json.loads(sh.to_geojson(sh.box(0, 0, 0.0004, 0.0002))),
        )

    def test_both_wings_keep_original_survey_id_and_height(self):
        db, counts = Mock(), Counter()
        ingest(self.city, db, [self.site], counts, models=[self.model])
        self.assertEqual(counts["shared_roofs"], 1)
        self.assertEqual(counts["indexed"], 2)
        mask = wing_masks(self.cfg, [self.model])["27"]
        for call in db.add.call_args_list:
            self.assertAlmostEqual(mask.distance(call.args[1]), 0.6)
            self.assertEqual(call.args[2][:2], [27, 13.2])

    def test_unlisted_roofs_and_courtyards_stay_intact(self):
        db = Mock()
        self.site["properties"]["id"] = "different"
        self.city.config = {}
        ingest(self.city, db, [self.site], Counter(), models=[self.model])
        self.assertEqual(db.add.call_count, 1)
        self.assertAlmostEqual(db.add.call_args.args[1].area, 800)
        court = sh.box(4, 4, 9, 12)
        ring = sh.box(0, 0, 40, 20).difference(court)
        self.assertTrue(retain_wings(27, ring, sh.box(22, 0, 30, 12)).disjoint(court.centroid))

    def test_missing_landmarks_roofs_and_masks_stop_a_full_build(self):
        with self.assertRaisesRegex(ValueError, "unknown shared roof"):
            wing_masks(self.cfg, [])
        with self.assertRaisesRegex(ValueError, "no building masks"):
            wing_masks(self.cfg, [dict(id="church", masks=self.model["masks"][1:])])
        with self.assertRaisesRegex(ValueError, "Missing shared survey roof"):
            ingest(self.city, Mock(), [], Counter(), models=[self.model])

    def test_window_can_exclude_a_reviewed_roof(self):
        db = Mock()
        self.site["properties"]["id"] = 28
        ingest(self.city, db, [self.site], Counter(), (0, 0, 1, 1), [self.model])
        self.assertEqual(db.add.call_count, 1)

    def test_zero_overlap_or_sliver_is_not_a_shared_building(self):
        with self.assertRaisesRegex(ValueError, "no longer occupies"):
            retain_wings(27, sh.box(0, 0, 40, 20), sh.box(50, 10, 60, 20))
        with self.assertRaisesRegex(ValueError, "no substantial"):
            retain_wings(27, sh.box(0, 0, 40, 20), sh.box(1, 0, 40, 20))
