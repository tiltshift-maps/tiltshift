#!/bin/sh
set -eu
cd "$(dirname "$0")"
set -- -O3 -mexec-model=reactor
for name in scores catalog camera indices capacity visible priorities schedule; do
    set -- "$@" "-Wl,--export=$name"
done
"${FTLC_WASM:-ftlc-wasm32-wasi}" "$@" frame.cpp -o frame.wasm
"${WASM_OPT:-wasm-opt}" -O3 --enable-tail-call --enable-multivalue --enable-bulk-memory --enable-sign-ext --enable-nontrapping-float-to-int --enable-mutable-globals frame.wasm -o frame-opt.wasm
