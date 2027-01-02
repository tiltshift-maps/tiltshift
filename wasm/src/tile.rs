//! Port of decodeTile() in decode.ts. `None` is any malformed tile. The host
//! then runs the TypeScript, which names the error.
use crate::State;
use crate::arena::{Arena, Buf};
use crate::cluster::{self, Packed};
use crate::earcut::earcut;
use crate::fixtures::{Unit, fixture};
use crate::heights::{Field, heights};
use crate::math::{floor, hypot, length, max, min, round};
use crate::mesh::{Layer, Mesh, Point, UP, dims, norm, norm_wall, pack};
use crate::packed;
use crate::unpack::unpack;

const SIZES: [f64; 4] = [8192.0, 2048.0, 1024.0, 512.0];
const SCALE: [f64; 4] = [1.0, 0.25, 0.125, 0.0625];
/// A few centimetres of separation make surfaces order-independent across tiles.
const GRADE: [f64; 32] = [
    0.0, 0.018, 0.084, 0.038, 0.050, 0.054, 0.060, 0.069, 0.103, 0.055, 0.080, 0.076, 0.077, 0.092, 0.13, 0.23,
    0.089, 0.089, 0.052, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.204, 0.219, 0.226, 0.246, 0.181, 0.0, 0.084,
];

pub struct Reader<'a> {
    pub rest: &'a [u8],
}
impl<'a> Reader<'a> {
    #[inline(always)]
    pub fn take(&mut self, n: usize) -> Option<&'a [u8]> {
        let (head, tail) = self.rest.split_at_checked(n)?;
        self.rest = tail;
        Some(head)
    }
    #[inline(always)]
    pub fn array<const N: usize>(&mut self) -> Option<[u8; N]> {
        self.take(N)?.try_into().ok()
    }
    pub fn u8(&mut self) -> Option<u8> {
        Some(self.array::<1>()?[0])
    }
    pub fn u16(&mut self) -> Option<u32> {
        Some(u16::from_le_bytes(self.array()?) as u32)
    }
    pub fn i16(&mut self) -> Option<f64> {
        Some(i16::from_le_bytes(self.array()?) as f64)
    }
    pub fn f32(&mut self) -> Option<f64> {
        Some(f32::from_le_bytes(self.array()?) as f64)
    }
    pub fn u32(&mut self) -> Option<u32> {
        Some(u32::from_le_bytes(self.array()?))
    }
}
#[inline(always)]
fn short(b: &[u8], i: usize) -> f64 {
    i16::from_le_bytes([b[i], b[i + 1]]) as f64
}

#[derive(Clone, Copy)]
pub struct Mask<'a> {
    layers: u32,
    ring: &'a [Point],
    bounds: [f64; 4],
}
impl<'a> Mask<'a> {
    pub fn new(layers: u32, ring: &'a [Point]) -> Self {
        let (mut left, mut right) = (f64::INFINITY, f64::NEG_INFINITY);
        let (mut bottom, mut top) = (left, right);
        for &[x, y] in ring {
            (left, right) = (min(left, x), max(right, x));
            (bottom, top) = (min(bottom, y), max(top, y));
        }
        Self { layers, ring, bounds: [left, bottom, right, top] }
    }
}
fn inside(x: f64, y: f64, ring: &[Point]) -> bool {
    let mut result = false;
    let Some(mut j) = ring.last() else { return false };
    for i in ring {
        let ([xi, yi], [xj, yj]) = (*i, *j);
        if (yi > y) != (yj > y) && x < (xj - xi) * (y - yi) / (yj - yi) + xi { result = !result; }
        j = i;
    }
    result
}
fn hidden(masks: &[Mask], x: f64, y: f64, layers: u32) -> bool {
    masks.iter().any(|m| {
        let [left, bottom, right, top] = m.bounds;
        m.layers & layers != 0 && x >= left && x <= right && y >= bottom && y <= top && inside(x, y, m.ring)
    })
}

#[repr(C)]
#[derive(Clone, Copy)]
pub struct Label {
    x: f64,
    y: f64,
    angle: f64,
    run: [f64; 2],
    role: u32,
    rank: u32,
    text: *const u8,
    len: u32,
    has_run: u32,
    pad: u32,
}

