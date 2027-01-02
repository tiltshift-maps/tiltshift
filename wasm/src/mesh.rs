//! Port of the Mesh class in mesh.ts. Vertices are written in their final
//! layout, so a compact mesh never stores the attributes it drops.
use crate::arena::{Arena, Buf};
use crate::math::{ceil, floor, hypot, length, max, min, round, sqrt};
use crate::terrain::Relief;
use core::arch::wasm32::*;

pub type Point = [f64; 2];
pub type Vec3 = [f64; 3];

pub const fn pack(a: u32, b: u32, c: u32, d: u32) -> u32 {
    a | b << 8 | c << 16 | d << 24
}
#[inline(never)]
pub fn norm(a: f64, b: f64, c: f64) -> u32 {
    // As in norm_wall, the result is three rounded bytes. In this
    // range a sum of three squares has no cancellation or overflow.
    // Even a relative error of 1e-12 in its length moves a scaled
    // component by less than 2e-10. Keep the reference calculation
    // within 1e-9 of a rounding boundary, and for extreme inputs.
    let d = a * a + b * b + c * c;
    if (1e-100..1e100).contains(&d) {
        let f = 127.0 / sqrt(d);
        let [x, y, z] = [a, b, c].map(|n| n * f + 0.5);
        let [i, j, k] = [x, y, z].map(floor);
        let far = |r: f64| r > 1e-9 && r < 1.0 - 1e-9;
        if far(x - i) && far(y - j) && far(z - k) {
            return pack(i as i32 as u32 & 255, j as i32 as u32 & 255, k as i32 as u32 & 255, 0);
        }
    }
    let f = 127.0 / length([a, b, c]);
    let [a, b, c] = [a, b, c].map(|v| round(v * f) as i32 as u32 & 255);
    pack(a, b, c, 0)
}
pub const UP: u32 = 127 << 16;
/// `norm` of a wall, given `hypot([a, b])` up to rounding. Works out the last
/// bits only where they could tip a component to the next integer.
pub fn norm_wall(a: f64, b: f64, length: f64) -> u32 {
    let f = 127.0 / length;
    let (x, y) = (a * f + 0.5, b * f + 0.5);
    let (u, v) = (floor(x), floor(y));
    let near = |t: f64| t < 1e-9 || t > 1.0 - 1e-9;
    if near(x - u) || near(y - v) { return norm(a, b, 0.0); }
    pack(u as i32 as u32 & 255, v as i32 as u32 & 255, 0, 0)
}

/// Width and height of a face in sixteenths of a metre.
pub fn dims(width: f64, height: f64) -> u32 {
    let int = |v: f64| round(v * 16.0) as i64 as u32;
    int(width) & 65535 | int(height) << 16
}

#[derive(Clone, Copy, PartialEq)]
pub enum Layer {
    Building = 1,
    Tree = 2,
    Furniture = 4,
    Cut = 8,
    Road = 16,
    Shell = 32,
    Overpass = 64,
    Outline = 128,
    Rail = 256,
    Water = 512,
    Pier = 1024,
}

/// The arena releases its temporary storage after a tile. Reuse a single
/// triangle scratch area while cutting a block into several building sites.
pub struct Clipper<'a> {
    old: Buf<'a, [u32; 3]>,
    pieces: [Buf<'a, u32>; 3],
    parents: Buf<'a, u32>,
}
impl<'a> Clipper<'a> {
    pub fn new(arena: &'a Arena) -> Self {
        Self { old: Buf::new(arena), parents: Buf::new(arena), pieces: [0; 3].map(|_| Buf::new(arena)) }
    }
}

/// Batching by source order keeps a short row of neighboring buildings together.
/// Clipping only subdivides or removes triangles. The original bounds remain
/// conservative as the end index changes under subsequent cuts.
#[derive(Clone, Copy)]
pub struct Span {
    lo: Point,
    hi: Point,
    end: usize,
}

/// x y z normal, then material u v dims. A compact vertex is x y z material.
type Quad = [u32; 4];

/// A vertex and its position as stored: x, y and their sum, the third
/// direction in which the terrain has edges.
#[derive(Clone, Copy)]
struct Corner {
    at: [f64; 3],
    id: u32,
}
impl Corner {
    #[inline(always)]
    fn new(id: u32, x: f64, y: f64) -> Self {
        Self { at: [x, y, x + y], id }
    }
}

