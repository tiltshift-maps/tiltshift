//! Learn src/prior.bin from canonical tiles.
//!   cargo run --release -- train FOLDER [LAMBDA]   replace the prior
//!   cargo run --release -- eval FOLDER             sizes, and check every file
//! FOLDER holds one folder per kind (0, 1, 2, 3 and paint) of BK01/BP01 files.
//! LAMBDA is what telling two contexts apart must save, in bits.
use std::sync::{Mutex, atomic::{AtomicUsize, Ordering}};
use tiltshift_pack::{encode, grid, lattice::Grid, packed::{self, Prior, normal}, rans::{Cdf, adapt, enc}, stream::{CONTEXTS, GROUPS}};

struct Tile { kind: String, name: String, raw: Vec<u8>, grid: Option<Grid> }
const RATES: [u8; 7] = [15, 3, 4, 5, 6, 7, 8];

fn tiles(root: &str) -> Vec<Tile> {
    let mut out = vec![];
    for kind in ["0", "1", "2", "3", "paint"] {
        let mut names: Vec<_> = std::fs::read_dir(format!("{root}/{kind}")).map(|d| d.map(|e| e.unwrap().path()).collect()).unwrap_or_default();
        names.sort();
        for p in names { out.push(Tile { kind: kind.into(), name: p.display().to_string(), raw: std::fs::read(&p).unwrap(), grid: None }); }
    }
    let grids = par(&out, |t| grid(&t.raw));
    for (t, g) in out.iter_mut().zip(grids) { t.grid = g; }
    out
}
fn par<T: Sync, R: Send>(v: &[T], f: impl Fn(&T) -> R + Sync) -> Vec<R> {
    let (next, out) = (AtomicUsize::new(0), Mutex::new((0..v.len()).map(|_| None).collect::<Vec<Option<R>>>()));
    std::thread::scope(|s| for _ in 0..6 { s.spawn(|| loop {
        let i = next.fetch_add(1, Ordering::Relaxed);
        if i >= v.len() { break; }
        let r = f(&v[i]);
        out.lock().unwrap()[i] = Some(r);
    }); });
    out.into_inner().unwrap().into_iter().map(Option::unwrap).collect()
}
fn flat() -> Prior { Prior { m: vec![normal(&[0; 16]); CONTEXTS], rate: vec![5; CONTEXTS], map: (0..CONTEXTS as u16).collect() } }

fn main() {
    let a: Vec<String> = std::env::args().collect();
    let fs = tiles(&a[2]);
    let mut p = Prior::read(packed::PRIOR, CONTEXTS).unwrap_or_else(flat);
    if a[1] == "train" {
        let lambda: f64 = a.get(3).map(|s| s.parse().unwrap()).unwrap_or(40000.);
        p = flat();
        for round in 0..3 {
            let logs = par(&fs, |f| { let r = encode(&f.raw, f.grid, &p, true).unwrap_or_else(|e| panic!("{} {e}", f.name)); (r.1.log, r.0.len()) });
            println!("round {round}: {}", logs.iter().map(|l| l.1).sum::<usize>());
            let mut n = vec![[0f64; 16]; CONTEXTS];
            for l in &logs { for &(c, s) in &l.0 { n[c as usize][s as usize] += 1.; } }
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
            // Measure each rate from the prior which will ship.
            let q = Prior::read(&data, CONTEXTS).unwrap();
            let costs = par(&logs, |l| {
                let mut t = vec![[0f32; 7]; k];
                let mut m: Vec<[Cdf; 7]> = q.m.iter().map(|m| [*m; 7]).collect();
                for &(c, s) in &l.0 {
                    let c = map[c as usize] as usize;
                    for (i, r) in RATES.iter().enumerate() {
                        let x = &mut m[c][i];
                        t[c][i] += enc::cost(x, s as usize);
                        adapt(x, s as usize, *r);
                    }
                }
                t
            });
            let mut total = 0f64;
            for c in 0..k {
                let mut t = [0f64; 7];
                for v in &costs { for i in 0..7 { t[i] += v[c][i] as f64; } }
                let b = (0..7).min_by(|&a, &b| t[a].total_cmp(&t[b])).unwrap();
                data[at + c] = RATES[b];
                total += t[b];
            }
            println!("  {k} models, estimate {:.0}", total / 8.);
            std::fs::write(concat!(env!("CARGO_MANIFEST_DIR"), "/../src/prior.bin"), &data).unwrap();
            p = Prior::read(&data, CONTEXTS).unwrap();
        }
    }
    let r = par(&fs, |f| {
        let v = encode(&f.raw, f.grid, &p, false).unwrap_or_else(|e| panic!("{} {e}", f.name)).0;
        assert!(packed::decode(&v, &p).unwrap_or_else(|e| panic!("{} {e}", f.name)) == f.raw, "{}", f.name);
        v.len()
    });
    for kind in ["0", "1", "2", "3", "paint", ""] {
        let v: Vec<_> = fs.iter().zip(&r).filter(|(f, _)| kind.is_empty() || f.kind == kind).collect();
        println!("{kind:6} {} files, {} to {}", v.len(), v.iter().map(|x| x.0.raw.len()).sum::<usize>(), v.iter().map(|x| *x.1).sum::<usize>());
    }
}

/// Merge contexts, smallest first, while telling them apart saves under lambda bits.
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
