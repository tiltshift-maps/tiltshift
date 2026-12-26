//! Pack a landmark file for BL01.
use crate::packed::Prior;
use crate::rans::enc::Enc;
use crate::solid::Solids;
use crate::stream::crc;

/// The packed file, and the context and symbol of every choice if asked.
pub fn encode(raw: &[u8], prior: &Prior, log: bool) -> Result<(Vec<u8>, Vec<(u16, u8)>), &'static str> {
    let mut m = prior.m.clone();
    let mut e = Enc { ops: vec![], m: &mut m, map: &prior.map, rate: &prior.rate, log: log.then(Vec::new) };
    Solids::new(raw.len()).walk(&mut e, raw, raw.len())?;
    let mut out = b"BL01".to_vec();
    let mut n = raw.len();
    while n > 127 { out.push(n as u8 | 128); n >>= 7; }
    out.push(n as u8);
    out.extend(crc::sum(raw).to_le_bytes());
    let log = e.log.take().unwrap_or_default();
    out.extend(e.finish());
    Ok((out, log))
}
