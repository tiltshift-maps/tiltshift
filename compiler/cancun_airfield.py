"""Read INEGI F16D41/51 (2021) on the Cancún local east/north metre frame.

python compiler/cancun_airfield.py RAW_DIRECTORY OUT_DIRECTORY
Writes GeoJSON-shaped review files in metre XY, NOT WGS84. The full aviation
polygon already includes aprons and taxiways. The two centre lines only guide
runway paint. The polygon ends include the blast pads, not threshold locations.
"""

import json
import math
import sys
from pathlib import Path

import pyogrio
import pyproj
import shapely as sh
from shapely.affinity import rotate
from shapely.geometry import mapping


def extract(raw, out, origin=(-86.835, 21.115)):
    phi = math.radians(origin[1])
    ell = 1 - 0.00669437999014 * math.sin(phi) ** 2
    sx = math.pi / 180 * 6378137 / math.sqrt(ell) * math.cos(phi)
    sy = math.pi / 180 * 6378137 * (1 - 0.00669437999014) / ell**1.5

    def convert(x, y):
        a, b = tr.transform(x, y)
        return (a - origin[0]) * sx, (b - origin[1]) * sy

    data = dict(paving=[], bridges=[], axes=[])

    def add(role, g, **kw):
        geom = mapping(sh.set_precision(g, 0.01))
        props = dict(sheet=sheet, layer=layer, fid=int(fid), identifica=int(r["identifica"]), **kw)
        data[role].append(dict(type="Feature", geometry=geom, properties=props))

    for sheet, code in [("F16D41", "889463855057"), ("F16D51", "889463855064")]:
        for layer in ["pista_aviaci_a", "puente_l"] if sheet == "F16D41" else ["puente_l"]:
            file = raw / (code + "_s.zip")
            path = "/vsizip/" + str(file.resolve()) + "/conjunto_de_datos/" + layer + ".shp"
            meta, ids, wkbs, values = pyogrio.raw.read(path, return_fids=True, encoding="utf-8")
            tr = pyproj.Transformer.from_crs(meta["crs"], 4326, always_xy=True)
            for fid, wkb, row in zip(ids, wkbs, zip(*values)):
                r = dict(zip(meta["fields"], row))
                g = sh.transform(sh.force_2d(sh.from_wkb(wkb)), convert, interleaved=False)
                if layer == "puente_l":
                    add("bridges", g, name=str(r["nom_geo"]), usage=str(r["uso"]))
                else:
                    add("paving", g)
                    if int(r["identifica"]) != 12031173:
                        continue
                    flat = rotate(g, 33.7, origin=(0, 0))
                    for name, y in [("north", -8224), ("south", -9645)]:
                        line = flat.intersection(sh.LineString([(-700, y), (3000, y)]))
                        assert line.geom_type == "LineString" and line.length > 2600
                        add("axes", rotate(line, -33.7, origin=(0, 0)), name=name)
    out.mkdir(exist_ok=True, parents=True)
    for key, features in data.items():
        doc = dict(type="FeatureCollection", origin=list(origin), units="local metres", features=features)
        (out / (key + ".geojson")).write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n")
    return data


if __name__ == "__main__":
    extract(Path(sys.argv[1]), Path(sys.argv[2]))
