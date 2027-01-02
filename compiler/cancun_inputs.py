"""Pinned metropolitan survey to district-indexed context and referenced roof tables."""

import gzip
import json
import math
import sqlite3
import unicodedata
import zipfile
from collections import Counter

import numpy as np
import pyogrio
import pyproj
import rasterio
import shapely as sh
from common import RAW, ROOT, City
from monterrey import city_scale, verify_inputs
from provenance import register
from rasterio.enums import Resampling

SURVEY = ROOT / "surveys" / "cancun"
CITY = City("cancun", config=json.loads((SURVEY / "city.json").read_bytes()))
CITY.path = SURVEY
ORIGIN = CITY.origin
EXTENT = CITY.bounds
BASE = CITY.temp
ROAD = BASE / "context.db"
TILES = BASE / "buildings.db"
SX, SY = city_scale(ORIGIN[1])
assert np.allclose([SX, SY], CITY.scale, rtol=1e-11)
proj = pyproj.Transformer.from_crs(4326, 32616, always_xy=True)


def xy(lon, lat):
    return (lon - ORIGIN[0]) * SX, (lat - ORIGIN[1]) * SY


def ll(x, y):
    return ORIGIN[0] + x / SX, ORIGIN[1] + y / SY


def local(g):
    return sh.transform(g, xy, interleaved=False)


def raster(path):
    if path.suffix == ".zip":
        with zipfile.ZipFile(path) as z:
            (name,) = [k for k in z.namelist() if k.lower().endswith(".tif")]
            import shutil

            target = BASE / (path.stem + ".tif")
            with z.open(name) as src, target.open("wb") as out:
                shutil.copyfileobj(src, out)
        return rasterio.open(target)
    return rasterio.open(path)


def read(layer):
    path = (
        "/vsizip/" + str((RAW / "23_quintanaroo.zip").resolve()) + "/conjunto_de_datos/23" + layer + ".shp"
    )
    meta, fids, wkb, data = pyogrio.raw.read(path, return_fids=True)
    forward = pyproj.Transformer.from_crs(4326, meta["crs"], always_xy=True)
    back = pyproj.Transformer.from_crs(meta["crs"], 4326, always_xy=True)
    corners = [forward.transform(*ll(x, y)) for x in EXTENT[::2] for y in EXTENT[1::2]]
    items = sh.from_wkb(wkb)
    sel = np.sort(sh.STRtree(items).query(sh.MultiPoint(corners).envelope.buffer(110)))
    geom = sh.transform(sh.force_2d(items[sel]), lambda x, y: xy(*back.transform(x, y)), interleaved=False)
    for idx, g in zip(sel, geom):
        yield int(fids[idx]), g, dict(zip(meta["fields"], (d[idx] for d in data)))


def norm(s):
    return "".join(c for c in unicodedata.normalize("NFD", s.casefold()) if unicodedata.category(c) != "Mn")


def street(v, name, d):
    dual = d == "Dos sentidos"
    n = norm(name)
    if v in ("Peatonal", "Andador", "Callejón") or d == "Peatonal":
        return "pedestrian" if v == "Peatonal" else "footway", 4 if v == "Peatonal" else 2.7
    if n in ("kukulkan", "kuk ulkan", "kukulcan"):
        return "primary", 16
    if v in ("Periférico", "Autopista"):
        return "motorway", 14 if dual else 10.5
    if v in ("Carretera", "Boulevard", "Calzada"):
        return "primary", 12 if dual else 8.2
    if v in ("Avenida", "Circunvalación"):
        return "secondary", 10.5 if dual else 7.8
    if v == "Privada":
        return "service", 5.1
    return "residential", 6.3 if dual else 5.25


def schema(db):
    db.executescript("""
    pragma journal_mode=off;
    pragma synchronous=off;
    create table features(id integer primary key,layer text,fid integer,op text,kind text,name text,width real,geom blob);
    create virtual table boxes using rtree(id,w,e,s,n);
    """)


# 23e FIDs with unnamed continuous carriageway between named Kukulkán segments.
BOULEVARD = {
    30656,
    42386,
    45000,
    50792,
    50793,
    54937,
    43852,
    52726,
    54202,
    32082,
    43656,
    45113,
    55209,
    32740,
    55210,
    56137,
    34395,
    41440,
    56470,
    44143,
    35779,
    47565,
    47564,
    47563,
    33487,
    33486,
    36918,
    44146,
    47575,
    47574,
    44145,
    33283,
    45282,
    45280,
    45279,
    42763,
    34185,
    51481,
    36471,
    51482,
    51483,
    51484,
    29292,
    51485,
    51486,
}


