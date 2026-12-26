"""Add reviewed, isolated tower estimates from Open Buildings Temporal to a verified survey."""

import argparse
import gzip
from hashlib import sha256
import json
from pathlib import Path
import tempfile

import numpy as np
from pyproj import Transformer
import rasterio
from rasterio.features import shapes
from rasterio.transform import from_origin
from scipy import ndimage
import shapely as sh

if __package__:
    from . import open_buildings as ob
    from .raster import encode, file_hash
else:
    import open_buildings as ob
    from raster import encode, file_hash


def contours(height, presence, previous_height, previous_presence, left, top):
    """Reject short, elongated, merged, fragmented and threshold-sensitive regions."""

    if height.shape != presence.shape or any(
        a.shape != height.shape for a in (previous_height, previous_presence)
    ):
        raise ValueError("Annual rasters must share one grid")

    def components(z, p):
        # Opening a 2 m overview twice removes thin paths between neighboring towers.
        mask = ndimage.binary_opening((height >= z) & (presence >= p), iterations=2)
        return ndimage.label(mask)[0]

    lower = components(45, 0.35)
    middle = components(55, 0.45)
    upper = components(65, 0.55)
    broad_sizes = np.bincount(lower.ravel())
    transform = from_origin(left, top, 2, 2)
    for geometry, number in shapes(middle, mask=middle > 0, transform=transform):
        g = sh.geometry.shape(geometry)
        if not g.is_valid or g.interiors or not 300 <= g.area <= 4000:
            continue
        rect = g.minimum_rotated_rectangle
        sides = np.linalg.norm(np.diff(sh.get_coordinates(rect), axis=0), axis=1)
        if g.area < 0.65 * rect.area or sides.min() < 12 or sides.max() > 3 * sides.min():
            continue
        x0, y0, x1, y1 = g.bounds
        a, b = int((top - y1) / 2), int((top - y0) / 2)
        c, d = int((x0 - left) / 2), int((x1 - left) / 2)
        if min(a, c, middle.shape[0] - b, middle.shape[1] - d) < 3:
            continue
        window = np.s_[a:b, c:d]
        inside = middle[window] == number
        size = int(np.count_nonzero(inside))
        # The three masks are nested. Reject an apparent tower that joins a broad
        # podium at lower thresholds or loses its contiguous core at higher ones.
        parents = np.unique(lower[window][inside])
        if len(parents) != 1 or parents[0] == 0:
            continue
        broad = int(broad_sizes[parents[0]])
        positive = upper[window][inside]
        _, parts = np.unique(positive[positive > 0], return_counts=True)
        if broad > 1.6 * size or len(parts) == 0 or parts.max() < 0.55 * size:
            continue
        z = height[window][inside]
        q10, median, q90 = np.percentile(z, [10, 50, 90])
        if q90 - q10 > 30:
            continue
        # A separate annual stack must support the same region and a similar height.
        prior = previous_height[window][inside]
        supported = (prior >= 45) & (previous_presence[window][inside] >= 0.40)
        previous_size = int(np.count_nonzero(supported))
        if previous_size < 0.75 * size:
            continue
        previous_median = float(np.median(prior[supported]))
        if abs(previous_median - median) > 20:
            continue
        # Preserve a direct contour of the evidence. Reject large simplifications.
        outline = g.simplify(2.25)
        if not outline.is_valid or outline.intersection(g).area < 0.84 * outline.union(g).area:
            continue
        yield (
            outline,
            {
                "id": f"temporal-tower:{int(x0)}:{int(y1)}",
                "height": round(float(median), 1),
                "area_m2": round(outline.area, 1),
                "pixels": size,
                "lower_pixels": broad,
                "upper_pixels": int(parts.max()),
                "previous_pixels": previous_size,
                "previous_height": round(previous_median, 1),
                "p10_m": round(float(q10), 1),
                "p90_m": round(float(q90), 1),
            },
        )


