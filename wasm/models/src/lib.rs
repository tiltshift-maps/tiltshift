//! The reader of packed landmarks. A page fetches this as dist/models.bin once
//! it has many of them ahead, so it holds nothing else. src/models.ts is the
//! host side. The mesh decoder takes the file that comes out.
#![no_std]
#![deny(unsafe_op_in_unsafe_fn)]

extern crate alloc;

#[path = "../../src/arena.rs"]
#[allow(dead_code)]
mod arena;
#[path = "../../src/lattice.rs"]
#[allow(dead_code)]
mod lattice;
#[path = "../../src/math.rs"]
#[allow(dead_code)]
mod math;
#[path = "../../src/packed.rs"]
#[allow(dead_code)]
mod packed;
#[path = "../../src/packed_models.rs"]
mod packed_models;
#[path = "../../src/pair.rs"]
#[allow(dead_code)]
mod pair;
#[path = "../../src/rans.rs"]
mod rans;
#[path = "../../src/solid.rs"]
mod solid;
#[path = "../../src/stream.rs"]
#[allow(dead_code)]
mod stream;

use alloc::boxed::Box;
use arena::Arena;
use core::cell::Cell;
use core::slice;
use packed::Prior;

#[panic_handler]
fn panic(_: &core::panic::PanicInfo) -> ! {
    core::arch::wasm32::unreachable()
}

/// The prior, and where the memory of a file starts.
struct State(Cell<Option<(&'static Prior, usize)>>);
// SAFETY: the module is built without threads.
unsafe impl Sync for State {}

static ARENA: Arena = Arena::new();
static STATE: State = State(Cell::new(None));

/// Room for a packed file. Ends the previous result.
#[unsafe(no_mangle)]
pub extern "C" fn reserve(bytes: usize) -> *mut u8 {
    if let Some((_, base)) = STATE.0.get() {
        // SAFETY: the host has copied what it wanted from the last file.
        unsafe { ARENA.rewind(base) };
    } else if let Some(prior) = packed_models::prior() {
        STATE.0.set(Some((Box::leak(Box::new(prior)), ARENA.mark())));
    }
    ARENA.slice::<u8>(bytes).as_mut_ptr()
}
/// The original file, as an address and a length, or zero for a damaged one.
/// # Safety
/// `at` must come from the last `reserve`, with that many bytes filled in.
#[unsafe(no_mangle)]
pub unsafe extern "C" fn restore(at: *const u8, bytes: usize) -> *const u32 {
    let Some((prior, _)) = STATE.0.get() else { return core::ptr::null() };
    // SAFETY: the host wrote this layout.
    let input = unsafe { slice::from_raw_parts(at, bytes) };
    let Ok(raw) = packed_models::decode(input, prior) else { return core::ptr::null() };
    let raw = raw.leak();
    let out = ARENA.slice::<u32>(2);
    out.copy_from_slice(&[raw.as_ptr() as u32, raw.len() as u32]);
    out.as_ptr()
}
