# Baton Rouge, LA building survey

The [Baton Rouge register](../../compiler/city_surveys/baton-rouge.json) uses Baton Rouge city in LA (Census GEOID `2205000`).  The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Tiger Stadium, Memorial Tower.

## Source coverage

The USA Structures selection contains 80,757 footprints. The source supplied 69,548 usable heights. The lidar passes supplied another 8,523 estimates.

- [USGS 3DEP USGS_LPC_LA_Amite_2018_LAS_2019](https://usgs-lidar-public.s3.amazonaws.com/USGS_LPC_LA_Amite_2018_LAS_2019/ept.json) at octree depth 9 for missing heights in the windows listed in the register.
- [USGS 3DEP USGS_LPC_LA_Amite_2018_LAS_2019](https://usgs-lidar-public.s3.amazonaws.com/USGS_LPC_LA_Amite_2018_LAS_2019/ept.json) at octree depth 8 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 2,686 records (3.3%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=baton-rouge`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
