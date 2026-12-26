//! BK03/BP03 to the canonical command stream. A file has the nine bytes of a
//! BK01 header, the size of the result as a varint, its CRC-32 and one rANS
//! stream. The models start from a prior learned from published tiles, which
//! is part of the format.
use crate::rans::{Cdf, Dec, N};
use crate::stream::{Tile, crc};
use alloc::vec::Vec;

/// Similar contexts share one adaptive model.
pub struct Prior {
    pub m: Vec<Cdf>,
    pub rate: Vec<u8>,
    pub map: Vec<u16>,
}

pub static PRIOR: &[u8] = include_bytes!("prior.bin");

impl Prior {
    /// Model count, then by column: map low and high bytes, rates, and symbol
    /// weights in quarter octaves.
    pub fn read(data: &[u8], contexts: usize) -> Option<Prior> {
        let k = u16::from_le_bytes([*data.first()?, *data.get(1)?]) as usize;
        let d = &data[2..];
        if d.len() != 2 * contexts + 17 * k {
            return None;
        }
        let map: Vec<u16> = (0..contexts).map(|c| d[c] as u16 | (d[contexts + c] as u16) << 8).collect();
        if map.iter().any(|m| *m as usize >= k) {
            return None;
        }
        let d = &d[2 * contexts..];
        let m = (0..k)
            .map(|c| {
                let mut w = [0u32; N];
                for (s, w) in w.iter_mut().enumerate() {
                    let v = d[k * (s + 1) + c] as u32;
                    if v > 0 {
                        *w = (4 + (v - 1) % 4) << ((v - 1) / 4);
                    }
                }
                normal(&w)
            })
            .collect();
        Some(Prior { m, rate: d[..k].to_vec(), map })
    }
}
/// Scale to 32768 with every symbol at least 4.
pub fn normal(w: &[u32; N]) -> Cdf {
    let t: u64 = w.iter().map(|w| *w as u64).sum();
    let (mut c, mut a) = ([0i16; N], 0u64);
    for s in 0..N {
        c[s] = (4 * s as u64 + if t == 0 { 2044 * s as u64 } else { a * (32768 - 64) / t }) as i16;
        a += w[s] as u64;
    }
    c
}

pub fn decode(src: &[u8], prior: &Prior) -> Result<Vec<u8>, &'static str> {
    if src.len() < 18 || !matches!(&src[..4], b"BK03" | b"BP03") {
        return Err("Unsupported tile");
    }
    let (mut size, mut p, mut shift) = (0usize, 9, 0);
    loop {
        let b = *src.get(p).ok_or("Truncated tile")? as usize;
        p += 1;
        size |= (b & 127) << shift;
        shift += 7;
        if b < 128 {
            break;
        }
        if shift > 21 {
            return Err("Invalid tile size");
        }
    }
    // No real tile comes near a ratio of 100, and a damaged size must not
    // reserve much memory.
    if size < 9 || size > (256 * src.len()).min(16 << 20) {
        return Err("Invalid tile size");
    }
    let sum = src.get(p..p + 4).ok_or("Truncated tile")?;
    let mut models = prior.m.clone();
    let mut d = Dec::new(&src[p + 4..], &mut models, &prior.map, &prior.rate);
    let mut t = Tile::new(size, None);
    t.b[..9].copy_from_slice(&src[..9]);
    t.b[3] = b'1';
    t.open(0);
    t.walk(&mut d)?;
    if !d.done() || crc::sum(&t.b).to_le_bytes() != sum {
        return Err("Damaged tile");
    }
    Ok(t.b)
}
