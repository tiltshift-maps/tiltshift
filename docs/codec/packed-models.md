# Packed landmarks

A published release also has two copies of each landmark model. `p/ID/CITY/landmarks/X.bkm` is the original, which is gzip and suits every browser. `l/1/ID/CITY/landmarks/X.bkm` holds the same model in about 30% fewer bytes. Nothing is lost: the decoder returns the original file byte for byte, so the mesh builder does not change.

## How it gets smaller

The unzipped file has points, colors and corners in separate columns. `wasm/src/solid.rs` walks them together, one triangle at a time. The first guess for a triangle or a point is what followed the last time the same few came before it. After that come relations to the corners nearby: the same height, the far side of a quad, the mirror image of an edge, a length used before. Two contexts share each important choice.

The rANS coder and the adaptive models are those of [packed tiles](packed.md). The prior in `wasm/src/solid.bin` is learned from 2,692 landmark files of every city except New York.

| Bytes | Contents |
|---|---|
| 0–3 | `BL01` |
| then | Size of the original file, as a varint |
| 4 | CRC-32 of the original file |
| rest | The rANS stream |

## Results

All 3,898 landmark files of the release from December 2026, against gzip:

| | Files | gzip | Packed |
|---|---|---|---|
| Small versions, New York | 602 | 2,127,514 B | 33% less |
| Small versions, all cities | 1,945 | 7,758,627 B | 33% less |
| Full versions, all cities | 1,953 | 15,804,084 B | 28% less |

38 files, such as the Golden Gate Bridge, would grow. They keep their original bytes.

Reading a small version takes about 0.5 ms on an M3 Max and a full one 1.6 ms. With Chrome slowed down six times, as a stand-in for a phone, that is 3.4 and 10 ms. Gzip needs a tenth of that. It happens in the worker.

## In the browser

The decoder is `wasm/models/`, a module apart from the one for tiles. The build zips it into `dist/models.bin`, 25 kB, next to `dist/mesh.bin`. Most views never fetch it.

The stream asks for it when all of these hold:

- The city has packed landmarks in a format that the SDK knows.
- The first ground is there and the camera is at rest.
- The [instant preview](../loading/instant.md) is gone. It shares its downloads with the map but has no reader, so it would fetch each landmark again.
- At least 48 landmarks still wait. A packed one saves 1.1 to 1.7 kB on average, so this many pay for the download about twice.
- Six downloads have come over the network, and they have not shown the link to be quick. On a quick link, unpacking takes a phone longer than the bytes it saves.

Until the worker has the module, and in every other case, landmarks come in the plain format. If the module is missing or a policy forbids it, that is all that happens. If a packed file can't be fetched or read, the stream fetches the original instead. After four of these it stops asking. A [dropped connection](../loading/pace.md#many-buildings-at-rest) counts once, however many downloads it takes along. This count is apart from the one for tiles.

A return visit costs some of this again. The browser cache then holds most landmarks only in the packed format, and the stream asks for plain ones until the reader is there. In a view of Midtown with 268 landmarks, whose first visit saves about 300 kB with the reader included, the next visit fetched 12 to 18 plain ones, 54 to 96 kB. If the link counts as quick from the start, the reader is never asked for, and all 251 came again, 1.02 MB. That happens once, since both copies are then in the cache.

## Publishing

`npm run tiles -- publish` packs every new landmark with `wasm/pack.wasm`, also in a release of models alone. Each result is decoded with the module that ships and compared before it is uploaded. `models` in the list of files, and in `store` of each `city.json`, says that every folder it names has these copies. If the previous release has none, or has another format, all landmarks are packed once more. SDKs that don't know the field ignore it.

## Changing it

**After any change to `solid.bin`, `solid.rs`, `pair.rs`, `rans.rs` or `lattice.rs` that alters the bytes, raise `MODELS` in `scripts/pack.mjs` and `src/tiles/store.ts`, and the magic word.** A test pins the output to catch this. Keep old folders under `l/`.

```sh
ALL=1 node --test tests/codec/packed-models.test.mjs   # every landmark
CHANNEL=chrome node tests/loading/packed-models.mjs    # damaged, missing and blocked, in a browser
# Learn a new prior from a list of paths
node tests/codec/corpus.mjs - < list.txt | (cd wasm/encoder && cargo run --release \
  --target "$(rustc -vV | sed -n 's/host: //p')" --bin train-models -- train ../src/solid.bin 6000)
npm run wasm
```
