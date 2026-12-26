# College Township, PA building survey

The [College Township register](../../compiler/city_surveys/college-township.json) uses College township in PA (Census GEOID `4202715136`).  The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Beaver Stadium.

## Source coverage

The USA Structures selection contains 4,391 footprints. The source supplied 0 usable heights. The lidar passes supplied another 4,200 estimates.

- [USGS 3DEP PA_Northcentral_B4_2019](https://usgs-lidar-public.s3.amazonaws.com/PA_Northcentral_B4_2019/ept.json) at octree depth 9 for missing heights in the windows listed in the register.
- [USGS 3DEP PA_Northcentral_B4_2019](https://usgs-lidar-public.s3.amazonaws.com/PA_Northcentral_B4_2019/ept.json) at octree depth 8 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 191 records (4.3%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=college-township`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