pub struct Tile<'a> {
    pub packed: Packed<'a>,
    pub field: Option<Field<'a>>,
    pub spans: &'a [[f32; 6]],
    pub water: &'a [[f32; 5]],
    pub labels: &'a [Label],
    /// Three kinds of tree and four of furniture, then the lights of a model.
    pub objects: [&'a [[f32; 7]]; 8],
    pub buildings: u32,
    pub panes: usize,
    pub compact: bool,
    /// Indices of the ground in an overview.
    pub ground: u32,
    pub wires: &'a [f32],
}

/// Unit vector to the next knot, or the previous direction at the end.
fn heading(line: &[Point], j: usize, last: Point) -> Point {
    let Some(&[x, y]) = line.get(j + 1) else { return last };
    let (dx, dy) = (x - line[j][0], y - line[j][1]);
    let d = length([dx, dy]);
    [dx / d, dy / d]
}

/// A planar path with mitred joins. The fragment shader adds curbs, dashes,
/// zebra markings and bike-lane edges from two vertices per knot.
pub fn stroke(m: &mut Mesh, line: &[Point], width: f64, z: f64, material: u32) {
    if line.len() < 2 { return; }
    let step = |j: usize| hypot([line[j][0] - line[j - 1][0], line[j][1] - line[j - 1][1]]);
    // Whole bars at both curbs. Use distance along the way for all other paint.
    let mut repeat = 1.0;
    if material & 255 == 24 {
        let length = (1..line.len()).fold(0.0, |sum, j| sum + step(j));
        if length > 0.1 { repeat = max(1.0, round(length / 1.09)) / length; }
    }
    let ([mut dx, mut dy], mut progress, mut prev) = ([0.0; 2], 0.0, 0);
    let size = dims(width, 0.0);
    for (j, &[x, y]) in line.iter().enumerate() {
        let [sx, sy] = heading(line, j, [dx, dy]);
        if j == 0 { (dx, dy) = (sx, sy); } else { progress += step(j); }
        let factor = width * 0.5 / max(0.45, 1.0 + dx * sx + dy * sy);
        let (ex, ey) = (-(dy + sy) * factor, (dx + sx) * factor);
        let v = m.vertex(x + ex, y + ey, z, UP, material, 0.0, progress * repeat, size);
        m.vertex(x - ex, y - ey, z, UP, material, width, progress * repeat, size);
        if j > 0 {
            m.tri(prev, prev + 1, v);
            m.tri(v, prev + 1, v + 1);
        }
        (dx, dy, prev) = (sx, sy, v);
    }
}

#[derive(Clone, Copy)]
struct Road {
    kind: u32,
    width: f64,
    lanes: u32,
    flags: u32,
    /// Level of detail.
    d: usize,
}
impl Road {
    fn lanes(self) -> u32 {
        if self.lanes != 0 { self.lanes } else if self.kind < 4 { 2 } else { 1 }
    }
}

fn deck(m: &mut Mesh, line: &[Point], rise: &[f64], road: Road) {
    if line.len() < 2 { return; }
    let Road { kind, width, d, .. } = road;
    let material = match kind {
        0..=5 => pack(19, kind, road.lanes(), road.flags & 7),
        8 => 21,
        _ => 20,
    };
    let edge = pack(22, 0, 0, 1);
    let size = dims(width, 0.0);
    let ([mut tx, mut ty], mut walk, mut prev) = ([0.0; 2], 0.0, 0);
    for (j, &[x, y]) in line.iter().enumerate() {
        let [u, v] = heading(line, j, [tx, ty]);
        if j == 0 { (tx, ty) = (u, v); } else { walk += hypot([x - line[j - 1][0], y - line[j - 1][1]]); }
        let f = 0.5 * width / max(0.47, 1.0 + tx * u + ty * v);
        let (ex, ey) = (-(ty + v) * f, (tx + u) * f);
        let z = m.ground(x, y) + rise[j] + 0.179;
        let top = |m: &Mesh, side: f64| max(0.176, z - m.ground(x + side * ex, y + side * ey));
        let (left, right) = (top(m, 1.0), top(m, -1.0));
        let here = m.vertex(x + ex, y + ey, left, UP, material, 0.0, walk, size);
        m.vertex(x - ex, y - ey, right, UP, material, width, walk, size);
        if j > 0 {
            m.raw(prev, prev + 1, here);
            m.raw(here, prev + 1, here + 1);
        }
        if d > 0 {
            // Dark fascia in shade, with a pale safety curb. Keep beneath-deck
            // streets, rail and water intact at every level of detail.
            let depth = min(1.46, width * 0.152);
            for (side, h) in [(1.0, left), (-1.0, right)] {
                let n = norm(side * ex, side * ey, 0.0);
                let at = m.plain(x + side * ex, y + side * ey, h + if d > 1 { 0.31 } else { 0.06 }, n, edge);
                m.plain(x + side * ex, y + side * ey, h - depth, n, edge);
                if j == 0 { continue; }
                let a = prev + (at - here);
                m.raw(a, at, at + 1);
                m.raw(a, a + 1, at + 1);
            }
            if j > 0 {
                m.raw(prev + 3, here + 3, prev + 5);
                m.raw(prev + 5, here + 3, here + 5);
            }
        }
        (tx, ty, prev) = (u, v, here);
    }
}

