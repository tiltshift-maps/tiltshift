"""Extract horizontal roof tiers from Toronto's 2026 3D Massing multipatches."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import gzip
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
from zipfile import ZipFile

import shapely as sh


def stage(gdb, layer, cache):
    # Keep Z explicitly. A plain MULTIPOLYGON conversion loses all levels
    # and assigns the top of a tower to the entire podium and its neighbors.
    out = cache / (layer + ".gz")
    command = [
        "ogr2ogr",
        "-f",
        "GeoJSONSeq",
        "/vsistdout/",
        str(gdb),
        layer,
        "-nlt",
        "MULTIPOLYGONZ",
        "-t_srs",
        "EPSG:4326",
        "-lco",
        "COORDINATE_PRECISION=8",
    ]
    with subprocess.Popen(command, stdout=subprocess.PIPE) as process, gzip.open(
        out, "wb", compresslevel=1
    ) as dest:
        for line in process.stdout:
            dest.write(line)
        if process.wait():
            raise ValueError("Failed to read " + layer)
    return out


def prepare(archive, cache):
    registry = json.loads(Path(__file__).with_name("toronto.json").read_text())
    with archive.open("rb") as src:
        if hashlib.file_digest(src, "sha256").hexdigest() != registry["sources"][0]["sha256"]:
            raise ValueError("Unreviewed 3D Massing archive")
    with ZipFile(archive) as z:
        z.extractall(cache)
    (gdb,) = cache.glob("*.gdb")
    data = json.loads(subprocess.check_output(["ogrinfo", "-al", "-so", "-json", str(gdb)]))
    layers = sorted(d["name"] for d in data["layers"] if d["name"].startswith("Multipatch_"))
    if len(layers) != 165:
        raise ValueError("Unexpected Toronto tile set")
    with ThreadPoolExecutor(max_workers=4) as pool:
        return list(pool.map(lambda name: stage(gdb, name, cache), layers))


def roofs(feature):
    """Top-down union, keeping only exposed areas at each level above grade."""
    import numpy as np
    from shapely.affinity import affine_transform
    from store import polygons

    geometry = feature["geometry"]
    if not geometry or geometry["type"] != "MultiPolygon":
        raise ValueError("Expected multipatch geometry")
    # Some vertical edges are stored as degenerate two-vertex rings.
    rings = [[r for r in f if len(r) >= 4] for f in geometry["coordinates"] if f and len(f[0]) >= 4]
    parts = sh.get_parts(sh.from_geojson(json.dumps(dict(type="MultiPolygon", coordinates=rings))))
    if not len(parts):
        return
    # This local projection is only for sub-metre simplification and area tests.
    # The shared compiler projects the resulting WGS84 rings to the city grid.
    xyz, index = sh.get_coordinates(parts, include_z=True, return_index=True)
    if not np.isfinite(xyz).all():
        raise ValueError("Expected 3D vertices")
    top = np.maximum.reduceat(xyz[:, 2], np.flatnonzero(np.r_[True, index[1:] != index[:-1]]))
    props = feature["properties"]
    # Planning models may include 10 m of underground foundation. Their
    # bldheight is relative to the local street, unlike their Z coordinates.
    base = xyz[:, 2].min()
    nominal = props["bldheight"] or 0
    if props["source"] == "City Planning" and 1.5 <= nominal <= 620:
        base = max(base, top.max() - nominal)
    levels = top - base
    keep = (sh.area(parts) * 80600 * 111100 > 0.08) & (levels >= 1.5) & (levels <= 620)
    if not keep.any():
        return
    levels = levels[keep]
    faces = sh.transform(sh.force_2d(parts[keep]), lambda p: (p - [-79.38, 43.7]) * [80600, 111100])
    # Avoid a separate sliver for each triangle on a sloping roof.
    groups = np.rint(levels / 2)
    occupied = sh.Polygon()
    for band in np.unique(groups)[::-1]:
        mask = groups == band
        height = float(levels[mask].max())
        shape = sh.union_all(sh.set_precision(sh.buffer(faces[mask], 0), 0.1)).buffer(0)
        exposed = shape.difference(occupied).buffer(0)
        occupied = occupied.union(shape).buffer(0)
        for piece in polygons(exposed.simplify(0.17)):
            if piece.area < 5 or piece.area / piece.length < 0.35:
                continue
            outline = affine_transform(piece, [1 / 80600, 0, 0, 1 / 111100, -79.38, 43.7])
            yield round(height, 2), json.loads(sh.to_geojson(outline))


def convert(path):
    out = path.with_suffix(".features.gz")
    with gzip.open(path, "rb") as src, gzip.open(out, "wb", compresslevel=1) as dest:
        for index, line in enumerate(src):
            feature = json.loads(line)
            p = feature["properties"]
            # The 2026 archive has 227 records without a credited source.
            if p["source"] is None:
                continue
            if p["source"] not in ("City Planning", "Geospatial Competency Centre"):
                raise ValueError("Unreviewed contributor: " + str(p["source"]))
            # Some downtown tiles are spread over six layers. Layer and row
            # locate a record even when the municipal building id is null.
            key = f"{path.stem}/{p['buildingid'] or '-'}/{index}"
            for part, (height, geometry) in enumerate(roofs(feature)):
                row = dict(
                    type="Feature", properties=dict(id=f"{key}/{part}", height=height), geometry=geometry
                )
                dest.write(json.dumps(row, separators=(",", ":"), allow_nan=False).encode() + b"\n")
    return out


def combine(parts, output):
    import shutil

    with output.open("xb") as f, gzip.GzipFile(
        filename="", fileobj=f, mode="wb", compresslevel=6, mtime=0
    ) as dest:
        for path in sorted(parts):
            with gzip.open(path) as src:
                shutil.copyfileobj(src, dest)


if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as cache:
        paths = prepare(args.archive, Path(cache))
        with ProcessPoolExecutor(max_workers=4) as pool:
            combine(pool.map(convert, paths), args.output)
