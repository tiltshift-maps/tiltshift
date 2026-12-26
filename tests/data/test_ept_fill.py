"""Small, offline point clouds exercise the shared missing-height reader."""

import gzip
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import numpy as np
from scipy.spatial import cKDTree
import shapely as sh

from city_surveys import ept_fill as ept
from city_surveys import usa_structures as us


class Heights(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        self.src = Path(self.folder.name) / "src.gz"
        self.dst = self.src.with_name("dst.gz")
        with gzip.open(self.src, "wt") as f:
            for key, height in (("measured", 7), ("missing", 0)):
                row = dict(
                    type="Feature",
                    properties=dict(id=key, height=height),
                    geometry=json.loads(sh.to_geojson(sh.box(0, 0, 0.0001, 0.0001))),
                )
                print(json.dumps(row), file=f)

    def test_local_grade_and_canopy(self):
        ground = np.array([(x, y, 1600 + x / 4, 2) for x in range(32) for y in range(32)])
        terrain = cKDTree(ground[:, :2])
        lot = sh.box(0, 0, 30, 30)

        def fit(points, ground=ground, terrain=terrain):
            returns = np.array(points)
            return ept.fit(lot, ground, terrain, returns, cKDTree(returns[:, :2]))

        roof = [(x, y, 1610 + x / 4, 6) for x in range(3, 28) for y in range(3, 28)]
        trees = [(x, y, 1630, 1) for x in range(1, 30) for y in range(1, 30)]
        self.assertAlmostEqual(fit(roof + trees), 10, delta=0.26)
        self.assertAlmostEqual(fit(roof + [(9, 9, 1700, 6)]), 10, delta=0.26)
        self.assertEqual(fit(roof[:3]), 0)
        self.assertEqual(fit([(x, 5, 1660, 6) for x in range(4, 15)]), 0)
        self.assertEqual(fit([(x, y, 2500, 6) for x, y, _, _ in roof]), 0)
        self.assertEqual(fit(roof, ground, cKDTree(ground[:, :2] + 150)), 0)

    def test_sources_and_areas(self):
        for host in ("file:///tmp/input", "https://example.org/ept.json", ept.HOST + "/../ept.json"):
            with self.assertRaises(ValueError):
                ept.Survey(dict(url=host, depth=8), 30, self.src.parent)
        for layer, gid in ((us.DESIGNATED, "1234567"), (us.SUBDIVISIONS, "1234567890")):
            feature = dict(properties={"GEOID": gid})
            with patch.object(us, "fetch", return_value=dict(features=[feature])) as get:
                self.assertEqual(us.boundary(dict(url=layer, geoid=gid), []), feature)
                self.assertEqual(get.call_args.args[0], layer + "/query")
                self.assertEqual(get.call_args.kwargs["where"], "GEOID='" + gid + "'")
                with self.assertRaisesRegex(ValueError, "Invalid"):
                    us.boundary(dict(url=layer, geoid="777"), [])
                with self.assertRaisesRegex(ValueError, "Wrong"):
                    us.boundary(dict(url=layer, geoid="0" * len(gid)), [])

    def test_hierarchy_and_integrity(self):
        spec = dict(url=ept.HOST + "/sample/ept.json", depth=1)
        meta = dict(srs=dict(horizontal="3857"), bounds=[0, 0, -1, 4096, 4096, 1], dataType="laszip")

        def request(url):
            if url.endswith("ept.json"):
                return json.dumps(meta).encode()
            return b'{"0-0-0-0":1,"1-0-0-1":8,"1-1-0-1":42}'

        with patch.object(ept, "request", side_effect=request):
            survey = ept.Survey(spec, 0, self.src.parent)
            records = ept.groups(survey, self.src)
            ((key, bounds, _),) = next(iter(records.values()))
            self.assertEqual(key, "missing")
            survey.plan([bounds])
            self.assertEqual(survey.keys([bounds]), ["0-0-0-0", "1-0-0-1"])
            record = survey.checksum()
            survey.fetch("ept.json")
            self.assertEqual(record, survey.checksum())
            (survey.cache / "ept.json").write_bytes(b"changed")
            survey.fetch("ept.json")
            self.assertNotEqual(record, survey.checksum())

    def test_windows_and_prior_measurements(self):
        spec = dict(url=ept.HOST + "/sample/ept.json", depth=1, windows=[[0, 0, 1, 1]])
        meta = dict(srs=dict(horizontal="3857"), bounds=[0, 0, -1, 128, 128, 1], dataType="laszip")
        with patch.object(ept, "request", return_value=json.dumps(meta).encode()):
            survey = ept.Survey(spec, 0, self.src.parent)
            self.assertEqual(len(ept.groups(survey, self.src)), 1)
            self.assertFalse(ept.groups(survey, self.src, {"missing": 10}))
            survey.windows = [[10, 10, 11, 11]]
            self.assertFalse(ept.groups(survey, self.src))
            with self.assertRaisesRegex(ValueError, "window"):
                ept.Survey(dict(spec, windows=[[90, 15, 70, 18]]), 0, self.src.parent)

    def test_only_fill_valid_unknowns(self):
        ept.write_heights(self.src, self.dst, {"missing": 13.5})
        with gzip.open(self.dst) as f:
            self.assertEqual([json.loads(x)["properties"]["height"] for x in f], [7, 13.5])
        digest = ept.fingerprint(self.dst)
        ept.write_heights(self.src, self.dst, {"missing": 13.5})
        self.assertEqual(ept.fingerprint(self.dst), digest)
        for invalid in ({"measured": 13.5}, {"unmapped": 13.5}):
            with self.assertRaises(ValueError):
                ept.write_heights(self.src, self.dst, invalid)
        with self.assertRaisesRegex(ValueError, "input changed"):
            ept.refine("needham", self.src, self.dst)
        with self.assertRaisesRegex(ValueError, "separate"):
            ept.refine("needham", self.src, self.src)

    def test_noaa_native_metres(self):
        lon, lat = -80.27867694, 25.72114815
        with gzip.open(self.src, "wt") as out:
            poly = sh.box(lon - 0.0001, lat - 0.0001, lon + 0.0001, lat + 0.0001)
            row = dict(type="Feature", properties=dict(id="missing", height=0), geometry=sh.geometry.mapping(poly))
            print(json.dumps(row), file=out)
        spec = dict(url=ept.NOAA + "/10338/ept.json", depth=1, windows=[[-81, 25, -80, 26]])
        srs = dict(authority="EPSG", horizontal="6346", vertical="5703")
        meta = dict(srs=srs, bounds=[572300, 2844950, -50, 572812, 2845462, 462], dataType="laszip")

        def request(url):
            if url.endswith("ept.json"):
                return json.dumps(meta).encode()
            return b'{"0-0-0-0":1}'

        with patch.object(ept, "request", side_effect=request):
            survey = ept.Survey(spec, lat, self.src.parent)
            self.assertEqual(survey.scale, 1)
            self.assertEqual(survey.margin, 130)
            np.testing.assert_allclose(survey.project(lon, lat), [59.103, 51.035], atol=0.01)
            records = ept.groups(survey, self.src)
            ((_, bounds, _),) = next(iter(records.values()))
            # UTM grid north and geographic north differ. Project all four corners.
            for x, y in sh.get_coordinates(poly):
                a, b = survey.transformer.transform(x, y)
                self.assertTrue(bounds[0] <= a <= bounds[2] and bounds[1] <= b <= bounds[3])
            points = np.array([(x, y, z, kind) for x in range(52, 66) for y in range(43, 58)
                               for z, kind in ((2, 2), (14, 6))])
            with patch.object(ept, "read_cloud", return_value=points):
                self.assertEqual(ept.fill(survey, records, 1), {"missing": 12})

    def test_noaa_sacramento_delta(self):
        # Project 8834 uses NAD83(NSRS2007) / UTM zone 10N and NAVD88 metres.
        spec = dict(url=ept.NOAA + "/8834/ept.json", depth=9)
        meta = dict(
            dataType="laszip", bounds=[563591, 4165440, -53197, 670457, 4272306, 53669],
            srs=dict(authority="EPSG", horizontal="3717", vertical="5703"),
        )
        with patch.object(ept, "request", return_value=json.dumps(meta).encode()):
            survey = ept.Survey(spec, 38.55, self.src.parent)
            self.assertEqual(survey.scale, 1)
            self.assertEqual(survey.step, 106866 / 512)
            np.testing.assert_allclose(survey.project(-121.5453, 38.5414), [63186.18, 101450.15], atol=1.5)

    def test_noaa_hawaii_5017(self):
        spec = dict(url=ept.NOAA_12B + "/5017/ept.json", depth=9)
        meta = dict(
            dataType="laszip", bounds=[178924, 2121585, -65744, 310826, 2253487, 66158],
            srs=dict(authority="EPSG", horizontal="3712", vertical="5703"),
        )
        with patch.object(ept, "request", return_value=json.dumps(meta).encode()):
            survey = ept.Survey(spec, 19.65, self.src.parent)
            self.assertEqual(survey.cache, self.src.parent / "noaa-geoid12b" / "5017")
            self.assertEqual(survey.scale, 1)
            self.assertEqual(survey.step, 131902 / 512)
            np.testing.assert_allclose(survey.project(-155.99285887, 19.82782192), [7557.81, 73622.48], atol=1.5)
        for horiz, vert in [(3717, 5703), (3712, 6360)]:
            meta["srs"].update(horizontal=horiz, vertical=vert)
            with patch.object(ept, "request", return_value=json.dumps(meta).encode()):
                with self.assertRaisesRegex(ValueError, "CRS"):
                    ept.Survey(spec, 19.65, self.src.parent / str(horiz))
        with self.assertRaisesRegex(ValueError, "URL"), patch.object(ept, "request", side_effect=AssertionError):
            ept.Survey(dict(url=ept.NOAA_12B + "/9999/ept.json", depth=9), 19.65, self.src.parent)

    def test_noaa_sources_and_units(self):
        for path in ("/../ept.json", "/10338/ept.json?x", "/abc/ept.json", "/1/2/ept.json"):
            with self.assertRaises(ValueError), patch.object(ept, "request", side_effect=AssertionError):
                ept.Survey(dict(url=ept.NOAA + path, depth=8), 35, self.src.parent)
        for index, (xy, z) in enumerate([(3857, 5703), (3717, 6360), (6346, 6360), (4326, 5703), (2263, 5703)]):
            spec = dict(url=f"{ept.NOAA}/{index}/ept.json", depth=9)
            meta = dict(srs=dict(authority="EPSG", horizontal=xy, vertical=z), dataType="laszip")
            with patch.object(ept, "request", return_value=json.dumps(meta).encode()):
                with self.assertRaisesRegex(ValueError, "CRS"):
                    ept.Survey(spec, 35, self.src.parent)
