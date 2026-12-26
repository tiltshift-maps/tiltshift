//! The model behind BL01: landmark files (BM02, BM03 and BM05) as triangles.
//! The unzipped file keeps corners, colors and points in separate columns.
//! This walks them together, one triangle at a time, so that each part can be
//! predicted from the others. One walker serves both directions, as in
//! stream.rs. Any change here needs a new prior and a new magic word.
//!
//! Buildings repeat. The first guess for a triangle, or for a point, is what
//! followed the last time the same few came before it.
use crate::pair::Pair;
use crate::rans::Io;
use crate::stream::{Er, byte, num, unum};
use alloc::{vec, vec::Vec};

macro_rules! contexts {
    ($($n:ident = $k:expr;)*) => { contexts!(@ 0usize; $($n = $k;)*); #[cfg(feature = "enc")] pub const GROUPS: &[(&str, usize, usize)] = &[$((stringify!($n), $n, $k)),*]; };
    (@ $at:expr; $n:ident = $k:expr; $($r:tt)*) => { const $n: usize = $at; contexts!(@ $n + $k; $($r)*); };
    (@ $at:expr;) => { pub const CONTEXTS: usize = $at; };
}
contexts! {
    HEAD = 64;
    TRI2 = 4*16*16;
    CORNER2 = 3*16*16;
    SPOT2 = 4*8*64;
    AXIS2 = 3*4*16*16;
    NEW2 = 3*17*8;
    BIG = 34*4;
    TRI = 3*2*8*4;
    CORNER = 3*16*16;
    BACK = 16*3;
    TINT = 16*4;
    PAINT = 17*4*2;
    SPOT = 3*9*8*3;
    AXIS = 3*17*16*2;
    NEW = 3*2*16;
    RANK = 16*9;
    SIGN = 3;
    DELTA = 16*3*5;
    FIELD = 32*4;
    FIELDN = 16*32;
}

type V = [i16; 3];
/// Corners as distances back from the next new point, and the color.
type T = ([i32; 3], u32);
const NONE: u32 = u32::MAX;

fn sub(a: V, b: V) -> V { [a[0].wrapping_sub(b[0]), a[1].wrapping_sub(b[1]), a[2].wrapping_sub(b[2])] }
fn mix(h: u32, v: u32) -> u32 { (h ^ v).wrapping_mul(0x9E37_79B1).rotate_left(13) }
fn blend(h: u32, v: V) -> u32 { mix(mix(h, v[0] as u16 as u32 | (v[1] as u16 as u32) << 16), v[2] as u16 as u32) }
fn class(v: u32) -> usize { (32 - v.leading_zeros()) as usize }

/// Where each recent run of values was last seen.
struct Seen { slots: Vec<u32>, shift: u32 }
impl Seen {
    fn new(n: usize) -> Self {
        let bits = class(n as u32).clamp(8, 18) as u32;
        Seen { slots: vec![NONE; 1 << bits], shift: 32 - bits }
    }
    /// The last place with this hash. The new one takes over.
    #[inline(always)]
    fn swap(&mut self, h: u32, at: usize) -> usize {
        let s = &mut self.slots[(h.wrapping_mul(0x85EB_CA6B) >> self.shift) as usize];
        core::mem::replace(s, at as u32) as usize
    }
}
/// Distinct values, the latest first.
struct Recent(Vec<i16>);
const KEEP: usize = 128;
impl Recent {
    fn touch(&mut self, v: i16) {
        if self.0.first() == Some(&v) { return; }
        let p = self.0.iter().position(|x| *x == v).unwrap_or_else(|| {
            if self.0.len() == KEEP { KEEP - 1 } else { self.0.push(v); self.0.len() - 1 }
        });
        self.0.copy_within(0..p, 1);
        self.0[0] = v;
    }
    fn find(&self, v: i16) -> Option<usize> { self.0.iter().position(|x| *x == v) }
    fn at(&self, r: u32) -> i16 { self.0.get(r as usize).copied().unwrap_or(0) }
}
/// How well the first guess has done lately, in eight steps.
#[derive(Clone, Copy, Default)]
struct Trust { run: usize, at: usize }
impl Trust {
    fn level(&self) -> usize { class(self.run as u32).min(7) }
    fn note(&mut self, good: bool) { self.run = if good { self.run + 1 } else { self.run / 8 }; }
}

/// Everything decoded so far.
pub struct Solids {
    points: Vec<V>,
    steps: Vec<V>,
    faces: Vec<T>,
    tris: [Seen; 2],
    spots: [Seen; 2],
    axes: Seen,
    /// By the shape of the triangles around it.
    twins: Seen,
    /// How each point was coded: a bit per axis, then four bits each.
    kinds: Vec<u16>,
    /// The first new point of each triangle, and the start of the edge to each point.
    starts: Vec<u32>,
    bases: Vec<V>,
    places: [Recent; 3],
    lengths: Recent,
    how: [usize; 3],
    hows: Vec<u16>,
    ids: [usize; 3],
    codes: usize,
    hits: usize,
    shape: [usize; 3],
    paint: Vec<u32>,
    trust: [Trust; 2],
    /// The outcome of the last two guesses.
    past: [usize; 2],
    sizes: [[i16; 4]; 3],
    turn: [u8; 8],
}

/// A signed or large number, up to 31 bits.
fn big<I: Io>(io: &mut I, c: usize, v: u32) -> u32 {
    let k = class(v);
    let h = io.sym(c, k.min(15));
    let k = if h == 15 { 15 + io.sym(c + 1, k.wrapping_sub(15) & 15) } else { h };
    if k < 2 { return k as u32; }
    let n = k as u32 - 1;
    let t = n.min(3);
    let mut x = 1 << t | (io.sym(c + 2 + k, (v >> (n - t)) as usize & ((1 << t) - 1)) as u32 & ((1 << t) - 1));
    let mut left = n - t;
    while left > 0 {
        let s = left.min(16);
        left -= s;
        x = x << s | io.raw(s, v >> left & ((1 << s) - 1));
    }
    x
}
fn paint<I: Io>(io: &mut I, seen: &mut Vec<u32>, c: usize, n: usize, v: u32) -> u32 {
    // Rank among recent colors, or four bytes.
    let r = seen.iter().take(15).position(|p| *p == v).unwrap_or(15);
    let r = io.sym(c, r);
    if r < 15 && r < seen.len() {
        let v = seen.remove(r);
        seen.insert(0, v);
        return v;
    }
    let mut out = 0;
    for i in 0..4 {
        out |= (byte(io, PAINT + 17 * (4 * n + i), (v >> (8 * i)) as usize & 255) as u32) << (8 * i);
    }
    seen.retain(|p| *p != out);
    seen.insert(0, out);
    seen.truncate(64);
    out
}

struct Input<'a> { b: &'a [u8], p: usize }
impl Input<'_> {
    /// The next bytes when encoding, and zeros when decoding.
    fn take<const N: usize>(&mut self) -> [u8; N] {
        let v = self.b.get(self.p..self.p + N).map_or([0; N], |s| s.try_into().unwrap());
        self.p += N;
        v
    }
}

