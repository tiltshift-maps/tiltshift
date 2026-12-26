// rustc --edition=2021 -C opt-level=2 scripts/tile-scan.rs
// NUL-separated path, SHA-256 and byte count. Node owns ordering and pin checks.
use std::fs;
use std::io::{self, Write};
use std::path::{Path, PathBuf};
use std::sync::atomic::{AtomicUsize, Ordering};
use std::thread;

#[cfg(target_os = "linux")]
#[link(name = "crypto")]
extern "C" {
    fn SHA256(data: *const u8, size: usize, out: *mut u8) -> *mut u8;
}

#[cfg(target_os = "macos")]
extern "C" {
    fn CC_SHA256(data: *const u8, size: u32, out: *mut u8) -> *mut u8;
}

fn digest(bytes: &[u8]) -> io::Result<[u8; 32]> {
    let mut out = [0; 32];
    // Both system APIs read exactly size bytes, write 32 bytes into out and
    // retain neither pointer. Never truncate CommonCrypto's 32-bit length.
    #[cfg(target_os = "macos")]
    let result = unsafe {
        CC_SHA256(
            bytes.as_ptr(),
            bytes
                .len()
                .try_into()
                .map_err(|_| io::Error::other("oversized tile"))?,
            out.as_mut_ptr(),
        )
    };
    #[cfg(target_os = "linux")]
    let result = unsafe { SHA256(bytes.as_ptr(), bytes.len(), out.as_mut_ptr()) };
    if result.is_null() {
        return Err(io::Error::other("SHA-256 failed"));
    }
    Ok(out)
}

fn collect(dir: &Path, files: &mut Vec<PathBuf>) -> io::Result<()> {
    for entry in fs::read_dir(dir)? {
        let entry = entry?;
        let path = entry.path();
        let name = entry.file_name();
        let name = name
            .to_str()
            .ok_or_else(|| io::Error::other("non-UTF8 path"))?;
        if name.starts_with('.') {
            continue;
        }
        let kind = entry.file_type()?;
        if kind.is_symlink() || name.contains('\\') {
            return Err(io::Error::other("use Node path handling"));
        }
        if kind.is_dir() {
            collect(&path, files)?;
        } else if kind.is_file() {
            files.push(path);
        }
    }
    Ok(())
}

fn scan(root: &Path) -> io::Result<()> {
    let mut files = Vec::new();
    collect(root, &mut files)?;
    let next = AtomicUsize::new(0);
    let count = thread::available_parallelism()?
        .get()
        .clamp(2, 12)
        .min(files.len());
    thread::scope(|scope| {
        let mut workers = Vec::new();
        for _ in 0..count {
            workers.push(scope.spawn(|| -> io::Result<Vec<u8>> {
                let mut rows = Vec::new();
                while let Some(path) = files.get(next.fetch_add(1, Ordering::Relaxed)) {
                    let bytes = fs::read(path)?;
                    let hash = digest(&bytes)?;
                    rows.extend_from_slice(
                        path.strip_prefix(root)
                            .unwrap()
                            .as_os_str()
                            .as_encoded_bytes(),
                    );
                    rows.push(0);
                    for byte in hash {
                        let hex = b"0123456789abcdef";
                        rows.push(hex[(byte >> 4) as usize]);
                        rows.push(hex[(byte & 15) as usize]);
                    }
                    write!(rows, "\0{}\0", bytes.len())?;
                }
                Ok(rows)
            }));
        }
        let mut out = io::stdout().lock();
        for worker in workers {
            out.write_all(&worker.join().unwrap()?)?;
        }
        out.flush()
    })
}

fn main() -> io::Result<()> {
    scan(Path::new(&std::env::args_os().nth(1).expect("tile folder")))
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn system_sha256_matches_standard_vectors() {
        for (bytes, expected) in [
            (
                &b""[..],
                "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
            ),
            (
                &b"abc"[..],
                "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad",
            ),
        ] {
            let hex: String = digest(bytes)
                .unwrap()
                .iter()
                .map(|b| format!("{b:02x}"))
                .collect();
            assert_eq!(hex, expected);
        }
    }

    #[test]
    fn missing_directory_is_an_error() {
        let mut files = Vec::new();
        let path = std::env::current_exe().unwrap().join("missing");
        assert!(collect(&path, &mut files).is_err());
    }
}
