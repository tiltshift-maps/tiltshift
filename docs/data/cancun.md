# Cancún regional survey

This proposal covers a 40.96 × 53.248 km frame in Quintana Roo. The survey includes Cancún, the hotel strip, the airport, and parts of Isla Mujeres and Puerto Morelos. The hosted catalog and the default SDK download stay unchanged. The [source register](../../surveys/cancun/source.json) records the terms, credits and exact SHA-256 for each proposed input. New data approvals remain with the maintainers.

## Local reproduction

Use the repository compiler environment with Python 3.13 and the locked model and geography dependencies. Put the 31 original files in a fresh cache's raw directory with the exact file names under each sha256 entry. These are the input URLs in the register, including query parameters for the CEM download. Preserve the original archives. Keep the cache, generated catalog, source archives and map output outside Git.

```sh
export TILTSHIFT_CACHE="$PWD/.cache/cun-build"
export TILTSHIFT_OUT="$PWD/.cache/cun-pack"
mkdir -p "$TILTSHIFT_CACHE/raw"
# Populate raw from the register before building.
npm run model -- sources
.venv/bin/python compiler/cancun_region.py --check
.venv/bin/python tests/data/test_cancun.py
.venv/bin/python compiler/cancun_region.py --fresh
.venv/bin/python compiler/cancun_region.py --audit
```

The first command checks standard cities. The regional check reads each survey source before running any recipe. The fresh build verifies the input fingerprints, extracts features, builds both detail levels and four tile levels, grades the terrain, and writes the candidate catalog to the chosen output. The audit checks every full-detail building command and receipt against the archive index and committed coverage. Reuse cached intermediates only when the register and extraction code are unchanged.

For a staged rebuild, run compiler/cancun_inputs.py and compiler/cancun_coast.py in order after the source gates. Then run compiler/cancun_region.py without --fresh. The first step verifies the raw files. To test repeatability, rebuild in separate output and cache directories with the same raw inputs and compare hashes of all files in both output trees and both cancun/sources cache directories.

## Interpretation

- The origin is 86.835° W, 21.115° N. Positions use the SDK ellipsoid scale in local metres east and north. DENUE points corroborate names and addresses. Roof and entrance anchors differ.
- INEGI state boundaries describe the marine edge. Permanent water and separate canal polygons on F16D41 and F16D51 define interior water. Pier centrelines retain short shore connections. The illustrative 3.3 m deck width, palms and median dimensions are estimates. ESA WorldCover distinguishes mangrove from taller forest. Smoothed sand remains on the land side of mapped water.
- CEM 3.0 is resampled to 32 m. Local terrain patches level rigid footprints and the three older crossings. Runway markings follow graded beds. Neither road grades nor runway markings support navigation.
- Open Buildings v3 footprints are filtered by confidence, size, water and street conflicts. The June 2023 Temporal grids support approximate heights or explicit fallback estimates. Neighboring fragments are clipped at model boundaries. These sources can miss or merge structures. The register and each individual recipe distinguish external data, appearance references and original procedural work.
- Check the airport, lagoon, approaches, coastal frontage and dense neighborhoods in both themes. Compare against unmasked tiles before clearing any existing site. Check each level transition at the same pose, including near the two ends of a long structure. Keep captures outside the source change.