fn path(m: &mut Mesh, line: &[Point], road: Road) {
    if line.len() < 2 { return; }
    let Road { kind, width, flags, d, .. } = road;
    let over = if flags & 1 != 0 { 1.2 } else { 0.0 };
    let curb = flags & 2 != 0;
    match kind {
        0..=5 => {
            if d == 3 && flags & 8 != 0 { return; } // measured street + paint, keep only the label
            if d > 1 && !curb { stroke(m, line, width + 1.0, 0.116 + over, pack(22, 0, 0, flags & 1)); }
            // Use the surveyed roadbed for the silhouette. Its centreline carries paint.
            let w = if curb { max(3.0, width * 0.68) } else { width };
            stroke(m, line, w, 0.146 + (5 - kind) as f64 * 0.006 + over, pack(19, kind, road.lanes(), flags));
        }
        6 | 7 => stroke(m, line, width, 0.112 + over, 20),
        13 => stroke(m, line, width, 0.108 + over, 22),
        8 => stroke(m, line, width, 0.185 + over, 21),
        9 => stroke(m, line, width, 0.184 + over, 23),
        10 => stroke(m, line, width, 0.115, 8),
        11 => stroke(m, line, width, 0.086, 2),
        12 => stroke(m, line, width, 0.201 + over, 24),
        14 => stroke(m, line, 0.157, 0.21, 25),
        _ => {}
    }
}

/// Reused between the outlines of a tile.
struct Outline<'a> {
    xy: Buf<'a, Point>,
    zs: Buf<'a, f64>,
    holes: Buf<'a, u32>,
    feet: Buf<'a, f64>,
}
/// The frame of a tile.
#[derive(Clone, Copy)]
struct Frame {
    ox: f64,
    oy: f64,
    q: f64,
}
#[derive(Clone, Copy)]
struct Skin {
    roof: u32,
    wall: u32,
    storey: f64,
}