def rows(layer):
    for fid, g, d in read(layer):
        if g is None or g.is_empty:
            continue
        ident, kind, name, width = "", "", "", 0
        condition = d.get("CONDICION")
        if condition in ("Fuera de Uso", "En Construcción"):
            continue
        if layer == "m":
            kind = d.get("TIPOMZA")
            name = d["CVEGEO"]
            ident, kind = ("land", "park") if kind == "Parque o Jardín" else ("block", kind)
        elif layer == "e":
            name = d["NOMVIAL"] or ""
            ident = "road"
            kind, width = ("primary", 16) if fid in BOULEVARD else street(d["TIPOVIAL"], name, d["SENTIDO"])
            # Generalize the service loop between two porte-cochère roofs.
            if fid == 31637:
                g, kind, width = g.simplify(12), "service", 3.8
        else:
            name = d.get("NOMSERV") or ""
            family, detail = d["GEOGRAFICO"], d["TIPO"]
            if layer == "sil":
                if family == "Vía Férrea":
                    ident, kind, width = "road", "rail", 5.3 if detail == "Vía Doble" else 2.9
                elif family == "Puente":
                    ident = "bridge"
                    kind, width = {"Peatonal": ("footway", 3), "Ferroviario": ("rail", 4.5)}.get(
                        detail, ("primary", 8.2)
                    )
                elif family == "Paso a Desnivel":
                    ident, kind, width = "grade", "primary", 7
                elif family == "Túnel":
                    ident, kind, width = "tunnel", "primary", 8
                elif family == "Corriente de Agua":
                    # Do not paint an entire dry floodplain blue. No bank width is supplied.
                    ident, kind = "seasonal" if condition == "Intermitente" else "stream", "stream"
                    width = 6.8 if detail == "Río" else 2.6
                elif family == "Canal":
                    ident, kind, width = "canal", "stream", 2.9
                elif family == "Carretera":
                    ident, kind, width = "regional", "trunk", 8.5
            elif layer == "sia":
                if family == "Cuerpo de Agua" and detail == "Lago":
                    ident, kind = "land", "water"
                elif family == "Instalación Deportiva o Recreativa":
                    ident = "land"
                    kind = {
                        "Parque": "park",
                        "Jardín": "garden",
                        "Cancha": "court",
                        "Áreas Verdes": "lawn",
                    }.get(detail, "grass")
                elif family == "Plaza":
                    ident, kind = "land", "plaza"
                elif family == "Camellón":
                    ident = "land"
                    kind = "lawn" if detail == "Área Verde" else "island"
            elif layer == "sip" and (
                family == "Plaza" or detail in ("Jardín", "Parque") or name not in ("Ninguno", "Sin Nombre")
            ):
                ident, kind = "poi", detail if detail != "No Aplica" else family
        if ident:
            yield layer, fid, ident, kind, name, width, g


def store():
    tmp = BASE / "context-tmp.db"
    if tmp.exists():
        tmp.unlink()
    db = sqlite3.connect(tmp)
    schema(db)
    stats = Counter()
    outer = sh.box(*EXTENT)
    sh.prepare(outer)

    def write(items):
        if not items:
            return
        geom = np.array([i[-1] for i in items])
        valid = sh.is_valid(geom)
        if not valid.all():
            geom[~valid] = sh.make_valid(geom[~valid])
        clip = ~sh.contains(outer, geom)
        geom[clip] = sh.intersection(geom[clip], outer)
        box = sh.bounds(geom)
        wkb = sh.to_wkb(geom, output_dimension=2)
        f = []
        b = []
        for item, g, (w, s, e, n), encoded in zip(items, geom, box, wkb):
            if not math.isfinite(w) or g.is_empty:
                continue
            key = write.k
            write.k += 1
            f.append((key, *item[:6], encoded))
            b.append((key, w, e, s, n))
            stats[item[0] + ":" + item[2] + ":" + item[3]] += 1
        db.executemany("insert into features values(?,?,?,?,?,?,?,?)", f)
        db.executemany("insert into boxes values(?,?,?,?,?)", b)

    write.k = 1
    for layer in ["sia", "sil", "e", "m", "sip"]:
        f = []
        for item in rows(layer):
            f.append(item)
            if len(f) >= 6500:
                write(f)
                f = []
        write(f)
        db.commit()
    # Fill only missing approaches, using the four-lane line on F16D41.
    from cancun_coast import vector
    from shapely.ops import substring

    road = next(g for g, r in vector("889463855057_s.zip", "carretera_l") if r["identifica"] == 12010748)

    def join(fid, end):
        (blob,) = db.execute("select geom from features where layer='e' and fid=?", (fid,)).fetchone()
        point = sh.Point(sh.from_wkb(blob).coords[end])
        assert road.distance(point) < 10
        return road.project(point), point.coords[0]

    for start, stop in [(None, join(48244, 0)), (join(34660, -1), join(54138, 0))]:
        coords = list(substring(road, start[0] if start else 0, stop[0]).coords)
        if start:
            coords[0] = start[1]
        coords[-1] = stop[1]
        write([("F16D41", 12010748, "road", "primary", "", 16.0, sh.LineString(coords))])
    db.execute("create index identities on features(layer,fid)")
    db.execute("create index types on features(op,kind)")
    db.commit()
    db.close()
    tmp.replace(ROAD)
    print("Context", sum(stats.values()), "bounded features", flush=True)


