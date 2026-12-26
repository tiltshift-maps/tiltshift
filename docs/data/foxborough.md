# Foxborough, MA building survey

The [Foxborough register](../../compiler/city_surveys/foxborough.json) uses Foxborough town in MA (Census GEOID `2502124820`).  The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Gillette Stadium.

## Source coverage

The USA Structures selection contains 6,565 footprints. The source supplied 2,332 usable heights. The lidar passes supplied another 3,634 estimates.

- [USGS 3DEP MA_CentralEastern_1_2021](https://usgs-lidar-public.s3.amazonaws.com/MA_CentralEastern_1_2021/ept.json) at octree depth 9 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 599 records (9.1%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=foxborough`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
