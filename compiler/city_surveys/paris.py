"""Normalize IGN's dated Paris BD TOPO shapefiles to the shared city survey input."""

import argparse
from collections import Counter
import gzip
from hashlib import file_digest
import json
from pathlib import Path
import subprocess
import tempfile

import numpy as np
import pyogrio
from pyogrio.raw import read
from pyproj import Transformer
import shapely as sh


ROOT = (
    "BDTOPO_3-5_TOUSTHEMES_SHP_LAMB93_D075_2026-09-15/BDTOPO/"
    "1_DONNEES_LIVRAISON_2026-09-00210/BDT_3-5_SHP_LAMB93_D075_ED2026-09-15"
)
COLUMNS = ["ID", "ETAT", "HAUTEUR", "NB_ETAGES", "DATE_APP", "USAGE1"]
ROLES = {
    "Résidentiel": "residential",
    "Industriel": "industrial",
    "Commercial et services": "commercial",
    "Agricole": "agricultural",
    "Sportif": "sports",
    "Annexe": "annex",
    "Religieux": "religious",
}


def digest(path):
    with path.open("rb") as stream:
        return file_digest(stream, "sha256").hexdigest()


def extract(archive, dest, expected):
    # Verify first. Only these ten regular files from the pinned delivery are needed.
    if digest(archive) != expected:
        raise ValueError("Unreviewed IGN archive")
    files = [
        f"{ROOT}/{layer}.{ext}"
        for layer in ("ADMINISTRATIF/COMMUNE", "BATI/BATIMENT")
        for ext in ("shp", "shx", "dbf", "prj", "cpg")
    ]
    subprocess.run(
        ["bsdtar", "-xf", str(archive), "-C", str(dest), "--strip-components", "5", *files],
        check=True,
    )


def properties(key, height, levels, date, usage):
    # HAUTEUR is already ground-to-eave height in metres. Vertex Z and
    # Z_*_TOIT are absolute elevations. NB_ETAGES includes the ground floor.
    h = float(height) if height is not None else 0
    props = {"id": key, "height": round(h, 2) if 1.5 <= h <= 620 else 0}
    if levels is not None and 0 < levels < 150 and float(levels).is_integer():
        props["levels"] = int(levels)
    # For buildings DATE_APP comes from the reported construction date.
    year = str(date)[:4]
    if year.isdigit() and 1000 <= int(year) <= 2026:
        props["year"] = int(year)
    if usage in ROLES:
        props["role"] = ROLES[usage]
    return props


def select(footprints, statuses, boundary):
    # D075 includes a large apron beyond Paris. Assign each complete outline
    # by centroid in Lambert-93, preserving courtyards and border buildings.
    return (statuses == "En service") & sh.covers(boundary, sh.centroid(footprints))


def project(shapes):
    tr = Transformer.from_crs(2154, 4326, always_xy=True)
    geographic = sh.transform(sh.force_2d(shapes), tr.transform, interleaved=False)
    rounded = sh.transform(geographic, lambda xy: np.round(xy, 8))
    if not sh.is_valid(rounded).all():
        raise ValueError("Invalid reprojected building")
    return sh.orient_polygons(rounded)


def convert(directory, output, batch=32768):
    commune = directory / "COMMUNE.shp"
    buildings = directory / "BATIMENT.shp"
    meta, _, raw, _ = read(commune, where="INSEE_COM = '75056'", columns=["INSEE_COM"])
    info = pyogrio.read_info(buildings)
    if meta["crs"] != "EPSG:2154" or info["crs"] != meta["crs"] or len(raw) != 1:
        raise ValueError("Expected one Lambert-93 Paris municipality")
    boundary = sh.from_wkb(raw[0])
    if not boundary.is_valid or not 105e6 < boundary.area < 106e6:
        raise ValueError("Unexpected Paris boundary")
    sh.prepare(boundary)
    seen = set()
    counts = Counter()
    with output.open("wb") as dest, gzip.GzipFile(
        fileobj=dest, mode="wb", mtime=0, filename="", compresslevel=6
    ) as stream:
        for offset in range(0, info["features"], batch):
            meta, _, geometry, columns = read(
                buildings, columns=COLUMNS, skip_features=offset, max_features=batch
            )
            fields = dict(zip(meta["fields"], columns, strict=True))
            shapes = sh.from_wkb(geometry)
            counts["input"] += len(shapes)
            active = select(shapes, fields["ETAT"], boundary)
            selected = np.flatnonzero(active)
            shapes = project(shapes[active])
            for i, poly in zip(selected, shapes, strict=True):
                key = fields["ID"][i]
                if not key or key in seen or poly.is_empty or poly.geom_type != "Polygon":
                    raise ValueError(f"Unexpected IGN building {key}")
                seen.add(key)
                props = properties(key, *(fields[name][i] for name in COLUMNS[2:]))
                feature = dict(type="Feature", properties=props, geometry=sh.geometry.mapping(poly))
                line = json.dumps(feature, allow_nan=False, separators=(",", ":"))
                stream.write(line.encode() + b"\n")
                counts["emitted"] += 1
                counts["withHeight" if props["height"] else "withoutHeight"] += 1
                counts["levelsOnly"] += int(not props["height"] and "levels" in props)
                counts["levels"] += int("levels" in props)
                counts["year"] += int("year" in props)
                counts["role"] += int("role" in props)
                counts["holes"] += len(poly.interiors)
    if counts["input"] != 606507 or counts["emitted"] != 118461:
        raise ValueError("Incomplete Paris survey")
    return dict(counts)


def build(archive, output):
    config = json.loads(Path(__file__).with_name("paris.json").read_text())
    if output.exists():
        raise FileExistsError(output)
    with tempfile.TemporaryDirectory(dir=output.parent) as name:
        cache = Path(name)
        extract(archive, cache, config["sources"][0]["sha256"])
        tmp = cache / "survey.gz"
        counts = convert(cache, tmp)
        result = digest(tmp)
        if config.get("sha256") and result != config["sha256"]:
            raise ValueError("Extract differs from reviewed survey")
        tmp.rename(output)
    return {"sha256": result, "counts": counts}


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("archive", type=Path)
    cli.add_argument("output", type=Path)
    args = cli.parse_args()
    print(json.dumps(build(args.archive, args.output), indent=2))
