# Opt-in WebGPU rendering trial

This experiment builds the combined Tiltshift and MapLibre implementation into
`.cache/ftlc-preview`. It leaves the normal build, SDK entry points and deployed
map unchanged. Use a separate checkout of MapLibre and keep the existing SDK
checkout on the integrated SDK revision. The patches target main at bfe0fa1d5
with model bundling. When reviewing PR 462 use GitHub's test merge ref
`refs/pull/462/merge` in a separate worktree. The original PR base predates
the SDK changes. Keep generated binaries out of Git.

For the desktop **Worker + FTLC** comparison, continue through the
[interaction build](interaction/README.md) and [worker guide](interaction/worker/README.md).
The baseline commands below only build the earlier rendering trial.

## Build

1. Follow the rebuild instructions in [the vendor notes](../../vendor/maplibre-webgpu/README.md)
   through the vendor patch series on upstream 09dcd1c14. In that checkout,
   apply this directory's `maplibre.patch` with `git apply`. It adds the
   experimental fork changes after the vendored terrain commit ead176efe.
   Run the vendor dependency setup, then `npm run codegen`, `npm run build-css`
   and `npm run build-prod`. Keep the source, worker and main bundle together.
2. In the SDK root, use the existing npm dependencies and built city tiles.
   Run `npm run build`. Set MAPLIBRE_DIR to the absolute path of the patched
   MapLibre checkout. Set FTLC_WASM to the absolute path to the FTLC 0.4.26
   wasm32-wasi cross compiler and WASM_OPT to Binaryen 123's wasm-opt.
3. Run the following from the SDK root.

```sh
sh benchmarks/ftlc/build.sh
node benchmarks/ftlc/compare.mjs 3
node benchmarks/ftlc/preview.mjs
```

The build applies `tiltshift.patch` to a temporary copy of SDK sources, checks
TypeScript, compiles the reactors and runs 64 mesh tests. The preview serves
only on loopback. Append `&noFTLC` to the printed URL to test the fallbacks.
The browser comparison requires Google Chrome with WebGPU. It rotates the
stock host, the candidate without FTLC and the combined build through a
two-second Z17 to Z11 Midtown zoom. It asserts backend and native path activity.
The disabled case also disables dependent paths like worker downloads.

## What to review

- The MapLibre patch includes C++ pass ordering, vector upload planning, pooled
  WebGPU resources, worker line packing and draw-state changes. WebGPU handles
  and command submission stay in the browser. The tile upload budget is a soft
  3 ms cap, not a deadline for a whole frame.
- The SDK patch and native sources cover city planning, mesh preparation,
  projection, label filtering, selection and request ordering. Same-origin
  model transfers can use a dedicated worker. Moving labels retain Canvas
  painting. The preview registers the kernels before creating the map.
- The later persistent model handles, shared upload pages and recorded render
  bundles are excluded. They did not consistently improve the median.

## Measurements and limits

In the earlier six-round Chrome lab at 1440 × 900 with local city tiles and
live OpenFreeMap, full synchronous MapLibre render time fell from 2.40 to
2.00 ms p50 and 5.50 to 4.70 ms p95. The two builds contributed 3,681 and
3,664 moving frames across zooms and two drag routes. Median render-start
interval stayed at 16.7 ms. The short comparison above covers first zoom only.
Network requests overlap rendering. Neither metric measures screen presentation.

The lab compared paired fixtures on Chrome. WebGPU had 1,648 nonblank exact
matches, 125 blank and 88 inconclusive due to errors. WebGL had 1,726 exact,
six terrain differences of 1–14 pixels, 50 blank and 90 with errors.
Repeating the original also produced terrain variation. These measurements
do not certify feature parity across browsers. The local synchronous loader,
extra payload, device loss, CSP, mobile behavior, long-term memory use and
the unresolved fixtures need review before any production integration.
