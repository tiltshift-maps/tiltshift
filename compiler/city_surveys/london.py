"""Extract Greater London OS footprints and above-ground heights from EA lidar."""

import zipfile
from pathlib import Path

import numpy as np
import pyogrio
import shapely as sh

if __package__:
    from .raster import extract, group, options, read_grid, verify
else:
    from raster import extract, group, options, read_grid, verify

EXTENT = (-0.511, 51.285, 0.335, 51.693)
EA = "https://data.source.coop/rebalance-earth/ea-dem"


def outlines(args, cfg, transform, audit):
    west, south, east, north = transform.transform_bounds(*args.bbox)
    for key, path in (("TQ", args.archive), ("TL", args.north)):
        if (key == "TQ" and south >= 200000) or (key == "TL" and north <= 200000):
            continue
        if not path:
            raise ValueError("Pass --north with the TL shapefile ZIP for London north of 200 km N")
        verify(path, cfg["sources"][0]["archives"][key]["sha256"], audit)
        with zipfile.ZipFile(path) as z:
            (name,) = [s for s in z.namelist() if s.endswith(f"/{key}_Building.shp")]
        src = f"/vsizip/{path.resolve()}/{name}"
        meta, _, wkb, fields = pyogrio.raw.read(src, columns=["ID"], bbox=(west, south, east, north))
        if meta["crs"] != "EPSG:27700" or list(meta["fields"]) != ["ID"]:
            raise ValueError(f"Unexpected OS schema for {key}")
        for start in range(0, len(wkb), 20000):
            geometries = sh.from_wkb(wkb[start : start + 20000], on_invalid="fix")
            yield geometries, fields[0][start : start + 20000], None, f"os-openmap-local-{key.lower()}+ea-nlp"


def grid_pair(i, j):
    if not 100 <= i < 120 or not 20 <= j < 60:
        raise ValueError("Expected a London grid in TQ or TL")
    tile = ("TL" if j >= 40 else "TQ") + str(i % 20 // 2) + str(j % 20 // 2) + "sn"[j % 2] + "we"[i % 2]
    return [f"{EA}/{s}/DEFLATE/{tile}_{s}_1m.tif" for s in ("DTM", "FZ_DSM")]


def raster(i, j, bounds):
    (terrain, ta), (surface, sa) = [read_grid(url, 27700, bounds, [1], 1) for url in grid_pair(i, j)]
    heights = surface[0] - terrain[0]
    heights[(terrain[0] < -100) | (surface[0] < -100)] = np.nan
    return heights, None, bounds[0], bounds[3], [ta, sa]


def deduplicate(groups, counts):
    # OS includes cross-boundary buildings in both squares. Conflicting shapes
    # sharing one ID are a source error and must be inspected before release.
    seen = {}
    for k in groups:
        unique = []
        for row in groups[k]:
            g, key = row[:2]
            if key in seen:
                if not g.equals(seen[key]):
                    raise ValueError(f"Conflicting geometries for OS id {key}")
                counts["duplicate_os_seam"] += 1
                continue
            seen[key] = g
            unique.append(row)
        groups[k] = unique
    return {k: v for k, v in groups.items() if v}


def prepare(args, cfg, forward, audit):
    rows = outlines(args, cfg, forward, audit)
    groups = group(rows, forward.transform_bounds(*args.bbox), audit["counts"])
    return deduplicate(groups, audit["counts"]), raster


if __name__ == "__main__":
    parser = options(__doc__)
    parser.add_argument("--north", type=Path, help="OS OpenMap Local TL ZIP for northern London")
    extract(parser.parse_args(), "london", 27700, EXTENT, prepare)
