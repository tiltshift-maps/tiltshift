"""Coastal masks in metres. The administrative outer edge and lagoon shores
are separate layers. Clip water at the boundary of the surveyed region."""

import json
import zipfile

import numpy as np
import pyogrio
import pyproj
import rasterio
import shapely as sh
from cancun_inputs import BASE, CITY, EXTENT, RAW, ll, raster, xy
from monterrey import encode_bh01
from provenance import register, require
from rasterio import Affine
from rasterio.features import rasterize, shapes
from scipy import ndimage
from shapely.geometry import shape
from store import polygons

frame = sh.box(*EXTENT)


def vector(file, layer):
    path = (RAW / file).resolve()
    with zipfile.ZipFile(path) as z:
        name = next((k for k in z.namelist() if k.lower().endswith("/" + layer + ".shp")), None)
    if name is None:
        return
    m, i, w, d = pyogrio.raw.read("/vsizip/" + str(path) + "/" + name, return_fids=True, encoding="latin1")
    proj = pyproj.Transformer.from_crs(m["crs"], 4326, always_xy=True)
    geo = sh.transform(
        sh.force_2d(sh.from_wkb(w)), lambda a, b: xy(*proj.transform(a, b)), interleaved=False
    )
    for j in np.flatnonzero(sh.intersects(geo, frame)):
        yield sh.make_valid(geo[j]).intersection(frame), {k: v[j] for k, v in zip(m["fields"], d)}


