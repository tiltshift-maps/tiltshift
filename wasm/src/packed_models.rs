//! BL01: one landmark file in one rANS stream. After the magic word come the
//! size of the result as a varint and its CRC-32. The models start from a
//! prior learned from published landmarks, which is part of the format.
use crate::packed::Prior;
use crate::rans::Dec;
use crate::solid::{CONTEXTS, Solids};
use crate::stream::crc;
use alloc::vec::Vec;

pub fn prior() -> Option<Prior> { Prior::read(include_bytes!("solid.bin"), CONTEXTS) }

pub fn decode(src: &[u8], prior: &Prior) -> Result<Vec<u8>, &'static str> {
    if src.get(..4) != Some(b"BL01") { return Err("Unsupported model"); }
    let (mut size, mut p, mut shift) = (0usize, 4, 0);
    loop {
        let b = *src.get(p).ok_or("Truncated model")? as usize;
        p += 1;
        size |= (b & 127) << shift;
        shift += 7;
        if b < 128 { break; }
        if shift > 21 { return Err("Invalid model size"); }
    }
    // Repetitive models reach a ratio of a few hundred. A damaged size must
    // not reserve much memory.
    if size > (1024 * src.len()).min(16 << 20) { return Err("Invalid model size"); }
    let sum = src.get(p..p + 4).ok_or("Truncated model")?;
    let mut models = prior.m.clone();
    let mut d = Dec::new(&src[p + 4..], &mut models, &prior.map, &prior.rate);
    let raw = Solids::new(size).walk(&mut d, &[], size)?;
    if raw.len() != size || !d.done() || crc::sum(&raw).to_le_bytes() != sum { return Err("Damaged model"); }
    Ok(raw)
}
