"""A depressed field must stay below its stadium without moving any meshes."""

from hashlib import sha256
import json
from pathlib import Path
import tempfile
import unittest

import numpy as np

from city_surveys.site_relief import depression, local_relief, terrain_bytes
from relief import read_grid


class SiteReliefTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.assets = Path(tmp.name)
        region = self.assets / "sports"
        region.mkdir()
        self.grid = np.full((17, 17), 1200, dtype=int)
        self.grid[8, 9:16] -= 40
        self.grid[9, 8] += 12
        self.grid[7, 8] -= 150
        (region / "terrain.bkh").write_bytes(terrain_bytes(self.grid, 32, -256, -256))
        (region / "city.json").write_text(json.dumps(dict(
            id="sports", terrain="terrain.bkh", landmarks=[dict(id="arena", position=[0, 0, 0])]
        )))
        files = {"sports/" + p.name: sha256(p.read_bytes()).hexdigest() for p in region.iterdir()}
        (self.assets / "assets.json").write_text(json.dumps(dict(files=files)))
        self.spec = dict(region="sports", landmark="arena", radius=128, fade=64)
        self.models = [dict(id="arena", position=[1024.39, -1452.8, 0])]

    def compile(self):
        config = dict(regions=["sports"], localDepression=self.spec)
        return local_relief(config, self.assets, self.models)

    def test_local_terrain(self):
        raw = self.compile()
        self.assertEqual(raw, self.compile())
        path = self.assets / "local.bkh"
        path.write_bytes(raw)
        step, x, y, heights, _, cells = read_grid(path)
        self.assertEqual((step, x, y), (32, 768, -1709))
        self.assertFalse(cells)
        self.assertEqual(heights[8, 8:15].tolist(), [0, -10, -10, -10, -10, -5, 0])
        self.assertEqual(heights[9, 8], 0)
        self.assertEqual(heights[7, 8], -37.5)
        self.assertFalse(heights[[0, -1], :].any() or heights[:, [0, -1]].any())
        self.assertEqual(self.models[0]["position"], [1024.39, -1452.8, 0])

    def test_bad_inputs(self):
        for radius, fade in ((10, 50), (40, 0), (200, 120), (float("nan"), 100)):
            with self.subTest(radius=radius, fade=fade), self.assertRaises(ValueError):
                depression(self.grid, -256, -256, 32, [0, 0], radius, fade)
        with self.assertRaisesRegex(ValueError, "below-grade"):
            depression(np.zeros_like(self.grid), -256, -256, 32, [0, 0], 60, 50)

    def test_requires_reviewed_region_and_model(self):
        self.spec["region"] = "../sports"
        with self.assertRaisesRegex(ValueError, "source region"):
            self.compile()
        self.spec.update(region="sports", landmark="other")
        with self.assertRaises(ValueError):
            self.compile()

    def test_mismatched_source(self):
        (self.assets / "sports/terrain.bkh").write_bytes(b"changed")
        with self.assertRaisesRegex(ValueError, "Changed elevation input"):
            self.compile()
