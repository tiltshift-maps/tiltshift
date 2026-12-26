# Provo, UT building survey

The [Provo register](../../compiler/city_surveys/provo.json) uses Provo city in UT (Census GEOID `4962470`).  The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Harold B. Lee Library, Marriott Center.

## Source coverage

The USA Structures selection contains 23,088 footprints. The source supplied 0 usable heights. The lidar passes supplied another 21,068 estimates.

- [USGS 3DEP USGS_LPC_UT_WasatchFault_L3_2013_LAS_2016](https://usgs-lidar-public.s3.amazonaws.com/USGS_LPC_UT_WasatchFault_L3_2013_LAS_2016/ept.json) at octree depth 7 for missing heights in the windows listed in the register.
- [USGS 3DEP USGS_LPC_UT_WasatchFault_L3_2013_LAS_2016](https://usgs-lidar-public.s3.amazonaws.com/USGS_LPC_UT_WasatchFault_L3_2013_LAS_2016/ept.json) at octree depth 6 for missing heights in the selected area.
- [USGS 3DEP USGS_LPC_UT_Wasatch_L5_2014_LAS_2016](https://usgs-lidar-public.s3.amazonaws.com/USGS_LPC_UT_Wasatch_L5_2014_LAS_2016/ept.json) at octree depth 7 for missing heights in the windows listed in the register.

Before filtering tiny polygons and replacing overlaps with custom models, 2,020 records (8.7%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=provo`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
