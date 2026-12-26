//! Tile decoder and mesh builder for the Tiltshift worker. This file is the
//! edge to src/wasm.ts: raw addresses become slices here and nowhere else.
//!
//! The host calls `setup` and `start` once for a city, then `reserve` and one
//! of `decode`, `overview` and `model` for every file. Results stay valid until the next `reserve`.
#![no_std]
#![deny(unsafe_op_in_unsafe_fn)]

extern crate alloc;

mod arena;
mod cluster;
mod earcut;
mod fixtures;
mod heights;
mod lattice;
mod math;
mod mesh;
mod model;
mod overview;
mod packed;
mod rans;
mod stream;
mod terrain;
mod tile;
mod unpack;

use alloc::boxed::Box;
use arena::{Arena, Buf};
use core::cell::Cell;
use core::slice;
use mesh::Point;
use packed::Prior;
use terrain::Relief;
use tile::{Mask, Tile};

#[panic_handler]
fn panic(_: &core::panic::PanicInfo) -> ! {
    core::arch::wasm32::unreachable()
}

/// Cosine and sine of every angle a tile can ask for, from the host's own
/// Math. Engines differ in the last bit, and this keeps the port exact.
#[repr(C)]
pub struct Trig {
    /// 256 steps of half a turn.
    pub turn: [Point; 256],
    pub seed: [Point; 256],
    /// Around a rooftop tank: mid-sides, corners, and slices of its base.
    pub side: [Point; 14],
    pub corner: [Point; 15],
    pub slice: [Point; 15],
    /// 256 steps up to half a turn, for the towers of an overview.
    pub half: [Point; 256],
}

/// What outlives a tile.
#[derive(Clone, Copy)]
pub struct State {
    /// Terrain at level 0, level 1 and the finer levels.
    relief: [Option<Relief>; 3],
    /// Ascending.
    ways: &'static [u32],
    trig: &'static Trig,
    prior: Option<&'static Prior>,
}

struct Global<T>(Cell<T>);
// SAFETY: the module is built without threads.
unsafe impl<T> Sync for Global<T> {}

static ARENA: Arena = Arena::new();
static STATE: Global<Option<&'static State>> = Global(Cell::new(None));
/// Where tiles start.
static BASE: Global<usize> = Global(Cell::new(0));

/// Room for the input of `start`. Frees everything else.
#[unsafe(no_mangle)]
pub extern "C" fn setup(bytes: usize) -> *mut u8 {
    STATE.0.set(None);
    // SAFETY: the state was the only reference into the arena between calls.
    unsafe { ARENA.rewind(0) };
    ARENA.slice::<u8>(bytes).as_mut_ptr()
}

/// Input: x, y, step, width, height, scale, ways, patches as f64, then Trig,
/// ways as u32, heights as i16, a u16 per cell with detail and the patches.
/// Zero width means no terrain.
/// # Safety
/// `at` must come from the last `setup`, with that many bytes filled in.
#[unsafe(no_mangle)]
pub unsafe extern "C" fn start(at: *const u8) {
    // SAFETY: the host wrote this layout. The block is aligned to 16 bytes.
    let (head, trig) = unsafe { (*at.cast::<[f64; 8]>(), &*at.add(64).cast::<Trig>()) };
    let [x, y, step, width, height, scale, ways, patches] = head;
    let (cells, ways, patches) = ((width * height) as usize, ways as usize, patches as usize);
    let mut at = unsafe { at.add(64 + size_of::<Trig>()) };
    let ways = unsafe { slice::from_raw_parts(at.cast::<u32>(), ways) };
    at = unsafe { at.add(size_of_val(ways)) };
    let values = unsafe { slice::from_raw_parts(at.cast::<i16>(), cells) };
    at = unsafe { at.add(size_of_val(values)) };
    let index = unsafe { slice::from_raw_parts(at.cast::<u16>(), if scale > 0.0 { cells } else { 0 }) };
    at = unsafe { at.add(size_of_val(index)) };
    let patches = unsafe { slice::from_raw_parts(at.cast::<i16>(), patches) };
    let full = (cells > 0).then(|| Relief::new([x, y, step, width, height, scale], values, index, patches));
    let relief = [full.map(|r| r.overview(&ARENA)), full.map(Relief::plain), full];
    let mut state = Buf::with_capacity(&ARENA, 1);
    let prior = Prior::read(packed::PRIOR, stream::CONTEXTS).map(|p| &*Box::leak(Box::new(p)));
    state.push(State { relief, ways, trig, prior });
    STATE.0.set(Some(&state.finish()[0]));
    BASE.0.set(ARENA.mark());
}
/// Room for the input of `decode`. Ends the previous result.
#[unsafe(no_mangle)]
pub extern "C" fn reserve(bytes: usize) -> *mut u8 {
    // SAFETY: the host has copied what it wanted from the last tile.
    unsafe { ARENA.rewind(BASE.0.get()) };
    ARENA.slice::<u8>(bytes).as_mut_ptr()
}

