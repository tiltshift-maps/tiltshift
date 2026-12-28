#!/bin/sh
set -eu
cd "$(dirname "$0")"
out=../../../../../.cache/ftlc-interaction/worker
mkdir -p "$out"
"${FTLC_WASM:-ftlc-wasm32-wasi}" -O3 -mexec-model=reactor -Wl,--export=buffer -Wl,--export=size -Wl,--export=match match.cpp -o "$out/match-raw.wasm"
"${WASM_OPT:-wasm-opt}" -O3 --enable-tail-call --enable-multivalue --enable-bulk-memory --enable-sign-ext --enable-nontrapping-float-to-int --enable-mutable-globals "$out/match-raw.wasm" -o "$out/match.wasm"