fn face(m: &mut Mesh, arena: &Arena, r: &mut Reader, o: &mut Outline, at: Frame, z: f64, skin: Skin) -> Option<()> {
    let Skin { roof, wall, storey } = skin;
    let count = r.u16()?;
    let varying = z == 0.0;
    let paving = matches!(roof, 26 | 27);
    let (mut longest, mut cs, mut sn) = (0.0, 1.0, 0.0);
    o.xy.clear();
    o.zs.clear();
    o.holes.clear();
    for ring in 0..count {
        let n = r.u16()? as usize;
        let stride = if varying { 6 } else { 4 };
        let points = r.take(n * stride)?;
        if n < 3 { continue; }
        let start = o.xy.len();
        let (mut area, mut last) = (0.0, [0.0; 2]);
        for (i, p) in points.chunks_exact(stride).enumerate() {
            let [x, y] = [at.ox + short(p, 0) * at.q, at.oy + short(p, 2) * at.q];
            o.xy.push([x, y]);
            if varying { o.zs.push(short(p, 4) * 0.1); }
            if i > 0 { area += last[0] * y - x * last[1]; }
            last = [x, y];
        }
        if start > 0 { o.holes.push(start as u32); }
        if (wall == 0 && !paving) || m.compact { continue; }
        let xy = &o.xy[start..];
        area += last[0] * xy[0][1] - xy[0][0] * last[1];
        let order = if (area > 0.0) != (ring > 0) { 1.0 } else { -1.0 };
        let next = |i: usize| if i + 1 == n { 0 } else { i + 1 };
        if paving {
            for i in 0..n {
                let (a, b) = (xy[i], xy[next(i)]);
                let w = hypot([b[0] - a[0], b[1] - a[1]]);
                if w > longest {
                    (cs, sn) = ((b[0] - a[0]) / w, (b[1] - a[1]) / w);
                    longest = w;
                }
                m.curb(a, b, z, order);
            }
            continue;
        }
        // Keep the top row of windows below the eaves. The two halves of a
        // gable share a ridge but neither should gain a storey at its midpoint.
        let zs = if varying { &o.zs[start..] } else { &[][..] };
        let eave = if varying { zs.iter().fold(f64::INFINITY, |a, b| min(a, *b)) } else { z };
        let floors = min(255.0, max(1.0, round((eave - 0.22) / storey)));
        let interval = max(2.36, min(5.6, (eave - 0.22) / floors));
        let skin = wall & 0xff00_ffff | (floors as u32) << 16;
        // A type past 223 wraps around to the ground materials.
        let quick = (32..48).contains(&(wall & 255));
        o.feet.clear();
        if quick {
            for p in xy { o.feet.push(m.foot(*p)); }
        }
        for i in 0..n {
            let j = next(i);
            let ([ax, ay], [bx, by]) = (xy[i], xy[j]);
            let w = hypot([bx - ax, by - ay]);
            if w < 0.03 { continue; }
            let normal = norm_wall((by - ay) * order, (ax - bx) * order, w);
            let (za, zb) = if varying { (zs[i], zs[j]) } else { (z, z) };
            let size = dims(w, interval);
            if quick {
                m.wall(xy[i], xy[j], [o.feet[i], o.feet[j]], [za, zb], normal, skin, w, size);
                continue;
            }
            // A type no survey uses.
            let v = m.vertex(ax, ay, 0.0, normal, skin, 0.0, 0.0, size);
            m.vertex(bx, by, 0.0, normal, skin, w, 0.0, size);
            m.vertex(bx, by, zb, normal, skin, w, zb, size);
            m.vertex(ax, ay, za, normal, skin, 0.0, za, size);
            m.quad(v);
        }
    }
    let (xy, zs, holes) = (&o.xy[..], &o.zs[..], &o.holes[..]);
    if xy.len() < 3 { return Some(()); }
    arena.scope(|scratch| {
        let ids: &[[u32; 3]] = if xy.len() == 3 { &[[0, 1, 2]] } else { earcut(scratch, xy, holes, 1.0 / at.q)? };
        let Some(&[a, b, c]) = ids.first() else { return Some(()) };
        let height = |i: usize| if varying { zs[i] } else { z };
        if m.compact && wall != 0 {
            let base = m.count();
            for (i, &[x, y]) in xy.iter().enumerate() {
                m.plain(x, y, 0.0, UP, wall);
                m.plain(x, y, height(i), UP, wall);
            }
            let mut first = 0;
            for end in holes.iter().copied().chain([xy.len() as u32]) {
                for i in first..end {
                    let (a, b) = (base + 2 * i, base + 2 * if i + 1 == end { first } else { i + 1 });
                    m.tri(a, b, b + 1);
                    m.tri(a, b + 1, a + 1);
                }
                first = end;
            }
            for t in ids {
                let [a, b, c] = t.map(|i| base + 2 * i + 1);
                m.tri(a, b, c);
            }
            return Some(());
        }
        let mut normal = UP;
        if varying {
            let [a, b, c] = [a, b, c].map(|i| i as usize);
            let (x, y, h) = (xy[b][0] - xy[a][0], xy[b][1] - xy[a][1], zs[b] - zs[a]);
            let (u, v, k) = (xy[c][0] - xy[a][0], xy[c][1] - xy[a][1], zs[c] - zs[a]);
            let sign = if x * v - y * u < 0.0 { -1.0 } else { 1.0 };
            normal = norm((y * k - h * v) * sign, (u * h - x * k) * sign, (x * v - y * u).abs());
        }
        let start = m.count();
        for (i, &[x, y]) in xy.iter().enumerate() {
            let (u, v) = if paving { (x * cs + y * sn, y * cs - x * sn) } else { (0.0, 0.0) };
            m.vertex(x, y, height(i), normal, roof, u, v, 0);
        }
        for t in ids { m.tri(start + t[0], start + t[1], start + t[2]); }
        Some(())
    })
}

