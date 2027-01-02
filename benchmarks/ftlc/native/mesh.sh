#!/bin/sh
set -eu
cd "$(dirname "$0")"
set -- -O3 -mexec-model=reactor
for name in vertices mapping material prepare pack indexSource combine; do
 set -- "$@" "-Wl,--export=$name"
done
"${FTLC_WASM:-ftlc-wasm32-wasi}" "$@" mesh.cpp -o mesh-raw.wasm
"${WASM_OPT:-wasm-opt}" -O3 --enable-tail-call --enable-multivalue --enable-bulk-memory --enable-sign-ext --enable-nontrapping-float-to-int --enable-mutable-globals mesh-raw.wasm -o mesh.wasm