impl Solids {
    /// `size` is the number of bytes to expect, for the size of the tables.
    pub fn new(size: usize) -> Self {
        let n = size / 14;
        Solids {
            points: Vec::with_capacity(n), steps: Vec::with_capacity(n), faces: Vec::with_capacity(n),
            tris: [Seen::new(n), Seen::new(n)], spots: [Seen::new(n), Seen::new(n)], axes: Seen::new(3 * n), twins: Seen::new(n), kinds: Vec::with_capacity(n), starts: Vec::with_capacity(n), bases: Vec::with_capacity(n),
            places: [0; 3].map(|_| Recent(Vec::with_capacity(KEEP))), lengths: Recent(Vec::with_capacity(KEEP)), how: [2; 3], hows: Vec::with_capacity(n), ids: [0; 3], codes: 0, hits: 0, shape: [0; 3],
            paint: vec![], trust: Default::default(), past: [0; 2], sizes: [[0; 4]; 3], turn: [0; 8],
        }
    }

    /// One whole file of at most `limit` bytes. The encoder passes it as `src`.
    pub fn walk<I: Pair>(mut self, io: &mut I, src: &[u8], limit: usize) -> Er<Vec<u8>> {
        let mut r = Input { b: src, p: 0 };
        let mut out = Vec::with_capacity(limit);
        let head: [u8; 4] = r.take();
        let version = io.sym(HEAD, head[3] as usize & 15);
        if !I::DEC && (&head[..3] != b"BM0" || !matches!(version, 2 | 3 | 5)) { return Err("Unsupported model"); }
        if !matches!(version, 2 | 3 | 5) { return Err("Unsupported model"); }
        out.extend([b'B', b'M', b'0', b'0' + version as u8]);
        let unit = u16::from_le_bytes(r.take());
        let unit = big(io, BIG, unit as u32);
        out.extend((unit as u16).to_le_bytes());
        let [n, t] = [0, 1].map(|i| big(io, BIG + 34 * (1 + i), u32::from_le_bytes(r.take())) as usize);
        if n == 0 || t == 0 || n > 300_000 || t > 100_000 || out.len() + n * 6 + t * 7 > limit { return Err("Invalid model size"); }
        out.extend((n as u32).to_le_bytes());
        out.extend((t as u32).to_le_bytes());
        let turn: [u8; 8] = r.take();
        if io.sym(HEAD + 1, (turn == self.turn) as usize) & 1 == 0 {
            for i in 0..8 { self.turn[i] = (io.raw(8, turn[i] as u32)) as u8; }
        }
        out.extend(self.turn);

        let (at, tint) = (out.len(), out.len() + 6 * n);
        out.resize(tint + 4 * t, 0);
        // The encoder reads its columns in step with the walk.
        let (steps, colors) = (22, 22 + 6 * n);
        let mut faces = 22 + 6 * n + 4 * t;
        if !I::DEC && src.len() < faces + 3 * t { return Err("Truncated model"); }
        let mut varint = || -> i32 {
            if I::DEC { return 0; }
            let (mut x, mut s) = (0u32, 0);
            while let Some(&b) = src.get(faces) {
                faces += 1;
                x |= (b as u32 & 127) << s;
                s += 7;
                if b < 128 || s > 21 { break; }
            }
            (x >> 1) as i32 ^ -((x & 1) as i32)
        };
        let mut next = 0usize; // points so far
        let mut lead = 0i32;
        let mut prev = [[0i32; 3]; 2];
        let point = |i: usize| -> V {
            if I::DEC { return [0; 3]; }
            [0, 1, 2].map(|k| { let p = steps + 2 * (n * k + i); i16::from_le_bytes([src[p], src[p + 1]]) })
        };

        for i in 0..t {
            let mut want = ([0i32; 3], 0u32);
            if !I::DEC {
                lead += varint();
                want.0 = [lead, lead + varint(), lead + varint()];
                let p = colors + 4 * i;
                want.1 = u32::from_le_bytes([src[p], src[p + 1], src[p + 2], src[p + 3]]);
                if want.0.iter().any(|v| *v < 0 || *v >= n as i32) { return Err("Invalid corner"); }
            }
            // Guess the whole triangle from the two before it, or from one.
            let m = self.faces.len();
            let (mut guess, mut order) = (None, 0);
            if m > 2 {
                let key = |f: &T| mix(mix(f.0[0] as u32, f.0[1] as u32), f.0[2] as u32);
                let (a, b, c) = (key(&self.faces[m - 1]), key(&self.faces[m - 2]), key(&self.faces[m - 3]));
                let (h1, h3) = (mix(a, b), mix(mix(a, b), c));
                let long = self.tris[0].swap(h3, m);
                let short = self.tris[1].swap(h1, m);
                let t = &mut self.trust[0];
                t.at += 1;
                if t.run > 0 && t.at < m { guess = Some(t.at); order = 2; }
                else if long < m { guess = Some(long); order = 2; } else if short < m { guess = Some(short); order = 1; }
                t.at = guess.unwrap_or(m);
            }
            let tint_last = if m > 0 { self.faces[m - 1].1 } else { 0 };
            let (g, gc) = match guess {
                // The color of that place if it changed there, or else the current one.
                Some(j) => (self.faces[j].0, if self.faces[j].1 != self.faces[j - 1].1 { self.faces[j].1 } else { tint_last }),
                None => ([0; 3], tint_last),
            };
            // Each new corner moves the next one on.
            let rel = |idx: i32, next: usize| next as i32 - idx;
            self.starts.push(next as u32);
            let mut hit = 0usize;
            if !I::DEC {
                let mut q = next;
                for k in 0..3 {
                    if rel(want.0[k], q) == g[k] { hit |= 1 << k; }
                    q = q.max(want.0[k] as usize + 1);
                }
                if want.1 == gc { hit |= 8; }
            }
            let c = TRI + ((order * 2 + (gc == tint_last) as usize) * 8 + self.trust[0].level()) * 4 + self.past[0];
            let c2 = TRI2 + (order * 16 + (self.codes & 15)) * 16 + (self.codes >> 4 & 15);
            let hit = io.pair(c, c2, hit);
            self.codes = self.codes << 4 | hit;
            self.trust[0].note(hit == 15);
            self.past[0] = (hit == 15) as usize | (hit & 8) >> 2;

            let color = if hit & 8 != 0 { gc } else {
                paint(io, &mut self.paint, TINT + (order.min(1) * 2 + (gc == tint_last) as usize) * 16 + (hit & 7), 0, want.1)
            };
            if hit & 8 != 0 && self.paint.first() != Some(&color) {
                if let Some(p) = self.paint.iter().position(|p| *p == color) { self.paint.remove(p); }
                self.paint.insert(0, color);
                self.paint.truncate(64);
            }
            out[tint + 4 * i..tint + 4 * i + 4].copy_from_slice(&color.to_le_bytes());

            let mut face = [0i32; 3];
            let mut back = [0i32; 3];
            let mut code = [15usize; 3];
            for k in 0..3 {
                let idx = if hit >> k & 1 != 0 {
                    code[k] = 14;
                    next as i32 - g[k]
                } else {
                    let v = want.0[k];
                    let known = |s: usize| match s {
                        0 => next as i32,
                        1..=3 => prev[0][s - 1],
                        4..=6 => prev[1][s - 4],
                        7 => face[0] + 1,
                        8 => face[k.max(1) - 1] + 1,
                        9 => face[k.max(1) - 1] - 1,
                        10 => prev[0][k] + 1,
                        11 => prev[0][k] + 2,
                        12 => prev[0][k] + 4,
                        _ => -1,
                    };
                    let s = (0..13).find(|&s| known(s) == v).unwrap_or(if v < next as i32 { 14 } else { 15 });
                    let before = if k == 0 { hit >> 1 & 3 | order.min(1) << 2 } else { code[k - 1] };
                    let first = if k == 2 { code[0] } else { self.past[0] };
                    let s = io.pair(CORNER + (k * 16 + before) * 16 + first, CORNER2 + (k * 16 + self.shape[k]) * 16 + hit, s);
                    code[k] = s;
                    self.shape[k] = s;
                    match s {
                        0..=12 => known(s),
                        15 => next as i32 + big(io, BIG + 34 * 3, (v - next as i32) as u32) as i32,
                        _ => {
                            let d = (next as i32 - v) as u32;
                            // Distances of 2^15 and more are rare.
                            let near = d < 1 << 15;
                            if io.sym(HEAD + 2, near as usize) & 1 == 1 { next as i32 - unum(io, BACK + 16 * k, d) as i32 }
                            else { next as i32 - (io.raw(16, d & 65535) | io.raw(4, d >> 16) << 16) as i32 }
                        }
                    }
                };
                if idx < 0 || idx >= n as i32 { return Err("Invalid corner"); }
                face[k] = idx;
                back[k] = next as i32 - idx;
                while next <= idx as usize {
                    // Points that no triangle uses come first.
                    let role = if next == idx as usize { k } else { 3 };
                    let near = [
                        if k > 0 { Some(face[0]) } else { None }, if k > 1 { Some(face[1]) } else { None },
                        Some(prev[0][0]), Some(prev[0][1]), Some(prev[0][2]),
                    ].map(|v| v.filter(|v| (*v as usize) < next).map(|v| self.points[v as usize]));
                    // Across the edge shared with the last triangle.
                    let across = if role == 2 && i > 0 {
                        let o = (0..3).find(|&o| prev[0][o] != face[0] && prev[0][o] != face[1]);
                        let s = (0..3).filter(|&o| prev[0][o] == face[0] || prev[0][o] == face[1]).count();
                        match (o, s, near[0], near[1]) {
                            (Some(o), 2, Some(a), Some(b)) => near[2 + o].map(|o| sub([a[0].wrapping_add(b[0]), a[1].wrapping_add(b[1]), a[2].wrapping_add(b[2])], o)),
                            _ => None,
                        }
                    } else { None };
                    let mut topo = role as u32;
                    for j in 0..3 {
                        if let Some(f) = self.faces.len().checked_sub(j + 1) { topo = mix(mix(mix(topo, self.faces[f].0[0] as u32), self.faces[f].0[1] as u32), self.faces[f].0[2] as u32); }
                    }
                    for j in 0..k { topo = mix(topo, back[j] as u32); }
                    // The same new point of the triangle that this one was guessed from.
                    let twin = guess.map(|j| self.starts[j] as usize + next - *self.starts.last().unwrap() as usize)
                        .filter(|t| *t < self.points.len() && role < 3 && hit & 7 & ((2 << k) - 1) == (2 << k) - 1);
                    let d = self.spot(io, role, topo, twin, point(next), &near, across);
                    for (k, d) in d.iter().enumerate() {
                        let p = at + 2 * (n * k + next);
                        out[p..p + 2].copy_from_slice(&d.to_le_bytes());
                    }
                    next += 1;
                }
            }
            self.faces.push((back, color));
            prev = [face, prev[0]];
        }
        while next < n {
            let near = prev[0].map(|v| Some(self.points[v as usize]));
            let d = self.spot(io, 3, 3, None, point(next), &[None, None, near[0], near[1], near[2]], None);
            for (k, d) in d.iter().enumerate() {
                let p = at + 2 * (n * k + next);
                out[p..p + 2].copy_from_slice(&d.to_le_bytes());
            }
            next += 1;
        }
        // Corners as the varints of the file.
        let (mut q, mut last) = (0i32, 0i32);
        for (back, _) in &self.faces {
            let mut f = [0; 3];
            for k in 0..3 { f[k] = q - back[k]; q = q.max(f[k] + 1); }
            for v in [f[0] - last, f[1] - f[0], f[2] - f[0]] {
                let mut x = (v << 1 ^ v >> 31) as u32;
                while x > 127 { out.push(x as u8 | 128); x >>= 7; }
                out.push(x as u8);
            }
            last = f[0];
        }
        r.p = faces;
        self.extras(io, version, &mut r, &mut out, limit)?;
        if !I::DEC && (r.p != src.len() || out != src) { return Err("Not a canonical model"); }
        Ok(out)
    }

