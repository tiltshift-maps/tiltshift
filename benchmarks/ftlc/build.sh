#!/bin/sh
# Run from the SDK root after building the patched MapLibre checkout.
set -eu
: "${MAPLIBRE_DIR:?set MAPLIBRE_DIR to the patched MapLibre checkout}"
fork=$(cd "$MAPLIBRE_DIR" && pwd)
test -s "$fork/dist/maplibre-gl.mjs"
test -s "$fork/dist/maplibre-gl-worker.mjs"
out=.cache/ftlc-preview
if [ "${FTLC_INTERACTION:-0}" = 1 ]; then out=.cache/ftlc-interaction; fi
mkdir -p .cache
work=$(mktemp -d .cache/ftlc-build.XXXXXX)
trap 'rm -rf "$work"' EXIT
cp -R src tsconfig.json benchmarks/ftlc/native benchmarks/ftlc/bootstrap.js benchmarks/ftlc/*.mjs "$work/"
git apply --directory="$work" benchmarks/ftlc/tiltshift.patch
if [ "${FTLC_INTERACTION:-0}" = 1 ]; then
  git apply --directory="$work" benchmarks/ftlc/interaction/sdk.patch
  if [ "${FTLC_MATCHER:-0}" = 1 ]; then
    sh benchmarks/ftlc/interaction/worker/matcher/build.sh
    node benchmarks/ftlc/interaction/worker/matcher/instrument.mjs "$work/src/world.ts"
  fi
fi
cp -R "$fork/native" "$work/fork"
if [ "${FTLC_PAINT:-0}" = 1 ]; then
  cp "$fork/.paint/painting.wasm" "$work/native/"
  grep -q setPaintingModule "$fork/dist/maplibre-gl.mjs" || exit 1
fi
(
  cd "$work"
  ../../node_modules/.bin/tsc --noEmit
  for script in build city frame labels mesh tiles; do sh "native/$script.sh"; done
  for module in z12 lines passes basemap lifecycle; do sh "fork/$module/build.sh"; done
  for module in z12/culling lines/upload passes/passes; do
    "${WASM_OPT:-wasm-opt}" -O3 --enable-tail-call --enable-multivalue --enable-bulk-memory \
      --enable-sign-ext --enable-nontrapping-float-to-int --enable-mutable-globals \
      "fork/$module.wasm" -o "native/${module#*/}.wasm"
  done
  cp fork/basemap/encoder.wasm fork/lifecycle/life.wasm native/
  node mesh-test.mjs
  node bundle.mjs
  cp "$fork/dist/"maplibre-gl*.mjs site/maplibre-webgpu/
  mv site/maplibre-webgpu/maplibre-gl.mjs site/maplibre-webgpu/engine.mjs
  cp register.mjs site/maplibre-webgpu/maplibre-gl.mjs
)
mkdir -p "$out"
cp -R "$work/site/." "$out/"
