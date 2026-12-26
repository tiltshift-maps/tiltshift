# Indianapolis, IN building survey

The [Indianapolis register](../../compiler/city_surveys/indianapolis.json) uses Indianapolis city (balance) in IN (Census GEOID `1836003`). The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Each entry in `retainedWings` pairs a USA Structures roof ID with one landmark. Only these records are clipped 0.6 m beyond the building masks in the local frame. The selected portions have individual section IDs under the shared source ID. A missing roof, insufficient overlap or a small residual stops the full build. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Lucas Oil Stadium, Gainbridge Fieldhouse.

## Source coverage

The USA Structures selection contains 335,462 footprints. The source supplied 292,373 usable heights. The lidar passes supplied another 21,405 estimates.

- [USGS 3DEP USGS_LPC_IN_Central_MarionCo_2016_LAS_2018](https://usgs-lidar-public.s3.amazonaws.com/USGS_LPC_IN_Central_MarionCo_2016_LAS_2018/ept.json) at octree depth 7 for missing heights in the windows listed in the register.
- [USGS 3DEP USGS_LPC_IN_Central_MarionCo_2016_LAS_2018](https://usgs-lidar-public.s3.amazonaws.com/USGS_LPC_IN_Central_MarionCo_2016_LAS_2018/ept.json) at octree depth 5 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 21,684 records (6.5%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Adjoining roofs

One USA Structures polygon joins Gainbridge Fieldhouse to a large roof east of the arena and an annex to the north. The selection preserves those adjoining roofs with separate estimates. It leaves out the narrow raised connector so the space underneath stays open. The arena keeps its original model.

The survey uses the point returns from `USGS 3DEP USGS_LPC_IN_Central_MarionCo_2016_LAS_2018` at the same depth as the city pass. Each block digest was checked against the city receipt. The reviewed WGS84 windows in `wingSections` select portions of the source outlines. They cannot extend a footprint or cover a building mask. After the 0.6 m landmark setback the compiler clips the windows in order, giving earlier sections priority and omitting unselected areas.

| Model | Section ID | Interior samples | Median height |
| --- | --- | ---: | ---: |
| gainbridge-fieldhouse | 47590514/east | 22,102 | 17.3 m |
| gainbridge-fieldhouse | 47590514/northwest | 1,324 | 23.9 m |
| gainbridge-fieldhouse | 47590514/north | 3,045 | 18.4 m |

Each estimate is the median height of non-ground returns in the source footprint at least 2 m inside the selected window and away from the model and any preceding sections. Ground elevation at each return comes from the median of its nearest eight classified ground samples. The outlines and heights simplify roof slopes and rooftop equipment. The full-grid audit checks all listed section IDs and heights. Splitting a roof leaves the source count unchanged.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=indianapolis`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
