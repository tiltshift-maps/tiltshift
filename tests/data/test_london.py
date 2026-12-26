from collections import Counter
import unittest
from unittest.mock import patch
import numpy as np
import shapely as sh
from city_surveys import london


class LondonTest(unittest.TestCase):
    def test_national_grid_quadrants(self):
        self.assertTrue(london.grid_pair(106, 36)[0].endswith("TQ38sw_DTM_1m.tif"))
        self.assertTrue(london.grid_pair(107, 37)[1].endswith("TQ38ne_FZ_DSM_1m.tif"))
        self.assertTrue(london.grid_pair(106, 40)[0].endswith("TL30sw_DTM_1m.tif"))

    def test_identical_seam_only(self):
        poly = sh.box(530000, 199998, 530020, 200002)
        counts = Counter()
        rows = [(poly, "a", None, "TQ"), (poly.reverse(), "a", None, "TL")]
        got = london.deduplicate({(106, 40): rows}, counts)
        self.assertEqual(len(got[106, 40]), 1)
        self.assertEqual(counts["duplicate_os_seam"], 1)
        with self.assertRaisesRegex(ValueError, "Conflicting"):
            london.deduplicate({(106, 40): rows + [(poly.buffer(2), "a", None, "TL")]}, counts)

    def test_surface_minus_terrain_and_nodata(self):
        dtm = np.array([[[4.0, -1.0e38]]])
        dsm = np.array([[[22.0, 9.0]]])
        with patch.object(london, "read_grid", side_effect=[(dtm, {}), (dsm, {})]):
            a, _, _, _, _ = london.raster(106, 36, (530000, 180000, 530004, 180002))
        self.assertEqual(a[0, 0], 18.0)
        self.assertTrue(np.isnan(a[0, 1]))


if __name__ == "__main__":
    unittest.main()
