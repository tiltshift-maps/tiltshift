# Monterrey metropolitan terrain pack

The [regional survey](../../surveys/monterrey/city.json) owns the terrain,
roads and landmarks from the mountain rim through Cadereyta. The web directory
uses this pack in place of the former flat survey. Keep the native region out
of the pinned city catalog and avoid loading a second building layer over it.

## Check the inputs and landmarks

Use the repository's Python 3.13 compiler environment with the model and survey
dependencies installed. Run these checks from the root before rebuilding.
The source check must precede the plan because the plan reads recipe metadata
by running the Python files.

```sh
npm run model -- sources
python compiler/monterrey.py plan
python -m unittest discover -s tests/data -p 'test_monterrey*.py'
node --test tests/web/survey-links.test.mjs
```

The plan checks each recipe's provenance and position in the regional frame.
The [landmark directory](../../surveys/monterrey/landmarks) contains 164 models.
The `absorbedLots` map preserves 140 original destinations, including Estación
San Juan. The other 24 comprise the eleven sloped sites below, twelve Santa
Lucía corridor components and Nave Ruedas in Fundidora. The compiler reads
the migrated recipes directly. Running the original lot importer again can
conflict with subsequent edits.

### Rebuild from the reviewed survey

1. Stage the 72 files named in the [source register](../../surveys/monterrey/source.json)
   under `$TILTSHIFT_CACHE/raw` (default `.cache/raw`). Run
   `python compiler/monterrey.py verify` to check all SHA-256 digests. The
   register covers 48 regional sources and 24 additional landmark inputs.
   Keep the publisher URLs, licenses, credits and measurement limits together.
2. Supply the audited full-detail survey `b92bb2555d1293b4` and its matching
   `.records.jsonl.gz`. The [importer](../../compiler/monterrey_survey.py)
   checks the frame, input fingerprints and record digest. Extracting the raw
   footprints again would discard decisions about duplicate roofs.
3. Follow the [regional build and audit instructions](../integration/monterrey.md)
   with a fresh output directory in an isolated checkout. The build uses a
   subset of the raw inputs, verifies the [park tiles](../../surveys/monterrey/parks/tiles.json)
   and can download missing park data. It writes roof records and refreshes
   [coverage.json](../../surveys/monterrey/coverage.json). Review those counts
   after the deep archive check. The current baseline is 1,831,861 contextual
   roofs across 20,592 level-three tiles.

The [building-only configuration](../../compiler/city_surveys/monterrey.json)
pins the Temporal manifest `87_EPSG_32614_2023_06_30.json` and its checksum.
Deriving the prefix from footprint tile `867` would select the wrong manifest.
For source terms and distribution of the separate landscape database, see
[NOTICE.md](../../NOTICE.md) and the regional integration guide.

## Coordinate frame and elevation

| Parameter | Value |
| --- | --- |
| Origin in WGS84 longitude and latitude | `-100.296°, 25.693°` |
| Local bounds in metres, west to east and south to north | `−32,768 … 47,104` and `−32,768 … 34,816` |
| Extent | 79.872 km × 67.584 km |
| Districts | 39 × 33 at 2,048 m |
| Base terrain (`BH01`) | 1,249 × 1,057 knots at 64 m, aligned with 512 m tiles |
| Fine terrain (`BR01`) | 2 m spacing, 32 subdivisions per base cell |

The [terrain builder](../../compiler/monterrey_relief.py) fills gaps in the
Nuevo León 15 m CEM with the Coahuila sheet. It aligns the pixel centers,
renormalizes weights around missing samples and rejects uncovered ground.
Local terrain patches use the paired INEGI sheets where available. A shared
podium can use a single control level across several recipes. For example,
Torre KOI and both Liu towers use 593 m.

### Terrain-dependent landmarks

These elevations are rounded model controls. Local ground varies across each site.

| Landmark ID | Municipality | Local terrain (`m` ASL) | Terrain dependency |
| --- | --- | --- | --- |
| `antiguo-santuario-de-guadalupe` | Monterrey | `554.88` | Hillside church on Loma Larga slope beside Basílica de Guadalupe |
| `basilica-de-guadalupe` | Monterrey | `550.38` | `4.2 m` slope along main axis from front forecourt to sanctuary |
| `biblioteca-fray-servando` | Monterrey | `528.13` | Multi-level Macroplaza deck (`532 m` western plaza vs `528 m` eastern street) |
| `estadio-borregos` | Monterrey | `523.00` | Sunken playing pitch `7 m` below western entry concourse |
| `palacio-del-obispado` | Monterrey | `615.50` | Cerro del Obispado ridge (`>4 m` drop under footprint) |
| `palacio-municipal-santiago` | Santiago | `490.50` | `5 m` hillside grade rise along Abasolo from Plaza Principal to uphill annex |
| `puente-de-la-unidad` | Monterrey / San Pedro | `590.75` | `304.4 m` cable-stayed span + slip roads crossing Río Santa Catarina & bank roads |
| `santiago-apostol` | Santiago | `491.25` | `4 m` slope from plaza stairs (`488.7 m`) to apse (`492.7 m`) |
| `teatro-de-la-ciudad` | Monterrey | `530.75` | Multi-level Macroplaza auditorium with sunken open-air theatre and lower Coss frontage |
| `top-corporativo` | Monterrey | `569.75` | `9 m` grade difference between Miguel Hidalgo and Constitución across one podium |
| `torre-amatis` | Santa Catarina | `674.50` | `14 m` mountain-foothill slope (`664 m` north to `678 m` south) with stepped retaining podium |

### Santa Lucía and Fundidora

The [corridor grading code](../../compiler/monterrey_corridor.py) shapes the
banks, approaches and museum terraces together. The two stations follow the
elevated corridor without independent flat pads. The channel datum of 519 m,
the museum terraces at 525.25 m and the Salón de la Fama terrace at 521.75 m
are illustrative levels. The rail section extends between the two stations.
Water levels, clearances, stairs and mooring positions are unsuitable for
engineering or navigation.
