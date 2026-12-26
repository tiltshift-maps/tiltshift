# New Brunswick, NJ building survey

The [New Brunswick register](../../compiler/city_surveys/new-brunswick.json) uses New Brunswick city in NJ (Census GEOID `3451210`).  The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Kirkpatrick Chapel, Old Queens.

## Source coverage

The USA Structures selection contains 5,292 footprints. The source supplied 230 usable heights. The lidar passes supplied another 4,938 estimates.

- [USGS 3DEP USGS_Lidar_Point_Cloud_NJ_SdL5_2014_LAS_2015](https://usgs-lidar-public.s3.amazonaws.com/USGS_Lidar_Point_Cloud_NJ_SdL5_2014_LAS_2015/ept.json) at octree depth 8 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 124 records (2.3%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=new-brunswick`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
