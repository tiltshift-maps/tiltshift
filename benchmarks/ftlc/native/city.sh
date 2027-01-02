#!/bin/sh
set -eu
cd "$(dirname "$0")"
set -- -O3 -mexec-model=reactor
for name in frame result itemsPtr motionKeys operations additions placement render facades water mirror clipping chooseWall vote totals starts commands reserve; do
 set -- "$@" "-Wl,--export=$name"
done
"${FTLC_WASM:-ftlc-wasm32-wasi}" "$@" city.cpp -o city-raw.wasm
"${WASM_OPT:-wasm-opt}" -O3 --enable-tail-call --enable-multivalue --enable-bulk-memory --enable-sign-ext --enable-nontrapping-float-to-int --enable-mutable-globals city-raw.wasm -o city.wasm
