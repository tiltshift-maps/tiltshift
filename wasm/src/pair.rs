//! One symbol from two contexts, for landmark models. The mean of what both
//! expect decides, and then both learn from the outcome.
use crate::rans::{Cdf, Dec, Io};
#[cfg(feature = "enc")]
use crate::rans::{adapt, enc::Enc};

pub trait Pair: Io {
    /// Code one symbol 0..16 in contexts a and b.
    fn pair(&mut self, a: usize, b: usize, v: usize) -> usize;
}

/// Every symbol keeps at least 2/32768, half the smallest step of each side.
#[inline(always)]
pub fn mean(a: &Cdf, b: &Cdf) -> Cdf { core::array::from_fn(|i| (a[i] >> 1) + (b[i] >> 1)) }

impl Pair for Dec<'_> {
    #[cfg(target_feature = "simd128")]
    #[inline(always)]
    fn pair(&mut self, a: usize, b: usize, _: usize) -> usize {
        use crate::rans::TARGET;
        use core::arch::wasm32::*;
        let (a, b) = (self.map[a] as usize, self.map[b] as usize);
        let r = self.x & 32767;
        let (s, lo, hi);
        // SAFETY: every model and target is sixteen lanes, two registers wide.
        unsafe {
            let load = |m: &Cdf| { let p = m.as_ptr() as *const v128; (v128_load(p), v128_load(p.add(1))) };
            let ((a0, a1), (b0, b1)) = (load(&self.m[a]), load(&self.m[b]));
            let m0 = i16x8_add(i16x8_shr(a0, 1), i16x8_shr(b0, 1));
            let m1 = i16x8_add(i16x8_shr(a1, 1), i16x8_shr(b1, 1));
            let q = i16x8_splat(r as i16);
            let k = i16x8_bitmask(i16x8_le(m0, q)) as u32 | (i16x8_bitmask(i16x8_le(m1, q)) as u32) << 8;
            s = 31 - k.leading_zeros() as usize; // lane 0 is always zero
            let at = |i: usize| (self.m[a][i] >> 1) as u32 + (self.m[b][i] >> 1) as u32;
            lo = at(s);
            hi = if s == 15 { 32768 } else { at(s + 1) };
            let (t0, t1) = load(&TARGET[s]);
            // Read again for the second. One model may stand on both sides.
            for c in [a, b] {
                let rate = self.rate[c] as u32;
                let (v0, v1) = load(&self.m[c]);
                let p = self.m[c].as_mut_ptr() as *mut v128;
                v128_store(p, i16x8_add(v0, i16x8_shr(i16x8_sub(t0, v0), rate)));
                v128_store(p.add(1), i16x8_add(v1, i16x8_shr(i16x8_sub(t1, v1), rate)));
            }
        }
        self.fill((hi - lo) * (self.x >> 15) + r - lo);
        s
    }
    /// Only the training tools run this. They have the encoder.
    #[cfg(all(feature = "enc", not(target_feature = "simd128")))]
    fn pair(&mut self, a: usize, b: usize, _: usize) -> usize {
        let (a, b) = (self.map[a] as usize, self.map[b] as usize);
        let r = (self.x & 32767) as i16;
        let m = mean(&self.m[a], &self.m[b]);
        let s = m[1..].iter().filter(|v| **v <= r).count();
        let lo = m[s] as u32;
        let hi = if s == 15 { 32768 } else { m[s + 1] as u32 };
        adapt(&mut self.m[a], s, self.rate[a]);
        adapt(&mut self.m[b], s, self.rate[b]);
        self.fill((hi - lo) * (self.x >> 15) + r as u32 - lo);
        s
    }
}
#[cfg(feature = "enc")]
impl Pair for Enc<'_> {
    fn pair(&mut self, a: usize, b: usize, s: usize) -> usize {
        assert!(s < 16, "symbol {s} in contexts {a} and {b}");
        // The first of two has the top bit in the log.
        if let Some(l) = &mut self.log { l.extend([(a as u16 | 0x8000, s as u8), (b as u16, s as u8)]); }
        let (a, b) = (self.map[a] as usize, self.map[b] as usize);
        let m = mean(&self.m[a], &self.m[b]);
        let hi = if s == 15 { 32768 } else { m[s + 1] as u32 };
        self.ops.push((m[s] as u16, (hi - m[s] as u32) as u16));
        adapt(&mut self.m[a], s, self.rate[a]);
        adapt(&mut self.m[b], s, self.rate[b]);
        s
    }
}