    /// The step from the previous point to this one. `topo` tells the shape of
    /// the last triangles, and `near` holds the corners around the new point.
    fn spot<I: Pair>(&mut self, io: &mut I, role: usize, topo: u32, twin: Option<usize>, want: V, near: &[Option<V>; 5], across: Option<V>) -> V {
        let m = self.steps.len();
        let last = if m == 0 { [0; 3] } else { self.points[m - 1] };
        let like = self.twins.swap(topo, m);
        let twin = twin.or(if like < m { Some(like) } else { None });
        let (mut guess, mut order) = ([0i16; 3], 0);
        if m > 3 {
            let h1 = blend(blend(role as u32, self.steps[m - 1]), self.steps[m - 2]);
            let h3 = blend(blend(h1, self.steps[m - 3]), self.steps[m - 4]);
            let long = self.spots[0].swap(h3, m);
            let short = self.spots[1].swap(h1, m);
            let t = &mut self.trust[1];
            t.at += 1;
            if t.run > 0 && t.at < m { order = 2; }
            else if long < m { t.at = long; order = 2; } else if short < m { t.at = short; order = 1; } else { t.at = m; }
            if order > 0 { guess = self.steps[t.at]; }
        }
        if order == 0 && let Some(a) = across { guess = sub(a, last); }
        let agree = across.map_or(2, |a| (sub(a, last) == guess) as usize);
        let hit = (0..3).filter(|&k| want[k] == guess[k]).map(|k| 1 << k).sum::<usize>();
        let before = twin.map_or(8, |t| self.kinds[t] as usize >> 12);
        let c = SPOT + ((order * 9 + before) * 8 + self.trust[1].level()) * 3 + agree;
        let c2 = SPOT2 + (role * 8 + (self.codes & 7)) * 64 + (self.hits & 63);
        let hit = io.pair(c, c2, hit) & 7;
        self.hits = self.hits << 3 | hit;
        self.trust[1].note(hit == 7);
        let mut hows = 0u16;
        let mut d = guess;
        let mut kinds = hit << 12;
        let mut kind = 0usize;
        let base = near[0].unwrap_or(last);
        for k in 0..3 {
            // What this axis did the last time its own few steps came before.
            let own = if m > 3 {
                let mut h = k as u32 + 77;
                for j in 1..4 { h = mix(h, self.steps[m - j][k] as u16 as u32); }
                if k > 0 { h = mix(h, d[k - 1] as u16 as u32); }
                let j = self.axes.swap(h, m);
                if j < m { Some(last[k].wrapping_add(self.steps[j][k])) } else { None }
            } else { None };
            if hit >> k & 1 == 0 {
                let not = last[k].wrapping_add(guess[k]);
                let to = last[k].wrapping_add(want[k]);
                let back = |j: usize| if m >= j { Some(self.points[m - j][k]) } else { None };
                let size = self.sizes[k];
                let known = |s: usize| match s {
                    0 => own,
                    1 => Some(last[k]),
                    2..=6 => near[s - 2].map(|v| v[k]),
                    7 => across.map(|v| v[k]),
                    8 => twin.map(|t| self.points[t][k]),
                    9..=11 => back(s - 7),
                    12 => Some(base[k].wrapping_sub(size[0])),
                    13 => Some(base[k].wrapping_add(size[0])),
                    _ => twin.map(|t| self.points[t][k].wrapping_add(self.bases[t][k]).wrapping_sub(base[k])),
                };
                let s = if I::DEC { 0 } else { (0..15).find(|&s| to != not && known(s) == Some(to)).unwrap_or(15) };
                let was = twin.map_or(16, |t| self.kinds[t] as usize >> (4 * k) & 15);
                let s = io.pair(AXIS + ((k * 17 + was) * 16 + kind) * 2 + (own.is_some()) as usize, AXIS2 + ((k * 4 + role) * 16 + self.ids[k]) * 16 + hit * 2 + (twin.is_some()) as usize, s);
                self.ids[k] = s;
                kind = s;
                kinds |= s << (4 * k);
                let v = if s < 15 { known(s).unwrap_or(0) } else { {
                    let edge = twin.map(|t| [
                        self.points[t][k].wrapping_sub(self.bases[t][k]).wrapping_add(base[k]),
                        self.points[t][k].wrapping_add(self.bases[t][k]).wrapping_sub(base[k])]);
                    // Rounding moves many repeated edges by one unit.
                    let by = |v: Option<i16>, d: i16| v.map(|v| v.wrapping_add(d));
                    let [e0, e1] = [edge.map(|e| e[0]), edge.map(|e| e[1])];
                    let close = [by(Some(not), 1), by(Some(not), -1), e0, by(e0, 1), by(e0, -1), by(e1, 1), by(e1, -1), by(own, 1), by(own, -1),
                        by(across.map(|v| v[k]), 1), by(across.map(|v| v[k]), -1)];
                    self.fresh(io, k, role, to, base[k], twin, &mut hows, &close)
                } };
                d[k] = v.wrapping_sub(last[k]);
            } else {
                kind = 0;
                kinds |= twin.map_or(0, |t| self.kinds[t] as usize) & 15 << (4 * k);
            }
            // Repeats need no place among the recent values.
            if hit >> k & 1 != 0 { continue; }
            let to = last[k].wrapping_add(d[k]);
            let e = to.wrapping_sub(base[k]);
            if e != 0 {
                let z = &mut self.sizes[k];
                let p = z.iter().position(|v| *v == e || *v == e.wrapping_neg()).unwrap_or(3);
                z.copy_within(0..p, 1);
                z[0] = e;
                self.lengths.touch(e.wrapping_abs());
            }
            self.places[k].touch(to);
        }
        self.kinds.push(kinds as u16);
        self.bases.push(base);
        self.hows.push(hows);
        self.steps.push(d);
        self.points.push([last[0].wrapping_add(d[0]), last[1].wrapping_add(d[1]), last[2].wrapping_add(d[2])]);
        d
    }
    /// A coordinate or a length from anywhere before, or else a number.
    fn fresh<I: Pair>(&mut self, io: &mut I, k: usize, role: usize, v: i16, base: i16, twin: Option<usize>, hows: &mut u16, close: &[Option<i16>; 11]) -> i16 {
        let e = v.wrapping_sub(base);
        let (mut how, mut rank) = (if e == i16::MIN { 3 } else { 2 }, 0);
        if !I::DEC {
            if let Some(i) = close.iter().position(|c| *c == Some(v)) { how = 5 + i; } else {
                let a = self.places[k].find(v);
                let b = self.lengths.find(e.wrapping_abs());
                if let Some(r) = a { (how, rank) = (0, r); }
                if let Some(r) = b && a.is_none_or(|a| r + 2 < a) { (how, rank) = (1, r); }
                if how == 2 && let Some(r) = self.lengths.0.iter().position(|x| x.wrapping_sub(e.wrapping_abs()).unsigned_abs() == 1) { (how, rank) = (4, r); }
            }
        }
        let was = twin.map_or(16, |t| self.hows[t] as usize >> (4 * k) & 15);
        let how = io.pair(NEW + ((k * 2 + (role > 0) as usize) * 16 + self.how[k]), NEW2 + (k * 17 + was) * 8 + self.trust[1].level(), how);
        *hows |= (how as u16) << (4 * k);
        self.how[k] = how;
        match how {
            0 => { let r = unum(io, RANK + 16 * k, rank as u32); self.places[k].at(r) }
            1 | 4 => {
                let r = unum(io, RANK + 16 * (3 + k + 3 * (how / 4)), rank as u32);
                let mut a = self.lengths.at(r);
                let s = io.sym(SIGN + k, (e < 0) as usize | ((e.wrapping_abs().wrapping_sub(a) == 1) as usize) << 1);
                if how == 4 { a = a.wrapping_add(if s & 2 != 0 { 1 } else { -1 }); }
                if s & 1 == 1 { base.wrapping_sub(a) } else { base.wrapping_add(a) }
            }
            2 => {
                let c = DELTA + (k * 5 + (class(self.sizes[k][0].unsigned_abs() as u32) / 3).min(4)) * 16;
                base.wrapping_add(num(io, c, e as i32) as i16)
            }
            3 => base.wrapping_add(i16::MIN),
            _ => close[how - 5].unwrap_or(0),
        }
    }

