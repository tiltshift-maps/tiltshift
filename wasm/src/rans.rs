//! Entropy coder of BK03: adaptive models of 16 symbols over one 32-bit rANS
//! state, renormalised 16 bits at a time.
pub const N: usize = 16;
pub type Cdf = [i16; N]; // c[0]=0 implied by layout: c[i] is the start of symbol i, end of 15 is 32768.

pub trait Io {
    const DEC: bool;
    /// Code one symbol 0..16 in context c. The argument v is ignored when decoding.
    fn sym(&mut self, c: usize, v: usize) -> usize;
    /// Up to 16 equiprobable bits.
    fn raw(&mut self, n: u32, v: u32) -> u32;
    #[cfg(feature = "enc")]
    fn models(&self) -> (&[Cdf], &[u16]);
}

/// Every symbol keeps at least 1/32768 because the target steps by FLOOR.
const FLOOR: i32 = 4;
pub static TARGET: [Cdf; N] = {
    let mut t = [[0i16; N]; N];
    let mut s = 0;
    while s < N {
        let mut i = 1;
        while i < N { t[s][i] = (if i <= s { FLOOR * i as i32 } else { 32768 - FLOOR * (N - i) as i32 }) as i16; i += 1; }
        s += 1;
    }
    t
};
/// Sixteen 16-bit lanes, two vector registers wide.
#[cfg(any(feature = "enc", not(target_feature = "simd128")))]
#[inline(always)]
pub fn adapt(m: &mut Cdf, s: usize, rate: u8) {
    let t = &TARGET[s & 15];
    let r = rate as u32 & 15;
    for i in 0..N { m[i] = m[i].wrapping_add(t[i].wrapping_sub(m[i]) >> r); }
}

pub struct Dec<'a> {
    pub x: u32,
    pub src: &'a [u8],
    pub p: usize,
    pub m: &'a mut [Cdf],
    pub map: &'a [u16],
    pub rate: &'a [u8],
}
impl<'a> Dec<'a> {
    pub fn new(src: &'a [u8], m: &'a mut [Cdf], map: &'a [u16], rate: &'a [u8]) -> Self {
        let x = if src.len() < 4 { 0 } else { (src[0] as u32) << 16 | (src[1] as u32) << 24 | src[2] as u32 | (src[3] as u32) << 8 };
        Dec { x, src, p: 4, m, map, rate }
    }
    /// Refill below 2^16. Taken about once in four symbols, so do without the branch.
    #[inline(always)]
    pub fn fill(&mut self, x: u32) {
        let need = (x < 1 << 16) as u32;
        let w = match self.src.get(self.p..self.p + 2) { Some(b) => u16::from_le_bytes([b[0], b[1]]) as u32, None => 0 };
        self.x = x << (16 * need) | (w & need.wrapping_neg());
        self.p += 2 * need as usize;
    }
    /// The state must return to its seed. This doubles as a 32-bit checksum.
    pub fn done(&self) -> bool { self.x == 1 << 16 && self.p == self.src.len() }
}
impl<'a> Io for Dec<'a> {
    const DEC: bool = true;
    #[cfg(target_feature = "simd128")]
    #[inline(always)]
    fn sym(&mut self, c: usize, _: usize) -> usize {
        use core::arch::wasm32::*;
        let c = self.map[c] as usize;
        let m = &mut self.m[c];
        let r = self.x & 32767;
        let rate = self.rate[c] as u32;
        // Sixteen lanes at once: compare, then drift towards the symbol just seen.
        let (s, lo, hi);
        unsafe {
            let p = m.as_mut_ptr() as *mut v128;
            let (a, b) = (v128_load(p), v128_load(p.add(1)));
            let q = i16x8_splat(r as i16);
            let k = i16x8_bitmask(i16x8_le(a, q)) as u32 | (i16x8_bitmask(i16x8_le(b, q)) as u32) << 8;
            s = 31 - k.leading_zeros() as usize; // lane 0 is always zero
            lo = m[s] as u32;
            hi = if s == 15 { 32768 } else { m[s + 1] as u32 };
            let t = TARGET[s].as_ptr() as *const v128;
            v128_store(p, i16x8_add(a, i16x8_shr(i16x8_sub(v128_load(t), a), rate)));
            v128_store(p.add(1), i16x8_add(b, i16x8_shr(i16x8_sub(v128_load(t.add(1)), b), rate)));
        }
        self.fill((hi - lo) * (self.x >> 15) + r - lo);
        s
    }
    #[cfg(not(target_feature = "simd128"))]
    #[inline(always)]
    fn sym(&mut self, c: usize, _: usize) -> usize {
        let c = self.map[c] as usize;
        let m = &mut self.m[c];
        let r = (self.x & 32767) as i16;
        // Two steps of four compares beat a branchy scan and need no SIMD.
        let mut s = ((r >= m[4]) as usize + (r >= m[8]) as usize + (r >= m[12]) as usize) * 4;
        s += (r >= m[s + 1]) as usize + (r >= m[s + 2]) as usize + (r >= m[s + 3]) as usize;
        let lo = m[s] as u32;
        let hi = if s == 15 { 32768 } else { m[s + 1] as u32 };
        adapt(m, s, self.rate[c]);
        self.fill((hi - lo) * (self.x >> 15) + r as u32 - lo);
        s
    }
    #[inline(always)]
    fn raw(&mut self, n: u32, _: u32) -> u32 {
        let v = self.x & ((1 << n) - 1);
        self.fill(self.x >> n);
        v
    }
    #[cfg(feature = "enc")]
    fn models(&self) -> (&[Cdf], &[u16]) { (self.m, self.map) }
}

