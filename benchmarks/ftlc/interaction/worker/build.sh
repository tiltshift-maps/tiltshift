#!/bin/sh
set -eu
cd "$(dirname "$0")"
out=../../../../.cache/ftlc-interaction/worker
mkdir -p "$out"
"${FTLC_WASM:-ftlc-wasm32-wasi}" -O3 -mexec-model=reactor -Wl,--export=tick -Wl,--export=immediate -Wl,--export=fraction -Wl,--export=interpolate pacing.cpp -o "$out/raw.wasm"
"${WASM_OPT:-wasm-opt}" -O3 --enable-tail-call --enable-multivalue --enable-bulk-memory --enable-sign-ext --enable-nontrapping-float-to-int --enable-mutable-globals "$out/raw.wasm" -o "$out/pacing.wasm"
