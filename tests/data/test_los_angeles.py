"""LA geographic clipping must retain a crossing outline once and preserve feet as metres."""

from pathlib import Path
import sys
import unittest
from unittest.mock import patch
import shapely
from shapely.geometry import mapping

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "compiler"))
from city_surveys import los_angeles as la


class TestLosAngeles(unittest.TestCase):
    def test_ignore_only_verified_outliers(self):
        self.assertEqual(la.height_m(1644934, 923.62), 0)
        self.assertEqual(la.height_m(1652899, 631.73), 0)
        self.assertEqual(la.height_m(1623186, 214.7), 0)
        self.assertEqual(la.height_m(1644934, 20), 6.1)
        self.assertEqual(la.height_m(1644935, 923.62), 281.52)

    def test_clipping_deduplication_and_unit_conversion(self):
        rows = [
            dict(
                geometry=mapping(shapely.box(-118.011, 34.01, -117.99, 34.02)),
                properties={"OBJECTID": 1, "HEIGHT": 1000},
            ),
            dict(
                geometry=mapping(shapely.box(-118.005, 34.026, -118.001, 34.029)),
                properties={"OBJECTID": 2, "HEIGHT": 20},
            ),
        ]
        with patch.object(
            la, "city_boundary", return_value=shapely.box(-118.02, 34, -117.98, 34.023)
        ), patch.object(la, "features", return_value=rows):
            output = list(la.outlines({}, [-118.02, 34, -117.98, 34.03]))
        self.assertEqual(len(output), 1)
        self.assertEqual(output[0]["properties"], {"id": 1, "height": 304.8})


if __name__ == "__main__":
    unittest.main()
