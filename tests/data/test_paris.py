"""Offline tests for IGN Paris selection, eaves and Lambert-93 geometry."""

from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

import numpy as np
import shapely as sh

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "compiler"))
from city_surveys.paris import extract, project, properties, select


class ParisTest(unittest.TestCase):
    def test_eaves_and_floors_are_already_relative_to_grade(self):
        row = properties("BATIMENT1", 6.7, 2.0, np.datetime64("1890-01-01"), "Résidentiel")
        self.assertEqual(row, dict(id="BATIMENT1", height=6.7, levels=2, year=1890, role="residential"))

    def test_missing_height_can_still_use_an_official_floor_count(self):
        for missing in (float("nan"), None, 0, 0.7, 9999):
            row = properties("BATIMENT2", missing, 6, np.datetime64("NaT"), "Indifférencié")
            self.assertEqual(row, dict(id="BATIMENT2", height=0, levels=6))
        row = properties("BATIMENT3", 12, float("nan"), None, None)
        self.assertEqual(row, dict(id="BATIMENT3", height=12))

    def test_keep_border_centroids_and_exclude_projects_and_adjacent_towns(self):
        boundary = sh.box(0, 0, 10, 10)
        shapes = [sh.box(8, 1, 11, 3), sh.box(9, 1, 13, 3)] + [sh.box(1, 1, 2, 2)] * 3
        states = np.array(["En service", "En service", "En projet", "En construction", "En ruine"])
        self.assertEqual(select(shapes, states, boundary).tolist(), [True, False, False, False, False])

    def test_lambert_projection_drops_absolute_roof_z_and_preserves_holes(self):
        x, y = 648235.6575, 6862260.1315
        outer = sh.box(x - 20, y - 20, x + 20, y + 20)
        inner = sh.box(x - 5, y - 5, x + 5, y + 5)
        [shape] = project(np.array([sh.force_3d(outer.difference(inner), 220)]))
        self.assertFalse(shape.has_z)
        self.assertTrue(shape.exterior.is_ccw)
        self.assertEqual(len(shape.interiors), 1)
        self.assertAlmostEqual(shape.centroid.x, 2.294479, places=6)
        self.assertAlmostEqual(shape.centroid.y, 48.858296, places=6)

    def test_unknown_archive_is_rejected_before_extraction(self):
        with TemporaryDirectory() as temp:
            path = Path(temp) / "bad.7z"
            path.write_bytes(b"not an IGN archive")
            with self.assertRaisesRegex(ValueError, "Unreviewed IGN"):
                extract(path, Path(temp), "0" * 64)
