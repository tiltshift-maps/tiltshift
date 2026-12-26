# Mérida building survey

The [city register](../../compiler/city_surveys/merida.json) covers central Mérida, its suburbs and parts of neighboring municipalities in Yucatán. The release has 571,024 building polygons with estimated heights before custom landmark replacement. The compiler keeps the existing cathedral, theatre and Gran Parque La Plancha models.

## Reproduce the extract

Use the compiler’s Python environment. Keep raw files, generated surveys and receipts outside Git. The reader downloads selected height windows over HTTP after checking the 314 MB footprint archive.

```sh
export PYTHONPATH=compiler
mkdir -p .cache
work=$(mktemp -d .cache/merida.XXXXXX)
city=merida
curl -fL --retry 3 "https://storage.googleapis.com/open-buildings-data/v3/polygons_s2_level_4_gzip/8f5_buildings.csv.gz" -o "$work/8f5.csv.gz"
python compiler/city_surveys/open_buildings.py --city "$city" "$work/8f5.csv.gz" "$work/survey.geojsonl.gz"
python -m unittest discover -s tests/data -p 'test_raster.py'
python -m unittest discover -s tests/data -p 'test_open_buildings.py'
```

Continue with [compile, check and photograph](city-surveys.md#compile-check-and-photograph). A fresh output with `--bbox -89.631 20.960 -89.614 20.976` is useful for inspecting the centre. Only the complete extract can pass the compiler fingerprint check.

### Reproduce the three-landmark inventory

The reviewed directory includes [Gran Parque La Plancha](https://github.com/tiltshift-maps/tiltshift/pull/263), which reached main after this branch was created. Its open-air amphitheatre has little roof coverage. A host tile can group the amphitheatre with unrelated buildings of the same height. The original three replacement rings in the catalog let the existing plot splitter separate those features. This prevents the host extrusion from covering the seating.

Use the following staging commands in place of the shared asset step if the branch predates this park. Fetch main first if the commit is missing locally.

```sh
repo="$PWD"
git archive e63ba0c42a413e98e79ffdfa792feda4ae5f24e8 site/ui/lots.json tiles.json | tar -x -C "$work"
(cd "$work" && node "$repo/compiler/city_surveys/assets.mjs" merida assets)
```

Continue at the compiler command in the [shared workflow](city-surveys.md#compile-check-and-photograph).

## Heights and coverage

The reader selects [Open Buildings v3](https://sites.research.google/gr/open-buildings/) tile 8f5 outlines with an area of at least 15 m² and detection score of at least 0.70. It takes the median of supported interior height predictions from [Open Buildings Temporal 2023](https://sites.research.google/gr/open-buildings/temporal/). The Latin America building presence threshold is 0.37, following [Sirko et al., Table 11](https://arxiv.org/abs/2310.11622). Outlines scoring below 0.85 need support under at least half the sampled area. Detection scores are uncalibrated. Dense blocks can merge, newer buildings can be absent and the height model tops out at 100 m.

The release uses 113 windows from 14 EPSG:32616 rasters. The audit records the source digests and the decoded 2 m overview windows. The underlying model has about 4 m effective resolution. Of 793,163 candidate polygons, 222,139 lacked sufficient height evidence. All emitted shapes passed geometry and ID checks.

## Independent central Mérida check

For sheet F16C52A1, subtract the [INEGI terrain model](https://www.inegi.org.mx/app/biblioteca/ficha.html?upc=794551140758) from the [surface model](https://www.inegi.org.mx/app/biblioteca/ficha.html?upc=794551133323) over the aligned 4,717 × 3,969 cells. The surface file has one extra southern row. Both use 1.5 m photogrammetry in ITRF08 UTM 16N. Keep only polygons wholly within the shared extent, inset by 1.5 m and take the median of at least four valid pixel centres. Across 80,754 matched polygons, the median absolute difference was 0.83 m and 96.65% were within 3 m. Low-rise buildings dominate the sample. For the 769 matches where either estimate reached 10 m, the median absolute difference was 3.57 m. This compares two estimates in one central sheet. Trees, rooftop equipment and imagery differences can affect either estimate. The independent check contributes no heights to the release.

## Credits

Google Research Open Buildings v3 and Open Buildings Temporal 2023, filtered and adapted for approximate 3D display under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Contains modified Copernicus Sentinel data 2023.

For the independent check only, “Fuente: INEGI, Modelos Digitales de Elevación, Superficie y Terreno 1.5 m, F16C52A1, 24 de noviembre de 2023.” See the [INEGI terms of use](https://www.inegi.org.mx/inegi/terminos.html).
