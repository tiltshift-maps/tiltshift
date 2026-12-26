"""Network-free tests for contour evidence, footprint clearance and input checks."""

import gzip
from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import numpy as np
from pyproj import Transformer
import shapely as sh

from city_surveys import temporal_towers as tt


class TemporalTowersTest(unittest.TestCase):
    def setUp(self):
        self.z = np.zeros((80, 80), dtype=np.float32)
        self.p = self.z.copy()
        self.z[10:30, 10:30] = 85
        self.p[10:30, 10:30] = 0.9
        self.previous_z = self.z.copy()
        self.previous_p = self.p.copy()

    def extract(self):
        return list(tt.contours(self.z, self.p, self.previous_z, self.previous_p, 100, 200))

    def test_direct_supported_contour(self):
        ((polygon, record),) = self.extract()
        self.assertEqual(polygon.bounds, (120, 140, 160, 180))
        self.assertEqual(record["id"], "temporal-tower:120:180")
        self.assertEqual(record["height"], 85)
        self.assertGreater(record["area_m2"], 1400)
        self.assertEqual(record["upper_pixels"], record["pixels"])

    def test_weak_prediction_lacks_stable_core(self):
        self.p[10:30, 10:30] = 0.50
        self.assertFalse(self.extract())

    def test_prior_year_rejects_weak_and_inconsistent_signals(self):
        self.previous_p[10:20, 10:30] = 0.20
        self.assertFalse(self.extract())
        self.previous_p = self.p.copy()
        self.previous_z[10:30, 10:30] = 54
        self.assertFalse(self.extract())

    def test_reject_different_grids(self):
        self.previous_z = self.previous_z[1:, :]
        with self.assertRaisesRegex(ValueError, "grid"):
            self.extract()

    def test_reject_broad_connected_podium(self):
        self.z[10:30, 30:60] = 48
        self.p[10:30, 30:60] = 0.9
        self.assertFalse(self.extract())

    def test_reject_fragmented_high_core(self):
        self.z[18:21, 10:30] = 58
        self.assertFalse(self.extract())

    def test_reject_edge_clipping(self):
        self.z[:10, 10:30] = 80
        self.p[:10, 10:30] = 0.9
        self.assertFalse(self.extract())

    def test_merge_preserves_every_base_row_and_clearance(self):
        inverse = Transformer.from_crs(32648, 4326, always_xy=True)
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "input.gz"
            base_row = tt.encode(sh.box(685000, 1190000, 685020, 1190020), inverse, "a", 25, 0.8, "base")
            with gzip.open(path, "wb") as f:
                f.write(base_row)
            estimates = [
                (sh.box(x, 1190000, x + 20, 1190020), {"id": str(n), "height": 75})
                for n, x in enumerate([685021, 685080, 685120, 685141])
            ]
            audit = {"counts": {"emitted": 1}}
            out = BytesIO()
            tt.merge(path, out, estimates, inverse, audit)
            first, added = out.getvalue().splitlines(keepends=True)
            self.assertEqual(first, base_row)
            feature = json.loads(added)
            self.assertEqual(feature["properties"]["id"], "1")
            self.assertEqual(feature["properties"]["source"], "estimated-tower+temporal-2023")
            self.assertEqual(audit["counts"]["emitted"], 2)
            self.assertEqual(audit["counts"]["near_base"], 1)
            self.assertEqual(audit["counts"]["near_estimate"], 2)
            with self.assertRaisesRegex(ValueError, "identities"):
                tt.merge(path, BytesIO(), estimates * 2, inverse, audit)

    def test_source_windows_and_manifest_years_are_pinned(self):
        sources = [
            {"sha256": str(year), "manifest": f"{tt.ob.TEMPORAL}/manifests/31_EPSG_32648_{year}_06_30.json"}
            for year in (2023, 2022)
        ]
        windows = [{"year": 2023}, {"year": 2022}]
        config = {
            "openBuildings": {"epsg": 32648, "token": "317", "towerBounds": [100, 40, 260, 200]},
            "sources": [{}, *sources],
            "towerWindowsSha256": tt.window_hash(windows),
        }
        audit = {}
        with (
            patch.object(tt.ob, "reference", return_value={}),
            patch.object(tt.ob, "manifest", return_value=[]),
            patch.object(tt.ob, "raster") as read,
        ):
            read.side_effect = [(self.z, self.p, 100, 200, [w]) for w in windows] * 2
            self.assertEqual(tt.records(config, audit, Path(".")), self.extract())
            self.assertEqual(audit["tower_windows"], windows)
            config["towerWindowsSha256"] = "0" * 64
            with self.assertRaisesRegex(ValueError, "pixels"):
                tt.records(config, audit, Path("."))
            sources[0]["manifest"] = sources[1]["manifest"]
            with self.assertRaisesRegex(ValueError, "manifest"):
                tt.records(config, audit, Path("."))

    def test_wrong_release_pin_does_not_publish(self):
        with TemporaryDirectory() as tmp:
            base = Path(tmp) / "base.geojsonl.gz"
            output = Path(tmp) / "survey.geojsonl.gz"
            inverse = Transformer.from_crs(32648, 4326, always_xy=True)
            row = tt.encode(sh.box(685000, 1190000, 685020, 1190020), inverse, "a", 25, 0.9, "base")
            base.write_bytes(gzip.compress(row, mtime=0))
            config = dict(
                id="test",
                baseSha256=tt.file_hash(base),
                windowsSha256=tt.window_hash([]),
                sha256="f" * 64,
                openBuildings={"epsg": 32648},
                sources=[{"sha256": "A"}, {"sha256": "B"}],
            )
            audit = dict(
                city="test",
                archives={"a": "A", "b": "B"},
                output_sha256=config["baseSha256"],
                height_windows=[],
                counts={"emitted": 1},
            )
            base.with_suffix(".audit.json").write_text(json.dumps(audit))
            with patch.object(tt, "records", return_value=[]), self.assertRaisesRegex(ValueError, "release"):
                tt.build(config, base, output, Path(tmp))
            self.assertFalse(output.exists())
            self.assertFalse(output.with_suffix(".audit.json").exists())

    def test_bad_pin_fails_before_network(self):
        with TemporaryDirectory() as tmp:
            base = Path(tmp) / "input.gz"
            base.write_bytes(b"wrong")
            with self.assertRaisesRegex(ValueError, "full-city"):
                tt.build({"baseSha256": "0" * 64}, base, Path(tmp) / "output.gz", Path(tmp))


if __name__ == "__main__":
    unittest.main()
