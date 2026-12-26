# Columbia, SC building survey

The [Columbia register](../../compiler/city_surveys/columbia-sc.json) uses Columbia city in SC (Census GEOID `4516000`).  The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Rutledge College, South Caroliniana Library.

## Source coverage

The USA Structures selection contains 45,367 footprints. The source supplied 25,651 usable heights. The lidar passes supplied another 17,816 estimates.

- [USGS 3DEP SC_SavannahPeeDee_5_2019](https://usgs-lidar-public.s3.amazonaws.com/SC_SavannahPeeDee_5_2019/ept.json) at octree depth 10 for missing heights in the windows listed in the register.
- [USGS 3DEP SC_SavannahPeeDee_5_2019](https://usgs-lidar-public.s3.amazonaws.com/SC_SavannahPeeDee_5_2019/ept.json) at octree depth 9 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 1,900 records (4.2%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=columbia-sc`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
