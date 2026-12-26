# Building surveys for new cities

This adapter builds an isolated SDK tile directory. It reads a reviewed extract, imports the existing published landmarks and writes the four building detail levels used by the normal renderer. A city survey supplies building geometry. The host map still supplies ground, streets, water, parks and any buildings that have no replacement. A base map with vector buildings is needed to see that context.

## Run Toronto

Use the repository’s Python 3.13 environment with [the pinned packages](../../compiler/requirements.txt), Node dependencies and Chrome. Toronto also uses GDAL with the OpenFileGDB driver. The reviewed run used GDAL 3.11.4. Run from the repository root. The input archive is about 242 MiB. Leave several GB free for the temporary geodatabase and tile build.

```sh
export PYTHONPATH=compiler
mkdir -p .cache
work=$(mktemp -d .cache/toronto.XXXXXX)
city=toronto
url=$(node -p "require('./compiler/city_surveys/toronto.json').sources[0].url")
curl -fL --retry 3 "$url" -o "$work/massing.zip"
python compiler/city_surveys/toronto.py "$work/massing.zip" "$work/survey.geojsonl.gz"
```

The [Toronto register](../../compiler/city_surveys/toronto.json) pins both the source archive and the normalized extract. Contains information licensed under the [Open Government Licence – Toronto](https://open.toronto.ca/open-data-licence/). Adapted from the City of Toronto’s [3D Massing](https://open.toronto.ca/dataset/3d-massing/) 2026 multipatches for illustrative use.

The reader retains Z through all 165 layers. It estimates street height using the lowest vertex, using the nominal height of a City Planning model to exclude its underground foundation when necessary. It merges faces in 2 m bands and subtracts upper roofs from the podium below. Small slivers and 227 rows without a credited source are omitted. The result has 635,609 roof sections before landmark replacement. Sloped roofs are approximated in steps. Several sections may belong to one property.

## Compile, check and photograph

Use these same commands after a different reader has produced its city’s reviewed extract. Set `city` and `work` as in that city’s guide. Choose unused asset and output paths.

```sh
node compiler/city_surveys/assets.mjs "$city" "$work/assets"
python compiler/city_survey.py "$city" "$work/survey.geojsonl.gz" "$work/pack" --assets "$work/assets"
python tests/data/verify_city_survey.py "$city" "$work/survey.geojsonl.gz" "$work/pack" --assets "$work/assets"
node scripts/build.mjs --model-review
node tests/data/survey-views.mjs "$work/assets" "$work/pack" "$work/shots"
```

The staging command reads regional assets against the pinned release and standalone meshes at the versioned URLs in the checkout’s lot directory. It records the exact file hashes, release ID and original lot references. It does not execute contributor recipes. The compiler translates each model, mask and label anchor to the survey frame, preserves the original mesh bytes and skips overlapping survey roofs. The old catalog entries for these sites are superseded inside the isolated preview. To reproduce a historical comparison, retain the checkout, asset directory and normalized input.

The browser captures the original and candidate catalogs at one camera in daylight and at night. It waits for the vector map, the survey and refinement to finish and rejects load errors and camera drift. The captures omit UI and credits. Show the source credits in the register and credit OpenFreeMap, MapLibre and [OpenStreetMap contributors](https://www.openstreetmap.org/copyright) alongside shared images. Override the view with `VIEW` containing a JSON object with the same fields as `home`. Set `CHANNEL=chromium` if using an installed Playwright Chromium build.

Serve `pack/` as an SDK tile root to try other locations. The generated directory is separate from the repository’s pinned release. The surrounding terrain and specialist road layers of a full city survey are outside this building-only adapter. Keep raw data, screenshots, meshes and generated packs out of source commits. A published release would also need normal distribution, attribution and per-building provenance checks.

## Add a source

1. Put a small reader and a JSON register in [compiler/city_surveys](../../compiler/city_surveys). Include the slug, label, local origin, home camera, standalone lot city names, existing region IDs, credits, source links, use terms and fingerprints. An optional `packId` avoids a collision with another area.
2. Emit one WGS84 GeoJSON Feature per line with a Polygon or MultiPolygon. The properties are unique `id`, `height` above local grade and optional `levels`, `year` and `role`. Use zero or null for a missing height. The default unit is metres. A register may specify `ft` or `us-ft` and a `fields` map to rename properties. For compressed input use a deterministic gzip header. Review revisions before changing the pinned SHA-256.
3. Test normalization, projection, municipal edges, representative heights and replacement masks. The compiler rejects a changed digest, unusable window, invalid geographic bounds or mismatched assets. `--window W S E N` selects polygon centroids from the pinned extract and keeps the supplied landmarks. Omit assets only for an offline geometry check.
4. Run the commands above. The source reader can supply measured, modelled or estimated heights. The shared [building compiler](../../compiler/buildings.py) derives floor counts, material families and window patterns deterministically. These appearances are illustrative. They are not measured exterior materials.

## Output contract

- `pack/catalog.json` and `pack/ID/city.json` contain standard SDK metadata with `surveyContext` enabled. The optional coverage occupancy bitmap marks 512 m cells containing a roof or landmark, row-major with the lowest bit first. It keeps the faded margin of a neighboring city from winning an overlap.
- `pack/ID/{0,1,2,3}/X_Y.bkt` contains ordinary gzipped BK01 geometry. The centroid assigns a polygon to one district and one tile at each level. Zero-detail overview tiles and lower detail levels intentionally omit some small buildings.
- `pack/ID/source.json` records the input, credits, asset inventory hash, coverage window, counts and the digest of the adjacent `pack.records.jsonl.gz`. Each line of the offline index identifies tile X, tile Y, full-detail building ordinal, input ID and compiler height method. A `flat` roof means the compiler drew a constant roof height. Refer to the city’s source guide for how that height was obtained.
- The readback verifier checks the catalog, asset bytes, all tile addresses, record order and full-detail heights and façade codes. Run the offline tests with `PYTHONPATH=compiler python -m unittest discover -s tests/data`.