fn skip_faces(r: &mut Reader, n: u32) -> Option<()> {
    for _ in 0..n {
        let stride = if r.u16()? == 0 { 6 } else { 4 };
        for _ in 0..r.u16()? {
            let n = r.u16()? as usize;
            r.take(n * stride)?;
        }
    }
    Some(())
}

/// A short stretch of the decoded centreline suitable for straight type.
fn track(line: &[Point], x: f64, y: f64, [ux, uy]: Point) -> Option<[f64; 2]> {
    if line.len() < 2 { return None; }
    let along = |p: Point| (p[0] - x) * ux + (p[1] - y) * uy;
    let across = |p: Point| (p[1] - y) * ux - (p[0] - x) * uy;
    let (mut low, mut high, mut active) = (0.0, 0.0, false);
    let (mut u, mut v) = (along(line[0]), across(line[0]));
    for &p in &line[1..] {
        let (a, b) = (along(p), across(p));
        if a <= u || (b - v).abs() > (a - u) * 0.15 || max(v.abs(), b.abs()) > 1.65 {
            if active && high >= 0.0 { break; }
            active = false;
        } else {
            if !active { low = u; }
            high = a;
            active = true;
        }
        (u, v) = (a, b);
    }
    (active && low <= 0.0 && high >= 0.0).then(|| [max(-60.0, low), min(60.0, high)])
}

/// Four bits per axis identify the page within an 8 km parent.
fn page_id(x: f64, y: f64) -> u32 {
    let page = |v: f64| floor(v / 512.0) as i64 as u32 & 15;
    page(x) | page(y) << 4
}

