# Tucson, AZ building survey

The [Tucson register](../../compiler/city_surveys/tucson.json) uses Tucson city in AZ (Census GEOID `0477000`).  The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Casino Del Sol Stadium (Arizona Stadium), Old Main.

## Source coverage

The USA Structures selection contains 197,458 footprints. The source supplied 138,947 usable heights. The lidar passes supplied another 44,451 estimates.

- [USGS 3DEP AZ_PimaCo_2_2021](https://usgs-lidar-public.s3.amazonaws.com/AZ_PimaCo_2_2021/ept.json) at octree depth 10 for missing heights in the windows listed in the register.
- [USGS 3DEP AZ_PimaCo_2_2021](https://usgs-lidar-public.s3.amazonaws.com/AZ_PimaCo_2_2021/ept.json) at octree depth 8 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 14,060 records (7.1%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=tucson`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