def connect(path):
    c = sqlite3.connect("file:" + str(path) + "?mode=ro", uri=True)
    c.execute("pragma temp_store=memory")
    return c


def nearby(db, bounds, *roles):
    w, s, e, n = bounds
    extra = " and f.op in (" + ",".join("?" for op in roles) + ")" if roles else ""
    q = (
        "select f.layer,f.fid,f.op,f.kind,f.name,f.width,f.geom from boxes b cross join features f where f.id=b.id and b.w<? and b.e>? and b.s<? and b.n>?"
        + extra
    )
    for row in db.execute(q, [e, w, n, s, *roles]):
        yield (*row[:6], sh.from_wkb(row[-1]))


# Zero means unmeasured. Values are encoded in decimetres + 1. 255 means unknown for confidence.
class Field:
    def __init__(self, data, meta):
        self.a = data
        self.r, self.c = self.a.shape
        self.b = meta.bounds
        self.pitch = ((self.b.right - self.b.left) / self.c, (self.b.top - self.b.bottom) / self.r)

    def sample(self, x, y):
        ix = np.floor((x - self.b.left) / self.pitch[0]).astype(int)
        iy = np.floor((self.b.top - y) / self.pitch[1]).astype(int)
        good = (ix >= 0) & (iy >= 0) & (ix < self.c) & (iy < self.r)
        v = np.full(x.shape, np.nan, dtype="f4")
        v[good] = self.a[iy[good], ix[good]]
        return v


def support(g):
    # True interior points only. Use 4 x 4 inset samples plus the point guaranteed on the polygon.
    llbox = sh.bounds(g)
    u, v = np.meshgrid(np.linspace(0.14, 0.86, 4), np.linspace(0.14, 0.86, 4))
    x = llbox[:, 0, None] + (llbox[:, 2] - llbox[:, 0])[:, None] * u.ravel()
    y = llbox[:, 1, None] + (llbox[:, 3] - llbox[:, 1])[:, None] * v.ravel()
    c = sh.get_coordinates(sh.point_on_surface(g))
    x = np.column_stack([c[:, 0], x])
    y = np.column_stack([c[:, 1], y])
    inside = sh.contains_xy(g[:, None], x, y)
    return (*proj.transform(x, y), inside)


def within(b, x, y):
    return np.flatnonzero(
        (x[:, 0] >= b.left) & (x[:, 0] < b.right) & (y[:, 0] > b.bottom) & (y[:, 0] <= b.top)
    )


def typical(a, b=0.58):
    # The centre and four-by-four sampling limit the influence of canopy, equipment and street edge.
    # Partition without per-roof Python calls.
    ok = np.isfinite(a)
    n = ok.sum(1)
    pos = np.maximum(0, np.rint((n - 1) * b).astype(int))
    a.sort(axis=1)
    return a[np.arange(len(a)), pos], n


def encode(z):
    return np.where(np.isfinite(z), 1 + np.rint(z.clip(0, 400) * 10), 0).astype("u2")


def decide(rec, confidence, area):
    """Reasons are exclusive. Confidence is a classifier score, never a per-site probability."""
    t = (rec["recent"].astype("f4") - 1) * 0.1
    p = rec["presence"].astype("f4") * 0.01
    # No classified surface model is available here. Keep high-confidence
    # outlines without a temporal sample only with an explicit fallback.
    recent = (t >= 2.3) & (p >= 0.42) & (p <= 1) & ((p >= 0.61) | (confidence >= 0.818))
    score = np.select([recent, (confidence >= 0.818) & (p > 1)], [2, 4], default=0).astype("u1")
    a = np.where(recent, t, np.where(area < 130, 4.2, 6.5))
    score[((area > 6500) & (a > 27)) | ((area < 50) & (a >= 22)) | ((a > 80) & (p < 0.60)) | (a > 300)] = 0
    return score, np.round(a, 1)


def layer(path, where):
    db = connect(path)
    rows = db.execute("select geom from features where " + where).fetchall()
    db.close()
    return sh.from_wkb([r[0] for r in rows])


