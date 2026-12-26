# Tallahassee, FL building survey

The [Tallahassee register](../../compiler/city_surveys/tallahassee.json) uses Tallahassee city in FL (Census GEOID `1270600`).  The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Doak Campbell Stadium, Westcott Building.

## Source coverage

The USA Structures selection contains 52,497 footprints. The source supplied 43,386 usable heights. The lidar passes supplied another 7,959 estimates.

- [USGS 3DEP FL_HurricaneMichael_4_2020](https://usgs-lidar-public.s3.amazonaws.com/FL_HurricaneMichael_4_2020/ept.json) at octree depth 8 for missing heights in the windows listed in the register.
- [USGS 3DEP FL_HurricaneMichael_4_2020](https://usgs-lidar-public.s3.amazonaws.com/FL_HurricaneMichael_4_2020/ept.json) at octree depth 7 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 1,152 records (2.2%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=tallahassee`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
