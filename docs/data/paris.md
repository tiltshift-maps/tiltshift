# Paris building survey

The [Paris register](../../compiler/city_surveys/paris.json) pins the 15 September 2026 edition of [IGN BD TOPO® 3.5](https://www.data.gouv.fr/datasets/bd-topo-r) for D075. The [delivery record](https://data.geopf.fr/telechargement/resource/BDTOPO/BDTOPO_3-5_TOUSTHEMES_SHP_LAMB93_D075_2026-09-15) lists an update on 5 October 2026 and a 147,884,166-byte archive.

## Reproduce the survey

Use the project Python 3.13 environment from [the city survey guide](city-surveys.md), plus a system `bsdtar` with 7-Zip support. The reader uses the project's pinned pyogrio, NumPy, Shapely and pyproj packages. Allow about 1 GiB of temporary space for extraction, plus room for the regular pack build. From the repository root run

```sh
export PYTHONPATH=compiler
mkdir -p .cache
work=$(mktemp -d .cache/paris.XXXXXX)
city=paris
url=$(node -p "require('./compiler/city_surveys/paris.json').sources[0].url")
curl -fL --retry 3 "$url" -o "$work/paris.7z"
python compiler/city_surveys/paris.py "$work/paris.7z" "$work/survey.geojsonl.gz"
python -m unittest discover -s tests/data -p test_paris.py
```

Continue with the shared asset staging, build, readback and camera checks in the [city survey guide](city-surveys.md). The reader checks the archive SHA-256 before extraction and verifies the normalized SHA-256 before publishing its output. A changed upstream release requires review.

## Coverage and height

The departmental delivery includes a large area outside Paris. The reader keeps each in-service BATIMENT polygon whose centroid in Lambert-93 falls inside or on the COMMUNE polygon for INSEE 75056. It preserves border outlines and interior courtyards. It then transforms the horizontal coordinates from EPSG:2154 to WGS84 longitude and latitude. Each stable ID is IGN's building identifier.

[IGN's specification](https://data.geopf.fr/annexes/ressources/documentation/DC_BDTOPO_3-5.pdf), sections 8.1–8.2, describes mixed acquisition methods including cadastral outlines, photogrammetry and interpolated heights. HAUTEUR measures metres from the low side of local ground to the highest eave. Ridge lines and ornate roof geometry are outside this representation. Absolute vertex elevations are discarded. The adapter passes through NB_ETAGES including the ground floor, the reported construction year from DATE_APP and the primary use from USAGE1 where available. Missing heights pass through as zero so that the compiler can fall back to floor count and then footprint area. Window patterns and materials are illustrative.

The edition contains 606,507 source buildings. Of 118,515 with centroids inside the capital, the 118,461 in service span every arrondissement. The selection excludes 42 planned structures, 11 under construction and one ruin. It contains 109,105 usable eave heights, another 1,417 floor counts where heights are absent, and 7,939 rows without either. The direct height records account for 98.0% of selected footprint area.

For the reviewed build the shared compiler skipped 4,740 outlines under 5 m² in its local frame. The Eiffel Tower's existing custom model replaced five additional records. The resulting 1,268 tiles contain 113,716 detail building commands, of which 106,369 use direct heights, 1,245 use level estimates and 6,102 use area estimates.

## Reuse

The [French Open Licence 2.0](https://www.data.gouv.fr/pages/legal/licences/etalab-2-0) permits adaptation and commercial redistribution and requires crediting the source and date of the reused information. Keep the register's attribution visible and retain the existing landmark credit. The separate hand-built model and its Wikidata position retain their own terms.

IGN, BD TOPO® 3.5 Paris, 2026-09-15 edition, published 2026-10-05. Adapted for 3D display under Licence Ouverte 2.0.