pub struct Mesh<'a> {
    pub terrain: Option<&'a Relief>,
    pub compact: bool,
    pub anchor: f64,
    pub drape: bool,
    pub follow_slope: bool,
    pub wet: bool,
    pub clear: bool,
    /// Set if a polygon could not be split, which takes absurd coordinates.
    pub broken: bool,
    depth: u32,
    flat_z: f64,
    verts: Buf<'a, Quad>,
    pub tris: Buf<'a, [u32; 3]>,
    pub objects: [Buf<'a, [f32; 7]>; 7],
    pub buildings: u32,
    /// Anchor, seed, top and a half-open vertex range per survey building.
    pub spans: Buf<'a, [f32; 6]>,
    /// Polygons of the recursive split. Never shrinks.
    poly: Buf<'a, Corner>,
    rows: [Buf<'a, u32>; 2],
}

impl<'a> Mesh<'a> {
    /// Expects about `quads` of vertex data and `tris` triangles.
    pub fn new(arena: &'a Arena, terrain: Option<&'a Relief>, compact: bool, quads: usize, tris: usize) -> Self {
        let tris = Buf::with_capacity(arena, tris + 1024);
        let buf = || Buf::with_capacity(arena, 64);
        let mut poly = Buf::with_capacity(arena, 256);
        for _ in 0..3 { poly.push(Corner::new(0, 0.0, 0.0)); }
        Self {
            terrain,
            compact,
            anchor: 0.0,
            drape: false,
            follow_slope: false,
            wet: false,
            clear: false,
            broken: false,
            depth: 0,
            flat_z: 0.0,
            tris,
            objects: core::array::from_fn(|_| Buf::new(arena)),
            buildings: 0,
            spans: Buf::new(arena),
            poly,
            rows: [buf(), buf()],
            // Last, so that it can grow in place.
            verts: Buf::with_capacity(arena, quads + 4096),
        }
    }
    pub fn ground(&self, x: f64, y: f64) -> f64 {
        self.terrain.map_or(0.0, |t| t.height(x, y))
    }

    #[inline(always)]
    fn at(&self, i: u32) -> usize {
        if self.compact { i as usize } else { 2 * i as usize }
    }
    #[inline(always)]
    pub fn count(&self) -> u32 {
        (if self.compact { self.verts.len() } else { self.verts.len() / 2 }) as u32
    }
    #[inline(always)]
    pub fn pos(&self, i: u32, axis: usize) -> f64 {
        f32::from_bits(self.verts[self.at(i)][axis]) as f64
    }
    /// x, y and z as f32, then a word of something else.
    #[inline(always)]
    pub fn position(&self, i: u32) -> v128 {
        let [x, y, z, w] = self.verts[self.at(i)];
        u32x4(x, y, z, w)
    }
    #[inline(always)]
    pub fn material(&self, i: u32) -> u32 {
        let at = self.at(i);
        if self.compact { self.verts[at][3] } else { self.verts[at + 1][0] }
    }
    #[inline(always)]
    pub fn kind(&self, i: u32) -> u32 {
        self.material(i) & 255
    }
    fn normal(&self, i: u32) -> u32 {
        if self.compact { UP } else { self.verts[self.at(i)][3] }
    }
    /// The words material, u, v and dims.
    fn rest(&self, i: u32) -> Quad {
        let at = self.at(i);
        if self.compact { [self.verts[at][3], 0, 0, 0] } else { self.verts[at + 1] }
    }
    pub fn finish(self) -> (&'a mut [Quad], &'a mut [[u32; 3]]) {
        (self.verts.finish(), self.tris.finish())
    }

    #[inline(always)]
    fn put(&mut self, [x, y, z]: Vec3, normal: u32, rest: Quad) -> u32 {
        let i = self.count();
        let p = [x, y, z].map(|v| (v as f32).to_bits());
        if self.compact {
            self.verts.push([p[0], p[1], p[2], rest[0]]);
        } else {
            self.verts.push([p[0], p[1], p[2], normal]);
            self.verts.push(rest);
        }
        i
    }
    #[allow(clippy::too_many_arguments)]
    pub fn vertex(&mut self, x: f64, y: f64, mut z: f64, normal: u32, material: u32, u: f64, mut v: f64, dims: u32) -> u32 {
        self.flat_z = z;
        let kind = material & 255;
        self.wet |= matches!(kind, 1 | 2 | 31 | 68);
        self.clear |= kind == 111;
        if kind < 32 || self.drape || self.follow_slope {
            z += self.ground(x, y);
        } else if kind < 48 {
            if z == 0.0 && self.terrain.is_some() {
                z = min(self.anchor, self.ground(x, y)) - 2.0;
                v = z - self.anchor;
            } else {
                z += self.anchor;
            }
        }
        self.put([x, y, z], normal, [material, (u as f32).to_bits(), (v as f32).to_bits(), dims])
    }
    /// Base and roof line of a wall at each corner: the foot stays below the
    /// ground on a slope. For the building materials only.
    pub fn foot(&self, [x, y]: Point) -> f64 {
        match self.terrain {
            Some(_) => min(self.anchor, self.ground(x, y)) - 2.0,
            None => self.anchor,
        }
    }
    /// One side of a building. `feet` come from `foot` and `tops` are relative
    /// to the anchor. The same as four calls of vertex and a quad.
    #[allow(clippy::too_many_arguments)]
    pub fn wall(&mut self, [ax, ay]: Point, [bx, by]: Point, feet: Point, tops: Point, normal: u32, material: u32, w: f64, size: u32) {
        let base = |foot: f64| if self.terrain.is_some() { foot - self.anchor } else { 0.0 };
        let (va, vb) = (base(feet[0]), base(feet[1]));
        let top = |z: f64| match self.terrain {
            Some(_) if z == 0.0 => None,
            _ => Some((z + self.anchor, z)),
        };
        // A top at zero counts as a foot.
        let ((zb, tb), (za, ta)) = (top(tops[1]).unwrap_or((feet[1], vb)), top(tops[0]).unwrap_or((feet[0], va)));
        let i = self.count();
        for (x, y, z, u, v) in [(ax, ay, feet[0], 0.0, va), (bx, by, feet[1], w, vb), (bx, by, zb, w, tb), (ax, ay, za, 0.0, ta)] {
            self.put([x, y, z], normal, [material, (u as f32).to_bits(), (v as f32).to_bits(), size]);
        }
        self.raw(i, i + 1, i + 2);
        self.raw(i, i + 2, i + 3);
    }
    /// A vertex without texture coordinates.
    #[inline(never)]
    pub fn plain(&mut self, x: f64, y: f64, z: f64, normal: u32, material: u32) -> u32 {
        self.vertex(x, y, z, normal, material, 0.0, 0.0, 0)
    }

    /// Already triangulated in 3D. Never drapes a deck over terrain again.
    #[inline(always)]
    pub fn raw(&mut self, a: u32, b: u32, c: u32) {
        self.tris.push([a, b, c]);
    }
    pub fn tri(&mut self, a: u32, b: u32, c: u32) {
        match self.terrain {
            Some(t) if self.drape || self.kind(a) < 32 => {
                if self.within(t, a, b, c) { return self.raw(a, b, c); }
                for (k, id) in [a, b, c].into_iter().enumerate() { self.poly[k] = self.corner(id); }
                self.split(0, 3, 0, self.flat_z, t, t.step);
            }
            _ => self.raw(a, b, c),
        }
    }
    pub fn quad(&mut self, i: u32) {
        self.tri(i, i + 1, i + 2);
        self.tri(i, i + 2, i + 3);
    }

    /// Whether a triangle is on one plane of the grid already, as most are.
    #[inline(always)]
    fn within(&self, t: &Relief, a: u32, b: u32, c: u32) -> bool {
        let [a, b, c] = [a, b, c].map(|i| f64x2(self.pos(i, 0), self.pos(i, 1)));
        let sum = |v| f64x2_extract_lane::<0>(v) + f64x2_extract_lane::<1>(v);
        let (p, q, r) = (sum(a), sum(b), sum(c));
        let clear = |lo, hi| {
            let first = f64x2_floor(t.cells(f64x2_add(lo, f64x2_splat(0.004))));
            let last = f64x2_ceil(t.cells(f64x2_sub(hi, f64x2_splat(0.004))));
            // No line from first + 1 to last - 1.
            f64x2_gt(f64x2_add(first, f64x2_splat(1.0)), f64x2_sub(last, f64x2_splat(1.0)))
        };
        let square = clear(f64x2_pmin(f64x2_pmin(a, b), c), f64x2_pmax(f64x2_pmax(a, b), c));
        if !i64x2_all_true(square) { return false; }
        if !i64x2_all_true(clear(f64x2_splat(min(min(p, q), r)), f64x2_splat(max(max(p, q), r)))) { return false; }
        if !t.has_detail() { return true; }
        // As in split, the mean of the corners, added up in order.
        let mean = f64x2_div(f64x2_add(f64x2_add(a, b), c), f64x2_splat(3.0));
        t.cell_step(f64x2_extract_lane::<0>(mean), f64x2_extract_lane::<1>(mean)) == t.step
    }

    /// Subdivide poly[from..to] on the elevation grid, so that a footpath and
    /// a park occupy exactly parallel planes, even over a hill. Uses what lies
    /// behind it as scratch space.
    fn split(&mut self, from: usize, to: usize, first_axis: usize, z: f64, t: &Relief, step: f64) {
        let n = to - from;
        let (mut lo, mut hi) = ([f64::INFINITY; 3], [f64::NEG_INFINITY; 3]);
        for c in &self.poly[from..to] {
            for k in 0..3 { (lo[k], hi[k]) = (min(lo[k], c.at[k]), max(hi[k], c.at[k])); }
        }
        for axis in first_axis..3 {
            // X and Y clipping have confined this polygon to one coarse cell.
            // Use an interior point since a vertex could lie on its upper edge.
            if axis == 2 && t.has_detail() && step == t.step {
                let (mut x, mut y) = (0.0, 0.0);
                for c in &self.poly[from..to] {
                    x += c.at[0];
                    y += c.at[1];
                }
                let finer = t.cell_step(x / n as f64, y / n as f64);
                if finer < step {
                    return self.split(from, to, 0, z, t, finer);
                }
            }
            let first = floor((lo[axis] + 0.004) / step) + 1.0;
            let last = ceil((hi[axis] - 0.004) / step) - 1.0;
            if first > last { continue; }
            let cut = floor((first + last) * 0.5) * step;
            // An edge adds up to two corners to a side. The left side comes
            // first and must leave the right one alone.
            let (right, left) = (to, to + 2 * n);
            while self.poly.len() < left + 2 * n { self.poly.push(Corner::new(0, 0.0, 0.0)); }
            let (mut l, mut r) = (left, right);
            let mut b = self.poly[from];
            let first = b;
            for j in from + 1..=to {
                let a = b;
                b = if j == to { first } else { self.poly[j] };
                let (p, q) = (a.at[axis], b.at[axis]);
                if p <= cut { self.poly[l] = a; l += 1; }
                if p >= cut { self.poly[r] = a; r += 1; }
                if (p < cut && q > cut) || (p > cut && q < cut) {
                    let i = self.between(a, b, (cut - p) / (q - p), z, t);
                    self.poly[l] = i;
                    self.poly[r] = i;
                    l += 1;
                    r += 1;
                }
            }
            // Far from the origin an f32 may round back to a corner forever.
            // Real tiles stay below 40.
            if self.depth == 200 { self.broken = true; }
            if self.broken { return; }
            self.depth += 1;
            if l - left >= 3 { self.split(left, l, axis, z, t, step); }
            if r - right >= 3 { self.split(right, r, axis, z, t, step); }
            self.depth -= 1;
            return;
        }
        for i in from + 2..to {
            self.raw(self.poly[from].id, self.poly[i - 1].id, self.poly[i].id);
        }
    }
    #[inline(always)]
    fn corner(&self, id: u32) -> Corner {
        Corner::new(id, self.pos(id, 0), self.pos(id, 1))
    }
    /// A new vertex at the fraction `t` from a to b.
    #[inline(always)]
    fn between(&mut self, a: Corner, b: Corner, t: f64, z: f64, terrain: &Relief) -> Corner {
        let mix = |a: f64, b: f64| a + (b - a) * t;
        let (x, y) = (mix(a.at[0], b.at[0]), mix(a.at[1], b.at[1]));
        // These lie on the ground or drape over it, whatever their material.
        let at = [x, y, z + terrain.height(x, y)];
        let id = if self.compact {
            self.put(at, UP, [self.material(a.id), 0, 0, 0])
        } else {
            let (p, q) = (self.rest(a.id), self.rest(b.id));
            let word = |k: usize| (mix(f32::from_bits(p[k]) as f64, f32::from_bits(q[k]) as f64) as f32).to_bits();
            // The height loses its fraction, as it does in TypeScript.
            let normal = UP | (self.normal(a.id) & 0xff00_0000);
            self.put(at, normal, [p[0], word(1), word(2), p[3] & 0xfff0_ffff])
        };
        Corner::new(id, x as f32 as f64, y as f32 as f64)
    }

    pub fn floor(&mut self, x: f64, y: f64, size: f64) {
        let Some(t) = self.terrain else { return };
        let (step, n) = (t.step, round(size / t.step) as i32);
        for j in 0..=n {
            self.rows.swap(0, 1);
            self.rows[1].clear();
            for i in 0..=n {
                let v = self.plain(x + i as f64 * step, y + j as f64 * step, 0.0, UP, 0);
                self.rows[1].push(v);
                if i == 0 || j == 0 { continue; }
                let (a, b) = (x + (i - 1) as f64 * step, y + (j - 1) as f64 * step);
                let local = t.cell_step(a, b);
                if local == step {
                    let k = i as usize;
                    let (p, q, r) = (self.rows[0][k - 1], self.rows[0][k], self.rows[1][k - 1]);
                    self.raw(p, q, r);
                    self.raw(q, v, r);
                } else {
                    self.patch(a, b, local, round(step / local) as u32);
                }
            }
        }
    }
    fn patch(&mut self, x: f64, y: f64, step: f64, n: u32) {
        for j in 0..=n {
            for i in 0..=n {
                let v = self.plain(x + i as f64 * step, y + j as f64 * step, 0.0, UP, 0);
                if i > 0 && j > 0 {
                    self.raw(v - n - 2, v - n - 1, v - 1);
                    self.raw(v - n - 1, v, v - 1);
                }
            }
        }
    }

    pub fn curb(&mut self, [ax, ay]: Point, [bx, by]: Point, z: f64, order: f64) {
        // A clipping edge on a tile boundary is not a real kerb.
        let edge = |v: f64| v % 512.0 == 0.0;
        if (ax == bx && edge(ax)) || (ay == by && edge(ay)) { return; }
        let (dx, dy) = (bx - ax, by - ay);
        let w = hypot([dx, dy]);
        if w < 0.11 { return; }
        let (nx, ny) = (dy * order / w, -dx * order / w);
        let n = norm(nx, ny, 0.68);
        let (u, v) = (0.082 * nx, 0.082 * ny);
        // Endpoints already follow the local terrain, like the walking surface.
        // A vertical lip has two heights, so bypass planar polygon splitting.
        let i = self.plain(ax + u, ay + v, 0.068, n, 30);
        self.plain(bx + u, by + v, 0.068, n, 30);
        self.plain(bx, by, z, n, 30);
        self.plain(ax, ay, z, n, 30);
        self.raw(i, i + 1, i + 2);
        self.raw(i, i + 2, i + 3);
    }

    pub fn face(&mut self, a: Vec3, b: Vec3, c: Vec3, material: u32) -> u32 {
        let [u, v, w] = [b[0] - a[0], b[1] - a[1], b[2] - a[2]];
        let [x, y, z] = [c[0] - a[0], c[1] - a[1], c[2] - a[2]];
        // Keep the model drape flag in normal.w for the selection shader.
        let n = norm(v * z - w * y, w * x - u * z, u * y - v * x) | ((material & 128) << 23);
        let material = material & !128;
        let kind = material & 255;
        let first = if !self.drape && !self.follow_slope && !self.compact && kind >= 64 {
            // Three model corners at their final elevations. The same flags
            // and attributes as three calls to plain(), with a single test.
            self.wet |= kind == 68;
            self.clear |= kind == 111;
            self.flat_z = c[2];
            let rest = [material, 0, 0, 0];
            let first = (self.verts.len() / 2) as u32;
            let point = |p: Vec3| {
                let [x, y, z] = p.map(|v| (v as f32).to_bits());
                [x, y, z, n]
            };
            self.verts.extend([point(a), rest, point(b), rest, point(c), rest]);
            self.raw(first, first + 1, first + 2);
            first
        } else {
            let first = self.plain(a[0], a[1], a[2], n, material);
            let second = self.plain(b[0], b[1], b[2], n, material);
            let third = self.plain(c[0], c[1], c[2], n, material);
            self.tri(first, second, third);
            first
        };
        if material & 255 == 88 && !self.compact {
            // Give a curved glass face a fixed window grid before smoothing.
            let (tx, ty) = (w * x - u * z, w * y - v * z);
            let scale = 1.0 / length([tx, ty]);
            for i in first..first + 3 {
                let at = self.at(i);
                let along = (tx * self.pos(i, 0) + ty * self.pos(i, 1)) * scale;
                self.verts[at + 1][1] = (along as f32).to_bits();
                self.verts[at + 1][2] = self.verts[at][2];
            }
        }
        first
    }

    /// Turn two triangles from `first` on into one row of chairs. Recover its
    /// four UVs from the order in which Model.quad() emits them.
    pub fn chairs(&mut self, first: u32) {
        let [x, y] = [0, 1].map(|k| self.pos(first, k) - self.pos(first + 1, k));
        let count = max(1.0, round(hypot([x, y]) / 0.539)) as f32;
        let at = self.at(first);
        for (i, u, v) in [(1, true, false), (2, true, true), (4, true, true), (5, false, true)] {
            let rest = &mut self.verts[at + 2 * i + 1];
            if u { rest[1] = count.to_bits(); }
            if v { rest[2] = 1f32.to_bits(); }
        }
    }
    /// Smooth a curved surface while keeping a sharp crease at a roof edge.
    /// `ids` are vertices which share a position and one material.
    pub fn soften(&mut self, ids: &[u32]) {
        if !(2..=128).contains(&ids.len()) { return; }
        let limit = (if self.kind(ids[0]) == 87 { 0.15 } else { 0.819 }) * 127.0 * 127.0;
        let mut normals = [[0i32; 3]; 128];
        let normals = &mut normals[..ids.len()];
        for (n, id) in normals.iter_mut().zip(ids) {
            let [x, y, z, _] = self.normal(*id).to_le_bytes();
            *n = [x, y, z].map(|v| v as i8 as i32);
        }
        for (i, id) in ids.iter().enumerate() {
            let a = normals[i];
            // Flat faces repeat a normal.
            let normal = if let Some(j) = normals[..i].iter().position(|b| *b == a) {
                self.normal(ids[j])
            } else {
                let mut sum = [0; 3];
                for b in normals.iter() {
                    if ((a[0] * b[0] + a[1] * b[1] + a[2] * b[2]) as f64) < limit { continue; }
                    for k in 0..3 { sum[k] += b[k]; }
                }
                let [x, y, z] = sum.map(f64::from);
                norm(x, y, z)
            };
            let at = self.at(*id);
            self.verts[at][3] = normal;
        }
    }

    pub fn shell_spans<'b>(&self, arena: &'b Arena) -> &'b mut [Span] {
        const SIZE: usize = 32;
        if self.tris.len() < SIZE * 16 { return &mut []; }
        let mut spans = Buf::with_capacity(arena, self.tris.len().div_ceil(SIZE));
        let mut end = 0;
        for row in self.tris.chunks(SIZE) {
            let (mut lo, mut hi) = ([f64::INFINITY; 2], [f64::NEG_INFINITY; 2]);
            for &face in row {
                if !(32..64).contains(&(self.material(face[0]) & 255)) { continue; }
                for corner in face {
                    for axis in 0..2 {
                        let x = self.pos(corner, axis);
                        lo[axis] = min(lo[axis], x);
                        hi[axis] = max(hi[axis], x);
                    }
                }
            }
            end += row.len();
            spans.push(Span { lo, hi, end });
        }
        spans.finish()
    }
    /// Subtract a convex loop after triangulation. Used on tiles touching a
    /// basin, plaza or a partially replaced building.
    pub fn cut(&mut self, arena: &'a Arena, ring: &[Point], layer: Layer, spans: &mut [Span], scratch: &mut Clipper<'a>) {
        let (mut x0, mut x1) = (f64::INFINITY, f64::NEG_INFINITY);
        let (mut y0, mut y1) = (x0, x1);
        for &[x, y] in ring {
            (x0, x1) = (min(x0, x), max(x1, x));
            (y0, y1) = (min(y0, y), max(y1, y));
        }
        let hit = |m: &Self, [a, b, c]: [u32; 3]| {
            let mat = m.material(a);
            let kind = mat & 255;
            let affected = match layer {
                Layer::Road => matches!(kind, 14 | 15 | 19..=30),
                Layer::Outline => matches!(kind, 14 | 15 | 25..=30),
                Layer::Overpass => kind == 15 || (matches!(kind, 19 | 22) && mat & 0x100_0000 != 0),
                Layer::Rail => kind == 23,
                Layer::Water => matches!(kind, 2 | 31),
                Layer::Pier => kind == 8,
                Layer::Shell => (32..64).contains(&kind),
                _ => kind < 32,
            };
            let over = |axis| {
                let [a, b, c] = [a, b, c].map(|i| m.pos(i, axis));
                (min(min(a, b), c), max(max(a, b), c))
            };
            if !affected { return false; }
            let ((l, r), (b, t)) = (over(0), over(1));
            !(r <= x0 || l >= x1 || t <= y0 || b >= y1)
        };
        let mut all = [Span { lo: [f64::NEG_INFINITY; 2], hi: [f64::INFINITY; 2], end: self.tris.len() }];
        let spans = if spans.is_empty() { &mut all[..] } else { spans };
        let overlaps = |s: &Span| !(s.hi[0] <= x0 || s.lo[0] >= x1 || s.hi[1] <= y0 || s.lo[1] >= y1);
        let mut begin = 0;
        let Some((first, start)) = spans.iter().enumerate().find_map(|(i, s)| {
            let range = begin..s.end;
            begin = s.end;
            if !overlaps(s) { return None; }
            range.into_iter().find(|&j| hit(self, self.tris[j])).map(|j| (i, j))
        }) else { return };
        // Triangles ahead of the first hit keep their place.
        let Clipper { old, parents, pieces: [poly, inside, outside] } = scratch;
        let track = layer == Layer::Shell && !self.spans.is_empty();
        let base = self.count() - parents.len() as u32;
        if old.is_empty() { *old = Buf::with_capacity(arena, self.tris.len()); }
        old.clear();
        for i in start..self.tris.len() { old.push(self.tris[i]); }
        self.tris.truncate(start);
        let mut from = start;
        for span in &mut spans[first..] {
            let row = &old[from - start..span.end - start];
            from = span.end;
            if !overlaps(span) {
                for &t in row { self.tris.push(t); }
                span.end = self.tris.len();
                continue;
            }
            for &t in row {
                if !hit(self, t) {
                    self.tris.push(t);
                    continue;
                }
                poly.clear();
                for i in t { poly.push(i); }
                for (j, &[x, y]) in ring.iter().enumerate() {
                    if poly.len() < 3 { break; }
                    let [u, v] = ring[if j + 1 == ring.len() { 0 } else { j + 1 }];
                    let distance = |m: &Self, i| (u - x) * (m.pos(i, 1) - y) - (v - y) * (m.pos(i, 0) - x);
                    inside.clear();
                    outside.clear();
                    for i in 0..poly.len() {
                        let (l, r) = (poly[i], poly[if i + 1 == poly.len() { 0 } else { i + 1 }]);
                        let (d, e) = (distance(self, l), distance(self, r));
                        if d >= 0.0 { inside.push(l); }
                        if d <= 0.0 { outside.push(l); }
                        if d * e < 0.0 {
                            let p = self.blend(l, r, d / (d - e));
                            if track {
                                let parent = if l < base { l } else { parents[(l - base) as usize] };
                                parents.push(parent);
                            }
                            inside.push(p);
                            outside.push(p);
                        }
                    }
                    for i in 2..outside.len() { self.raw(outside[0], outside[i - 1], outside[i]); }
                    core::mem::swap(poly, inside);
                }
            }
            span.end = self.tris.len();
        }
    }
    /// Mirror Mesh.groupCorners. A cut can put the last vertex first in
    /// triangle order. Restore the building intervals used by picks and tints.
    pub fn group_corners(&mut self, arena: &Arena, clipper: &Clipper) {
        let parents = &clipper.parents;
        if parents.is_empty() { return; }
        let count = self.count() as usize;
        let base = count - parents.len();
        arena.scope(|scratch| {
            let map = scratch.slice::<u32>(count);
            map.fill(0);
            for &p in parents.iter() { map[p as usize] += 1; }
            let tail = scratch.slice::<Quad>(2 * parents.len());
            tail.copy_from_slice(&self.verts[2 * base..]);
            let (mut end, mut shift) = (base, parents.len());
            for i in (0..base).rev() {
                let n = map[i] as usize;
                map[i] = (i + shift) as u32;
                if n == 0 { continue; }
                if i + 1 < end {
                    self.verts.copy_within(2 * (i + 1)..2 * end, 2 * (i + 1 + shift));
                }
                end = i + 1;
                shift -= n;
            }
            for (i, &p) in parents.iter().enumerate().rev() {
                let dest = map[p as usize] as usize;
                map[p as usize] -= 1;
                self.verts[2 * dest..2 * dest + 2].copy_from_slice(&tail[2 * i..2 * i + 2]);
                map[base + i] = dest as u32;
            }
            for v in self.tris.as_flattened_mut() { *v = map[*v as usize]; }
            for span in self.spans.iter_mut() {
                span[4] = map[span[4] as usize] as f32;
                span[5] = if span[5] as usize == base { count as f32 } else { map[span[5] as usize] as f32 };
            }
        });
    }
    /// All corners are in the same face. Preserve its normal and dimensions,
    /// interpolating the height and window coordinates.
    fn blend(&mut self, l: u32, r: u32, t: f64) -> u32 {
        let mix = |a: f64, b: f64| a + t * (b - a);
        let p = [0, 1, 2].map(|k| mix(self.pos(l, k), self.pos(r, k)));
        let (a, b) = (self.rest(l), self.rest(r));
        let word = |k: usize| (mix(f32::from_bits(a[k]) as f64, f32::from_bits(b[k]) as f64) as f32).to_bits();
        let rest = [a[0], word(1), word(2), a[3]];
        self.put(p, self.normal(l), rest)
    }

    /// Small bounds for visible water. The main thread can select a reflection
    /// plane without reading GPU memory or asking for a second set of tiles.
    pub fn water(&self, arena: &'a Arena) -> &'a [[f32; 5]] {
        let mut water = Buf::new(arena);
        if !self.wet { return water.finish(); }
        for &[a, b, c] in self.tris.iter() {
            if !matches!(self.kind(a), 1 | 2 | 31 | 68) { continue; }
            let (x, y) = (self.pos(a, 0), self.pos(a, 1));
            let (bx, by) = (self.pos(b, 0) - x, self.pos(b, 1) - y);
            let (cx, cy) = (self.pos(c, 0) - x, self.pos(c, 1) - y);
            let area = (bx * cy - by * cx).abs() * 0.5;
            if area < 2.0 { continue; }
            let (dx, dy) = ((bx + cx) / 3.0, (by + cy) / 3.0);
            let radius = [dx, dy, bx - dx, by - dy, cx - dx, cy - dy].iter().fold(0.0, |r, v| max(r, v.abs()));
            let z = (self.pos(a, 2) + self.pos(b, 2) + self.pos(c, 2)) / 3.0;
            water.push([x + dx, y + dy, z, radius, area].map(|v| v as f32));
        }
        water.finish()
    }

    /// Keep thin, translucent panels out of depth, shadows and picking. A
    /// stable partition preserves the artist's pane order with one upload.
    /// Returns the number of triangles which are not panes.
    pub fn sort_panes(&mut self, arena: &'a Arena) -> usize {
        let mut opaque = self.tris.len();
        if self.clear {
            let mut next = Buf::with_capacity(arena, self.tris.len());
            for pane in [false, true] {
                for &t in self.tris.iter() {
                    if (self.kind(t[0]) == 111) == pane { next.push(t); }
                }
                if !pane { opaque = next.len(); }
            }
            self.tris = next;
        }
        opaque
    }
}
