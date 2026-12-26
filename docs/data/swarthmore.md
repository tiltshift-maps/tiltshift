# Swarthmore, PA building survey

The [Swarthmore register](../../compiler/city_surveys/swarthmore.json) uses Swarthmore borough in PA (Census GEOID `4275648`).  The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Parrish Hall.

## Source coverage

The USA Structures selection contains 1,716 footprints. The source supplied 1,441 usable heights. The lidar passes supplied another 232 estimates.

- [USGS 3DEP USGS_LPC_DE_DelawareValleyHD_5A_2015_LAS_2017](https://usgs-lidar-public.s3.amazonaws.com/USGS_LPC_DE_DelawareValleyHD_5A_2015_LAS_2017/ept.json) at octree depth 6 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 43 records (2.5%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=swarthmore`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
