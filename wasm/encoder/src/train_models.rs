//! Learn src/solid.bin from landmark files, or measure a prior.
//!   node ../../tests/codec/corpus.mjs FILE ... | cargo run --release --bin train-models -- train OUT [LAMBDA]
//!   ... | cargo run --release --bin train-models -- eval PRIOR     (`flat` for none)
//! Standard input holds the unzipped files: name and data, each after its
//! length as a u32. `eval` prints the size before and after, and decodes
//! everything.
use std::io::Read;
use std::sync::{Mutex, atomic::{AtomicUsize, Ordering}};
use tiltshift_pack::{models::encode, packed::{Prior, normal}, packed_models::decode, pair::mean, rans::{Cdf, adapt, enc}, solid::{CONTEXTS, GROUPS}};

struct Model { name: String, data: Vec<u8> }
const RATES: [u8; 7] = [15, 3, 4, 5, 6, 7, 8];

fn corpus() -> Vec<Model> {
    let mut all = vec![];
    std::io::stdin().read_to_end(&mut all).unwrap();
    let mut p = 0;
    let mut out = vec![];
    while p < all.len() {
        let mut part = || {
            let n = u32::from_le_bytes(all[p..p + 4].try_into().unwrap()) as usize;
            p += 4 + n;
            all[p - n..p].to_vec()
        };
        out.push(Model { name: String::from_utf8(part()).unwrap(), data: part() });
    }
    out
}
fn par<T: Sync, R: Send>(v: &[T], f: impl Fn(&T) -> R + Sync) -> Vec<R> {
    let (next, out) = (AtomicUsize::new(0), Mutex::new((0..v.len()).map(|_| None).collect::<Vec<Option<R>>>()));
    std::thread::scope(|s| for _ in 0..4 { s.spawn(|| loop {
        let i = next.fetch_add(1, Ordering::Relaxed);
        if i >= v.len() { break; }
        let r = f(&v[i]);
        out.lock().unwrap()[i] = Some(r);
    }); });
    out.into_inner().unwrap().into_iter().map(Option::unwrap).collect()
}
fn flat() -> Prior { Prior { m: vec![normal(&[0; 16]); CONTEXTS], rate: vec![5; CONTEXTS], map: (0..CONTEXTS as u16).collect() } }
fn pack(m: &Model, p: &Prior, log: bool) -> (Vec<u8>, Vec<(u16, u8)>) {
    encode(&m.data, p, log).unwrap_or_else(|e| panic!("{} {e}", m.name))
}

