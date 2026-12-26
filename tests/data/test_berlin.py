"""Offline regression fixtures for the Berlin CityGML adapter."""

import gzip
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "compiler"))
from city_surveys import berlin

WEST = "LoD2_391_5819.zip"
EAST = "LoD2_392_5819.zip"
OUTER = "391100 5819300 36 391130 5819300 36 391130 5819330 36 391100 5819330 36 391100 5819300 36"
INNER = "391110 5819310 36 391110 5819320 36 391120 5819320 36 391120 5819310 36 391110 5819310 36"


def block(key, code="31001_1010", height=17.25, ring=OUTER, tag="Building", unit="urn:adv:uom:m"):
    usage = f"<b:function>{code}</b:function>" if code else ""
    return f"""<b:{tag} g:id="{key}">{usage}
    <b:measuredHeight uom="{unit}">{height}</b:measuredHeight>
    <b:lod2Solid><g:surfaceMember xlink:href="#foot-{key}"/></b:lod2Solid>
    <b:boundedBy><b:GroundSurface><g:Polygon g:id="foot-{key}">
    <g:exterior><g:LinearRing><g:posList srsDimension="3">{ring}</g:posList></g:LinearRing></g:exterior>
    <g:interior><g:LinearRing><g:posList srsDimension="3">{INNER}</g:posList></g:LinearRing></g:interior>
    </g:Polygon></b:GroundSurface></b:boundedBy></b:{tag}>"""


def zipped(name, content, crs=berlin.CRS):
    buf = BytesIO()
    filename = "LoD2_33_" + name[5:-4] + "_1_BE.xml"
    with ZipFile(buf, "w") as z:
        z.writestr(
            filename,
            f"""<CityModel xmlns:g="http://www.opengis.net/gml"
        xmlns:b="http://www.opengis.net/citygml/building/1.0"
        xmlns:xlink="http://www.w3.org/1999/xlink">
        <g:Envelope srsName="{crs}"/>{content}</CityModel>""",
        )
    return buf.getvalue()


def tile(name, body):
    return berlin.read_tile(name, zipped(name, body))


