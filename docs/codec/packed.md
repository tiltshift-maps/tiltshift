# Packed tiles

A published release has two copies of each tile. `p/ID/CITY/3/0_0.bkt` is the original, which is gzip and suits every browser. `k/1/ID/CITY/3/0_0.bkt` holds the same tile in about 41% fewer bytes. Only the WebAssembly decoder reads it. Nothing is lost: the decoder returns the original commands byte for byte.

## How it gets smaller

Gzip looks for repeated bytes. City geometry rarely repeats exactly, but it follows habits, and the module knows them before the first tile arrives.

- **Shared statistics.** `wasm/src/prior.bin` holds 403 small models, learned from all 21,004 tiles of New York, Boston and San Francisco. They say how likely each kind of command, roof, height step, street width or tree size is after what came before. It is 14 KB zipped and part of the module, so no tile has to repeat it. The models keep adapting within a tile.
- **Geometry as context.** Corners are predicted from the previous edges of the same outline: right angles, parallel sides and closing edges cost few bits. Points shared with a neighbour are named instead of repeated.
- **An entropy coder.** Every choice goes into one rANS stream, at a fraction of a bit where the model is sure.

The model was tested on cities it had not seen. Trained on two of the three, it still made the third 37 to 39% smaller, so a new city does not need a new model.

Landmarks have [a format and a decoder of their own](packed-models.md). Terrain and the overview stay gzip.

## The file

| Bytes | Contents |
|---|---|
| 0–8 | `BK03` or `BP03`, level, column and row, as in the unzipped `BK01` |
| then | Size of the original commands, as a varint |
| 4 | CRC-32 of the original commands |
| rest | The rANS stream |

`wasm/src/stream.rs` walks the commands. The encoder runs the same code, so the two can't drift apart. Arithmetic on doubles is limited to operations with one exact result on every machine.

## In the browser

The stream uses the originals until the worker says the module is ready, so the first picture never waits for it. After that it asks for packed tiles. If one can't be fetched or read for any reason, the stream fetches the original instead. After four of these it stops asking. A [dropped connection](../loading/pace.md#many-buildings-at-rest) counts once. A `tiles` folder without `store.packed` in its `city.json`, such as a local one, works as before. So does one with a `format` that the SDK doesn't know.

## Publishing

`npm run tiles -- publish`, and so `npm run release`, packs every new tile with `wasm/pack.wasm`. No Rust is needed. Each result is decoded with the module that ships and compared before it is uploaded. A file that would not shrink keeps its original bytes. `packed` in the list of files says that every folder it names has packed copies. If the previous release has none, or has another format, all tiles are packed once more.

## Changing it

A file only decodes with the prior and the model that made it. **After any change to `prior.bin`, `stream.rs`, `rans.rs`, `lattice.rs` or `packed.rs` that alters the bytes, raise `FORMAT` in `scripts/pack.mjs` and `src/tiles/store.ts`, and the magic word.** SDKs from before the change then use the originals. A test pins the output to catch this. Keep old folders under `k/`, since open pages and older SDKs read them.

```sh
cd wasm/encoder
# Learn a new prior from a folder of unzipped tiles, 0/ to 3/ and paint/
cargo run --release --target "$(rustc -vV | sed -n 's/host: //p')" --bin train -- train FOLDER
cd ../.. && npm run wasm
ALL=1 node --test tests/codec/packed.test.mjs   # every tile, a few minutes
```
