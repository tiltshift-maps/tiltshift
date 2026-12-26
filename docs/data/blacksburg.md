# Blacksburg, VA building survey

The [Blacksburg register](../../compiler/city_surveys/blacksburg.json) uses Blacksburg town in VA (Census GEOID `5107784`). The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Each entry in `retainedWings` pairs a USA Structures roof ID with one landmark. Only these records are clipped 0.6 m beyond the building masks in the local frame. The selected portions have individual section IDs under the shared source ID. A missing roof, insufficient overlap or a small residual stops the full build. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Burruss Hall, Lane Stadium.

## Source coverage

The USA Structures selection contains 8,317 footprints. The source supplied 0 usable heights. The lidar passes supplied another 7,737 estimates.

- [USGS 3DEP VA_South_Central_B1_2017](https://usgs-lidar-public.s3.amazonaws.com/VA_South_Central_B1_2017/ept.json) at octree depth 10 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 580 records (7.0%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Adjoining roofs

A lower, narrow range extends northwest of Burruss Hall. Keep this roof where the survey extends past the authored hall, leaving the core and entrance to the existing model.

The survey uses the point returns from `USGS 3DEP VA_South_Central_B1_2017` at the same depth as the city pass. Each block digest was checked against the city receipt. The reviewed WGS84 windows in `wingSections` select portions of the source outlines. They cannot extend a footprint or cover a building mask. After the 0.6 m landmark setback the compiler clips the windows in order, giving earlier sections priority and omitting unselected areas.

| Model | Section ID | Interior samples | Median height |
| --- | --- | ---: | ---: |
| burruss-hall | 134758948/low-range | 324 | 8.9 m |

Each estimate is the median height of non-ground returns in the source footprint at least 2 m inside the selected window and away from the model and any preceding sections. Ground elevation at each return comes from the median of its nearest eight classified ground samples. The outlines and heights simplify roof slopes and rooftop equipment. The full-grid audit checks all listed section IDs and heights. Splitting a roof leaves the source count unchanged.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=blacksburg`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
