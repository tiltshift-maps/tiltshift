# Valladolid, Yucatán · local regional survey

The proposed [register](../../surveys/valladolid/source.json) supplies 11 input files. Put the named original downloads in the cache's raw directory. The archive keys in each sha256 entry give the expected filenames, including the short local name cem31.zip. See [source terms](../../NOTICE.md). The local proposal does not activate a public catalog entry.

Use the project Python 3.13 survey and model environments and the existing Node toolchain. Keep output paths separate from the default release.

```sh
export TILTSHIFT_CACHE="$PWD/.cache/val-build"
export TILTSHIFT_OUT="$PWD/.cache/val-pack"
mkdir -p "$TILTSHIFT_CACHE/raw"
# Populate raw using the URLs in the register before compiling.
npm run model -- sources
.venv/bin/python compiler/valladolid_region.py --check
.venv/bin/python tests/data/test_valladolid.py
.venv/bin/python compiler/valladolid_region.py --fresh
.venv/bin/python compiler/valladolid_region.py --audit
.venv/bin/python tests/data/check_valladolid_sites.py
```

The regional gate checks the 15 source ledgers before model execution. The fresh build verifies the input hashes and regenerates every intermediate. The deep audit checks records against full-detail building commands in 576 tiles. Retain the generated catalog and the sources directory in the local city cache as separate review artifacts.

The frame uses local east and north metres at 20.6895° N, 88.2025° W. CEM 3.0 is resampled on a 32 m grid with local grading under the landmark sites. Street and block geometry comes from the Yucatán Marco Geoestadístico. The park extent comes from the block between Calles 39, 40, 41 and 42. Tree positions, paths, facade finishes, illumination and mechanical features are approximate. Garden sculpture and business branding are excluded.

The Open Buildings v3 filter keeps polygons of at least 15 square metres and confidence 0.70 or higher for consideration. Temporal observations require interior support, plausible height and sufficient presence. Footprints in conflict with street centres, mapped water and authored replacement areas are filtered. The sources retain per-feature evidence. Heights and outlines require independent confirmation for new landmarks.

For review, compare the church, plaza and palace from the north, then check the arcade from the northwest side of San Bernardino de Siena. Inspect the Candelaria and San Juan frontages from opposite directions and check the preserved roads at each entrance. Verify in both themes. Review source dates before using any aerial views as appearance references.

## Historic corridor and local relief

The five 31e lines 123662, 123682, 123683, 124229 and 123684 form a continuous 625.9 m route. The Calzada recipe follows these centre lines. Its lighting, materials and offsets are approximate. The separately modeled street properties use their own small roof masks. The regional compiler adds estimated garden paths and seating only in complete park blocks 44867, 45346 and 45274.

The 1998 INEGI F16C66b aerial was consulted only for visual comparison. Its age limits its value for later work. The local cave and well-house studies are excluded. No opening, artificial waterline or replacement mask has been added to the cenote block. Adding either feature requires verified measurements and a review of the new inputs.