    /// Lights, trees and wires.
    fn extras<I: Io>(&self, io: &mut I, version: usize, r: &mut Input, out: &mut Vec<u8>, limit: usize) -> Er<()> {
        let mut tints = vec![];
        // Bytes per field. A negative one is a color.
        const LIGHT: &[i8] = &[2, 2, 2, 2, -4];
        const TREE: &[i8] = &[2, 2, 2, 2, 1, 1, 1];
        for (part, fields) in [(0, LIGHT), (1, TREE)] {
            if part == 1 && version == 2 { break; }
            let n = big(io, BIG + 34 * 2, u16::from_le_bytes(r.take()) as u32) as usize;
            if n > 8192 || out.len() + n * (12 - part) > limit { return Err("Too many objects"); }
            out.extend((n as u16).to_le_bytes());
            let mut prior = [[0i16; 2]; 8];
            for _ in 0..n {
                for (f, size) in fields.iter().enumerate() {
                    if *size < 0 {
                        let v = u32::from_le_bytes(r.take());
                        out.extend(paint(io, &mut tints, HEAD + 16, 1, v).to_le_bytes());
                        continue;
                    }
                    let v = if *size == 1 { r.take::<1>()[0] as i16 } else { i16::from_le_bytes(r.take()) };
                    let v = field(io, part * 8 + f, v, &mut prior[f]);
                    if *size == 1 { out.push(v as u8) } else { out.extend(v.to_le_bytes()) }
                }
            }
        }
        if version < 5 { return Ok(()); }
        let n = big(io, BIG + 34 * 2, u16::from_le_bytes(r.take()) as u32) as usize;
        if n > 16384 || out.len() + n * 18 > limit { return Err("Too many wires"); }
        out.extend((n as u16).to_le_bytes());
        let (at, from) = (out.len(), r.p);
        out.resize(at + 12 * n, 0);
        r.p += 12 * n;
        let mut prior = [[0i16; 2]; 8];
        for i in 0..n {
            for k in 0..6 {
                let p = 2 * (n * k + i);
                let v = r.b.get(from + p..from + p + 2).map_or(0, |b| i16::from_le_bytes([b[0], b[1]]));
                // These are differences between rows already.
                let v = field(io, 16 + k, v, &mut prior[k]);
                out[at + p..at + p + 2].copy_from_slice(&v.to_le_bytes());
            }
        }
        for _ in 0..n {
            let v = i16::from_le_bytes(r.take());
            let v = field(io, 22, v, &mut prior[7]);
            out.extend(v.to_le_bytes());
            let v = u32::from_le_bytes(r.take());
            out.extend(paint(io, &mut tints, HEAD + 17, 1, v).to_le_bytes());
        }
        Ok(())
    }
}
/// A value as the last one, the one before, the same step again, or a difference.
fn field<I: Io>(io: &mut I, f: usize, v: i16, seen: &mut [i16; 2]) -> i16 {
    let [last, older] = seen;
    let list = [*last, last.wrapping_add(last.wrapping_sub(*older)), *older, last.wrapping_neg(), 0];
    let d = v.wrapping_sub(*last);
    let s = list.iter().position(|x| *x == v).unwrap_or(if d == i16::MIN { 6 } else { 5 });
    let s = io.sym(FIELD + f * 4 + (*last == *older) as usize, s);
    let v = match s {
        0..=4 => list[s],
        5 => last.wrapping_add(num(io, FIELDN + 16 * f, d as i32) as i16),
        _ => last.wrapping_add(i16::MIN),
    };
    *older = *last;
    *last = v;
    v
}
