"""Exercise the Mumbai registry with a synthetic Open Buildings CSV."""

from collections import Counter
from copy import deepcopy
import gzip
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest

import numpy as np
from pyproj import Transformer
import shapely as sh

from city_survey import config_for, sha
from city_surveys.open_buildings import outlines, deduplicate


class MumbaiTest(unittest.TestCase):
    def test_generalize_and_resolve_duplicate_footprints(self):
        cfg = deepcopy(config_for("mumbai"))
        spec = cfg["openBuildings"]
        self.assertEqual((spec["epsg"], spec["gridMetres"], spec["heightStepMetres"]), (32643, 4, 4))
        data = b"latitude,longitude,area_in_meters,confidence,geometry,full_plus_code\n"
        for score in (0.8, 0.9):
            data += f'19.1,72.9,470,{score},"POLYGON((72.9 19.1,72.9002 19.1,72.9002 19.1002,72.9 19.1002,72.9 19.1))",xx\n'.encode()
        counts = Counter()
        with TemporaryDirectory() as d:
            path = Path(d) / "synthetic.gz"
            path.write_bytes(gzip.compress(data))
            cfg["sources"][0]["sha256"] = sha(path)
            args = SimpleNamespace(city="mumbai", archive=path, bbox=spec["bounds"])
            forward = Transformer.from_crs(4326, spec["epsg"], always_xy=True)
            ((geometry, keys, scores, source),) = outlines(
                args, cfg, spec["token"], forward, dict(archives={}, counts=counts)
            )
            self.assertTrue(np.all(sh.get_coordinates(geometry) % 4 == 0))
            groups = {(0, 0): [(g, k, s, source) for g, k, s in zip(geometry, keys, scores, strict=True)]}
            deduplicate(groups, counts)
            self.assertEqual([row[1] for row in groups[0, 0]], ["3bf:3"])
            self.assertEqual(counts["duplicate_after_snapping"], 1)


if __name__ == "__main__":
    unittest.main()
