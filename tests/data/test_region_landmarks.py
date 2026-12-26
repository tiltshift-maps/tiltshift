"""Boundary landmarks use only their own published meshes."""

import unittest

from city_survey import regional_landmarks


class RegionalLandmarks(unittest.TestCase):
    def setUp(self):
        self.cfg = dict(regions=["district", "town"], regionLandmarks={"district": ["outside"]})
        self.models = [dict(id="inside"), dict(id="outside")]

    def test_limit_one_region_and_preserve_the_other(self):
        self.assertEqual(regional_landmarks(self.cfg, "district", self.models), [dict(id="outside")])
        self.assertEqual(regional_landmarks(self.cfg, "town", self.models), self.models)
        self.assertEqual(self.models[0]["id"], "inside")

    def test_empty_duplicate_or_unknown_selections_fail(self):
        for selection in ([], ["inside", "inside"], ["absent"], "inside"):
            with self.subTest(selection=selection), self.assertRaises(ValueError):
                self.cfg["regionLandmarks"]["district"] = selection
                regional_landmarks(self.cfg, "district", self.models)
        with self.assertRaisesRegex(ValueError, "Unknown landmark source region"):
            self.cfg["regionLandmarks"] = {"unknown": ["inside"]}
            regional_landmarks(self.cfg, "district", self.models)

    def test_ambiguous_source_ids_fail(self):
        with self.assertRaisesRegex(ValueError, "repeated"):
            regional_landmarks(self.cfg, "district", self.models * 2)
