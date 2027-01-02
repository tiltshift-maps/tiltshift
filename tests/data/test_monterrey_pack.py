"""Offline unit tests for the Monterrey city-pack register, compiler helpers and survey config."""

from copy import deepcopy
import json
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import numpy as np
import shapely as sh

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "compiler"))

import monterrey
from monterrey_sources import (
    BASE_SOURCE_KEYS,
    LOT_SOURCE_KEYS,
    CC_BY_4,
    CC_BY_4_URL,
    ELEVATION_1_5M_SHEETS,
    INEGI_TERMS,
    INEGI_TERMS_URL,
    LIDAR_5M_SHEETS,
    SOURCES,
    sources_by_category,
)
from provenance import data_source, register, validate
from records import describe


class MonterreySourcesTests(unittest.TestCase):
    def test_all_pinned_sources_have_valid_urls_grants_credits_and_digests(self):
        self.assertEqual(len(BASE_SOURCE_KEYS), 48)
        self.assertEqual(len(LOT_SOURCE_KEYS), 24)
        self.assertEqual(set(SOURCES), set(BASE_SOURCE_KEYS) | set(LOT_SOURCE_KEYS))
        self.assertEqual(set(sources_by_category("landmark-survey")), set(LOT_SOURCE_KEYS))
        ledger = json.loads((ROOT / "compiler" / "lot_surveys.json").read_text())
        for key in LOT_SOURCE_KEYS:
            self.assertEqual(ledger[key][0], "monterrey")
            SOURCES[key].check(ledger[key][1])
        self.assertEqual(len(sources_by_category("terrain")), 2)
        self.assertEqual(len(sources_by_category("elevation-1_5m")), len(ELEVATION_1_5M_SHEETS) * 2)
        self.assertEqual(len(sources_by_category("lidar-5m")), len(LIDAR_5M_SHEETS) * 2)
        self.assertEqual(len(sources_by_category("topography")), 7)
        self.assertEqual(len(sources_by_category("buildings")), 5)
        self.assertEqual(len(sources_by_category("landcover")), 1)

        for key, src in SOURCES.items():
            with self.subTest(key=key):
                self.assertRegex(key, r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
                self.assertTrue(src.url.startswith("https://"))
                self.assertIn(src.terms, (INEGI_TERMS, CC_BY_4))
                self.assertEqual(
                    src.terms_url,
                    INEGI_TERMS_URL if src.terms == INEGI_TERMS else CC_BY_4_URL,
                )
                self.assertGreaterEqual(len(src.credit), 32)
                self.assertTrue(src.sha256)
                for filename, digest in src.sha256.items():
                    self.assertFalse(Path(filename).is_absolute())
                    self.assertNotIn("..", Path(filename).parts)
                    self.assertRegex(digest, r"^[0-9a-f]{64}$")

        # ESA WorldCover N24W102 must match the upstream US/border cover register.
        upstream_cover = json.loads((ROOT / "compiler" / "us_cover_sources.json").read_text())
        self.assertEqual(
            SOURCES["esa-worldcover-n24w102"].sha256["ESA_WorldCover_10m_2021_v200_N24W102_Map.tif"],
            upstream_cover["N24W102"],
        )

    def test_rebuilding_the_register_preserves_survey_uses_and_grid_spacing(self):
        survey = ROOT / "surveys" / "monterrey"
        config = json.loads((survey / "city.json").read_text())
        record = json.loads((survey / "source.json").read_text())
        self.assertEqual(config["terrainStep"], monterrey.TERRAIN_STEP)
        self.assertIn(f"{monterrey.TERRAIN_STEP} m BH01", record["datasets"]["inegi-cem3-19"]["use"])
        self.assertEqual(monterrey.build_source_record(checked=record["checked"]), record)

    def test_provenance_register_and_landmark_validation_fail_closed(self):
        with TemporaryDirectory() as tmp:
            mty = Path(tmp) / "monterrey"
            mty.mkdir()
            record = monterrey.build_source_record(checked="2026-12-26")
            (mty / "source.json").write_text(json.dumps(record), encoding="utf8")

            datasets = register(mty)
            self.assertEqual(set(datasets), set(SOURCES))

            # Both INEGI-Libre-Uso and CC-BY-4.0 must carry credit in landmark citations.
            inegi_src = data_source(datasets, "inegi-mg-19-2025", "19m 1903900014144032", "Block reference")
            temporal_src = data_source(
                datasets,
                "open-buildings-temporal-8662c-2023",
                "tile_in1W4gABjiE.tif bands 2-3",
                "Height estimate",
            )
            self.assertEqual(inegi_src["credit"], SOURCES["inegi-mg-19-2025"].credit)
            self.assertEqual(temporal_src["credit"], SOURCES["open-buildings-temporal-8662c-2023"].credit)

            landmark_doc = dict(
                version=1,
                id="monterrey/top-corporativo",
                license="MIT",
                origin="survey",
                checked="2026-12-26",
                description="Original terrain-dependent Monterrey landmark model.",
                sources=[inegi_src, temporal_src],
            )
            validate(landmark_doc, landmark_doc["id"], datasets)

            # Removing credit must fail validation.
            missing_credit = deepcopy(landmark_doc)
            missing_credit["sources"][0].pop("credit")
            with self.assertRaisesRegex(ValueError, "rights must match"):
                validate(missing_credit, missing_credit["id"], datasets)

            # Even if a Monterrey dataset key also appears in LOT_SURVEYS, cities/monterrey/ must still pass.
            fake_lot = {"inegi-mg-19-2025": ["monterrey", record["datasets"]["inegi-mg-19-2025"]]}
            with patch("provenance.LOT_SURVEYS", fake_lot):
                self.assertIn("inegi-mg-19-2025", register(mty))

            # Fail closed on tampered URL, terms, credit, digest, unknown layer, or wrong city folder.
            for mutation in (
                {"url": "https://www.inegi.org.mx/other.zip"},
                {"terms": "CC-BY-4.0"},
                {"termsUrl": CC_BY_4_URL},
                {"credit": "INEGI"},
                {"sha256": {"19_nuevoleon.zip": "0" * 64}},
            ):
                with self.subTest(mutation=mutation):
                    bad = deepcopy(record)
                    bad["datasets"]["inegi-mg-19-2025"].update(mutation)
                    (mty / "source.json").write_text(json.dumps(bad), encoding="utf8")
                    with self.assertRaises(ValueError):
                        register(mty)

            unknown = deepcopy(record)
            unknown["datasets"]["inegi-unreviewed"] = deepcopy(record["datasets"]["inegi-mg-19-2025"])
            (mty / "source.json").write_text(json.dumps(unknown), encoding="utf8")
            with self.assertRaisesRegex(ValueError, "Unreviewed Monterrey layer"):
                register(mty)

            other = Path(tmp) / "other-city"
            other.mkdir()
            other_doc = deepcopy(record)
            other_doc["city"] = "other-city"
            (other / "source.json").write_text(json.dumps(other_doc), encoding="utf8")
            with self.assertRaisesRegex(ValueError, "Unreviewed grant"):
                register(other)

    def test_records_describe_monterrey_buildings(self):
        flat = describe("monterrey", "flat", True, "75QXMM8Q+GF4Q", "0_0")
        self.assertEqual(
            [row[:2] for row in flat],
            [
                ("open-buildings-867", "Plus Code 75QXMM8Q+GF4Q"),
                ("open-buildings-temporal-87-2023-manifest", "Plus Code 75QXMM8Q+GF4Q"),
            ],
        )
        checked = describe("monterrey", "flat", True, ["75QXMM8Q+GF4Q", "G14C26A3"], "0_0")
        self.assertEqual(
            [row[0] for row in checked],
            [
                "open-buildings-867",
                "open-buildings-temporal-87-2023-manifest",
                "inegi-mds-g14c26a3",
                "inegi-mdt-g14c26a3",
            ],
        )
        assumed = describe("monterrey", "assumed", True, "75QXMM8Q+GF4Q", "0_0")
        self.assertEqual([row[0] for row in assumed], ["open-buildings-867"])
        for height_source, authority, ref in (
            ("height", True, "75QXMM8Q+GF4Q"),
            ("flat", False, "75QXMM8Q+GF4Q"),
            ("flat", True, ""),
        ):
            with self.assertRaises(ValueError):
                describe("monterrey", height_source, authority, ref, "0_0")


class MonterreyCompilerHelperTests(unittest.TestCase):
    def test_frame_scale_bounds_and_grid_dimensions(self):
        self.assertAlmostEqual(monterrey.SCALE[0], 100376.50442305293, places=6)
        self.assertAlmostEqual(monterrey.SCALE[1], 110783.30920486568, places=6)
        rows, cols = monterrey.grid_shape()
        self.assertEqual((rows, cols), (1057, 1249))
        self.assertLessEqual(rows * cols, 4_000_000)
        self.assertEqual(512 % monterrey.TERRAIN_STEP, 0)
        self.assertTrue(all(v % monterrey.TERRAIN_STEP == 0 for v in monterrey.BOUNDS))
        self.assertEqual(monterrey.TERRAIN_STEP // monterrey.SUBDIVISIONS, 2)
        self.assertEqual(monterrey.SUBDIVISIONS, 32)

        x, y = monterrey.to_xy(*monterrey.ORIGIN)
        self.assertEqual((x, y), (0.0, 0.0))
        lon, lat = monterrey.to_ll(1000.0, -2500.0)
        rx, ry = monterrey.to_xy(lon, lat)
        self.assertAlmostEqual(rx, 1000.0, places=6)
        self.assertAlmostEqual(ry, -2500.0, places=6)

        west, south, east, north = monterrey.geographic_bounds()
        self.assertAlmostEqual(west, -100.62245090, places=5)
        self.assertAlmostEqual(south, 25.39721537, places=5)
        self.assertAlmostEqual(east, -99.82672683, places=5)
        self.assertAlmostEqual(north, 26.00727117, places=5)
        self.assertTrue(monterrey.in_bounds(0, 0))
        self.assertTrue(monterrey.in_bounds(32768, 0))
        self.assertFalse(monterrey.in_bounds(47104, 0))
        self.assertEqual(monterrey.district_index(-1.0, 0.0), (-1, 0))

    def test_cem_mosaic_alignment_fills_nodata_and_renormalizes_weights(self):
        nodata = 32767.0
        primary = np.array([[500.0, nodata, 510.0], [nodata, 520.0, nodata]], dtype=np.float32)
        secondary = np.full((4, 5), 600.0, dtype=np.float32)
        # Put a known gradient on the middle cells and one NoData neighbor to test renormalization.
        secondary[1, 2] = 504.0
        secondary[1, 3] = 508.0
        secondary[2, 2] = nodata
        secondary[2, 3] = 524.0

        merged, stats = monterrey.align_and_mosaic(primary, secondary, nodata, (0.25, 0.0))
        self.assertEqual(stats["native_covered_secondary"], 3)
        self.assertEqual(stats["native_uncovered"], 0)
        # Primary non-NoData values stay untouched; filled cell (0, 1) interpolates 0.75*504 + 0.25*508 = 505.
        self.assertAlmostEqual(float(merged[0, 0]), 500.0, places=4)
        self.assertAlmostEqual(float(merged[0, 1]), 505.0, places=4)
        self.assertAlmostEqual(float(merged[1, 1]), 520.0, places=4)
        # Cell (1, 1) was already valid; cell (1, 2) averages valid right-hand neighbor cleanly.
        self.assertTrue(np.isfinite(merged).all())

    def test_bh01_and_br01_roundtrip_and_zero_seam_blending(self):
        # 5x5 coarse grid at 32 m spacing with a steep cliff (>32 m step) to test int16 escape.
        coarse = np.array(
            [
                [500.0, 502.0, 540.0, 541.5, 542.0],
                [501.0, 503.0, 541.0, 542.5, 543.0],
                [502.0, 504.0, 542.0, 543.5, 544.0],
                [503.0, 505.0, 543.0, 544.5, 545.0],
                [504.0, 506.0, 544.0, 545.5, 546.0],
            ],
            dtype=float,
        )
        sw = (-64, -64)

        def pad_patch(xs, ys):
            d = np.hypot(xs - 0.0, ys - 0.0)
            w = monterrey.smoothstep((28.0 - d) / 14.0)
            return np.full_like(xs, 535.0, dtype=float), w, d <= 6.0, 1.0

        br01, stats = monterrey.blend_fine_patches(
            coarse,
            step=32,
            sw=sw,
            patches=[("site-a", (-28.0, -28.0, 28.0, 28.0), pad_patch)],
            subdivisions=16,
        )
        self.assertGreater(stats["patches"], 0)
        self.assertEqual(stats["seam_max_m"], 0.0)
        self.assertEqual(stats["overlaps"], [])

        blob, _ = monterrey.encode_bh01(coarse, step=32, sw=sw, br01_payload=br01)
        step, x, y, decoded, scale, cells = monterrey.decode_bh01(blob)
        self.assertEqual((step, x, y, scale), (32, -64, -64, 16))
        self.assertTrue(np.array_equal(decoded, coarse))
        self.assertEqual(len(cells), stats["patches"])

        # Center (0, 0) lies at cell (2, 2), local knot (0, 0) and must hit 535.0 m cleanly.
        base_at_origin = float(monterrey.sample_nw_se_plane(decoded, 2.0, 2.0))
        extra_at_origin = float(cells[(2, 2)][0, 0])
        self.assertAlmostEqual(base_at_origin + extra_at_origin, 535.0, places=2)

    def test_height_fusion_and_cross_validation_metrics(self):
        # Agreement blends 60% Temporal + 40% INEGI.
        self.assertEqual(
            monterrey.classify_building_height(12.0, 0.72, 11.0, 0.85, 250.0),
            ("two_epochs", 11.6),
        )
        # New post-2017 tower (no INEGI return) uses Temporal when presence is strong.
        self.assertEqual(
            monterrey.classify_building_height(48.0, 0.75, None, 0.86, 1200.0),
            ("temporal", 48.0),
        )
        # Weak Temporal presence on an apron (>6500 m^2, >27 m) without agreement is rejected.
        self.assertEqual(
            monterrey.classify_building_height(35.0, 0.70, None, 0.90, 9000.0),
            (None, 0.0),
        )
        # Tiny polygon (<50 m^2) with impossible tower spike (>=22 m) is rejected.
        self.assertEqual(
            monterrey.classify_building_height(25.0, 0.80, None, 0.90, 32.0),
            (None, 0.0),
        )
        # Cross-validation statistics check.
        cv = monterrey.cross_validate_heights(
            inegi_m=np.array([6.0, 8.0, 12.0, 18.0, 1.0]),
            temporal_m=np.array([6.5, 9.0, 14.0, 15.0, 5.0]),
            presence=np.array([0.55, 0.42, 0.65, 0.70, 0.80]),
        )
        self.assertEqual(cv["matched"], 4)
        self.assertEqual(cv["median_abs_diff_m"], 1.5)
        self.assertEqual(cv["within_3m_pct"], 100.0)
        self.assertEqual(cv["tall_matched"], 2)
        self.assertEqual(cv["tall_median_abs_diff_m"], 2.5)

    def test_replacement_evaluation_and_lod_safe_neighbor_trimming(self):
        mask = sh.box(0, 0, 40, 40)
        inside = sh.box(5, 5, 25, 25)
        edge_neighbor = sh.box(38, 10, 58, 30)  # 40 m^2 overlap out of 400 m^2 -> 10% share (retained, >5 m^2 flagged)
        far_neighbor = sh.box(70, 10, 90, 30)

        result = monterrey.evaluate_replacements(
            {"landmark-a": mask},
            [
                (1, "CODE_IN", 15.0, inside),
                (2, "CODE_EDGE", 9.0, edge_neighbor),
                (3, "CODE_FAR", 6.0, far_neighbor),
            ],
        )
        self.assertEqual(result["suppressed"], [1])
        self.assertEqual(result["inspect"], 1)
        self.assertEqual(result["records"][0]["retainedEdges"], ["CODE_EDGE"])

        pieces, gap = monterrey.trim_retained_footprint(edge_neighbor, mask)
        self.assertEqual(len(pieces), 1)
        self.assertGreaterEqual(gap, 0.75)
        self.assertEqual(pieces[0].intersection(mask).area, 0.0)
        self.assertGreater(pieces[0].distance(mask), 0.19)

    def test_verify_inputs_rejects_missing_or_tampered_file(self):
        with TemporaryDirectory() as tmp:
            city_dir = Path(tmp) / "monterrey"
            raw_dir = Path(tmp) / "raw"
            city_dir.mkdir()
            raw_dir.mkdir()
            rec = monterrey.build_source_record(checked="2026-12-26", keys=["inegi-cem3-19"])
            (city_dir / "source.json").write_text(json.dumps(rec), encoding="utf8")

            fake_city = type("C", (), {"path": city_dir})()
            with self.assertRaisesRegex(ValueError, "missing or changed"):
                monterrey.verify_inputs(fake_city, raw_dir=raw_dir)
            (raw_dir / "cem3.zip").write_bytes(b"corrupted")
            with self.assertRaisesRegex(ValueError, "missing or changed"):
                monterrey.verify_inputs(fake_city, raw_dir=raw_dir)


class MonterreyCitySurveyConfigTests(unittest.TestCase):
    def test_city_survey_json_matches_upstream_open_buildings_schema(self):
        path = ROOT / "compiler" / "city_surveys" / "monterrey.json"
        cfg = json.loads(path.read_text(encoding="utf8"))

        self.assertEqual(cfg["id"], "monterrey")
        self.assertEqual(cfg["name"], "Monterrey")
        self.assertEqual(cfg["origin"], list(monterrey.ORIGIN))
        self.assertEqual(len(cfg["sources"]), 2)
        for src in cfg["sources"]:
            for field in ("name", "terms", "termsUrl", "url", "credit", "sha256"):
                self.assertTrue(src.get(field), f"Missing {field}")
            self.assertEqual(src["terms"], CC_BY_4)
            self.assertEqual(src["termsUrl"], CC_BY_4_URL)
            self.assertTrue(src["url"].startswith("https://"))
            self.assertTrue(re.fullmatch(r"[0-9a-f]{64}", src["sha256"]))

        # Verify source pins agree with monterrey_sources.py and handle S2 867 -> manifest 87 quirk.
        self.assertEqual(
            cfg["sources"][0]["sha256"],
            SOURCES["open-buildings-867"].sha256["867_buildings.csv.gz"],
        )
        self.assertEqual(
            cfg["sources"][1]["manifest"],
            SOURCES["open-buildings-temporal-87-2023-manifest"].url,
        )
        self.assertEqual(
            cfg["sources"][1]["sha256"],
            SOURCES["open-buildings-temporal-87-2023-manifest"].sha256["87_EPSG_32614_2023_06_30.json"],
        )

        ob = cfg["openBuildings"]
        self.assertEqual(ob["token"], "867")
        self.assertEqual(ob["epsg"], 32614)
        self.assertEqual(ob["minimumPresence"], monterrey.LATIN_AMERICA_PRESENCE)
        west, south, east, north = ob["bounds"]
        self.assertTrue(west < cfg["origin"][0] < east)
        self.assertTrue(south < cfg["origin"][1] < north)
        self.assertTrue(west < cfg["home"]["center"][0] < east)
        self.assertTrue(south < cfg["home"]["center"][1] < north)
        self.assertIn("Monterrey", cfg["lots"])
        self.assertIn("San Pedro Garza García", cfg["lots"])
        self.assertEqual(cfg["regions"], [])


if __name__ == "__main__":
    unittest.main()