fn main() {
    let a: Vec<String> = std::env::args().collect();
    let all = corpus();
    if a[1] == "train" {
        let lambda: f64 = a.get(3).map(|s| s.parse().unwrap()).unwrap_or(4000.);
        let mut p = flat();
        for round in 0..3 {
            let logs = par(&all, |b| { let (v, log) = pack(b, &p, true); (log, v.len()) });
            eprintln!("round {round}: {}", logs.iter().map(|l| l.1).sum::<usize>());
            // A large file adapts by itself. Weigh it down so that small ones decide.
            let mut n = vec![[0f64; 16]; CONTEXTS];
            for l in &logs {
                let w = (3000. / l.1 as f64).min(1.);
                for &(c, s) in &l.0 { n[c as usize & 0x7fff][s as usize] += w; }
            }
            if round == 0 { for &(g, at, len) in GROUPS { eprintln!("  {g} {:.0}", n[at..at + len].iter().flatten().sum::<f64>()); } }
            let (map, sums) = merge(&n, lambda);
            let k = sums.len();
            let mut data = (k as u16).to_le_bytes().to_vec();
            data.extend(map.iter().map(|m| *m as u8));
            data.extend(map.iter().map(|m| (*m >> 8) as u8));
            let at = data.len();
            data.extend(vec![0u8; 17 * k]);
            for c in 0..k {
                let t: f64 = sums[c].iter().sum();
                for s in 0..16 {
                    let w = if t > 0. { (sums[c][s] / t * 65536.) as u32 } else { 0 };
                    let v = if w < 4 { 0 } else { (1..64).min_by_key(|v| (((4 + (v - 1) % 4) << ((v - 1) / 4)) as u32).abs_diff(w)).unwrap() };
                    data[at + k * (s + 1) + c] = v as u8;
                }
            }
            let q = Prior::read(&data, CONTEXTS).unwrap();
            let costs = par(&logs, |l| {
                let mut t = vec![[0f32; 7]; k];
                let mut m: Vec<[Cdf; 7]> = q.m.iter().map(|m| [*m; 7]).collect();
                for &(c, s) in &l.0 {
                    let c = map[c as usize & 0x7fff] as usize;
                    for (i, r) in RATES.iter().enumerate() {
                        t[c][i] += enc::cost(&m[c][i], s as usize);
                        adapt(&mut m[c][i], s as usize, *r);
                    }
                }
                let w = (3000. / l.1 as f32).min(1.);
                for t in t.iter_mut().flatten() { *t *= w; }
                t
            });
            for c in 0..k {
                let mut t = [0f64; 7];
                for v in &costs { for i in 0..7 { t[i] += v[c][i] as f64; } }
                data[at + c] = RATES[(0..7).min_by(|&a, &b| t[a].total_cmp(&t[b])).unwrap()];
            }
            eprintln!("  {k} models, {} bytes", data.len());
            std::fs::write(&a[2], &data).unwrap();
            p = Prior::read(&data, CONTEXTS).unwrap();
        }
        return;
    }
    let p = if a[2] == "flat" { flat() } else { Prior::read(&std::fs::read(&a[2]).unwrap(), CONTEXTS).unwrap() };
    if a[1] == "why" {
        // Bytes by kind of choice.
        let bits = par(&all, |b| {
            let (mut m, mut t) = (p.m.clone(), vec![(0usize, 0f64); GROUPS.len()]);
            let log = pack(b, &p, true);
            let mut coded = 0.;
            let mut first = None;
            for (c, s) in log.1 {
                let (k, s) = (p.map[c as usize & 0x7fff] as usize, s as usize);
                if c > 0x7fff { first = Some(k); continue; }
                let g = GROUPS.iter().position(|g| (g.1..g.1 + g.2).contains(&(c as usize))).unwrap();
                let v = match first { Some(a) => enc::cost(&mean(&m[a], &m[k]), s), None => enc::cost(&m[k], s) } as f64;
                t[g].0 += 1;
                t[g].1 += v;
                coded += v;
                if let Some(a) = first.take() { adapt(&mut m[a], s, p.rate[a]); }
                adapt(&mut m[k], s, p.rate[k]);
            }
            (t, log.0.len() as f64 * 8. - coded)
        });
        for (i, g) in GROUPS.iter().enumerate() {
            println!("{:8} {:9} choices {:9.0} bytes", g.0, bits.iter().map(|b| b.0[i].0).sum::<usize>(), bits.iter().map(|b| b.0[i].1).sum::<f64>() / 8.);
        }
        println!("raw bits and headers {:.0} bytes", bits.iter().map(|b| b.1).sum::<f64>() / 8.);
        return;
    }
    let packed = par(&all, |b| pack(b, &p, false).0);
    let start = std::time::Instant::now();
    for (m, v) in all.iter().zip(&packed) {
        assert!(decode(v, &p).unwrap_or_else(|e| panic!("{} {e}", m.name)) == m.data, "{}", m.name);
        println!("{}\t{}\t{}", m.name, m.data.len(), v.len());
    }
    eprintln!("{} models, {} to {} bytes, decoded and compared in {:.0} ms on one thread", all.len(), all.iter().map(|m| m.data.len()).sum::<usize>(),
        packed.iter().map(|v| v.len()).sum::<usize>(), start.elapsed().as_secs_f64() * 1000.);
}

/// As in train.rs, for the contexts of solid.rs.
fn merge(n: &[[f64; 16]], lambda: f64) -> (Vec<u16>, Vec<[f64; 16]>) {
    let bits = |a: &[f64; 16]| { let t: f64 = a.iter().sum(); a.iter().filter(|v| **v > 0.).map(|v| v * (t / v).log2()).sum::<f64>() };
    let plus = |a: &[f64; 16], b: &[f64; 16]| { let mut c = *a; for i in 0..16 { c[i] += b[i]; } c };
    let mut map = vec![0u16; CONTEXTS];
    let mut out = vec![];
    for &(_, at, len) in GROUPS {
        let mut v: Vec<(Vec<usize>, [f64; 16], f64)> = (at..at + len).filter(|&c| n[c].iter().sum::<f64>() > 0.).map(|c| (vec![c], n[c], bits(&n[c]))).collect();
        let mut done = vec![];
        while !v.is_empty() {
            let j = (0..v.len()).min_by(|&a, &b| v[a].1.iter().sum::<f64>().total_cmp(&v[b].1.iter().sum::<f64>())).unwrap();
            let x = v.swap_remove(j);
            let best = v.iter().enumerate().map(|(i, y)| (i, bits(&plus(&x.1, &y.1)) - x.2 - y.2)).min_by(|a, b| a.1.total_cmp(&b.1));
            match best {
                Some((i, d)) if d < lambda => { let y = &mut v[i]; y.0.extend(x.0); y.1 = plus(&y.1, &x.1); y.2 = bits(&y.1); }
                _ => done.push(x),
            }
        }
        done.sort_by(|a, b| b.1.iter().sum::<f64>().total_cmp(&a.1.iter().sum::<f64>()));
        let base = out.len() as u16;
        for c in at..at + len { map[c] = base; }
        if done.is_empty() { out.push([1.; 16]); }
        for (i, d) in done.into_iter().enumerate() { for c in d.0 { map[c] = base + i as u16; } out.push(d.1); }
    }
    (map, out)
}
