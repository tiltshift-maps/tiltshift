"""A surveyed open-air attraction must not be hidden by a host-map roof."""

from types import SimpleNamespace
import unittest

from city_survey import world_replacements


class WorldReplacements(unittest.TestCase):
    def test_only_selected_building_masks_move_to_geographic_coordinates(self):
        city = SimpleNamespace(
            config={"worldReplacements": ["arena"]},
            ll=lambda x, y: (-89.6 + x / 100000, 21 + y / 100000),
        )
        ring = [[10, 20], [30, 40], [50, 20]]
        other = dict(ring=ring, layers=["tree"])
        arena = dict(id="arena", masks=[dict(ring=ring, layers=["building"]), other])
        library = dict(id="library", masks=arena["masks"])
        self.assertEqual(
            world_replacements(city, [arena, library]),
            [[[-89.5999, 21.0002], [-89.5997, 21.0004], [-89.5995, 21.0002]]],
        )
        with self.assertRaisesRegex(ValueError, "Missing replacement"):
            world_replacements(city, [library])
        with self.assertRaisesRegex(ValueError, "No building masks"):
            world_replacements(city, [dict(id="arena", masks=[other])])
