"""Network-free tests for the survey window, sampling and output contracts."""

from collections import Counter
from io import BytesIO
import gzip
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import numpy as np
from pyproj import Transformer
import rasterio
import shapely as sh

from city_surveys import raster


class RasterTest(unittest.TestCase):
    def test_single_owner_and_parts(self):
        geoms = [sh.MultiPolygon([sh.box(4998, 0, 5004, 6), sh.box(7000, 0, 7020, 20)]), sh.box(1, 1, 2, 2)]
        counts = Counter()
        result = raster.group([(geoms, ["lot", "small"], None, "test")], (0, 0, 10000, 5000), counts)
        self.assertEqual(list(result), [(1, 0)])
        self.assertEqual([r[1] for r in result[1, 0]], ["lot", "lot/2"])
        self.assertEqual(counts["invalid_or_tiny"], 1)
        self.assertEqual(raster.window(1, 0, result[1, 0]), (5000, 0, 7020, 20))

    def test_interior_mask_for_courtyard_and_outlier(self):
        hole = sh.box(2, 2, 8, 8)
        roof = sh.box(0, 0, 10, 10).difference(hole)
        pixels = np.full((5, 5), 12.0)
        pixels[1:4, 1:4] = 200
        pixels[0, :] = np.nan
        pixels[-1, :] = 300
        self.assertEqual(raster.estimate(roof, None, (pixels, None, 0, 10, [])), 12.0)
        self.assertEqual(raster.estimate(hole, None, (pixels, None, 0, 10, [])), 200.0)

    def test_temporal_score_requires_supported_area(self):
        roof = sh.box(0, 0, 4, 4)
        presence = np.array([[0.34, 0.33], [0.25, 0.10]])
        grid = (np.array([[8.0, 0.0], [0.0, 0.0]]), presence, 0, 4, [])
        self.assertIsNone(raster.estimate(roof, 0.80, grid))
        self.assertEqual(raster.estimate(roof, 0.90, grid), 8.0)
        self.assertIsNone(raster.estimate(sh.box(8, 8, 10, 10), 0.9, grid))

    def test_presence_threshold_by_region(self):
        roof = sh.box(0, 0, 4, 4)
        presence = np.array([[0.37, 0.36], [0.35, 0.33]], dtype=np.float32)
        grid = (np.array([[6.0, 9.0], [9.0, 5.0]]), presence, 0, 4, [])
        self.assertEqual(raster.estimate(roof, 0.8, grid), 9.0)
        self.assertIsNone(raster.estimate(roof, 0.8, grid, minimum_presence=0.37))
        self.assertEqual(raster.estimate(roof, 0.9, grid, minimum_presence=0.37), 6.0)

    def test_region_setting_reaches_full_extract(self):
        def prepare(args, cfg, forward, audit):
            def read(i, j, bounds):
                return np.array([[6, 9], [9, 6]]), np.array([[0.38, 0.36], [0.35, 0.3]]), 0, 4, []

            return {(0, 0): [(sh.box(0, 0, 4, 4), "r", 0.9, "test")]}, read

        with TemporaryDirectory() as tmp, patch.object(raster, "__file__", str(Path(tmp) / "raster.py")):
            path = Path(tmp) / "survey.json"
            args = SimpleNamespace(output=Path(tmp) / "survey.gz", bbox=None, jobs=1)

            def run(value):
                path.write_text(json.dumps({"id": "survey", "openBuildings": {"minimumPresence": value}}))
                raster.extract(args, "survey", 3857, (0, 0, 1, 1), prepare)

            for bad in (-1, 1.1, None, True, "0.37"):
                with self.assertRaisesRegex(ValueError, "threshold"):
                    run(bad)
            run(0.37)
            with gzip.open(args.output) as f:
                self.assertEqual(json.loads(f.readline())["properties"]["height"], 6)

    def test_real_geotiff_window_and_pin(self):
        with TemporaryDirectory() as tmp:
            p = Path(tmp) / "grid.tif"
            with rasterio.open(
                p,
                "w",
                driver="GTiff",
                height=16,
                width=16,
                count=1,
                dtype="float32",
                crs="EPSG:27700",
                transform=rasterio.transform.from_origin(100, 116, 1, 1),
            ) as ds:
                ds.write(np.full((16, 16), 7, dtype="float32"), 1)
                ds.build_overviews([2], rasterio.enums.Resampling.nearest)
            data, receipt = raster.read_grid(str(p), 27700, (100, 100, 108, 108), [1], 1)
            self.assertEqual(data.shape, (1, 4, 4))
            self.assertEqual(data.mean(), 7)
            self.assertEqual(len(receipt["sha256"]), 64)
            with self.assertRaisesRegex(ValueError, "CRS"):
                raster.read_grid(str(p), 32643, (100, 100, 108, 108), [1], 1)
            with self.assertRaisesRegex(ValueError, "Unaligned"):
                raster.read_grid(str(p), 27700, (101, 100, 109, 108), [1], 1)
            with self.assertRaisesRegex(ValueError, "digest"):
                raster.verify(p, "f" * 64, {"archives": {}})

    def test_order_is_stable_and_height_rounded(self):
        records = {(i, 0): [(sh.box(5000 * i, 0, 5000 * i + 4, 4), f"r{i}", 0.9, "test")] for i in [2, 1]}

        def read(i, j, bounds):
            return np.full((2, 2), 10.5), None, bounds[0], bounds[3], []

        def encode(jobs):
            dest = BytesIO()
            inverse = Transformer.from_crs(3857, 4326, always_xy=True)
            raster.emit(
                dest, inverse, records.copy(), read, jobs, {"counts": Counter(), "height_windows": []}, 4
            )
            return dest.getvalue()

        lines = encode(1)
        self.assertEqual(lines, encode(2))
        features = [json.loads(row) for row in lines.splitlines()]
        self.assertEqual([x["properties"]["id"] for x in features], ["r1", "r2"])
        self.assertEqual(features[0]["properties"]["height"], 12)
        self.assertTrue(sh.from_geojson(lines.splitlines()[0]).is_valid)


if __name__ == "__main__":
    unittest.main()