pub fn decode<'a>(arena: &'a Arena, state: &'a State, masks: &[Mask], input: &'a [u8]) -> Option<Tile<'a>> {
    let bytes = match input.get(..4)? {
        b"BK02" | b"BP02" => unpack(arena, input)?,
        b"BK03" | b"BP03" => packed::decode(input, state.prior?).ok()?.leak(),
        _ => input,
    };
    let overlay = match &bytes[..4] {
        b"BK01" => false,
        b"BP01" => true,
        _ => return None,
    };
    let trig = &state.trig;
    let mut r = Reader { rest: &bytes[4..] };
    let d = r.u8()? as usize;
    let (size, q) = (*SIZES.get(d)?, SCALE[d]);
    let terrain = state.relief[d.min(2)].as_ref();
    let (ox, oy) = ((r.i16()? + 0.5) * size, (r.i16()? + 0.5) * size);
    let at = Frame { ox, oy, q };

    let mut labels = Buf::<Label>::new(arena);
    let mut line = Buf::<Point>::with_capacity(arena, 64);
    let mut rise = Buf::<f64>::with_capacity(arena, 64);
    let mut street = false;
    let mut o = Outline {
        xy: Buf::with_capacity(arena, 256),
        zs: Buf::with_capacity(arena, 256),
        holes: Buf::with_capacity(arena, 16),
        feet: Buf::with_capacity(arena, 256),
    };
    let mut m = Mesh::new(arena, terrain, d <= 1, bytes.len() * 2, bytes.len() * 2 / 3);
    if !overlay { m.floor(ox - size / 2.0, oy - size / 2.0, size); }
    let hide = |x, y, layer: Layer| hidden(masks, x, y, layer as u32);
    let point = |r: &mut Reader| Some([ox + r.i16()? * q, oy + r.i16()? * q]);

    while !r.rest.is_empty() {
        let [command, kind] = r.array()?;
        let kind32 = kind as u32;
        match command {
            1 => {
                let z = *GRADE.get(kind as usize)?;
                if z == 0.0 { return None; }
                face(&mut m, arena, &mut r, &mut o, at, z, Skin { roof: kind32, wall: 0, storey: 0.0 })?;
            }
            2 | 9 => {
                let [w, lanes, flags] = r.array::<3>()?;
                let way = if command == 9 { r.u32()? } else { 0 };
                let measured = command == 9 && flags & 32 != 0;
                let stride = if measured { 6 } else { 4 };
                let n = r.u16()? as usize;
                let points = r.take(n * stride)?;
                street = false;
                if way != 0 && state.ways.binary_search(&way).is_ok() { continue; }
                line.clear();
                rise.clear();
                for p in points.chunks_exact(stride) {
                    line.push([ox + short(p, 0) * q, oy + short(p, 2) * q]);
                    if measured { rise.push(short(p, 4) * 0.1); }
                }
                street = command == 2;
                let road = Road { kind: kind32, width: w as f64 * 0.2, lanes: lanes as u32, flags: flags as u32, d };
                if measured { deck(&mut m, &line, &rise, road); } else { path(&mut m, &line, road); }
            }
            3 => {
                let [seed, levels] = r.array()?;
                let h = r.u16()? as f64 * 0.1;
                let [x, y] = point(&mut r)?;
                let count = r.u16()?;
                if hide(x, y, Layer::Building) {
                    skip_faces(&mut r, count)?;
                    continue;
                }
                m.buildings += 1;
                m.anchor = m.ground(x, y);
                let look = pack(0, seed as u32, levels as u32, page_id(x, y));
                let first = m.count();
                let storey = max(2.4, min(5.0, h / levels.max(1) as f64));
                // A type past 215 spills into the seed, as it does in TypeScript.
                let skin = Skin { roof: (40 + kind32) | look, wall: (32 + kind32) | look, storey };
                for _ in 0..count {
                    let z = r.u16()? as f64 * 0.1;
                    face(&mut m, arena, &mut r, &mut o, at, z, skin)?;
                }
                if d > 1 && !overlay && m.count() > first {
                    let end = m.count();
                    let mut top = f64::NEG_INFINITY;
                    for i in first..end { top = max(top, m.pos(i, 2)); }
                    m.spans.push([x as f32, y as f32, seed as f32, top as f32, first as f32, end as f32]);
                }
            }
            4 => {
                let [x, y] = point(&mut r)?;
                let [h, seed, variant] = r.array()?;
                let tree = kind <= 2;
                if kind >= 7 { return None; }
                let [c, s] = if tree { trig.seed[seed as usize] } else { trig.turn[variant as usize] };
                let form = seed as f64 + if kind == 0 { variant as f64 * 256.0 } else { 0.0 };
                if !hide(x, y, if tree { Layer::Tree } else { Layer::Furniture }) {
                    let row = [x, y, h as f64 * 0.1, form, c, s, m.ground(x, y)];
                    m.objects[kind as usize].push(row.map(|v| v as f32));
                }
            }
            5 => {
                let [x, y] = point(&mut r)?;
                let [angle, rank, len] = r.array()?;
                let text = r.take(len as usize)?;
                let run = if kind == 0 && street { track(&line, x, y, trig.turn[angle as usize]) } else { None };
                labels.push(Label {
                    x,
                    y,
                    angle: angle as f64 * core::f64::consts::PI / 128.0,
                    run: run.unwrap_or_default(),
                    role: kind32,
                    rank: rank as u32,
                    text: text.as_ptr(),
                    len: len as u32,
                    has_run: run.is_some() as u32,
                    pad: 0,
                });
            }
            6 => {
                // A low-rise group occupies one shape. Individual towers and
                // contributed models remain separate at every zoom.
                if d != 0 || kind == 0 { return None; }
                m.follow_slope = true;
                face(&mut m, arena, &mut r, &mut o, at, kind as f64, Skin { roof: 40, wall: 32, storey: 0.0 })?;
                m.follow_slope = false;
            }
            7 => {
                if !overlay || kind > 2 { return None; }
                let ([x, y], [ax, ay]) = (point(&mut r)?, point(&mut r)?);
                let z = r.u16()? as f64 * 0.1;
                let [w, depth, h, angle] = r.array()?;
                if !hide(ax, ay, Layer::Building) {
                    let [w, d, h] = [w, depth, h].map(|v| v as f64 * 0.1);
                    let z = z + m.ground(ax, ay);
                    fixture(&mut m, trig, kind, Unit { x, y, z, w, d, h, turn: trig.turn[angle as usize] });
                }
            }
            8 => {
                if d != 1 || kind != 1 { return None; }
                let count = r.u16()? as usize;
                for c in r.take(3 * count)?.chunks_exact(3) {
                    let bits = u32::from_le_bytes([c[0], c[1], c[2], 0]);
                    let x = ox - 1023.0 + (2 * (bits & 1023)) as f64;
                    let y = oy - 1023.0 + (2 * (bits >> 10 & 1023)) as f64;
                    if hide(x, y, Layer::Tree) { continue; }
                    let seed = (x as i64 * 5393 ^ y as i64 * 8957) & 255;
                    let row = [x, y, (4 + (bits >> 20)) as f64, seed as f64, 1.0, 0.0, m.ground(x, y)];
                    m.objects[0].push(row.map(|v| v as f32));
                }
            }
            _ => return None,
        }
        if m.broken { return None; }
    }

    let mut clipper = crate::mesh::Clipper::new(arena);
    let mut gone = 0;
    for layer in [Layer::Cut, Layer::Road, Layer::Shell, Layer::Overpass, Layer::Outline, Layer::Rail, Layer::Water, Layer::Pier] {
        let cuts = masks.iter().filter(|m| m.layers & layer as u32 != 0);
        let spans = if layer == Layer::Shell && cuts.clone().nth(4).is_some() {
            m.shell_spans(arena)
        } else { &mut [] };
        for mask in cuts {
            m.cut(arena, mask.ring, layer, spans, &mut clipper);
            if matches!(layer, Layer::Road | Layer::Overpass | Layer::Outline) { gone |= layer as u32; }
        }
        if layer == Layer::Shell { m.group_corners(arena, &clipper); }
    }
    let labels = labels.finish();
    let mut kept = labels.len();
    if gone != 0 {
        kept = 0;
        for i in 0..labels.len() {
            let a = labels[i];
            if a.role == 0 && hidden(masks, a.x, a.y, gone) { continue; }
            labels[kept] = a;
            kept += 1;
        }
    }

    let edge = ([ox - size / 2.0, oy - size / 2.0], size);
    let result = seal(arena, m, (d > 1 && !overlay).then_some(3.5), Some(edge), false)?;
    Some(Tile { labels: &labels[..kept], ..result })
}

