"""An individual stadium roof strip can straddle a model boundary."""

from collections import Counter
import json
from types import SimpleNamespace
from unittest import TestCase
from unittest.mock import Mock

import shapely as sh

from city_survey import check_fragment, ingest


class LandmarkFragments(TestCase):
    def setUp(self):
        self.cfg = dict(landmarkFragments={"712": "stadium"}, worldReplacements=["stadium"])
        self.mask = sh.box(0, 0, 100, 120)
        self.model = dict(id="stadium", masks=[dict(layers=["building"], ring=list(self.mask.exterior.coords))])
        self.city = SimpleNamespace(
            config=self.cfg, xy=lambda x, y: (x * 100000, y * 100000), contains=lambda x, y: True
        )

    @staticmethod
    def row(key, y):
        geom = sh.box(0.00095, y, 0.00115, y + 0.0001)
        return dict(properties=dict(id=key, height=64), geometry=json.loads(sh.to_geojson(geom)))

    def test_exclude_only_the_reviewed_strip(self):
        db, counts = Mock(), Counter()
        ingest(self.city, db, [self.row(712, 0), self.row(713, 0.0002)], counts, models=[self.model])
        self.assertEqual((counts["input"], counts["indexed"], counts["landmark_fragments"]), (2, 1, 1))
        self.assertEqual(db.add.call_args.args[2][:2], [713, 64.0])

    def test_incompatible_shared_roof_and_missing_id_fail_the_full_build(self):
        with self.assertRaisesRegex(ValueError, "Missing reviewed landmark fragment"):
            ingest(self.city, Mock(), [self.row(713, 0)], Counter(), models=[self.model])
        self.cfg["retainedWings"] = self.cfg["landmarkFragments"]
        with self.assertRaisesRegex(ValueError, "cannot also have retained wings"):
            ingest(self.city, Mock(), [self.row(712, 0)], Counter(), models=[self.model])

    def test_unrelated_or_oversized_geometry_is_never_dropped(self):
        for geom in [self.mask, sh.box(0, 0, 1, 1), sh.box(99, 10, 150, 20), sh.box(100, 110, 120, 125)]:
            with self.subTest(bounds=geom.bounds), self.assertRaisesRegex(ValueError, "no longer matches"):
                check_fragment("712", geom, self.mask)
