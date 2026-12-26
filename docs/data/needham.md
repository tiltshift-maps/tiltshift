# Needham, MA building survey

The [Needham register](../../compiler/city_surveys/needham.json) uses Needham town in MA (Census GEOID `2502144105`). The camera looks across the town common toward town hall. The existing high school remains available to the northeast.

The survey retains these custom models — Needham Town Hall, Needham High School, Needham Town Common.

## Source coverage

The USA Structures selection contains 10,029 footprints. The source supplied 0 usable heights. The 3DEP passes supplied another 9,790 estimates.

- [USGS 3DEP MA_CentralEastern_1_2021](https://usgs-lidar-public.s3.amazonaws.com/MA_CentralEastern_1_2021/ept.json) at octree depth 9 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 239 records (2.4%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=needham`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