/// Everything the host needs to know about a tile. Pairs are an address and
/// a number of items. src/wasm.ts reads this by position.
#[repr(C)]
#[derive(Clone, Copy)]
struct Output {
    field: [f64; 4],
    field_size: [u32; 2],
    field_values: *const u16,
    vertices: [u32; 2],
    indices: [u32; 2],
    index_bytes: u32,
    clusters: [u32; 2],
    water: [u32; 2],
    labels: [u32; 2],
    objects: [[u32; 2]; 8],
    buildings: u32,
    panes: u32,
    compact: u32,
    /// Indices of the ground in an overview.
    ground: u32,
    wires: [u32; 2],
    owners: [u32; 2],
    spans: [u32; 2],
}

#[unsafe(no_mangle)]
pub extern "C" fn output_words() -> usize {
    size_of::<Output>() / 4
}
fn span<T>(s: &[T]) -> [u32; 2] {
    [s.as_ptr() as u32, s.len() as u32]
}

/// Input: masks as f64 (layers, corners, then x y for each corner), then the
/// tile. Returns an `Output`, or zero for a tile it does not accept.
/// # Safety
/// `at` must come from the last `reserve`, with that many bytes filled in.
#[unsafe(no_mangle)]
pub unsafe extern "C" fn decode(at: *const u8, mask_words: usize, bytes: usize) -> *const u8 {
    let Some(state) = STATE.0.get() else { return core::ptr::null() };
    // SAFETY: the host wrote this layout. The block is aligned to 16 bytes.
    let mut words = unsafe { slice::from_raw_parts(at.cast::<f64>(), mask_words) };
    let input = unsafe { slice::from_raw_parts(at.add(8 * mask_words), bytes) };
    let mut masks = Buf::new(&ARENA);
    while let [layers, corners, rest @ ..] = words {
        let (ring, tail) = rest.split_at(2 * *corners as usize);
        masks.push(Mask::new(*layers as u32, ring.as_chunks().0));
        words = tail;
    }
    emit(tile::decode(&ARENA, state, &masks, input))
}
/// The canonical commands of a packed tile, as an address and a length, or
/// zero. A release compares them with the original before it goes out.
/// # Safety
/// As for `decode`.
#[unsafe(no_mangle)]
pub unsafe extern "C" fn unpack(at: *const u8, bytes: usize) -> *const u32 {
    let Some(prior) = STATE.0.get().and_then(|s| s.prior) else { return core::ptr::null() };
    // SAFETY: the host wrote this layout.
    let input = unsafe { slice::from_raw_parts(at, bytes) };
    let Ok(raw) = packed::decode(input, prior) else { return core::ptr::null() };
    let mut out = Buf::with_capacity(&ARENA, 2);
    for v in span(raw.leak()) {
        out.push(v);
    }
    out.finish().as_ptr()
}
/// A city-wide mesh. Input: the unzipped file. Output as for `decode`.
/// # Safety
/// As for `decode`.
#[unsafe(no_mangle)]
pub unsafe extern "C" fn overview(at: *const u8, bytes: usize) -> *const u8 {
    let Some(state) = STATE.0.get() else { return core::ptr::null() };
    // SAFETY: the host wrote this layout.
    let input = unsafe { slice::from_raw_parts(at, bytes) };
    emit(overview::decode(&ARENA, state.trig, input))
}
/// A landmark. Input: its position as f64, then the unzipped file. Output as
/// for `decode`.
/// # Safety
/// As for `decode`.
#[unsafe(no_mangle)]
pub unsafe extern "C" fn model(at: *const u8, bytes: usize) -> *const u8 {
    let Some(state) = STATE.0.get() else { return core::ptr::null() };
    // SAFETY: the host wrote this layout. The block is aligned to 16 bytes.
    let position = unsafe { *at.cast::<mesh::Vec3>() };
    let input = unsafe { slice::from_raw_parts(at.add(size_of::<mesh::Vec3>()), bytes) };
    emit(model::decode(&ARENA, state, position, input))
}

fn emit(result: Option<Tile>) -> *const u8 {
    let Some(t) = result else { return core::ptr::null() };
    let mut out = Buf::with_capacity(&ARENA, 1);
    let f = t.field.as_ref();
    out.push(Output {
        field: f.map_or([0.0; 4], |f| [f.x, f.y, f.step, f.top]),
        field_size: f.map_or([0; 2], |f| [f.width as u32, f.height as u32]),
        field_values: f.map_or(core::ptr::null(), |f| f.values.as_ptr()),
        vertices: span(t.packed.verts),
        indices: [t.packed.indices as u32, t.packed.count],
        index_bytes: if t.packed.narrow { 2 } else { 4 },
        clusters: span(t.packed.clusters),
        water: span(t.water),
        labels: span(t.labels),
        objects: t.objects.map(span),
        buildings: t.buildings,
        panes: t.panes as u32 * 3,
        compact: t.compact as u32,
        ground: t.ground,
        wires: span(t.wires),
        owners: f.map_or([0; 2], |f| span(f.owners)),
        spans: span(t.spans),
    });
    out.finish().as_ptr().cast()
}