def fields(data):
    temporal = []
    for k in sorted(data):
        if k.startswith("temporal-"):
            with raster(RAW / next(iter(data[k]["sha256"]))) as ds:
                z, p = ds.read(
                    [2, 3],
                    out_shape=(2, ds.height // 4, ds.width // 4),
                    resampling=Resampling.average,
                    masked=True,
                ).filled(np.nan)
                z[(z < 0) | (z > 320)] = np.nan
                p[(p < 0) | (p > 1.05)] = np.nan
                temporal.append((k, Field(z, ds), Field(p, ds)))
    print("Height rasters", len(temporal), flush=True)
    return temporal


def samples(g, temporal):
    x, y, inside = support(g)
    out = np.zeros(len(g), dtype=[("presence", "u1"), ("recent", "u2")])
    out["presence"] = 255
    scenes = np.full(len(g), "", dtype=object)
    for k, s, t in temporal:
        use = within(s.b, x, y)
        if not len(use):
            continue
        h = s.sample(x[use], y[use])
        p = t.sample(x[use], y[use])
        h[~inside[use]] = np.nan
        p[~inside[use]] = np.nan
        z, n = typical(h)
        c, nc = typical(p, 0.5)
        ok = np.minimum(n, nc) >= np.maximum(3, 0.5 * inside[use].sum(1))
        out["recent"][use[ok]] = encode(z[ok])
        out["presence"][use[ok]] = np.round(100 * c[ok].clip(0, 1))
        scenes[use[ok]] = k
    return out, scenes


def candidates():
    west, south = ll(*EXTENT[:2])
    east, north = ll(*EXTENT[2:])
    batch = []
    with gzip.open(RAW / "8f5_buildings.csv.gz", "rb") as f:
        next(f)
        for no, row in enumerate(f, 1):
            lat, lon, a, c, other = row.split(b",", 4)
            if not (
                south < float(lat) < north
                and west < float(lon) < east
                and float(c) >= 0.765
                and 12 <= float(a) <= 200000
            ):
                continue
            poly, code = other.rsplit(b",", 1)
            batch.append((no, float(a), float(c), poly[1:-1].decode(), code.strip().decode()))
            if len(batch) >= 14000:
                yield batch
                batch = []
    if batch:
        yield batch


def roofs():
    temporal = fields(register(CITY.path))
    streets = sh.STRtree(layer(ROAD, "op='road' and kind not in ('footway','pedestrian','service')"))
    exclusion = sh.STRtree(layer(ROAD, "op='land' and (kind='water' or layer='sia' and kind='island')"))
    tmp = TILES.with_suffix(".partial")
    db = sqlite3.connect(tmp)
    db.executescript("""
      pragma journal_mode=off;
      drop table if exists b;
      create table b(id integer primary key,code text,ix integer,iy integer,x real,y real,z real,src integer,area real,geom blob,scene text);
    """)
    frame = sh.box(*EXTENT)
    stats = Counter()
    for num, rows in enumerate(candidates()):
        raw, area, conf, wkt, code = zip(*rows)
        g = sh.from_wkt(wkt, on_invalid="ignore")
        keep = np.flatnonzero(sh.is_valid(g) & (sh.get_type_id(g) == 3) & ~sh.is_empty(g))
        g = g[keep]
        data, scenes = samples(g, temporal)
        src, h = decide(data, np.array(conf)[keep], np.array(area)[keep])
        poly = local(g)
        pt = sh.point_on_surface(poly)
        ok = sh.contains(frame, poly) & (src > 0)
        ok[exclusion.query(pt, predicate="within")[0]] = False
        ok[streets.query(pt, predicate="dwithin", distance=2.5)[0]] = False
        st = sh.bounds(poly)
        span = np.maximum(st[:, 2] - st[:, 0], st[:, 3] - st[:, 1])
        ok &= (span < 850) & (np.array(area)[keep] / np.maximum(1, span) > 2.15)
        pts = sh.get_coordinates(sh.centroid(poly))
        wkb = sh.to_wkb(poly, output_dimension=2)
        items = []
        for j in np.flatnonzero(ok):
            k = keep[j]
            x, y = pts[j]
            items.append(
                (
                    raw[k],
                    code[k],
                    int(x // 2048),
                    int(y // 2048),
                    x,
                    y,
                    float(h[j]),
                    int(src[j]),
                    area[k],
                    wkb[j],
                    scenes[j],
                )
            )
            stats[int(src[j])] += 1
        db.executemany("insert into b values(?,?,?,?,?,?,?,?,?,?,?)", items)
        if num % 10 == 0:
            print(num, stats, flush=True)
    db.execute("create index district on b(ix,iy)")
    db.commit()
    db.close()
    tmp.replace(TILES)
    print(stats, flush=True)


if __name__ == "__main__":
    print("Verified", verify_inputs(CITY), "files", flush=True)
    store()
    roofs()