def records(cfg, audit, cache):
    spec = cfg["openBuildings"]
    crs = spec["epsg"]
    region = spec["towerBounds"]
    name = f"{spec['token'][:2]}_EPSG_{crs}"
    windows = []
    bands = []
    with rasterio.Env(
        GDAL_DISABLE_READDIR_ON_OPEN="EMPTY_DIR", GDAL_HTTP_MAX_RETRY="4", GDAL_HTTP_TIMEOUT="120"
    ):
        for index, year in enumerate((2023, 2022), 1):
            temporal = cfg["sources"][index]
            manifest = f"{ob.TEMPORAL}/manifests/{name}_{year}_06_30.json"
            if manifest != temporal["manifest"]:
                raise ValueError("Unexpected Temporal manifest")
            file = name + (".json" if year == 2023 else "_2022.json")
            catalog = ob.reference(cache / file, manifest, temporal["sha256"], audit)
            z, p, _, _, grids = ob.raster(crs, list(ob.manifest(catalog)), 0, 0, region)
            bands.extend((z, p))
            windows.extend(grids)
    audit["tower_windows"] = windows
    if window_hash(windows) != cfg["towerWindowsSha256"]:
        raise ValueError("Tower input pixels have changed")
    return sorted(contours(*bands, region[0], region[3]), key=lambda row: row[1]["id"])


def window_hash(windows):
    return sha256(json.dumps(windows, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def merge(base, out, estimates, inverse, audit):
    """Copy all original rows intact. Require 2 m of clearance from the base and other estimates."""
    keys = [r["id"] for _, r in estimates]
    if len(set(keys)) != len(keys):
        raise ValueError("Unexpected tower identities")
    skip = {}
    borders = [sh.transform(g.buffer(2), inverse.transform, interleaved=False) for g, _ in estimates]
    tree = sh.STRtree(borders)
    for g, r in estimates:
        if len(tree.query(sh.transform(g, inverse.transform, interleaved=False), predicate="intersects")) > 1:
            skip[r["id"]] = "near_estimate"
    with gzip.open(base, "rb") as src:
        while rows := src.readlines(2**20):
            geos = sh.from_geojson(rows)
            _, overlaps = tree.query(geos, predicate="intersects")
            for j in np.unique(overlaps):
                skip[keys[j]] = "near_base"
            out.write(b"".join(rows))
    kept = []
    for g, r in estimates:
        if r["id"] in skip:
            continue
        out.write(encode(g, inverse, r["id"], r["height"], None, "estimated-tower+temporal-2023"))
        kept.append(r)
    audit["towers"] = kept
    audit["rejected_towers"] = skip
    counts = audit["counts"]
    counts["base_emitted"] = counts["emitted"]
    counts["tower_candidates"] = len(estimates)
    counts["tower_estimates"] = len(kept)
    counts["near_base"] = sum(reason == "near_base" for reason in skip.values())
    counts["near_estimate"] = sum(reason == "near_estimate" for reason in skip.values())
    counts["emitted"] += len(kept)


def build(cfg, base, target, cache):
    if file_hash(base) != cfg["baseSha256"]:
        raise ValueError("Expected the reviewed full-city base")
    audit = json.loads(base.with_suffix(".audit.json").read_bytes())
    if (
        audit["city"] != cfg["id"]
        or audit["output_sha256"] != cfg["baseSha256"]
        or window_hash(audit["height_windows"]) != cfg["windowsSha256"]
        or not {r["sha256"] for r in cfg["sources"][:2]}.issubset(audit["archives"].values())
    ):
        raise ValueError("Expected the matching base audit")
    receipt = target.with_suffix(".audit.json")
    if target.suffix != ".gz" or target.exists() or receipt.exists():
        raise ValueError("Choose an unused .geojsonl.gz output path")
    cache.mkdir(parents=True, exist_ok=True)
    audit.update(base_sha256=cfg["baseSha256"])
    spec = cfg["openBuildings"]
    inverse = Transformer.from_crs(spec["epsg"], 4326, always_xy=True)
    estimates = records(cfg, audit, cache)
    with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
        path = Path(tmp) / "survey.gz"
        with path.open("wb") as raw, gzip.GzipFile(
            filename="", mode="wb", fileobj=raw, compresslevel=6, mtime=0
        ) as out:
            merge(base, out, estimates, inverse, audit)
        audit["output_sha256"] = file_hash(path)
        if audit["output_sha256"] != cfg["sha256"]:
            raise ValueError("Tower survey differs from reviewed release")
        receipt.write_text(json.dumps(audit, indent=2) + "\n")
        path.rename(target)
    print(json.dumps(audit["counts"], indent=2))


if __name__ == "__main__":
    from city_survey import config_for

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--city", required=True)
    parser.add_argument("base", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--cache", type=Path, default=Path(".cache/city-surveys"))
    args = parser.parse_args()
    build(config_for(args.city), args.base, args.output, args.cache)