def build():
    land = sh.union_all([g for g, _ in vector("23_quintanaroo.zip", "23ent")]).simplify(1.1)
    ocean = frame.difference(land)
    topo = []
    lakes = []
    docks = []
    for key, ds in register(CITY.path).items():
        if not key.startswith("inegi-topo-"):
            continue
        (filename,) = ds["sha256"]
        for g, rec in vector(filename, "cuerpo_agua_a"):
            if rec["condicion"] == "Perenne" and g.area > 450:
                lakes.append(g)
        # The topographic sheets store marina canals separately from lakes.
        lakes.extend(g for g, _ in vector(filename, "canal_a") if g.area > 100)
        docks.extend(g for g, r in vector(filename, "ins_portuar_l") if r["tipo"] == "Muelle")
        for g, _ in vector(filename, "pista_aviaci_a"):
            topo.extend(("plaza", p) for p in polygons(g) if p.area > 1000)
    lagoons = sh.union_all(lakes).intersection(land).simplify(0.85)
    water = sh.union_all([ocean, lagoons])
    (BASE / "water.wkb").write_bytes(water.wkb)
    for typ, g in [("sea", ocean), ("water", lagoons)]:
        topo.extend((typ, p) for p in polygons(g) if p.area > 180)
    # Retain measured dock axes over water and a short tie to the bank.
    # The narrow timber deck width is an illustration, not a surveyed boundary.
    fringe = water.buffer(5)
    for g in docks:
        if not g.intersects(water):
            continue
        deck = g.intersection(fringe).buffer(1.65, cap_style="flat", join_style="bevel")
        topo.extend(("pier", p) for p in polygons(deck) if p.area > 14)
    print("Ocean, inland water, km²:", ocean.area / 1e6, lagoons.area / 1e6)
    west, south, east, north = EXTENT
    x = np.arange(west + 4, east, 8)
    y = np.arange(south + 4, north, 8)
    lon, lat = ll(x, y)
    transform = Affine.translation(west, south) * Affine.scale(8, 8)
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
    wet = rasterize([water], out_shape=cover.shape, transform=transform).astype(bool)
    habitat = np.zeros_like(cover)
    for k, classes in [(2, [20, 30, 40]), (1, [10, 95])]:
        keep = ndimage.uniform_filter(np.isin(cover, classes).astype("f4"), size=5) > 0.44
        habitat[keep & ~wet & (cover != 50)] = k
    # Sand is restricted to classified bare areas close to the ocean.
    marine = rasterize([ocean], out_shape=cover.shape, transform=transform).astype(bool)
    sand = (
        ndimage.binary_closing((cover == 60) & ndimage.binary_dilation(marine, iterations=12), iterations=1)
        & ~wet
    )
    # Close isolated gaps in the bare coastal band. Constrain every smoothed
    # edge to the survey shore and exclude built land and mapped water.
    sand = ndimage.binary_closing(sand, iterations=2) & ~wet & (cover != 50)
    habitat[sand] = 0
    for geom, _ in shapes(sand.astype("u1"), mask=sand, transform=transform):
        p = shape(geom)
        if p.area > 400:
            smooth = p.buffer(10, quad_segs=3).buffer(-6, quad_segs=3).simplify(2.2)
            topo.extend(("beach", q) for q in polygons(smooth.difference(water)) if q.area > 80)
    np.savez_compressed(
        BASE / "cover.npz",
        land=habitat,
        tree=np.where(wet | sand, 0, np.where(cover == 95, 2, cover == 10)).astype("u1"),
    )
    (BASE / "public-realm.json").write_text(json.dumps([(k, p.wkb_hex) for k, p in topo]))
    print("Pavement and cover", len(topo), int(sand.sum()), np.unique(cover))
    with raster(RAW / "cem23.zip") as src:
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
    t = Affine.translation(west - 16, south - 16) * Affine.scale(32, 32)
    surface = rasterize([water], out_shape=z.shape, transform=t).astype(bool)
    z[surface] = 0
    z *= np.minimum(1, ndimage.distance_transform_edt(~surface) / 2)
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
    # CEM includes local elevation noise across the long paved strips. Level the
    # runway beds at the median of nearby samples, then feather the shoulders.
    # Keep the apron, terminals and surrounding wetlands on the original relief.
    for row in json.loads((BASE / "airfield/axes.geojson").read_text())["features"]:
        axis = shape(row["geometry"])
        left, bottom, right, top = axis.buffer(180).bounds
        ix = np.arange(int((left - EXTENT[0]) // 32), int((right - EXTENT[0]) // 32) + 1)
        iy = np.arange(int((bottom - EXTENT[1]) // 32), int((top - EXTENT[1]) // 32) + 1)
        x, y = np.meshgrid(EXTENT[0] + 32 * ix, EXTENT[1] + 32 * iy)
        dist = sh.distance(sh.points(x, y), axis)
        samples = grid[np.ix_(iy, ix)]
        level = np.median(samples[dist < 40])
        w = smoothstep((158 - dist) / 86)
        grid[np.ix_(iy, ix)] = np.rint(4 * (samples * (1 - w) + level * w)) / 4
    patches = []
    levels = {}
    water = sh.from_wkb((BASE / "water.wkb").read_bytes())
    sh.prepare(water)
    for item in scene["landmarks"]:
        name = item["id"]
        x, y = item["position"][:2]
        bridge = item["group"] == "bridge"
        rings = [
            sh.Polygon(m["ring"])
            for m in item["masks"]
            if ("building" in m["layers"] or (bridge and "road" in m["layers"]))
        ]
        if not rings and not bridge:
            continue
        footprint = sh.union_all([*rings, sh.Point(x, y).buffer(3)])
        if not footprint.is_valid:
            raise ValueError(name + " invalid base")
        pts = sh.get_coordinates(sh.segmentize(footprint.boundary, 3))
        heights = sample_nw_se_plane(grid, (pts[:, 0] - EXTENT[0]) / 32, (pts[:, 1] - EXTENT[1]) / 32)
        level = 0 if bridge else max(0.5, float(np.rint(np.median(heights) * 4) / 4))
        levels[name] = dict(
            level=level,
            shore_distance_m=round(footprint.distance(water), 2),
            water_overlap_m2=round(water.intersection(footprint).area, 2),
        )

        def pad(x, y, geom=footprint, z=level, span=bridge):
            d = sh.distance(sh.points(x, y), geom)
            w = smoothstep((20 - d) / 13 if span else (38 - d) / 34)
            wet = sh.intersects_xy(water, x, y)
            return np.where(wet, 0.0, z), w, d <= (7 if span else 3), 1.0

        patches.append((name, footprint.buffer(42).bounds, pad))
    detail, stats = blend_fine_patches(grid, 32, EXTENT[:2], patches)
    require(stats["seam_max_m"] == 0, "Unmatched grade patches")
    (BASE / "levels.json").write_text(json.dumps(dict(sites=levels, grade=stats), indent=2))
    (CITY.out / "terrain.bkh").write_bytes(encode_bh01(grid, 32, EXTENT[:2], detail)[0])
