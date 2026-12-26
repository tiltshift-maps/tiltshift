# Berlin building survey

[Berlin Open Data](https://daten.berlin.de/datensaetze/3d-gebaudemodelle-im-level-of-detail-2-lod-2-3c7c49af) publishes the state’s LoD2 model through [Geoportal Berlin](https://gdi.berlin.de/data/a_lod2/atom/0.atom). The publisher is Senatsverwaltung für Stadtentwicklung, Bauen und Wohnen Berlin. [Datenlizenz Deutschland – Zero – Version 2.0](https://www.govdata.de/dl-de/zero-2-0) allows commercial reuse, adaptation and redistribution. We retain the publisher, license and changes with the pack.

## Rebuild

Use the repository’s Python 3.13 compiler environment and a fresh output directory. The extractor reads one 1 km CityGML ZIP per worker at a time. A compact temporary survey lets it resolve coincident footprints across sheet boundaries.

```sh
mkdir -p .cache
dir=$(mktemp -d .cache/berlin.XXXXXX)
python compiler/city_surveys/berlin.py "$dir/buildings.geojsonl.gz" --jobs 4
repo="$PWD"
git archive e63ba0c42a413e98e79ffdfa792feda4ae5f24e8 site/ui/lots.json tiles.json | tar -x -C "$dir"
(cd "$dir" && node "$repo/compiler/city_surveys/assets.mjs" berlin assets)
python compiler/city_survey.py berlin "$dir/buildings.geojsonl.gz" "$dir/pack" --assets "$dir/assets"
python tests/data/verify_city_survey.py berlin "$dir/buildings.geojsonl.gz" "$dir/pack" --assets "$dir/assets"
python tests/data/test_berlin.py
```

The asset step uses the reviewed lot directory from main, including the newly published Kaiser Wilhelm Memorial Church. Fetch main first if that commit is missing locally. The compiler checks individual building masks and their union for each model. This catches a TV Tower podium spanning three wings without counting their overlapping area twice.

For a small independent preview, add `--tile LoD2_391_5819.zip --tile LoD2_387_5818.zip` to the extractor command. The complete pack checks the citywide digest in [berlin.json](../../compiler/city_surveys/berlin.json).

## From CityGML to building commands

- Read the [Berlin cadastral building class](https://www.berlin.de/sen/stadt/stadtdaten/geoinformation/liegenschaftskataster/alkis/) `31001` and omit underground parking. Separate object classes include bridges, masts, open canopies and memorial stones. See the [Berlin Environmental Atlas methodology](https://www.berlin.de/umweltatlas/en/land-use/building-heights/continually-updated/methodology/) for the distinction between buildings and other structures.
- Select each `BuildingPart` when a building is divided into parts. Otherwise use the parent. A child identifier is `parent/part`, derived from the published GML identifiers. Read the inline ground polygons and their courtyard rings once. The solid’s XLinks point back to those boundary geometries.
- Convert the horizontal ETRS89 / UTM zone 33N coordinates (EPSG 25833) to WGS84 longitude and latitude. Use `measuredHeight` in metres above local grade. The DHHN2016 coordinate in each ground ring is an absolute elevation. Do not subtract it from the relative height.
- Exclude relative heights under 1.5 m and fragments with no ground polygon. Keep the taller of two identical normalized footprints. Equal heights retain the first in sorted sheet and source order. The shared compiler repairs invalid rings and removes polygon parts smaller than 5 m².
- The [AdV function catalogue](https://www.adv-online.de/sites/default/files/documents/2026-07/Objektartenkatalog__AFIS-ALKIS-ATKIS_Anwendungsschema601_.html) identifies industrial, warehouse, garage and parking uses. The adapter carries those roles through to the façade selector. It omits source addresses and technical creation dates.

Berlin enables `combineBuildingMasks` so a single surveyed podium can be excluded when covered jointly by several wings of the same landmark. Separate landmarks retain independent masks.

An individual part has a flat roof at its measured height in the current pack. Adjacent parts retain their different heights. The original sloped roof faces, photographs and absolute terrain elevations are excluded. Materials, windows and floors are illustrative.

## Fingerprints

The adjacent JSON receipt records the original Atom feed, ZIP names, individual archive hashes, extraction counts, and compressed and uncompressed survey digests. `tilesSha256` hashes the sorted archive manifest. Each UTF-8 line consists of a lowercase SHA-256 digest, two spaces, the exact ZIP filename and a line feed. Refresh the source review before changing a digest.

The receipt’s `measured` value counts published CityGML `measuredHeight` attributes. The [AdV quality specification](https://sgx.geodatenzentrum.de/public/gdz/dokumentation/deu/LoD2_Pruefplan_fuer_Gebaeudemodelle.pdf#page=7) describes several possible derivation methods. In the seven landmark sheets used for QA, the roof source code was 5000, meaning automatic photogrammetry.
