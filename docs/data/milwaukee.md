# Milwaukee, WI building survey

The [Milwaukee register](../../compiler/city_surveys/milwaukee.json) uses Milwaukee city in WI (Census GEOID `5553000`).  The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Fiserv Forum, American Family Field.

## Source coverage

The USA Structures selection contains 201,371 footprints. The source supplied 46,915 usable heights. The lidar passes supplied another 149,424 estimates.

- [USGS 3DEP USGS_LPC_WI_SEWRPC_2017_LAS_2019](https://usgs-lidar-public.s3.amazonaws.com/USGS_LPC_WI_SEWRPC_2017_LAS_2019/ept.json) at octree depth 9 for missing heights in the windows listed in the register.
- [USGS 3DEP USGS_LPC_WI_SEWRPC_2017_LAS_2019](https://usgs-lidar-public.s3.amazonaws.com/USGS_LPC_WI_SEWRPC_2017_LAS_2019/ept.json) at octree depth 8 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 5,032 records (2.5%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=milwaukee`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
