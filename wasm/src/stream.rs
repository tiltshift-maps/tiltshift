//! The model behind BK03/BP03: how likely each part of a BK01/BP01 command
//! stream is, given the geometry so far. One walker serves both directions.
//! The encoder holds the finished bytes and reads ahead. The decoder fills
//! them in. Any change here needs a new prior and a new magic word.
//!
//! Doubles only see add, multiply, divide, floor and square root, which IEEE
//! rounds alike everywhere.
use crate::math::{floor, sqrt};
use crate::rans::*;
use alloc::{vec, vec::Vec};
use core::{mem, ptr};

macro_rules! contexts {
    ($($n:ident = $k:expr;)*) => { contexts!(@ 0usize; $($n = $k;)*); #[cfg(feature = "enc")] pub const GROUPS: &[(&str, usize, usize)] = &[$((stringify!($n), $n, $k)),*]; };
    (@ $at:expr; $n:ident = $k:expr; $($r:tt)*) => { pub const $n: usize = $at; contexts!(@ $n + $k; $($r)*); };
    (@ $at:expr;) => { pub const CONTEXTS: usize = $at; };
}
// A signed number takes 16 contexts: its magnitude class, then sign and leading bits by class.
contexts! {
    HEAD = 64;
    OP = 256;
    TYPE = 10*32*3;
    RINGS = 16*4;
    COUNT = 16*16*8;
    MODE = KINDS*4*17*4*4;
    DIST = 16*KINDS*2;
    LEN = KINDS*3*2*4*2*LV;
    LENM = 11*3*LV;
    RESID = 16*8*3*2*KINDS*4;
    TURN = 4*KINDS;
    RAWX = KINDS*3*16*16*LV;
    RAWM = KINDS*2*16*LV*3;
    SIDE = 5*KINDS;
    BORD = 16*KINDS*2;
    START = KINDS*4*2;
    STARTN = 16*KINDS*2*LV*7;
    PACE = KINDS*112;
    ZSYM = 3*16*3;
    ZNUM = 16*3*2;
    STYLE = 8*16;
    LEVEL = 16*3;
    HEIGHT = 17*17*8;
    HEIGHTM = 256;
    FACES = 16*4;
    FACEH = 16*4;
    FACEN = 16*4;
    CENTRE = 16*2*2*4;
    SEED = 6;
    ROAD = 2*16*2;
    WIDTH = 2*16*17;
    LANES = 2*16*17;
    FLAGS = 2*16*17;
    WAY = 4+16;
    POINT = 32*17;
    TREEH = 3*17*3;
    TREEF = 3*4*17*3;
    TREEP = 2+32+16+16*5;
    OBJ = 8*17*4;
    OBJP = 16*2*2;
    LABEL = 16*4;
    LABP = 48*2*4;
    LABT = 16*4;
    LABA = 16;
    LABB = 34*4;
    LABR = 16*8;
    LABN = 34;
    TEXT = 128*17;
    CANOPY = 16*16;
    CANOPYH = 17;
    FIX = 16*12;
    BYTES = 17*8;
}
const LV: usize = 4;
pub const KINDS: usize = 5; // building outline, further roof faces, surface, road, bridge

pub type Er<T> = Result<T, &'static str>;
const NONE: u32 = u32::MAX;

#[inline(always)]
fn class(v: u32) -> usize { (32 - v.leading_zeros()) as usize }

/// Unsigned below 2^15: class, then up to four leading bits below the top one, then raw.
#[inline(never)]
pub fn unum<I: Io>(io: &mut I, c: usize, v: u32) -> u32 {
    let k = io.sym(c, class(v));
    if k < 2 { return k as u32; }
    let n = k as u32 - 1;
    let t = n.min(4);
    let hi = io.sym(c + k, ((v >> (n - t)) & ((1 << t) - 1)) as usize & 15) as u32 & ((1 << t) - 1);
    (1 << t | hi) << (n - t) | io.raw(n - t, v & ((1 << (n - t)) - 1))
}
/// Signed, magnitude below 2^15. The second symbol holds the sign and three leading bits.
#[inline(never)]
pub fn num<I: Io>(io: &mut I, c: usize, v: i32) -> i32 {
    let a = v.unsigned_abs();
    let k = io.sym(c, class(a));
    if k == 0 { return 0; }
    body(io, c + k, k, v)
}
/// Two related numbers: the second one's class depends on the first one's.
#[inline(never)]
fn step<I: Io>(io: &mut I, c: usize, v: P) -> P {
    let kx = io.sym(c, class(v.0.unsigned_abs()));
    let x = if kx > 0 { body(io, c + kx, kx, v.0) } else { 0 };
    let b = (kx.max(2) / 2 - 1).min(4);
    let ky = io.sym(c + 32 + b * 16, class(v.1.unsigned_abs()));
    (x, if ky > 0 { body(io, c + 16 + ky, ky, v.1) } else { 0 })
}
#[inline(never)]
fn body<I: Io>(io: &mut I, c: usize, k: usize, v: i32) -> i32 {
    let a = v.unsigned_abs();
    let n = k as u32 - 1;
    let t = n.min(3);
    let s = io.sym(c, ((v < 0) as usize) << 3 | ((a >> (n - t)) & ((1 << t) - 1)) as usize);
    let m = (1 << t | (s as u32 & ((1 << t) - 1))) << (n - t) | io.raw(n - t, a & ((1 << (n - t)) - 1));
    if s & 8 != 0 { -(m as i32) } else { m as i32 }
}
#[inline(never)]
fn cgap<I: Io>(io: &mut I, c: usize, v: u32) -> u32 {
    let k = io.sym(c, class(v));
    if k == 15 { return io.raw(16, 0) | io.raw(4, 0) << 16; }
    if k < 2 { return k as u32; }
    let n = k as u32 - 1;
    let t = n.min(4);
    let hi = io.sym(c + k, ((v >> (n - t)) & ((1 << t) - 1)) as usize) as u32 & ((1 << t) - 1);
    (1 << t | hi) << (n - t) | io.raw(n - t, v & ((1 << (n - t)) - 1))
}
#[inline(never)]
pub fn byte<I: Io>(io: &mut I, c: usize, v: usize) -> usize {
    let h = io.sym(c, v >> 4);
    h << 4 | io.sym(c + 1 + h, v & 15)
}
#[inline(never)]
fn wide<I: Io>(io: &mut I, c: usize, v: i32) -> i32 {
    // Numbers which can exceed 15 bits: escape class 0 of a second context.
    let small = v.unsigned_abs() < 32768;
    if io.sym(c, small as usize) & 1 == 1 { num(io, c + 1, v) } else {
        let l = io.raw(16, v as u32 & 65535);
        (io.raw(16, v as u32 >> 16) << 16 | l) as i32
    }
}

pub type P = (i32, i32);
#[inline(always)]
fn sub(a: P, b: P) -> P { (a.0 - b.0, a.1 - b.1) }
#[inline(always)]
fn add(a: P, b: P) -> P { (a.0 + b.0, a.1 + b.1) }
#[inline(always)]
fn cross(a: P, b: P) -> f64 { a.0 as f64 * b.1 as f64 - a.1 as f64 * b.0 as f64 }
#[inline(always)]
fn size(a: P) -> i32 { a.0.abs().max(a.1.abs()) }
#[inline(always)]
fn turn(a: P, t: usize) -> P {
    match t & 3 { 0 => a, 1 => (-a.1, a.0), 2 => (-a.0, -a.1), _ => (a.1, -a.0) }
}
/// Which quarter turn of r points most nearly along e.
#[inline(always)]
fn quadrant(e: P, r: P) -> usize {
    let d = e.0 as i64 * r.0 as i64 + e.1 as i64 * r.1 as i64;
    let c = r.0 as i64 * e.1 as i64 - r.1 as i64 * e.0 as i64;
    if d.abs() >= c.abs() { if d >= 0 { 0 } else { 2 } } else if c > 0 { 1 } else { 3 }
}
#[inline(always)]
fn nearest(a: f64, b: f64) -> f64 { floor((2. * a + b) / (2. * b)) }
/// The minor coordinate at major length m along d, rounded.
#[inline(always)]
fn slope(m: i32, minor: i32, major: i32) -> i32 {
    // Everything fits in 32 bits: m < 4096 and |minor| < 2^17.
    let v = (m * minor.abs().min(1 << 18) + (major >> 1)) / major;
    if minor < 0 { -v } else { v }
}

/// Exact on every engine: IEEE square roots are correctly rounded.
#[inline(always)]
fn length(d: P) -> i64 { sqrt(((d.0 as i64 * d.0 as i64 + d.1 as i64 * d.1 as i64) << 8) as f64) as i64 }
/// atan2 in 256ths of a turn.
fn bearing(d: P) -> i32 {
    const TAN: [i64; 32] = [804, 2414, 4026, 5644, 7268, 8901, 10545, 12202, 13874, 15564, 17273, 19005, 20762, 22546, 24360, 26208, 28093, 30018, 31986, 34002, 36071, 38196, 40382, 42636, 44963, 47369, 49863, 52451, 55144, 57950, 60880, 63947];
    let (x, y) = (d.0.abs() as i64, d.1.abs() as i64);
    let (a, b) = if x >= y { (x, y) } else { (y, x) };
    let k = TAN.iter().position(|&t| b * 65536 < a * t).unwrap_or(32) as i32;
    let k = if x >= y { k } else { 64 - k };
    let k = if d.0 < 0 { 128 - k } else { k };
    (if d.1 < 0 { -k } else { k }) & 255
}

/// Every vertex so far, linked along its outline and to the last visit to the same spot.
#[derive(Clone, Copy)]
struct Node { at: P, next: u32, prev: u32, older: u32, uid: u32, z: i32 }

#[derive(Clone, Copy, Default)]
struct Ring {
    kind: usize,
    i: usize,
    n: usize,
    first: P,
    cur: P,
    e1: P,
    e2: P,
    r0: P,
    r2: P,
    cand: [P; 3],
    from: [u32; 3],
    cands: usize,
    mode: usize,
    noise: usize,
    sh: u32,
    lv: usize,
    border: i32,
    uniq: usize,
    old: [i32; 4], // edge lengths of the previous outline
}

pub struct Tile {
    pub b: Vec<u8>,
    p: usize,
    h: Vec<Node>,
    last: Vec<u32>, // by unique id
    /// Encoder only. Position to unique id.
    #[cfg(feature = "enc")]
    map: std::collections::HashMap<P, u32>,
    line: Vec<P>,
    names: Vec<(u32, u32)>,
    level: usize,
    sh: u32,
    all: u32,
    road_dir: P,
    build_dir: P,
    start: [P; KINDS],
    old: [[i32; 4]; KINDS],
    pace: [P; KINDS],
    corners: [usize; KINDS],
    pub grid: Option<crate::lattice::Grid>,
}

/// Everything after the mode symbol, for the modes which spell out a position.
#[inline(never)]
fn params<I: Io>(io: &mut I, r: &Ring, mode: usize, to: P, noise: &mut usize) -> P {
    let sh = r.sh;
    let d = sub(to, r.cur);
    let d = (d.0 >> sh, d.1 >> sh);
    let e = match mode {
        4..=11 | 14 => {
            let which = match mode { 4..=7 => 0, 8..=11 => 1, _ => 2 };
            let base = [r.r0, r.e1, r.r2][which];
            let head = if r.i > 1 && which != 1 { quadrant(r.e1, base) } else { 0 };
            let q = if mode == 14 {
                let q = if I::DEC { 0 } else { (quadrant(d, base) + 4 - head) & 3 };
                io.sym(TURN + r.kind * 4 + (r.i.min(2) - 1) * 2, q) & 3
            } else { mode & 3 };
            let v = turn(base, q + head);
            let flip = v.0.abs() < v.1.abs();
            let (major, minor) = if flip { (v.1, v.0) } else { v };
            let (tm, tn) = if flip { (d.1, d.0) } else { d };
            let neg = major < 0;
            let m = if neg { -tm } else { tm };
            let closing = r.i + 1 == r.n && r.n > 2 && r.kind < 3;
            // The side opposite, or the foot of the first corner on this side.
            let guess = if closing {
                let c = sub(r.first, r.cur);
                let c = (c.0 >> sh, c.1 >> sh);
                let l2 = v.0 as f64 * v.0 as f64 + v.1 as f64 * v.1 as f64;
                let dot = c.0 as f64 * v.0 as f64 + c.1 as f64 * v.1 as f64;
                if dot <= 0. || l2 == 0. { 0 } else { nearest(dot * major.abs() as f64, l2).min(4095.) as i32 }
            } else if r.i > 2 { size(r.e2) } else { r.old[r.i] };
            let have = if guess <= 2 { 0 } else if r.i > 2 || closing { 1 } else { 2 };
            let c = LEN + r.lv * KINDS * 48 + (((r.kind * 3 + have) * 2 + closing as usize) * 4 + q) * 2 + (which != 0) as usize;
            let s = if have > 0 && (m - guess).abs() <= 2 { (m - guess + 2) as usize } else { 4 + class(m.max(1) as u32).min(11) };
            let s = io.sym(c, s);
            let m = if s < 5 { guess + s as i32 - 2 } else {
                let n = s as u32 - 5;
                let t = n.min(4);
                let g = if r.kind < 2 { 0 } else { r.kind - 2 }.min(2);
                let hi = io.sym(LENM + (r.lv * 3 + g) * 11 + n as usize, ((m >> (n - t)) & ((1 << t) - 1)) as usize) as i32 & ((1 << t) - 1);
                (1 << t | hi) << (n - t) | io.raw(n - t, (m & ((1 << (n - t)) - 1)) as u32) as i32
            };
            let a = major.abs().max(1);
            let guess = slope(m, minor, a);
            // Precision follows the ratio of the two lengths.
            let k = (class(m.unsigned_abs()) + 3).saturating_sub(class(a as u32)).min(7);
            let e = num(io, RESID + ((((r.noise.min(3) * KINDS + r.kind) * 8 + k) * 3 + which) * 2 + closing as usize) * 16, tn - guess);
            *noise = class(e.unsigned_abs());
            let n = guess + e;
            let m = if neg { -m } else { m };
            if flip { (n, m) } else { (m, n) }
        }
        13 => {
            let on = side(r.cur, r.border);
            let s = io.sym(SIDE + r.kind * 5 + on, if I::DEC { 0 } else { side(to, r.border) - 1 }) & 3;
            let along = if s < 2 { r.cur.1 } else { r.cur.0 };
            let t = along + (num(io, BORD + (r.kind * 2 + (on > 0) as usize) * 16, (if s < 2 { to.1 } else { to.0 } - along) >> sh) << sh);
            let b = if s & 1 == 0 { -r.border } else { r.border };
            return if s < 2 { (b, t) } else { (t, b) };
        }
        _ => {
            let c = (r.lv * KINDS + r.kind) * 3;
            let w = RAWM + (r.lv * KINDS + r.kind) * 96;
            let was = |v: i32| (v.signum() + 1) as usize * 32;
            let pk = if r.i > 1 { class(size(r.e1) as u32).min(15) } else { 0 };
            let kx = io.sym(RAWX + c * 256 + pk, class(d.0.unsigned_abs()));
            let ky = io.sym(RAWX + ((c + 1) * 16 + kx) * 16 + pk, class(d.1.unsigned_abs()));
            let x = if kx > 0 { body(io, w + was(r.e1.0) + kx, kx, d.0) } else { 0 };
            let y = if ky > 0 { body(io, w + was(r.e1.1) + 16 + ky, ky, d.1) } else { 0 };
            (x, y)
        }
    };
    (r.cur.0 + (e.0 << sh), r.cur.1 + (e.1 << sh))
}
#[inline(always)]
fn side(p: P, b: i32) -> usize {
    if p.0 == -b { 1 } else if p.0 == b { 2 } else if p.1 == -b { 3 } else if p.1 == b { 4 } else { 0 }
}

impl Tile {
    pub fn new(size: usize, raw: Option<&[u8]>) -> Tile {
        Tile {
            b: raw.map(|r| r.to_vec()).unwrap_or_else(|| vec![0; size]), p: 0, h: Vec::with_capacity(size / 5), last: Vec::with_capacity(size / 5),
            #[cfg(feature = "enc")]
            map: Default::default(),
            line: vec![], names: vec![], level: 0, sh: 0, all: 0, road_dir: (0, 0), build_dir: (0, 0),
            start: [(0, 0); KINDS], grid: None, corners: [0; KINDS], pace: [(0, 0); KINDS], old: [[0; 4]; KINDS],
        }
    }
    #[inline(always)]
    fn g8(&self, p: usize) -> usize { self.b[p] as usize }
    #[inline(always)]
    fn g16(&self, p: usize) -> i32 { i16::from_le_bytes([self.b[p], self.b[p + 1]]) as i32 }
    #[inline(always)]
    fn put8<I: Io>(&mut self, v: usize) -> Er<()> {
        if self.p >= self.b.len() { return Err("Tile overflow"); }
        if I::DEC { self.b[self.p] = v as u8; } else { debug_assert_eq!(self.b[self.p], v as u8); }
        self.p += 1;
        Ok(())
    }
    #[inline(always)]
    fn put16<I: Io>(&mut self, v: i32) -> Er<()> {
        let p = self.p;
        if p + 2 > self.b.len() { return Err("Tile overflow"); }
        if I::DEC { self.b[p..p + 2].copy_from_slice(&(v as i16).to_le_bytes()); }
        else { debug_assert_eq!(self.g16(p), v as i16 as i32, "at {p}"); }
        self.p += 2;
        Ok(())
    }
    /// The source value, which only the encoder can know.
    #[inline(always)]
    fn s8<I: Io>(&self, o: usize) -> usize { if I::DEC { 0 } else { self.g8(self.p + o) } }
    #[inline(always)]
    fn s16<I: Io>(&self, o: usize) -> i32 { if I::DEC { 0 } else { self.g16(self.p + o) } }
    #[inline(always)]
    fn u16<I: Io>(&self, o: usize) -> u32 { self.s16::<I>(o) as u32 & 65535 }

    fn candidates(&self, r: &mut Ring, at: u32) {
        r.cands = 0;
        let mut p = self.h[at as usize].older;
        let back = r.mode == 1; // keep walking the way the last match went
        let mut hops = 0;
        while p != NONE && hops < 2 && r.cands < 3 {
            let (a, b) = (self.h[p as usize].next, self.h[p as usize].prev);
            for q in if back { [b, a] } else { [a, b] } {
                if q == NONE || r.cands == 3 { continue; }
                let v = self.h[q as usize].at;
                if v == r.cur || (r.i > 1 && v == sub(r.cur, (r.e1.0 << r.sh, r.e1.1 << r.sh))) || (r.kind < 3 && v == r.first) { continue; }
                if r.cand[..r.cands].contains(&v) { continue; }
                r.cand[r.cands] = v;
                r.from[r.cands] = q;
                r.cands += 1;
            }
            p = self.h[p as usize].older;
            hops += 1;
        }
    }
    /// Append a vertex to the history. A copy keeps its identity.
    fn push<I: Io>(&mut self, at: P, copy: u32, linked: bool) -> u32 {
        let i = self.h.len() as u32;
        if linked { self.h[i as usize - 1].next = i; }
        let (uid, older) = if copy == NONE {
            let u = self.last.len() as u32;
            self.last.push(i);
            #[cfg(feature = "enc")]
            if !I::DEC { self.map.insert(at, u); }
            (u, NONE)
        } else {
            let u = self.h[copy as usize].uid;
            (u, mem::replace(&mut self.last[u as usize], i))
        };
        self.h.push(Node { at, next: NONE, prev: if linked { i - 1 } else { NONE }, older, uid, z: 0 });
        i
    }
    #[cfg(feature = "enc")]
    fn find(&self, to: P) -> Option<u32> { self.map.get(&to).copied() }
    #[cfg(not(feature = "enc"))]
    fn find(&self, _: P) -> Option<u32> { None }

    /// Copy a vertex by its distance among distinct ones.
    #[inline(never)]
    fn far<I: Io>(&self, io: &mut I, kind: usize, i: usize, to: P) -> Er<u32> {
        let n = self.last.len() as u32;
        let d = if I::DEC { 0 } else { n - 1 - self.find(to).unwrap() };
        let v = if n < 32768 { unum(io, DIST + (kind * 2 + (i > 0) as usize) * 16, d) } else {
            io.raw(16, d & 65535) | io.raw(16, d >> 16) << 16
        };
        if v >= n { return Err("Invalid vertex reference"); }
        Ok(self.last[(n - 1 - v) as usize])
    }

    #[cfg(feature = "enc")]
    fn choose<I: Io>(&self, io: &I, c: usize, r: &Ring, to: P) -> usize {
        use crate::rans::enc::Price;
        for i in 0..r.cands { if r.cand[i] == to { return i; } }
        let m = io.models();
        let mut best = (f32::MAX, 12);
        let mut offer = |mode: usize, t: f32| { let t = t + Price::one(m, c, mode); if t < best.0 { best = (t, mode); } };
        if let Some(u) = self.find(to) {
            if self.last.len() < 32768 {
                let mut p = Price { m, t: 0. };
                unum(&mut p, DIST + (r.kind * 2 + 1) * 16, self.last.len() as u32 - 1 - u);
                // A match usually pays for itself again on the next vertex.
                offer(3, p.t - 2.);
            }
        }
        let d = sub(to, r.cur);
        let d = (d.0 >> r.sh, d.1 >> r.sh);
        let price = |mode: usize| { let mut p = Price { m, t: 0. }; params(&mut p, r, mode, to, &mut 0); p.t };
        if class(d.0.unsigned_abs()) < 16 && class(d.1.unsigned_abs()) < 16 { offer(12, price(12)); }
        if side(to, r.border) > 0 { offer(13, price(13)); }
        for (which, base) in [r.r0, r.e1, r.r2].into_iter().enumerate() {
            if size(base) == 0 || size(d) == 0 { continue; }
            if which == 1 && r.i < 2 { continue; }
            let head = if r.i > 1 && which != 1 { quadrant(r.e1, base) } else { 0 };
            let q = quadrant(d, base);
            let v = turn(base, q);
            let long = if v.0.abs() < v.1.abs() { if v.1 < 0 { -d.1 } else { d.1 } } else if v.0 < 0 { -d.0 } else { d.0 };
            if !(1..2048).contains(&long) { continue; }
            let q = (q + 4 - head) & 3;
            let mode = [4 + q, 8 + q, 14][which];
            offer(mode, price(mode));
        }
        best.1
    }

    fn vertex<I: Io>(&mut self, io: &mut I, r: &mut Ring, last: u32) -> Er<u32> {
        let to = (self.s16::<I>(0), self.s16::<I>(2));
        let pos = if r.i == 1 { 0 } else if r.i == 2 { 1 } else if r.i + 1 == r.n { 3 } else { 2 };
        self.candidates(r, last);
        let shape = if r.n == 4 { 0 } else if r.n % 2 == 0 { 1 } else if r.n < 8 { 2 } else { 3 };
        let c = MODE + (((r.kind * 4 + r.cands) * 17 + r.mode) * 4 + pos) * 4 + shape;
        #[cfg(feature = "enc")]
        let mode = if I::DEC { 0 } else { self.choose(io, c, r, to) };
        #[cfg(not(feature = "enc"))]
        let mode = 0;
        let mode = io.sym(c, mode);
        let mut noise = r.noise;
        let (at, copy) = if mode < 3 {
            if mode >= r.cands { return Err("Invalid neighbour"); }
            (r.cand[mode], r.from[mode])
        } else if mode == 3 {
            let i = self.far(io, r.kind, 1, to)?;
            (self.h[i as usize].at, i)
        } else {
            (params(io, &*r, mode, to, &mut noise), NONE)
        };
        r.mode = mode;
        r.noise = noise;
        let e = sub(at, r.cur);
        let e = (e.0 >> r.sh, e.1 >> r.sh);
        r.e2 = r.e1;
        r.e1 = e;
        if r.kind < 3 {
            if size(e) > size(r.r0) || r.uniq == 0 { r.r0 = e; r.uniq = 1; }
        }
        r.cur = at;
        if r.i < 4 { self.old[r.kind][r.i] = size(e); }
        r.i += 1;
        self.put16::<I>(at.0)?;
        self.put16::<I>(at.1)?;
        Ok(self.push::<I>(at, copy, true))
    }

    /// n vertices. Heights follow each vertex when varying.
    fn ring<I: Io>(&mut self, io: &mut I, r: &mut Ring, hole: usize, varying: bool) -> Er<()> {
        let k = r.kind;
        let n = unum(io, COUNT + ((k * 3 + hole.min(2)) * 8 + if hole < 2 { self.corners[k] } else { 0 }) * 16, self.u16::<I>(0)) as usize;
        self.put16::<I>(n as i32)?;
        r.n = n;
        self.corners[k] = match n { 0..=2 => 0, 3 => 1, 4 => 2, 5 => 3, 6 => 4, 7..=8 => 5, 9..=14 => 6, _ => 7 };
        r.i = 0;
        r.old = self.old[k];
        r.mode = 16;
        r.e1 = (0, 0);
        r.e2 = (0, 0);
        if n == 0 { return Ok(()); }
        let to = (self.s16::<I>(0), self.s16::<I>(2));
        // First vertex: a known one, or a step from where something else began.
        let c = START + (k * 4 + hole.min(1) * 2 + (self.h.is_empty()) as usize) * 2;
        let from = if hole > 0 { r.first } else { self.start[k] };
        #[cfg(feature = "enc")]
        let known = !I::DEC && self.find(to).is_some() && self.last.len() < 32768;
        let mut s = 0;
        #[cfg(feature = "enc")]
        if !I::DEC {
            use crate::rans::enc::Price;
            let m = io.models();
            let mut best = f32::MAX;
            for o in 0..4 {
                let mut p = Price { m, t: Price::one(m, c, o) };
                match o {
                    0 if known => { self.far(&mut p, k, 0, to)?; p.t -= 3.; }
                    1 => { let a = self.origin(from, to, r.sh); if class(a.0.unsigned_abs()) > 15 || class(a.1.unsigned_abs()) > 15 { continue; } step(&mut p, STARTN + ((r.lv * KINDS + k) * 2 + hole.min(1)) * 112, a); }
                    3 if hole == 0 => { let a = self.origin(add(from, self.pace[k]), to, r.sh); if size(a) > 127 { continue; } step(&mut p, PACE + k * 112, a); }
                    2 => { if to.0.abs() > 4095 << 1 || to.1.abs() > 4095 << 1 { continue; } p.t += 28. }
                    _ => continue,
                }
                if p.t < best { best = p.t; s = o; }
            }
        }
        s = io.sym(c, s);
        let (at, copy) = match s {
            0 => { let i = self.far(io, k, 0, to)?; (self.h[i as usize].at, i) }
            1 => {
                let c = STARTN + ((r.lv * KINDS + k) * 2 + hole.min(1)) * 112;
                let d = self.origin(from, to, r.sh);
                let d = step(io, c, d);
                ((((from.0 >> r.sh) + d.0) << r.sh, ((from.1 >> r.sh) + d.1) << r.sh), NONE)
            }
            3 => {
                let from = add(from, self.pace[k]);
                let d = step(io, PACE + k * 112, self.origin(from, to, r.sh));
                ((((from.0 >> r.sh) + d.0) << r.sh, ((from.1 >> r.sh) + d.1) << r.sh), NONE)
            }
            _ => ((io.raw(14, (to.0 + 8192) as u32 & 16383) as i32 - 8192, io.raw(14, (to.1 + 8192) as u32 & 16383) as i32 - 8192), NONE),
        };
        self.put16::<I>(at.0)?;
        self.put16::<I>(at.1)?;
        let start = self.push::<I>(at, copy, false);
        if hole == 0 { self.pace[k] = sub(at, self.start[k]); self.start[k] = at; if k == 0 { self.start[1] = at; } }
        r.first = at;
        r.cur = at;
        r.i = 1;
        r.r2 = if k < 3 { self.build_dir } else { self.incident(start) };
        if varying { self.height::<I>(io, r, start, start)?; }
        let mut last = start;
        while r.i < n {
            last = self.vertex(io, r, last)?;
            if varying { self.height::<I>(io, r, start, last)?; }
            if k >= 3 { r.r2 = self.incident(last); r.r0 = if size(r.r2) > 0 { r.r2 } else { r.r0 }; }
        }
        if k < 3 && n > 1 {
            self.h[last as usize].next = start;
            self.h[start as usize].prev = last;
        }
        Ok(())
    }
    #[inline(always)]
    fn origin(&self, from: P, to: P, sh: u32) -> P { ((to.0 >> sh) - (from.0 >> sh), (to.1 >> sh) - (from.1 >> sh)) }
    /// Direction of the street already meeting this vertex.
    fn incident(&self, at: u32) -> P {
        let p = self.h[at as usize].older;
        if p == NONE { return self.road_dir; }
        let (a, b) = (self.h[p as usize].next, self.h[p as usize].prev);
        let q = if a != NONE { a } else { b };
        if q == NONE { self.road_dir } else {
            let d = sub(self.h[q as usize].at, self.h[p as usize].at);
            (d.0 >> self.all, d.1 >> self.all)
        }
    }

    fn height<I: Io>(&mut self, io: &mut I, r: &Ring, start: u32, at: u32) -> Er<()> {
        let z = self.s16::<I>(0);
        let old = self.h[at as usize].older;
        let i = (at - start) as usize;
        let hz = |k: u32| self.h[k as usize].z;
        let known = if old != NONE { hz(old) } else { -1 };
        // The plane of the first three corners, else the running trend.
        let mut plane = -1;
        if i >= 3 && r.kind < 2 {
            let a = self.h[start as usize].at;
            let (u, v, w) = (sub(self.h[start as usize + 1].at, a), sub(self.h[start as usize + 2].at, a), sub(self.h[at as usize].at, a));
            let det = cross(u, v);
            if det.abs() > 16. {
                let z0 = hz(start);
                let q = cross(w, v) * (hz(start + 1) - z0) as f64 + cross(u, w) * (hz(start + 2) - z0) as f64;
                let (q, det) = if det < 0. { (-q, -det) } else { (q, det) };
                plane = (z0 as f64 + nearest(q, det)).clamp(0., 32767.) as i32;
            }
        } else if r.kind == 4 && i >= 2 { plane = (2 * hz(at - 1) - hz(at - 2)).clamp(0, 32767); }
        let prev = if i > 0 { hz(at - 1) } else { -1 };
        let prev2 = if i > 1 { hz(at - 2) } else { -1 };
        let g = r.kind.min(2).max(if r.kind == 4 { 2 } else { 0 });
        let c = ZSYM + (g * 16 + i.min(3) * 4 + (known >= 0) as usize * 2 + (plane >= 0) as usize) * 3;
        let guess = if plane >= 0 { plane } else if prev >= 0 { prev } else if known >= 0 { known } else { 0 };
        let s = if I::DEC { 0 } else if z == known { 0 } else if z == plane { 1 } else if z == prev { 2 } else if z == prev2 { 3 }
            else { 4 };
        let s = io.sym(c, s);
        let z = match s {
            0 => known, 1 => plane, 2 => prev, 3 => prev2,
            _ => guess + num(io, ZNUM + (g * 2 + (plane >= 0) as usize) * 16, z - guess),
        };
        if !(0..32768).contains(&z) { return Err("Invalid height"); }
        self.h[at as usize].z = z;
        self.put16::<I>(z)
    }

    fn outline<I: Io>(&mut self, io: &mut I, r: &mut Ring, varying: bool) -> Er<()> {
        let n = unum(io, RINGS + r.kind.min(3) * 16, self.u16::<I>(0));
        self.put16::<I>(n as i32)?;
        for h in 0..n as usize { self.ring(io, r, h, varying)?; }
        Ok(())
    }

    fn building<I: Io>(&mut self, io: &mut I, style: usize) -> Er<()> {
        let at = self.p;
        if at + 10 > self.b.len() { return Err("Tile overflow"); }
        let q = [1, 4, 8, 16][self.level];
        let h = self.u16::<I>(2);
        let lv = self.level;
        // Height in decimetres.
        let k = io.sym(HEIGHT + style.min(7) * 17 * 17 + lv, class(h).min(15));
        let h = if k < 2 { k as u32 } else {
            let n = k as u32 - 1;
            if n <= 4 { 1 << n | io.sym(HEIGHTM + k, (h & ((1 << n) - 1)) as usize) as u32 & ((1 << n) - 1) } else {
                let a = io.sym(HEIGHTM + 16 + k, (h >> (n - 4)) as usize & 15) as u32;
                let m = n - 4;
                let t = m.min(4);
                let b = io.sym(HEIGHT + style.min(7) * 17 * 17 + 17 + (k - 6).min(6) * 16 + a as usize, (h >> (m - t)) as usize & ((1 << t) - 1)) as u32 & ((1 << t) - 1);
                ((16 | a) << t | b) << (m - t) | io.raw(m - t, h & ((1 << (m - t)) - 1))
            }
        };
        if h > 65535 { return Err("Invalid height"); }
        let floor = if (3..6).contains(&style) { 76 } else { 63 };
        let guess = ((h * 4 + floor) / (2 * floor)).clamp(1, 255) as i32;
        let g = (class(h).saturating_sub(5) / 2).min(2);
        let levels = guess + num(io, LEVEL + g * 16, self.s8::<I>(1) as i32 - guess);
        self.p += 8;
        let nf = unum(io, FACES + lv * 16, self.u16::<I>(0)) as usize;
        self.put16::<I>(nf as i32)?;
        let mut r = Ring { sh: self.sh, lv: self.level, border: 4096, kind: 0, r0: self.build_dir, ..Default::default() };
        let mut prev = h as i32;
        let mut prev2 = -1;
        let mut area = [0f64; 3];
        let first = self.h.len();
        for f in 0..nf {
            // Roof altitude: the whole height, the previous tier, pitched, or a step.
            let z = self.u16::<I>(0) as i32;
            let c = FACEH + ((f > 0) as usize * 2 + (nf > 1) as usize) * 16 + if f == 0 { 0 } else if prev == 0 { 1 } else if prev == h as i32 { 2 } else { 3 };
            let s = if I::DEC { 0 } else if z == 0 { 1 } else if z == prev { 2 } else if z == h as i32 { 0 } else if z == prev2 { 3 } else { 4 };
            let last = if prev == 0 { h as i32 } else { prev };
            let z = match io.sym(c, s) { 0 => h as i32, 1 => 0, 2 => prev, 3 => prev2, _ => last + wide(io, FACEN + (f > 0) as usize * 32, z - last) };
            if !(0..65536).contains(&z) { return Err("Invalid roof"); }
            self.put16::<I>(z)?;
            if z != prev { prev2 = prev; }
            prev = z;
            r.kind = (f > 0) as usize;
            self.outline(io, &mut r, z == 0)?;
        }
        // Rings share an orientation convention, so holes subtract themselves.
        let mut guess = (0, 0);
        if self.h.len() > first {
            let o = self.h[first].at;
            let mut i = first;
            while i < self.h.len() {
                let (a, j) = (self.h[i].at, self.h[i].next);
                if j != NONE {
                    let (a, b) = (sub(a, o), sub(self.h[j as usize].at, o));
                    let w = cross(a, b);
                    area[0] += w;
                    area[1] += w * (a.0 + b.0) as f64;
                    area[2] += w * (a.1 + b.1) as f64;
                }
                i += 1;
            }
            if area[0] < 0. { for a in &mut area { *a = -*a; } }
            guess = o;
            if area[0] > 0. {
                let f = |v: f64| nearest(v, 3. * area[0]).clamp(-8192., 8192.) as i32;
                guess = (o.0 + f(area[1]), o.1 + f(area[2]));
            }
        }
        let to = if I::DEC { (0, 0) } else { (self.g16(at + 4), self.g16(at + 6)) };
        let c = CENTRE + (lv * 2 + (nf > 1) as usize) * 32;
        let x = guess.0 + num(io, c, to.0 - guess.0);
        let y = guess.1 + num(io, c + 16, to.1 - guess.1);
        let seed = self.seed::<I>(io, x, y, q, if I::DEC { 0 } else { self.g8(at) })?;
        if size(r.r0) > 0 { self.build_dir = r.r0; }
        let end = self.p;
        self.p = at;
        self.put8::<I>(seed)?;
        self.put8::<I>(levels.clamp(0, 255) as usize)?;
        self.put16::<I>(h as i32)?;
        self.put16::<I>(x)?;
        self.put16::<I>(y)?;
        self.p = end;
        Ok(())
    }

    /// The compiler hashes the position, printed to a decimetre, into the seed.
    /// Only a few decimetre positions fit a quantised one, so name which.
    fn seed<I: Io>(&mut self, io: &mut I, x: i32, y: i32, q: i32, v: usize) -> Er<usize> {
        let half = 4096;
        let (i, j) = (self.g16(5), self.g16(7));
        let range = |w: i32| {
            // t such that a point within half a unit of w rounds to t decimetres.
            let c = 10 * w;
            let r = 5 + q / 2;
            ((c - r + q - 1).div_euclid(q), (c + r).div_euclid(q))
        };
        let (wx, wy) = ((2 * i + 1) * half + x, (2 * j + 1) * half + y);
        let (a, b) = (range(wx), range(wy));
        // Likelier roundings first: order by distance from the centre.
        let mut order = [(0i32, 0i32, 0i32); 25];
        let mut k = 0;
        if self.level > 0 {
            for s in a.0..=a.1 { for t in b.0..=b.1 {
                if k == 25 { break; }
                let d = (s * q - 10 * wx).abs().max((t * q - 10 * wy).abs());
                let mut at = k;
                while at > 0 && order[at - 1].0 > d { order[at] = order[at - 1]; at -= 1; }
                order[at] = (d, s, t);
                k += 1;
            } }
        }
        let mut known = [0u8; 15];
        let mut n = 0;
        let want = if I::DEC { io.sym(SEED + self.level, 0) } else { 15 };
        if want < 15 || !I::DEC {
            for &(_, s, t) in &order[..k] {
                let h = crc::seed(s, t);
                if !known[..n].contains(&h) { known[n] = h; n += 1; if n == 15 || n > want { break; } }
            }
        }
        let s = if I::DEC { want } else {
            let s = known[..n].iter().position(|&h| h as usize == v).unwrap_or(15);
            io.sym(SEED + self.level, s)
        };
        if s < n { Ok(known[s] as usize) } else if s == 15 { Ok(io.raw(8, v as u32) as usize) } else { Err("Invalid seed") }
    }

    fn road<I: Io>(&mut self, io: &mut I, cmd: usize, t: usize, memo: &mut [[usize; 3]; 32], way: &mut u32) -> Er<usize> {
        let g = (cmd == 9) as usize * 16 + t.min(15);
        let v = [self.s8::<I>(0), self.s8::<I>(1), self.s8::<I>(2)];
        let same = io.sym(ROAD + g * 2, (v == memo[g]) as usize) & 1;
        let v = if same == 1 { memo[g] } else {
            [byte(io, WIDTH + g * 17, v[0]), byte(io, LANES + g * 17, v[1]), byte(io, FLAGS + g * 17, v[2])]
        };
        memo[g] = v;
        for b in v { self.put8::<I>(b)?; }
        let mut r = Ring { kind: 3, sh: self.all, lv: self.level, border: 4096 + [40, 112, 224, 448][self.level], r0: self.road_dir, ..Default::default() };
        let measured = cmd == 9 && v[2] & 32 != 0;
        if cmd == 9 {
            r.kind = 4;
            let w = if I::DEC { 0 } else { self.u16::<I>(0) | self.u16::<I>(2) << 16 };
            let d = w.wrapping_sub(*way) as i32;
            let s = io.sym(WAY, if d == 0 { 0 } else if d.unsigned_abs() < 32768 { 1 } else if w < 1 << 20 { 2 } else { 3 });
            *way = match s {
                0 => *way,
                1 => way.wrapping_add(num(io, WAY + 4, d) as u32),
                2 => io.raw(16, w & 65535) | io.raw(4, w >> 16 & 15) << 16,
                _ => io.raw(16, w & 65535) | io.raw(16, w >> 16) << 16,
            };
            self.put16::<I>(*way as i32)?;
            self.put16::<I>((*way >> 16) as i32)?;
        }
        let from = self.h.len();
        self.ring(io, &mut r, 0, measured)?;
        if size(r.e1) > 0 { self.road_dir = r.e1; }
        self.line.clear();
        self.line.extend(self.h[from..].iter().map(|n| n.at));
        Ok(v[0])
    }

    pub fn walk<I: Io>(&mut self, io: &mut I) -> Er<()> {
        // Grid of two units: 0 nowhere, 1 walls, 2 every outline.
        let half = io.sym(HEAD, self.sh as usize + 2 * self.all as usize);
        self.sh = (half > 0) as u32;
        self.all = (half > 1) as u32;
        if self.level > 1 && self.b[1] == b'K' {
            let q = [1, 4, 8, 16][self.level] << 16;
            let metre = [0, 0, q, 0, 0, q];
            self.grid = match io.sym(HEAD + 1, match self.grid { None => 0, Some(g) if g == metre => 2, _ => 1 }) {
                1 => { let g = self.grid.unwrap_or_default(); Some(g.map(|v| (io.raw(16, v as u32 & 65535) | io.raw(16, v as u32 >> 16) << 16) as i32)) }
                2 => Some(metre),
                _ => None,
            };
        }
        let (mut cell, mut on) = ((0, 0), 1);
        let mut ops = (0, 0);
        let mut types = [0usize; 10];
        let mut memo = [[0; 3]; 32];
        let mut way = 0;
        let mut width = (0, 0);
        let (mut tree, mut obj, mut label) = ((0, 0), (0, 0), 0);
        let mut fix = [0i32; 9];
        loop {
            let end = self.p == self.b.len();
            let op = io.sym(OP + ops.1 * 16 + ops.0, if I::DEC { 0 } else if end { 15 } else { self.g8(self.p) });
            if op == 15 { return if end { Ok(()) } else { Err("Truncated tile") }; }
            if op == 0 || op > 9 { return Err("Invalid tile opcode"); }
            ops = (op, ops.0);
            self.put8::<I>(op)?;
            let t = self.s8::<I>(0);
            let c = TYPE + (op * 32 + types[op].min(31)) * 3;
            // Ordinary types have two digits. The far level uses this byte as a height.
            let t = if op == 6 { byte(io, BYTES, t) } else { let h = io.sym(c, t >> 4) & 1; h << 4 | io.sym(c + 1 + h, t & 15) };
            types[op] = t;
            self.put8::<I>(t)?;
            match op {
                1 | 6 => {
                    let mut r = Ring { kind: 2, sh: self.all, lv: self.level, border: 4096, ..Default::default() };
                    r.uniq = 0;
                    self.outline(io, &mut r, false)?;
                }
                2 | 9 => { let w = self.road(io, op, t, &mut memo, &mut way)?; width = (t, w); label = 0; }
                3 => self.building(io, t)?,
                4 => {
                    let to = (self.s16::<I>(0), self.s16::<I>(2));
                    let mut at = (0, 0);
                    let mut free = true;
                    if t < 3 && let Some(g) = &self.grid {
                        #[cfg(feature = "enc")]
                        let uv = if I::DEC { None } else { crate::lattice::index(g, to) };
                        #[cfg(not(feature = "enc"))]
                        let uv: Option<P> = None;
                        on = io.sym(TREEP + on, uv.is_some() as usize) & 1;
                        if on == 1 {
                            let uv = uv.unwrap_or_default();
                            let v = num(io, TREEP + 34, uv.1 - cell.1);
                            let u = num(io, TREEP + 50 + 16 * class(v.unsigned_abs()).min(4), uv.0 - cell.0);
                            cell = (cell.0 + u, cell.1 + v);
                            at = crate::lattice::at(g, cell.0, cell.1);
                            free = false;
                        }
                    }
                    let from = if t < 3 { &mut tree } else { &mut obj };
                    if free {
                        let c = if t < 3 { TREEP + 2 } else { OBJP };
                        let d = sub(to, *from);
                        at = (from.0 + num(io, c, d.0), from.1 + num(io, c + 16, d.1));
                    }
                    *from = at;
                    self.put16::<I>(at.0)?;
                    self.put16::<I>(at.1)?;
                    let v = [self.s8::<I>(0), self.s8::<I>(1), self.s8::<I>(2)];
                    let v = if t < 3 {
                        let q = [1, 4, 8, 16][self.level];
                        let s = self.seed::<I>(io, at.0, at.1, q, v[1])?;
                        let h = byte(io, TREEH + t * 17, v[0]);
                        let c = TREEF + t * 68;
                        [h, s, io.sym(c + s % 10, v[2] >> 4) << 4 | io.sym(c + 10 + s % 10, v[2] & 15)]
                    } else {
                        let c = OBJ + t.min(7) * 17 * 4;
                        [byte(io, c, v[0]), byte(io, c + 17, v[1]), byte(io, c + 34, v[2])]
                    };
                    for b in v { self.put8::<I>(b)?; }
                }
                5 => self.label::<I>(io, t, width, label).map(|_| label += 1)?,
                7 => {
                    // Position, centroid, base and size.
                    for (k, f) in fix.iter_mut().enumerate() {
                        let v = if k < 5 { self.s16::<I>(0) } else { self.s8::<I>(0) as i32 };
                        let v = if k == 4 { v & 65535 } else { v };
                        *f = if k < 5 { *f + wide(io, FIX + k * 17, v - *f) } else { byte(io, FIX + 85 + (k - 5) * 17, v as usize) as i32 };
                        let v = *f;
                        if k < 5 { self.put16::<I>(v)?; } else { self.put8::<I>(v as usize)?; }
                    }
                }
                8 => {
                    let n = self.u16::<I>(0);
                    let n = io.raw(16, n);
                    self.put16::<I>(n as i32)?;
                    let (mut last, mut k, mut hh) = (-1i32, 0, 0);
                    for _ in 0..n {
                        let v = if I::DEC { 0 } else { self.u16::<I>(0) | (self.g8(self.p + 2) as u32) << 16 };
                        let d = ((v & 0xfffff) as i32 - last - 1) as u32;
                        let c = CANOPY + k * 16;
                        let d = if I::DEC || d < 16384 { cgap(io, c, d) } else { io.sym(c, 15); io.raw(16, d & 65535) | io.raw(4, d >> 16 & 15) << 16 };
                        k = class(d).min(15);
                        last += d as i32 + 1;
                        hh = io.sym(CANOPYH + hh, (v >> 20) as usize & 15);
                        if last >= 1 << 20 { return Err("Invalid canopy"); }
                        self.put16::<I>(last)?;
                        self.put8::<I>((last as usize >> 16) | hh << 4)?;
                    }
                }
                _ => return Err("Invalid tile opcode"),
            }
        }
    }

    /// Street names sit at even fractions of the line just drawn.
    fn midway(&self, at: i64) -> P {
        // Positions in sixteenths of a unit.
        let mut s = at;
        for w in self.line.windows(2) {
            let d = sub(w[1], w[0]);
            let l = length(d);
            if s <= l || ptr::eq(w, &self.line[self.line.len() - 2..]) {
                let l = l.max(1);
                let s = s.clamp(0, l);
                let f = |a: i32, d: i32| (a as i64 * 16 + (d as i64 * 32 * s + l).div_euclid(2 * l)) as i32;
                return (f(w[0].0, d.0), f(w[0].1, d.1));
            }
            s -= l;
        }
        (0, 0)
    }
    fn label<I: Io>(&mut self, io: &mut I, t: usize, road: (usize, usize), k: usize) -> Er<()> {
        let g = t.min(3);
        let to = (self.s16::<I>(0), self.s16::<I>(2));
        let q = [1, 4, 8, 16][self.level];
        let mut from = (0, 0);
        let mut angle = 0;
        let mut on = 0;
        if t == 0 && self.line.len() > 1 {
            on = 1;
            let len: i64 = self.line.windows(2).map(|w| length(sub(w[1], w[0]))).sum();
            let step = if self.level == 3 { 190 } else { 320 } * q as i64 * 16;
            let n = ((2 * len + step) / (2 * step)).max(1);
            let spot = |i: i64| (2 * i + 1) * len / (2 * n);
            // Labels outside this tile are left to its neighbours.
            let mut i = k.min(15);
            if !I::DEC {
                let mut best = i32::MAX;
                for j in 0..n.min(16) {
                    let p = self.midway(spot(j));
                    let e = size((p.0 - to.0 * 16, p.1 - to.1 * 16));
                    if e < best { best = e; i = j as usize; }
                }
            }
            let i = io.sym(LABEL + (n.min(4) as usize - 1) * 16 + k.min(15), i) as i64;
            let p = self.midway(spot(i));
            from = ((p.0 + 8) >> 4, (p.1 + 8) >> 4);
            let (a, b) = (self.midway(spot(i) - 80 * q as i64), self.midway(spot(i) + 80 * q as i64));
            angle = bearing(sub(b, a));
        }
        let c = LABP + (g * 2 + on) * 48;
        let x = from.0 + wide(io, c, to.0 - from.0);
        let y = from.1 + wide(io, c + 17, to.1 - from.1);
        self.put16::<I>(x)?;
        self.put16::<I>(y)?;
        let a = if on == 1 {
            // Two ends of a line name the same direction.
            let d = (self.s8::<I>(0) as i32 - angle + 128).rem_euclid(256) - 128;
            (angle + num(io, LABA, d)) & 255
        } else { byte(io, LABB + g * 34, self.s8::<I>(0)) as i32 };
        self.put8::<I>(a as usize)?;
        let r = if on == 1 {
            let base = (2 * road.1 as i32 + 2) / 5 + 50;
            (base + num(io, LABR + road.0.min(7) * 16, self.s8::<I>(0) as i32 - base)) & 255
        } else { byte(io, LABB + g * 34 + 17, self.s8::<I>(0)) as i32 };
        self.put8::<I>(r as usize)?;
        // A name already used in this tile, most recent first, or a new one.
        let n = self.s8::<I>(0);
        let find = if I::DEC { 0 } else {
            let s = &self.b[self.p + 1..self.p + 1 + n];
            self.names.iter().rev().position(|&(a, l)| &self.b[a as usize..(a + l) as usize] == s).map(|i| i + 1).unwrap_or(0)
        };
        let i = unum(io, LABT + (g.min(1) * 2 + (k > 0) as usize) * 16, find as u32) as usize;
        if i > self.names.len() { return Err("Invalid name"); }
        if i > 0 {
            let j = self.names.len() - i;
            let e = self.names.remove(j);
            self.names.push(e);
            self.put8::<I>(e.1 as usize)?;
            let p = self.p;
            if p + e.1 as usize > self.b.len() { return Err("Tile overflow"); }
            if I::DEC { self.b.copy_within(e.0 as usize..(e.0 + e.1) as usize, p); }
            self.p += e.1 as usize;
        } else {
            let n = byte(io, LABN + g.min(1) * 17, n);
            self.put8::<I>(n)?;
            let p = self.p;
            let mut last = 0;
            for _ in 0..n {
                let v = byte(io, TEXT + last * 17, self.s8::<I>(0));
                self.put8::<I>(v)?;
                last = v & 127;
            }
            self.names.push((p as u32, n as u32));
        }
        Ok(())
    }
    pub fn open(&mut self, half: usize) { self.p = 9; self.level = (self.b[4] & 3) as usize; self.sh = (half > 0) as u32; self.all = (half > 1) as u32; }
}

pub mod crc {
    const TABLE: [u32; 256] = {
        let mut t = [0; 256];
        let mut i = 0;
        while i < 256 {
            let mut c = i as u32;
            let mut k = 0;
            while k < 8 { c = if c & 1 != 0 { c >> 1 ^ 0xedb88320 } else { c >> 1 }; k += 1; }
            t[i] = c;
            i += 1;
        }
        t
    };
    #[inline(always)]
    fn step(c: u32, b: u8) -> u32 { c >> 8 ^ TABLE[((c ^ b as u32) & 255) as usize] }
    fn decimal(mut c: u32, v: i32) -> u32 {
        if v < 0 { c = step(c, b'-'); }
        let a = v.unsigned_abs();
        let (mut n, t) = (a / 10, a % 10);
        let mut d = [0u8; 8];
        let mut k = 0;
        loop { d[k] = b'0' + (n % 10) as u8; k += 1; n /= 10; if n == 0 || k == 8 { break; } }
        while k > 0 { k -= 1; c = step(c, d[k]); }
        step(step(c, b'.'), b'0' + t as u8)
    }
    pub fn sum(b: &[u8]) -> u32 { !b.iter().fold(!0, |c, b| step(c, *b)) }
    /// crc32("x.x/y.y") & 255 for coordinates in decimetres.
    pub fn seed(x: i32, y: i32) -> u8 {
        (!decimal(step(decimal(!0, x), b'/'), y)) as u8
    }
}

/// Which outlines keep to even coordinates: 0 none, 1 walls, 2 all.
#[cfg(feature = "enc")]
pub fn halves(raw: &[u8]) -> usize {
    let even = |op| vertices(raw, op).iter().all(|p| (p.0 | p.1) & 1 == 0);
    if !even(3) || raw[1] == b'P' && raw[4] != 3 { 0 } else if even(1) && even(2) && even(6) && even(9) { 2 } else if raw[1] == b'K' { 1 } else { 0 }
}
/// Tree positions, in order.
#[cfg(feature = "enc")]
pub fn trees(raw: &[u8]) -> Vec<P> { let mut v = vec![]; scan(raw, |c, i| if c == 4 && raw[i - 1] < 3 { let g = |p: usize| i16::from_le_bytes([raw[p], raw[p + 1]]) as i32; v.push((g(i), g(i + 2))) }); v }
/// Visit every command as (opcode, offset after its two leading bytes). Returns the offsets.
#[cfg(feature = "enc")]
pub fn scan(raw: &[u8], mut f: impl FnMut(u8, usize)) {
    let g = |p: usize| u16::from_le_bytes([raw[p], raw[p + 1]]) as usize;
    let mut i = 9;
    while i + 1 < raw.len() {
        let c = raw[i];
        i += 2;
        f(c, i);
        match c {
            1 | 6 => { let n = g(i); i += 2; for _ in 0..n { i += 2 + 4 * g(i); } }
            2 | 9 => { let w = c == 9 && raw[i + 2] & 32 != 0; i += 3 + if c == 9 { 4 } else { 0 }; i += 2 + g(i) * if w { 6 } else { 4 }; }
            3 => { let n = g(i + 8); i += 10; for _ in 0..n { let z = g(i) == 0; let k = g(i + 2); i += 4; for _ in 0..k { i += 2 + g(i) * if z { 6 } else { 4 }; } } }
            4 => i += 7, 5 => i += 7 + raw[i + 6] as usize, 7 => i += 14, 8 => i += 2 + 3 * g(i), _ => return,
        }
    }
}

/// Every vertex of one kind of command.
#[cfg(feature = "enc")]
pub fn vertices(raw: &[u8], op: u8) -> Vec<P> { let mut v = vec![]; corners(raw, op, |i| v.push(i)); v.iter().map(|&i| { let g = |p: usize| i16::from_le_bytes([raw[p], raw[p + 1]]) as i32; (g(i), g(i + 2)) }).collect() }
/// Offsets of the vertices of one kind of command.
#[cfg(feature = "enc")]
pub fn corners(raw: &[u8], op: u8, mut f: impl FnMut(usize)) {
    let g = |p: usize| u16::from_le_bytes([raw[p], raw[p + 1]]) as usize;
    let mut ring = |mut i: usize, n: usize, w: usize| { for _ in 0..n { f(i); i += w; } i };
    scan(raw, |c, mut i| if c == op { match c {
        1 | 6 => { let n = g(i); i += 2; for _ in 0..n { i = ring(i + 2, g(i), 4); } }
        2 => { ring(i + 5, g(i + 3), 4); }
        9 => { ring(i + 9, g(i + 7), if raw[i + 2] & 32 != 0 { 6 } else { 4 }); }
        3 => { let n = g(i + 8); i += 10; for _ in 0..n { let w = if g(i) == 0 { 6 } else { 4 }; let k = g(i + 2); i += 4; for _ in 0..k { i = ring(i + 2, g(i), w); } } }
        _ => {}
    } });
}
