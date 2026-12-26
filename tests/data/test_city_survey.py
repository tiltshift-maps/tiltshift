"""Exercise the normal SDK wire format using a tiny offline survey."""

from base64 import b64decode
import gzip
import json
from pathlib import Path
import struct
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import shapely as sh

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "compiler"))
from city_survey import compile_pack, config_for, landmark_masks, replaced, roof_hull, sha
from wire import decode
from verify_city_survey import audit


def feature(key, outline, height=20, **values):
    return dict(
        type="Feature",
        geometry=json.loads(sh.to_geojson(outline)),
        properties=dict(id=key, height=height, **values),
    )


class SurveyTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        self.path = self.folder / "input.gz"
        self.pack = self.folder / "pack"
        self.config = dict(
            id="sample",
            name="Sample",
            origin=[0, 0],
            regions=[],
            lots=[],
            home={"center": [0, 0], "zoom": 16, "bearing": 0, "pitch": 45, "altitude": 0},
            sources=[dict(credit="Illustrative example", termsUrl="https://example.org/")],
        )
        self.block = sh.box(-0.0001, -0.0001, 0.0001, 0.0001)

    def stage(self, *rows):
        data = b"".join(b"\x1e" + json.dumps(row).encode() + b"\n" for row in rows)
        self.path.write_bytes(gzip.compress(data, mtime=0))
        self.config["sha256"] = sha(self.path)

    def bake(self, **args):
        return compile_pack(self.config, self.path, output=self.pack, assets=args.pop("assets", None), **args)

    def records(self):
        with gzip.open(self.folder / "pack.records.jsonl.gz", "rt") as f:
            return [json.loads(line) for line in f]

    def command(self, record):
        i, j, n = record[:3]
        path = self.pack / self.config.get("packId", "sample") / "3" / f"{i}_{j}.bkt"
        cmds = []
        data = decode(gzip.decompress(path.read_bytes()), building_commands=cmds)
        self.assertEqual(struct.unpack_from("<4sBhh", data), (b"BK01", 3, i, j))
        return cmds[n]

    def test_district_seam_holes_units_levels_and_unknown_height(self):
        # Cross the equator and prime meridian, spanning four districts.
        hollow = self.block.difference(sh.box(-0.00004, -0.00004, 0.00004, 0.00004))
        pair = sh.MultiPolygon([sh.box(-0.02, -0.02, -0.019, -0.019), sh.box(0.02, 0.02, 0.021, 0.021)])
        self.config.update(unit="ft", packId="sample-city")
        self.stage(
            feature("atrium", hollow, 200),
            feature("pair", pair, 0, levels=5),
            feature("shed", sh.box(0.001, 0.001, 0.00105, 0.00105), None),
            feature("tiny", sh.box(0, 0, 0.000001, 0.000001)),
        )
        audit = self.bake()
        stats = audit["counts"]
        self.assertEqual((stats["buildings"], stats["height_assumed"], stats["tiny"]), (4, 1, 1))
        self.assertEqual(audit["recordsSha256"], sha(self.folder / "pack.records.jsonl.gz"))
        entries = self.records()
        self.assertEqual(sorted(r[3] for r in entries), ["atrium", "pair", "pair", "shed"])
        for r in entries:
            cmd = self.command(r)
            self.assertEqual(cmd[0], 3)
            self.assertEqual(
                struct.unpack_from("<H", cmd, 4)[0], {"atrium": 610, "pair": 155, "shed": 42}[r[3]]
            )
            if r[3] == "atrium":
                self.assertEqual(struct.unpack_from("<H", cmd, 14)[0], 2)
        region = json.loads((self.pack / "catalog.json").read_text())["cities"][0]
        self.assertTrue(region["surveyContext"])
        self.assertEqual(region["id"], "sample-city")
        self.assertEqual(region["attribution"][0]["name"], "Illustrative example")
        mask = region["coverage"]
        self.assertEqual(len(b64decode(mask["values"])), mask["width"] * mask["height"])
        self.assertGreater(max(b64decode(mask["values"])), 0)
        self.assertTrue(
            all(list((self.pack / "sample-city" / str(level)).glob("*.bkt")) for level in range(4))
        )
        with self.assertRaises(FileExistsError):
            self.bake()

    def test_readback_detects_changed_height_and_missing_empty_tile(self):
        self.stage(feature("one", self.block))
        self.bake()
        with patch("verify_city_survey.config_for", return_value=self.config):
            self.assertEqual(audit("sample", self.path, self.pack)["commands"], 1)
            i, j = self.records()[0][:2]
            tile = self.pack / "sample" / "3" / f"{i}_{j}.bkt"
            original = tile.read_bytes()
            changed = bytearray(gzip.decompress(original))
            changed[13] += 1
            tile.write_bytes(gzip.compress(changed))
            with self.assertRaisesRegex(ValueError, "Wrong height"):
                audit("sample", self.path, self.pack)
            tile.write_bytes(original)
            (self.pack / "sample" / "2" / "-2_-2.bkt").unlink()
            with self.assertRaises(FileNotFoundError):
                audit("sample", self.path, self.pack)

    def test_window_selects_each_polygon_by_its_own_center(self):
        geom = sh.MultiPolygon([self.block, sh.box(0.02, 0.02, 0.021, 0.021)])
        self.stage(feature("site", geom))
        self.assertEqual(self.bake(window=[-0.001, -0.001, 0.001, 0.001])["counts"]["buildings"], 1)
        self.assertEqual(len(self.records()), 1)

    def test_repair_before_matching_and_preserve_aliases(self):
        self.config.update(fields={"height": "roof_ft", "id": "gid"}, unit="us-ft")
        cross = sh.Polygon([(-0.001, 0), (0.001, 0.001), (-0.001, 0.001), (0.001, 0)])
        self.stage(feature("unused", cross, roof_ft=100, gid=229))
        self.assertEqual(self.bake()["counts"]["repaired"], 1)
        self.assertEqual([r[3] for r in self.records()], [229, 229])

    def test_reject_invalid_input_without_partial_products(self):
        for row in [
            feature(True, self.block),
            feature("bad", self.block, "inf"),
            feature("point", sh.Point(0, 0)),
            feature("far", sh.box(7, 7, 8, 8)),
            feature("utm", sh.box(500000, 120, 500040, 150)),
        ]:
            self.stage(row)
            with self.assertRaises(ValueError):
                self.bake()
            self.assertFalse(self.pack.exists())
            self.assertFalse((self.folder / "pack.records.jsonl.gz").exists())
        self.stage(feature(1, self.block))
        with self.assertRaisesRegex(ValueError, "window"):
            self.bake(window=[1, 1, -1, -1])
        self.path.write_bytes(b"tampered")
        with self.assertRaisesRegex(ValueError, "reviewed extract"):
            self.bake()
        with self.assertRaises(ValueError):
            config_for("../other")

    def test_tower_mask_suppresses_podium_and_keeps_neighbor(self):
        tree = landmark_masks(
            [{"masks": [dict(ring=[[0, 0], [20, 0], [20, 20], [0, 20]], layers=["building"])]}]
        )
        self.assertTrue(replaced(sh.box(-80, -5, 22, 40), tree))
        self.assertTrue(replaced(sh.box(15, 2, 22, 10), tree))
        self.assertFalse(replaced(sh.box(19, 0, 55, 23), tree))

    def test_landmark_wings_can_share_a_surveyed_podium(self):
        def wing(west, east):
            return dict(ring=list(sh.box(west, -20, east, 40).exterior.coords), layers=["building"])

        left, right = wing(0, 6), wing(14, 20)
        podium = sh.box(0, 0, 20, 20)
        model = {"masks": [left, right]}
        self.assertFalse(replaced(podium, landmark_masks([model])))
        self.assertTrue(replaced(podium, landmark_masks([model], combine=True)))
        duplicate = {"masks": [left, left]}
        self.assertFalse(replaced(podium, landmark_masks([duplicate], combine=True)))
        adjacent = [{"masks": [left]}, {"masks": [right]}]
        self.assertFalse(replaced(podium, landmark_masks(adjacent, combine=True)))

    def test_shift_published_model_masks_and_reflectors(self):
        assets = self.folder / "assets"
        folder = assets / "one"
        (folder / "landmarks").mkdir(parents=True)
        self.config.update(lots=["Sample"], packId="sample-city")
        mesh = folder / "landmarks/one.bkm"
        mesh.write_bytes(gzip.compress(b"standalone"))
        model = dict(
            id="one",
            name="One",
            file="landmarks/one.bkm",
            anchor=[1, 2, 3],
            position=[0, 0, 0],
            group="detail",
            frame=1,
            order=1,
            radius=35,
            height=30,
            masks=[],
            reflect=[[[1, 2], [3, 4]]],
            **self.config["home"],
        )
        (folder / "city.json").write_text(
            json.dumps(dict(id="one", origin=[0.00001, 0], landmarks=[model], attribution=[]))
        )
        lot = dict(
            name="Sample, Region",
            id="one",
            place={"id": "one"},
            replace=[[[-20, -20], [20, -20], [20, 20], [-20, 20]]],
        )
        files = {str(path.relative_to(assets)): sha(path) for path in [mesh, folder / "city.json"]}
        (assets / "assets.json").write_text(
            json.dumps(dict(survey="sample", lots=[dict(lot=lot)], cities=[], files=files))
        )
        self.stage(feature("replaced", self.block), feature("other", sh.box(0.001, 0.001, 0.002, 0.002)))
        data = mesh.read_bytes()
        mesh.write_bytes(b"tampered")
        with self.assertRaisesRegex(ValueError, "Changed asset"):
            self.bake(assets=assets)
        mesh.write_bytes(data)
        report = self.bake(assets=assets)
        self.assertEqual(report["counts"]["replaced"], 1)
        self.assertEqual(self.records()[0][3], "other")
        result = json.loads((self.pack / "sample-city/city.json").read_text())["landmarks"][0]
        self.assertEqual(result["position"], [1.113, 0, 0])
        self.assertEqual(result["reflect"], [[[2.113, 2], [4.113, 4]]])
        self.assertEqual((self.pack / "sample-city/landmarks/one.bkm").read_bytes(), data)

    def test_rotated_elevated_mesh_ignores_ground_vertices(self):
        path = self.folder / "test.bkm"
        header = struct.pack("<4sHIIff", b"BM04", 1000, 4, 2, 0, 1)
        axes = struct.pack("<12h", 0, 6, -6, 100, 0, 0, 8, 92, 4, 0, 0, -4)
        path.write_bytes(gzip.compress(header + axes + b"\0" * 14))
        hull = roof_hull(path, [10, 4, 0])
        self.assertEqual(hull.bounds, (2, 4, 10, 10))
        self.assertEqual(hull.area, 24)


if __name__ == "__main__":
    unittest.main()
