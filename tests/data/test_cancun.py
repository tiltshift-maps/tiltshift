"""Offline checks for the local Cancún survey. No contributed recipes are run."""

import json
import sys
import unittest
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "compiler"))
from cancun_inputs import CITY, EXTENT, decide, encode, ll, xy
from cancun_region import gate


class Cancun(unittest.TestCase):
    def test_caribbean_frame(self):
        for point, expected in [
            ((-86.774773158, 21.077842713), (6257, -4114)),
            ((-86.741825024, 21.135683079), (9680, 2290)),
            ((-86.870025321, 21.047636521), (-3638.8, -7458.385)),
        ]:
            np.testing.assert_allclose(xy(*point), expected, rtol=0, atol=0.01)
            np.testing.assert_allclose(xy(*point), CITY.xy(*point), rtol=0, atol=1e-7)
            np.testing.assert_allclose(ll(*expected), point, rtol=0, atol=1e-7)

    def test_survey_sources(self):
        gate()
        self.assertEqual(CITY.config["terrainStep"], 32)
        self.assertTrue(all(n % 2048 == 0 for n in EXTENT))
        coverage = json.loads((CITY.path / "coverage.json").read_text())
        w, s, e, n = EXTENT
        self.assertEqual(coverage["fine_tiles"], (e - w) * (n - s) // 512**2)

    def test_complete_registry(self):
        register = json.loads((CITY.path / "source.json").read_text())["datasets"]
        pins = json.loads((CITY.path.parents[1] / "compiler/cancun_sources.json").read_text())
        self.assertEqual(register, pins)
        files = [name for layer in pins.values() for name in layer["sha256"]]
        self.assertEqual(len(files), len(set(files)))
        self.assertEqual(len(files), 31)

    def test_height_evidence(self):
        data = dict(
            recent=encode(np.array([13, 74, 8, np.nan, np.nan, 4])),
            presence=np.array([80, 86, 12, 255, 255, 100]),
        )
        reason, z = decide(
            data,
            np.array([0.9, 0.9, 0.9, 0.95, 0.79, 0.82]),
            np.array([450, 30, 90, 200, 70, 100]),
        )
        np.testing.assert_array_equal(reason, [2, 0, 0, 4, 0, 2])
        np.testing.assert_allclose(z[reason > 0], [13, 6.5, 4])


if __name__ == "__main__":
    unittest.main()
