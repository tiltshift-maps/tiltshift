#!/bin/sh
set -eu
cd "$(dirname "$0")"
set -- -O3 -mexec-model=reactor
for name in plan metadata frustum bounds output boundary; do
 set -- "$@" "-Wl,--export=$name"
done
"${FTLC_WASM:-ftlc-wasm32-wasi}" "$@" draw.cpp -o raw.wasm
"${WASM_OPT:-wasm-opt}" -O3 --enable-tail-call --enable-multivalue --enable-bulk-memory --enable-sign-ext --enable-nontrapping-float-to-int --enable-mutable-globals raw.wasm -o draw.wasm
