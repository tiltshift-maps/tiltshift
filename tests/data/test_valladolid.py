"""Validate the geographic frame and data register without executing model recipes."""

import json
import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "compiler"))
from valladolid_inputs import CITY, EXTENT, decide, encode, ll, xy
from valladolid_region import gate


class Valladolid(unittest.TestCase):
    def test_city_frame(self):
        for anchor, expected in [
            ((-88.20192410, 20.68918387), (60, -35)),
            ((-88.20171293, 20.690204524), (82, 78)),
            ((-88.204196999, 20.693361335), (-176.8, 427.5)),
        ]:
            np.testing.assert_allclose(xy(*anchor), expected, rtol=0, atol=0.02)
            np.testing.assert_allclose(CITY.xy(*anchor), expected, rtol=0, atol=0.02)
            np.testing.assert_allclose(ll(*expected), anchor, rtol=0, atol=2e-7)

    def test_registered_sources(self):
        gate()
        records = json.loads((CITY.path / "source.json").read_text())["datasets"]
        self.assertEqual(
            records,
            json.loads(
                (CITY.path.parents[1] / "compiler/valladolid_sources.json").read_text()
            ),
        )
        self.assertEqual(len(records), 11)
        self.assertEqual(sum(key.startswith("temporal-") for key in records), 6)
        w, s, e, n = EXTENT
        self.assertEqual(
            json.loads((CITY.path / "coverage.json").read_text())["fine_tiles"],
            (e - w) * (n - s) // 512**2,
        )

    def test_low_rise_height_filter(self):
        data = dict(
            recent=encode(np.array([3.2, 11.0, 9.0, np.nan])),
            presence=np.array([60, 81, 12, 255]),
        )
        kind, z = decide(
            data, np.array([0.78, 0.8, 0.85, 0.9]), np.array([110, 400, 120, 180])
        )
        np.testing.assert_array_equal(kind, [2, 2, 0, 4])
        np.testing.assert_allclose(z[kind > 0], [3.2, 11.0, 6.5])


if __name__ == "__main__":
    unittest.main()
