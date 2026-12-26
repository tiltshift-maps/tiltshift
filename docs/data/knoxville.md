# Knoxville, TN building survey

The [Knoxville register](../../compiler/city_surveys/knoxville.json) uses Knoxville city in TN (Census GEOID `4740000`).  The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Neyland Stadium, Ayres Hall.

## Source coverage

The USA Structures selection contains 71,885 footprints. The source supplied 5,033 usable heights. The lidar passes supplied another 51,456 estimates.

- [USGS 3DEP USGS_LPC_TN_Eastern_2_16_B16_Del2_2016_LAS_2017](https://usgs-lidar-public.s3.amazonaws.com/USGS_LPC_TN_Eastern_2_16_B16_Del2_2016_LAS_2017/ept.json) at octree depth 7 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 15,396 records (21.4%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=knoxville`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
