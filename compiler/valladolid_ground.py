"""Sample the Yucatán elevation model and WorldCover, then grade authored footprints."""

import json

import numpy as np
import rasterio
import shapely as sh
from monterrey import encode_bh01
from provenance import register, require
from scipy import ndimage
from valladolid_inputs import BASE, CITY, EXTENT, RAW, ll, raster


def build():
    west, south, east, north = EXTENT
    x = np.arange(west + 4, east, 8)
    y = np.arange(south + 4, north, 8)
    lon, lat = ll(x, y)
    cover = np.zeros((len(y), len(x)), dtype="u1")
    for f in sorted(
        RAW / name
        for ds in register(CITY.path).values()
        for name in ds["sha256"]
        if name.startswith("ESA") and name.endswith("Map.tif")
    ):
        with rasterio.open(f) as src:
            t = src.transform
            r = np.floor((lat - t.f) / t.e).astype(int)
            c = np.floor((lon - t.c) / t.a).astype(int)
            j = np.flatnonzero((r >= 0) & (r < src.height))
            i = np.flatnonzero((c >= 0) & (c < src.width))
            if not (len(j) and len(i)):
                continue
            b, a = r[j], c[i]
            v = src.read(1, window=((b.min(), b.max() + 1), (a.min(), a.max() + 1)))
            cover[np.ix_(j, i)] = v[np.ix_(b - b.min(), a - a.min())]
    require(np.count_nonzero(cover) / cover.size > 0.98, "WorldCover coverage incomplete")
    habitat = np.zeros_like(cover)
    for k, classes in [(2, [20, 30, 40]), (1, [10, 95])]:
        keep = ndimage.uniform_filter(np.isin(cover, classes).astype("f4"), size=5) > 0.44
        habitat[keep & (cover != 50)] = k
    np.savez_compressed(BASE / "cover.npz", land=habitat, tree=cover == 10)
    with raster(RAW / "cem31.zip") as src:
        print(src.bounds, src.crs, src.nodata)
        lon, lat = ll(np.arange(west, east + 1, 32), np.arange(south, north + 1, 32))
        a, b = (
            (lon - src.transform.c) / src.transform.a - 0.5,
            (lat - src.transform.f) / src.transform.e - 0.5,
        )
        c, r = int(a.min()) - 4, int(b.min()) - 4
        arr = src.read(
            1, window=((r, int(b.max()) + 6), (c, int(a.max()) + 6)), boundless=True, fill_value=-9999
        ).astype("f4")
        arr[(arr < 0) | (arr > 150)] = 0
        z = ndimage.map_coordinates(
            ndimage.gaussian_filter(arr, 0.85), np.broadcast_arrays(b[:, None] - r, a[None, :] - c), order=1
        )
    np.save(BASE / "basin.npy", z)
    print("Terrain", z.shape, np.percentile(z, [0, 50, 99, 100]))
    (CITY.out / "terrain.bkh").write_bytes(encode_bh01(z, 32, (west, south))[0])


if __name__ == "__main__":
    build()


def grade():
    """Hold structural bases level, with a smooth return to the regional CEM."""
    from monterrey import blend_fine_patches, sample_nw_se_plane, smoothstep

    grid = np.rint(np.load(BASE / "basin.npy").astype(float) * 4) / 4
    scene = json.loads((CITY.out / "city.json").read_text())
    patches = []
    levels = {}
    for item in scene["landmarks"]:
        name = item["id"]
        x, y = item["position"][:2]

        rings = [
            sh.Polygon(m["ring"])
            for m in item["masks"]
            if "building" in m["layers"] or "cut" in m["layers"]
        ]
        if not rings:
            continue
        footprint = sh.union_all([*rings, sh.Point(x, y).buffer(3)])
        if not footprint.is_valid:
            raise ValueError(name + " invalid base")
        pts = sh.get_coordinates(sh.segmentize(footprint.boundary, 3))
        heights = sample_nw_se_plane(grid, (pts[:, 0] - EXTENT[0]) / 32, (pts[:, 1] - EXTENT[1]) / 32)
        level = max(0.5, float(np.rint(np.median(heights) * 4) / 4))
        levels[name] = dict(level=level, base_area_m2=round(footprint.area, 1))

        def pad(x, y, geom=footprint, z=level):
            d = sh.distance(sh.points(x, y), geom)
            w = smoothstep((22 - d) / 18)
            return np.full_like(d, z), w, d <= 3, 1.0

        patches.append((name, footprint.buffer(42).bounds, pad))
    detail, stats = blend_fine_patches(grid, 32, EXTENT[:2], patches)
    require(stats["seam_max_m"] == 0, "Unmatched grade patches")
    (BASE / "levels.json").write_text(json.dumps(dict(sites=levels, grade=stats), indent=2))
    (CITY.out / "terrain.bkh").write_bytes(encode_bh01(grid, 32, EXTENT[:2], detail)[0])