class BerlinTests(unittest.TestCase):
    def test_parts_inherit_function_and_preserve_courtyard(self):
        part = block("a", code=None, tag="BuildingPart")
        body = f"""<b:Building g:id="site"><b:function>31001_2143</b:function>
        <b:consistsOfBuildingPart>{part}</b:consistsOfBuildingPart></b:Building>"""
        audit, blob = tile(WEST, body)
        self.assertEqual(audit["counts"]["volumes"], 1)
        self.assertEqual(audit["counts"]["holes"], 1)
        row = json.loads(blob)
        self.assertEqual(row["properties"], dict(id="site/a", height=17.25, role="warehouse"))
        outer, hole = row["geometry"]["coordinates"]
        self.assertEqual(outer[0], outer[-1])
        self.assertEqual(hole[0], hole[-1])
        lon, lat = outer[0]
        self.assertTrue(13.3 < lon < 13.5 and 52.4 < lat < 52.6)

    def test_omit_open_structures_and_fragments(self):
        body = block("bridge", "53001_1800") + block("memorial", "51009_1750")
        body += block("underground", "31001_2465") + block("short", height=1.2)
        body += block("seam").replace("GroundSurface", "WallSurface")
        body += block("garage", "31001_2463", height=3.1)
        info, rows = tile(WEST, body)
        self.assertEqual(info["counts"]["other_objects"], 2)
        self.assertEqual(info["counts"]["without_ground"], 1)
        self.assertEqual(json.loads(rows)["properties"], dict(id="garage", height=3.1, role="garage"))

    def test_reject_changed_schema(self):
        with self.assertRaisesRegex(ValueError, "CRS"):
            berlin.read_tile(WEST, zipped(WEST, block("sample"), "EPSG:4326"))
        with self.assertRaisesRegex(ValueError, "wrong unit"):
            tile(WEST, block("sample", unit="ft"))
        with self.assertRaisesRegex(ValueError, "ring"):
            tile(WEST, block("sample", ring=OUTER.rsplit(" ", 3)[0]))
        with self.assertRaisesRegex(ValueError, "ground polygon"):
            tile(WEST, block("sample").replace("g:Polygon", "g:Unknown"))
        with self.assertRaisesRegex(ValueError, "CityGML"):
            berlin.read_tile(WEST, zipped(EAST, block("sample")))

    def test_keep_tallest_coincident_volume_and_reject_stale_output(self):
        reversed_ring = " ".join(" ".join(OUTER.split()[i : i + 3]) for i in range(12, -1, -3))
        low = tile(WEST, block("low", height=5))
        high = tile(EAST, block("high", height=24, ring=reversed_ring))
        with TemporaryDirectory() as root:
            dst = Path(root) / "buildings.geojsonl.gz"
            with patch.object(berlin, "download", return_value=b"fixed"):
                first = berlin.save(dst, b"fixed", [WEST, EAST], [low, high])
                before = dst.read_bytes()
                self.assertEqual(first["features"], 1)
                self.assertEqual(first["counts"]["coincident"], 1)
                self.assertEqual(first["file_sha256"], sha256(before).hexdigest())
                self.assertEqual(json.loads(gzip.decompress(before))["properties"]["id"], "high")
                berlin.save(dst, b"fixed", [WEST, EAST], [low, high])
                self.assertEqual(before, dst.read_bytes())
            with patch.object(berlin, "download", return_value=b"changed"):
                with self.assertRaisesRegex(ValueError, "inventory"):
                    berlin.save(dst, b"fixed", [WEST], [low])
            self.assertEqual(before, dst.read_bytes())

    def test_reject_partial_sheet_and_repeated_identifiers(self):
        page = tile(WEST, block("a"))
        repeated = tile(EAST, block("a", height=30))
        for names, records, reason in (
            ([WEST], [(page[0], b"")], "partial"),
            ([EAST], [page], "partial"),
            ([WEST, EAST], [page, repeated], "Repeated volume"),
        ):
            with self.subTest(reason=reason), self.assertRaisesRegex(ValueError, reason):
                berlin.unique_volumes(records, names, [], BytesIO())

    def test_multipart_and_equal_heights(self):
        shell = block("a")
        boundary = shell[shell.index("<b:boundedBy>") : shell.index("</b:Building>")]
        second = boundary.replace("foot-a", "foot-b").replace("3911", "3912")
        info, rows = tile(WEST, shell.replace("</b:Building>", second + "</b:Building>"))
        self.assertEqual(info["counts"]["holes"], 2)
        geometry = json.loads(rows)["geometry"]
        self.assertEqual(geometry["type"], "MultiPolygon")
        self.assertEqual(len(geometry["coordinates"]), 2)
        with patch("sys.stderr"):
            dropped = berlin.unique_volumes(
                [tile(WEST, block("a")), tile(EAST, block("b"))], [WEST, EAST], [], BytesIO()
            )
        self.assertEqual(dropped, {1})

    def test_inventory_limits_archive_links_to_the_publisher(self):
        feed = f"""<feed><id>{berlin.CATALOG}</id><rights>{berlin.TERMS}</rights>
        <entry><link rel="section" title="{WEST}" href="{berlin.BASE}{WEST}"/></entry></feed>""".encode()
        self.assertEqual(berlin.tile_names(feed), [WEST])
        with self.assertRaisesRegex(ValueError, "license"):
            berlin.tile_names(feed.replace(berlin.TERMS.encode(), b"unknown"))
        with self.assertRaisesRegex(ValueError, "tile"):
            berlin.tile_names(feed.replace(b'href="https://gdi.berlin.de', b'href="https://example.com'))


if __name__ == "__main__":
    unittest.main()
