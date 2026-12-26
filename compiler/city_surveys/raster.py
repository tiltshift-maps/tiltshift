"""Common projected footprint and height-grid pipeline for the offline city compiler."""

import argparse
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
import gzip
from hashlib import file_digest, sha256
import json
import math
from pathlib import Path
import sys
import tempfile

import numpy as np
from pyproj import Transformer
import rasterio
import shapely as sh

# Sirko et al., arXiv:2310.11622, Table 11. South/Southeast Asia is the default.
DEFAULT_PRESENCE = 0.34


def file_hash(path):
    with path.open("rb") as src:
        return file_digest(src, "sha256").hexdigest()


def verify(path, expected, audit):
    digest = file_hash(path)
    if digest != expected:
        raise ValueError(f"Unexpected source digest for {path}: {digest}")
    audit["archives"][path.name] = digest


def options(description):
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("archive", type=Path)
    parser.add_argument("output", type=Path, help="New .geojsonl.gz path")
    parser.add_argument("--bbox", nargs=4, type=float, metavar=("W", "S", "E", "N"))
    parser.add_argument("--jobs", type=int, default=3, choices=range(1, 9))
    return parser


def group(polygons, bounds, counts):
    """Assign each outline to one 5 km cell, including buildings with courtyards."""
    groups = defaultdict(list)
    for geometries, keys, scores, source in polygons:
        parts, parents = sh.get_parts(geometries, return_index=True)
        valid = sh.is_valid(parts) & (sh.area(parts) >= 12) & (sh.get_type_id(parts) == 3)
        counts["invalid_or_tiny"] += int(np.count_nonzero(~valid))
        parts, parents = parts[valid], parents[valid]
        positions = sh.get_coordinates(sh.point_on_surface(parts))
        prev, serial = -1, 0
        for g, i, (x, y) in zip(parts, parents, positions, strict=True):
            serial = serial + 1 if prev == i else 1
            prev = i
            if not (bounds[0] <= x <= bounds[2] and bounds[1] <= y <= bounds[3]):
                continue
            key = str(keys[i]) + (f"/{serial}" if serial > 1 else "")
            score = None if scores is None else scores[i]
            groups[int(x // 5000), int(y // 5000)].append((g, key, score, source))
    return groups


def window(i, j, rows):
    """Align a tight crop to the raster's 2 m overview and the 5 km cell."""
    left, bottom, right, top = sh.total_bounds([row[0] for row in rows])
    return (
        max(i * 5000, math.floor(left / 2) * 2),
        max(j * 5000, math.floor(bottom / 2) * 2),
        min((i + 1) * 5000, math.ceil(right / 2) * 2),
        min((j + 1) * 5000, math.ceil(top / 2) * 2),
    )


def read_grid(url, crs, bounds, bands, resolution):
    """Use an exact 2 m COG overview. Fingerprint only the decoded input pixels."""
    with rasterio.open(url) as ds:
        if (
            ds.crs is None
            or ds.crs.to_epsg() != crs
            or not math.isclose(ds.transform.a, resolution)
            or not math.isclose(ds.transform.e, -resolution)
            or ds.transform.b
            or ds.transform.d
            or any(2 / resolution not in ds.overviews(band) for band in bands)
        ):
            raise ValueError(f"Unexpected CRS, alignment or resolution for {url}")
        left, bottom, right, top = bounds
        crop = ds.window(*bounds)
        if (
            crop.col_off < 0
            or crop.row_off < 0
            or crop.col_off + crop.width > ds.width
            or crop.row_off + crop.height > ds.height
            or any(value * resolution % 2 for value in (crop.row_off, crop.col_off, crop.width, crop.height))
        ):
            raise ValueError(f"Unaligned or out-of-bounds raster window at {bounds}")
        shape = (len(bands), int((top - bottom) / 2), int((right - left) / 2))
        data = ds.read(bands, window=crop, out_shape=shape)
        if data.shape != shape:
            raise ValueError(f"Wrong window shape for {url}")
        digest = sha256(data.astype("<f4", copy=False).tobytes()).hexdigest()
        return data, dict(url=url, bounds=bounds, bands=bands, sha256=digest)


def estimate(g, score, grid, minimum_presence=DEFAULT_PRESENCE):
    """Median height at interior pixel centres. Courtyards and nodata are excluded."""
    values, presence, x0, y1, _ = grid
    left, bottom, right, top = g.bounds
    # Bound work for large industrial sheds. Use only the owning tile at seams.
    stride = max(1, math.ceil(math.sqrt((right - left) * (top - bottom) / 6400)))
    cols = np.arange(
        max(0, math.floor((left - x0) / 2)), min(values.shape[1], math.ceil((right - x0) / 2)), stride
    )
    rows = np.arange(
        max(0, math.floor((y1 - top) / 2)), min(values.shape[0], math.ceil((y1 - bottom) / 2)), stride
    )
    inside = sh.contains_xy(g, x0 + cols * 2 + 1, y1 - rows[:, None] * 2 - 1)
    j, i = np.nonzero(inside)
    if not len(i):
        return None
    z = values[rows[j], cols[i]]
    valid = (z >= 2.5) & (z <= 510)
    if presence is not None:
        p = presence[rows[j], cols[i]]
        # Confidence is uncalibrated. Demand more corroboration for weaker outlines.
        valid &= p >= minimum_presence
        if score < 0.85 and np.count_nonzero(valid) < 0.5 * len(z):
            return None
    z = z[valid]
    return float(np.median(z)) if len(z) else None


def encode(g, inverse, key, height, score, source):
    p = sh.transform(g, inverse.transform, interleaved=False)
    rounded = sh.transform(p, lambda a: a.round(6))
    geo = sh.to_geojson(rounded if sh.is_valid(rounded) else p)
    props = dict(id=key, height=height, confidence=score, source=source)
    return (
        '{"type":"Feature","geometry":'
        + geo
        + ',"properties":'
        + json.dumps(props, separators=(",", ":"), allow_nan=False)
        + "}\n"
    ).encode()


def emit(output, inverse, groups, raster, jobs, audit, height_step, minimum_presence=DEFAULT_PRESENCE):
    counts = audit["counts"]
    written = set()

    def load(k):
        with rasterio.Env(
            GDAL_DISABLE_READDIR_ON_OPEN="EMPTY_DIR",
            GDAL_HTTP_MAX_RETRY="4",
            GDAL_CACHEMAX=64 * 1024 * 1024,
            GDAL_HTTP_RETRY_DELAY="1",
            GDAL_HTTP_TIMEOUT="120",
        ):
            return raster(*k, window(*k, groups[k]))

    with ThreadPoolExecutor(max_workers=jobs) as pool:
        keys = sorted(groups)
        tasks = {}
        for n, k in enumerate(keys):
            # Bounded prefetch keeps both memory use and output order predictable.
            for q in keys[n : n + jobs]:
                if q not in tasks:
                    tasks[q] = pool.submit(load, q)
            grid = tasks.pop(k).result()
            audit["height_windows"].extend(grid[-1])
            for g, key, score, source in groups.pop(k):
                h = estimate(g, score, grid, minimum_presence)
                if h is None:
                    counts["no_reliable_height"] += 1
                    continue
                h = max(height_step, round(h / height_step) * height_step) if height_step else round(h, 1)
                if key in written:
                    raise ValueError(f"Duplicate building id {key}")
                written.add(key)
                output.write(encode(g, inverse, key, h, score, source))
                counts["emitted"] += 1
            print(f"{n+1}/{len(keys)} {counts['emitted']} rows", file=sys.stderr, flush=True)
    if not counts["emitted"]:
        raise ValueError("No eligible features")


def extract(args, city, crs, extent, prepare, height_step=None):
    cfg = json.loads(Path(__file__).with_name(city + ".json").read_bytes())
    if cfg["id"] != city:
        raise ValueError("Wrong city config")
    minimum_presence = cfg.get("openBuildings", {}).get("minimumPresence", DEFAULT_PRESENCE)
    if type(minimum_presence) not in (int, float) or not 0 <= minimum_presence <= 1:
        raise ValueError("Expected a building presence threshold between 0 and 1")
    dest = args.output
    receipt = dest.with_suffix(".audit.json")
    if dest.suffix != ".gz" or dest.exists() or receipt.exists():
        raise ValueError("Choose an unused .geojsonl.gz output path")
    args.bbox = args.bbox or extent
    west, south, east, north = args.bbox
    if not (extent[0] <= west < east <= extent[2] and extent[1] <= south < north <= extent[3]):
        raise ValueError("Preview bounds must be inside the release window")
    forward = Transformer.from_crs(4326, crs, always_xy=True)
    inverse = Transformer.from_crs(crs, 4326, always_xy=True)
    audit = dict(city=city, bbox=args.bbox, crs=crs, archives={}, height_windows=[], counts=Counter())
    groups, raster = prepare(args, cfg, forward, audit)
    audit["counts"]["candidates"] = sum(map(len, groups.values()))
    full = tuple(args.bbox) == tuple(extent)
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        path = Path(tmp) / "survey.gz"
        with path.open("wb") as raw, gzip.GzipFile(
            filename="", mode="wb", fileobj=raw, compresslevel=6, mtime=0
        ) as output:
            emit(output, inverse, groups, raster, args.jobs, audit, height_step, minimum_presence)
        windows = json.dumps(audit["height_windows"], sort_keys=True, separators=(",", ":")).encode()
        audit["windows_sha256"] = sha256(windows).hexdigest()
        audit["output_sha256"] = file_hash(path)
        if full and cfg.get("windowsSha256") and cfg["windowsSha256"] != audit["windows_sha256"]:
            raise ValueError("Raster inputs have changed. Review source windows before rebuilding.")
        expected = cfg.get("baseSha256", cfg.get("sha256"))
        if full and expected and expected != audit["output_sha256"]:
            raise ValueError("Extract differs from the reviewed release")
        receipt.write_text(json.dumps(audit, indent=2) + "\n")
        path.rename(dest)
    print(json.dumps(audit["counts"], indent=2))
