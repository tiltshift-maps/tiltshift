# US building surveys

The [USA Structures](https://gis-fema.hub.arcgis.com/pages/usa-structures) reader and the [3DEP](https://registry.opendata.aws/usgs-lidar/) reader turn two different public products into the same input as the other [city surveys](city-surveys.md). Each place has its own register, selection boundary, source digests, landmark list and camera. These commands are offline preparation steps. The browser reads the compiled tiles.

## Repeat a build

Use the Python environment, Node dependencies and Chrome from the [shared guide](city-surveys.md). From the repository root, replace `needham` with the register name. Use a fresh output directory. A large municipal area may require several gigabytes of free space while building.

```sh
export PYTHONPATH=compiler
mkdir -p .cache
city=needham
work=$(mktemp -d ".cache/$city.XXXXXX")
python compiler/city_surveys/usa_structures.py "$city" "$work/structures.geojsonl.gz"
if node -e 'process.exit(require("./compiler/city_surveys/"+process.argv[1]+".json").sources.length>2 ? 0 : 1)' "$city"
then
  python compiler/city_surveys/ept_fill.py "$city" "$work/structures.geojsonl.gz" "$work/survey.geojsonl.gz"
else
  cp "$work/structures.geojsonl.gz" "$work/survey.geojsonl.gz"
fi
python -m unittest discover -s tests/data
```

Continue at **Compile, check and photograph** in the [shared guide](city-surveys.md) in the same shell. The optional `--cache PATH` on the lidar command retains downloaded point blocks for a second run. By default the cache lasts for one build. The reader accepts one to eight download threads with `--jobs`. Four is the default.

## Selection and provenance

The [Census TIGERweb service](https://tigerweb.geo.census.gov/arcgis/rest/services/TIGERweb/Places_CouSub_ConCity_SubMCD/MapServer) returns an incorporated place, a Census-designated place or a county subdivision by GEOID. The register names its layer and records the boundary response hash. Only structures whose bounding-box centers lie inside the selected area enter the extract. This keeps border buildings intact.

The [source layer](https://www.arcgis.com/home/item.html?id=0ec8512ad21e4bb987d7e848d14e7e24) is queried by object ID. Each page must yield exactly the IDs requested. The export keeps geometry, source ID, height in metres and a broad occupancy class. It does not request addresses. Heights from 1.5 through 620 m pass through unchanged apart from rounding to centimetres. Full runs check the source terms, boundary hash, stable edit timestamp during extraction and normalized extract digest. The audit file lists the queries by hash. Both primary services can change. A changed fingerprint needs a new data review before updating a pin.

## Missing heights

The optional [USGS Entwine Point Tiles reader](../../compiler/city_surveys/ept_fill.py) visits the octree only near records without a usable height. Each pass in the register names its project, maximum octree depth, metadata digest and a combined digest of all retrieved files. Optional windows are longitude and latitude boxes in west, south, east, north order. They restrict the supplemental lidar pass while keeping the complete municipal footprint selection. Where several surveys apply, the first valid height wins.

For USGS data, horizontal coordinates are converted from Web Mercator using a local scale. For [NOAA Digital Coast](https://registry.opendata.aws/noaa-coastal-lidar/) collections, the reader supports the reviewed native UTM grids (EPSG 6346, 6339 and 3740) with NAVD88 heights in metres. It transforms each footprint into the project grid, projects all four corners for search bounds, and rejects other NOAA coordinate systems. Source dates and credits vary by project. The per-city register identifies the provider, metadata and terms for each pass. Withheld points are excluded. The estimator uses classified building points when available, otherwise unclassified returns. It samples inside the roof outline, estimates local grade from the nearest eight ground returns and rejects isolated peaks and poorly supported tall roofs. The result approximates the main roof. Sloped sites, trees, mixed roof levels and differences in acquisition date can affect it. Buildings still lacking a height use the shared compiler’s footprint-based estimate. The adjacent lidar receipt records node hashes and individual estimates.

## Preserve campus and venue trees

List selected IDs from `regions` in `vegetationRegions`, as in [Ann Arbor](../../compiler/city_surveys/ann-arbor.json). Stage a fresh asset directory. The staging command verifies both tree detail levels and the original source ledgers against the release in `tiles.json`. Set `TILTSHIFT_OUT` to an existing tile directory to reuse matching files. The output keeps the regional credits, release ID and lidar and road source records.

The original tree positions were inferred from local peaks in a 2 m surface grid. The compiler transfers positions through longitude and latitude, keeping each tree’s class, height, seed, variant and original zoom membership. It leaves 2.1 m around municipal footprints and landmark masks, and 3.2 m around authored stems and earlier regions’ trees. Region order resolves overlaps. The source receipt counts blocked and overlapping trees. Without `vegetationRegions`, the adapter skips this import.

## Keep landmark roofs visible

The optional `worldReplacements` list names landmark IDs in the compiled survey. It supplies their building outlines to the map’s existing footprint splitter. This lets the host separate a covered footprint even when several roofs share one vector tile feature. For older campus models that lack a building mask, the compiler uses the horizontal outline of the elevated mesh vertices. Inspect other wings of large complexes before accepting the result. The city register keeps the individual source entries even when two lidar passes share a credit.

## Credits

Retain credits in the register and the compiled catalog alongside those of the original models. [USA Structures](https://openenergyhub.ornl.gov/explore/assets/usa_structures/) is credited to Oak Ridge National Laboratory and the FEMA Geospatial Response Office, adapted for 3D display under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Boundary selection uses [U.S. Census Bureau data](https://www.census.gov/about/policies/open-gov/open-data.html). Where specified, grade and roof estimates use public [U.S. Geological Survey, National Geospatial Program data](https://www.usgs.gov/faqs/what-are-terms-uselicensing-map-services-and-data-national-map). Materials and window arrangements are procedural.
