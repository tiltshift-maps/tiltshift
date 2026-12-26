"""The Seattle height estimator should distinguish upper roofs from ground and walls."""

from pathlib import Path
import sys
import unittest
import numpy as np
import shapely

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "compiler"))
from city_surveys import seattle


class Sites:
    def map(self, func, keys):
        return map(func, keys)


class TestSeattle(unittest.TestCase):
    def test_upper_band_and_unknown_height(self):
        # 12 bare earth returns at 11 m, 110 wall returns, 10 rooftop returns and one spike.
        ground = [[0.0, 1.0, 11.0, 2.0] for i in range(12)]
        cloud = [
            [i % 4 + 1.0, (i // 4) % 4 + 1.0, float(z), 1.0]
            for i, z in enumerate([80] * 110 + [201] * 10 + [300])
        ]
        a = seattle.Elevation.__new__(seattle.Elevation)
        a.nodes = lambda bounds: ["test"]
        a.cloud = lambda key: np.array(ground + cloud)
        estimates = list(a.heights([shapely.box(0, 0, 5, 5), shapely.box(20, 20, 22, 22)], Sites()))
        self.assertEqual(estimates, [190, 0])

    def test_narrow_peak_on_a_broad_roof(self):
        grid = [(x, y) for x in (1, 5, 15, 19) for y in (1, 5, 15, 19)]
        ground = [[x, y, 12, 2] for x, y in grid]
        roof = [[x, y, 19, 1] for x, y in grid]
        mast = [[9 + x / 10, 9 + y / 10, 172, 1] for x, y in grid] * 10
        tower = [[x, y, 172, 1] for x, y in grid] * 10
        polygon = shapely.box(0, 0, 20, 20)
        survey = seattle.Elevation.__new__(seattle.Elevation)
        survey.nodes = lambda bounds: ["tile"]

        def measured(cloud):
            survey.cloud = lambda key: np.array(cloud)
            return next(survey.heights([polygon], Sites()))

        self.assertEqual(measured(ground + roof + mast), 7)
        self.assertEqual(measured(ground + mast), 0)
        localized = [[x, y, 72, 1] for x, y, _, _ in mast]
        self.assertEqual(measured(ground + roof + localized), 7)
        self.assertEqual(measured(ground + roof + tower), 160)
        self.assertEqual(measured(ground[:8] + roof), 0)


if __name__ == "__main__":
    unittest.main()
