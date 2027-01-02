#!/bin/sh
set -eu
FTLC_INTERACTION=1 sh benchmarks/ftlc/build.sh
node benchmarks/ftlc/interaction/verify-plan.mjs
