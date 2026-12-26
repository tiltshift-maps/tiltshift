# Somerset, NJ building survey

The [Somerset register](../../compiler/city_surveys/somerset-nj.json) uses Somerset CDP in NJ (Census GEOID `3468370`). The survey covers the Census-designated place within Franklin Township.

The survey retains these custom models — Somerset Colonial.

## Source coverage

The USA Structures selection contains 5,485 footprints. The source supplied 0 usable heights. The 3DEP passes supplied another 5,392 estimates.

- [USGS 3DEP NJ_NW6Co_2017](https://usgs-lidar-public.s3.amazonaws.com/NJ_NW6Co_2017/ept.json) at octree depth 9 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 93 records (1.7%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=somerset-nj`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
