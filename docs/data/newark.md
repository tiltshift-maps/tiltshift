# Newark, NJ building survey

The [Newark register](../../compiler/city_surveys/newark.json) uses Newark city in NJ (Census GEOID `3451000`).  The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Prudential Center.

## Source coverage

The USA Structures selection contains 36,964 footprints. The source supplied 33,131 usable heights. The lidar passes supplied another 3,052 estimates.

- [USGS 3DEP USGS_Lidar_Point_Cloud_NJ_SdL5_2014_LAS_2015](https://usgs-lidar-public.s3.amazonaws.com/USGS_Lidar_Point_Cloud_NJ_SdL5_2014_LAS_2015/ept.json) at octree depth 8 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 781 records (2.1%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=newark`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