/// Mesh.finish() in mesh.ts, then cluster() with the west and south edge and
/// the size of a tile, and narrow(). `field` is the spacing of a height field.
pub fn seal<'a>(arena: &'a Arena, mut m: Mesh<'a>, field: Option<f64>, area: Option<(Point, f64)>, share: bool) -> Option<Tile<'a>> {
    // No survey has panes on a compact building. TypeScript sorts those by
    // whatever lies in the compacted buffer.
    if m.broken || m.compact && m.clear { return None; }
    let water = m.water(arena);
    let opaque = m.sort_panes(arena);
    let spans = core::mem::replace(&mut m.spans, Buf::new(arena)).finish();
    let spans = if spans.len() <= u16::MAX as usize { spans } else { &mut [] };
    let field = field.and_then(|step| heights(arena, &m, &m.tris[..opaque], step, spans));
    let (compact, buildings) = (m.compact, m.buildings);
    let mut objects = [&[][..]; 8];
    for (to, from) in objects.iter_mut().zip(core::mem::replace(&mut m.objects, core::array::from_fn(|_| Buf::new(arena)))) {
        *to = from.finish();
    }
    let (verts, tris) = m.finish();
    // Clusters are ranges of indices in f32. Leave absurd sizes to TypeScript.
    if tris.len() > 5_000_000 { return None; }
    if compact {
        // Bit 7 distinguishes compact vertices independently of any generic
        // attribute values left behind by a host GL context.
        for v in verts.iter_mut() { v[3] |= 128; }
    }
    let panes = tris.len() - opaque;
    let share = share && !compact && spans.is_empty();
    let packed = cluster::finish(arena, verts, if compact { 1 } else { 2 }, tris, area.filter(|_| panes == 0), spans, share);
    Some(Tile { packed, field, spans, water, labels: &[], objects, buildings, panes, compact, ground: 0, wires: &[] })
}
