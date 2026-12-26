"""Offline tests for height revisions supported by a broad roof return."""

import unittest
from unittest.mock import patch
import numpy as np
from scipy.spatial import cKDTree
import shapely as sh
from city_surveys import usgs_roofs as lidar


def grid(z):
    x, y = np.meshgrid(np.arange(2, 39, 3), np.arange(2, 39, 3))
    return np.column_stack((x.ravel(), y.ravel(), np.full(x.size, z)))


def points(high):
    ground = grid(11)
    return cKDTree(ground[:, :2]), ground, cKDTree(high[:, :2]), high


class RoofTest(unittest.TestCase):
    def test_broad_roof_and_narrow_mast(self):
        roof = sh.box(0, 0, 40, 40)
        high = grid(60)
        high[:3, 2] = 210
        self.assertEqual(lidar.estimate(roof, points(high))[0], 49)
        self.assertIsNone(lidar.estimate(roof, points(high[:9])))
        self.assertIsNone(lidar.estimate(sh.box(1, 1, 4, 4), points(high)))
        self.assertIsNone(lidar.estimate(sh.box(400, 400, 440, 440), points(high)))

    def test_preserve_low_rise_and_newer_heights(self):
        def height(h, preserve_below):
            row = dict(properties={"height": h}, geometry=sh.geometry.mapping(sh.box(0, 0, 40, 40)))
            return lidar.revised(row, preserve_below, [-1, -1, 41, 41], lambda x, y: (x, y), None)

        with patch.object(lidar, "estimate", return_value=(40, 0.8)):
            self.assertIsNone(height(9, 10))
            self.assertEqual(height(9, 0), 40)
            self.assertEqual(height(0, 10), 40)
            self.assertIsNone(height(39, 0))
            self.assertIsNone(height(80, 0))
            self.assertIsNone(height(1, 0))

    def test_verify_input_before_network(self):
        from pathlib import Path

        with patch.object(lidar, "survey") as network:
            with self.assertRaisesRegex(ValueError, "verified municipal"):
                lidar.refine("philadelphia", Path(__file__), Path("unused.gz"))
            network.assert_not_called()


if __name__ == "__main__":
    unittest.main()
