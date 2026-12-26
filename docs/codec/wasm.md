# The WebAssembly tile decoder

The worker builds city tiles, overviews and landmark models in Rust, compiled to `wasm/mesh.wasm`. `src/wasm.ts` is the host side. One call takes an unzipped file, with the masks of a tile or the position of a model, and returns every final buffer. Terrain, replaced roads and the sine tables are uploaded once per city.

The module is also the only reader of [packed tiles](packed.md), the smaller copies of a published release. `wasm/encoder/` holds the matching encoder, compiled to `wasm/pack.wasm`. [Packed landmarks](packed-models.md) have a module of their own, `wasm/models/`, since most views don't need it.

`src/decode.ts` stays the reference. The worker uses it until the module has loaded, when WebAssembly or SIMD is missing, when a page's CSP blocks compilation, after a trap, and for any file the module turns down. It also words the error for a malformed file. After three traps in a row the next 50 files go straight to TypeScript, and then the module gets another try.

## Loading

The build zips the module into `dist/mesh.bin`, next to the SDK. TypeScript builds the first meshes. The stream asks for the module once there is a map and nothing on the wire, so either the view is complete or decoding is what holds it up. The worker then checks that the browser accepts WebAssembly with SIMD, and fetches the file. Inside the worker script it would add 76 KB to the startup path and delay the first map. It is zipped like the tiles because many hosts don't compress WebAssembly. The worker accepts a plain module too.

The SDK finds it with `new URL('./mesh.bin',import.meta.url)`, which Vite, Rollup and webpack are meant to turn into an asset. A bundler that leaves the address alone, such as esbuild, needs a copy beside its output. If the file is missing, or if `connect-src` doesn't allow it, the map looks the same and TypeScript carries on for that session.

A strict CSP needs `'wasm-unsafe-eval'` in the policy that covers the worker. Without it the module isn't downloaded, though the browser may log a violation.

## Changing it

You need Rust 1.90.0 with the `wasm32-unknown-unknown` target only to edit `wasm/`. Change the TypeScript and the Rust together, then run the following. A new mask layer has to be added to `layers` in `src/wasm.ts` and to the cuts in `wasm/src/`. The build fails on a layer without a bit.

```sh
npm run wasm             # rebuild the three binaries and wasm/mesh.sha256
npm run wasm -- --check  # compare them with a fresh build
FUZZ=20000 node --test tests/codec/*.test.mjs
npm run build && BROWSER=webkit node tests/codec/browser.mjs
```

`npm test` compares real, random and damaged files in both decoders, bit for bit. It checks the digests of the source and the binary everywhere, and rebuilds the binary where that compiler is installed. The last command runs the worker in a real browser under three policies, compares with TypeScript in Node, and makes the module run out of memory to see it recover.

## Memory

Each tile starts at the same address, so memory is reused. Linear memory can't shrink. After a tile that leaves it above 32 MB, the worker drops the instance and opens a new one from the compiled module. The module can never exceed 256 MB. Past that it traps, and TypeScript takes the tile.