#[cfg(feature = "enc")]
pub mod enc {
    use super::*;
    pub struct Enc<'a> {
        pub ops: Vec<(u16, u16)>, // (start, freq) or (value, 0x8000|bits)
        pub m: &'a mut [Cdf],
        pub map: &'a [u16],
        pub rate: &'a [u8],
        pub log: Option<Vec<(u16, u8)>>, // context and symbol, for training
    }
    pub fn cost(m: &Cdf, s: usize) -> f32 {
        let hi = if s == 15 { 32768 } else { m[s + 1] as u32 };
        15. - ((hi - m[s] as u32) as f32).log2()
    }
    impl<'a> Enc<'a> {
        pub fn finish(self) -> Vec<u8> {
            let mut x = 1u32 << 16;
            let mut w: Vec<u16> = vec![];
            for &(a, f) in self.ops.iter().rev() {
                if f & 0x8000 != 0 && f != 0x8000 {
                    let n = (f & 0x7fff) as u32;
                    if (x as u64) >= 1u64 << (32 - n) { w.push(x as u16); x >>= 16; }
                    x = x << n | a as u32;
                } else {
                    let f = f as u32;
                    if (x as u64) >= (f as u64) << 17 { w.push(x as u16); x >>= 16; }
                    x = (x / f) << 15 | (x % f + a as u32);
                }
            }
            w.push(x as u16);
            w.push((x >> 16) as u16);
            w.iter().rev().flat_map(|v| v.to_le_bytes()).collect()
        }
    }
    impl<'a> Io for Enc<'a> {
        const DEC: bool = false;
        fn sym(&mut self, c: usize, s: usize) -> usize {
            debug_assert!(s < 16);
            assert!(s < 16, "symbol {s} in context {c}");
            let at = c;
            let c = self.map[c] as usize;
            let m = &mut self.m[c];
            let hi = if s == 15 { 32768 } else { m[s + 1] as u32 };
            self.ops.push((m[s] as u16, (hi - m[s] as u32) as u16));
            if let Some(l) = &mut self.log { l.push((at as u16, s as u8)); }
            adapt(m, s, self.rate[c]);
            s
        }
        fn raw(&mut self, n: u32, v: u32) -> u32 {
            assert!(n <= 16 && v < 1 << n);
            if n > 0 { self.ops.push((v as u16, 0x8000 | n as u16)); }
            v
        }
        fn models(&self) -> (&[Cdf], &[u16]) { (self.m, self.map) }
    }
    /// Prices an alternative without touching the stream.
    pub struct Price<'a> { pub m: (&'a [Cdf], &'a [u16]), pub t: f32 }
    impl<'a> Price<'a> { pub fn one(m: (&[Cdf], &[u16]), c: usize, s: usize) -> f32 { cost(&m.0[m.1[c] as usize], s) } }
    impl<'a> Io for Price<'a> {
        const DEC: bool = false;
        fn sym(&mut self, c: usize, s: usize) -> usize { self.t += Price::one(self.m, c, s); s }
        fn raw(&mut self, n: u32, v: u32) -> u32 { self.t += n as f32; v }
        fn models(&self) -> (&[Cdf], &[u16]) { self.m }
    }
}
