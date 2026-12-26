# Rochester, NY building survey

The [Rochester register](../../compiler/city_surveys/rochester.json) uses Rochester city in NY (Census GEOID `3663000`).  The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Rush Rhees Library, Strong Auditorium.

## Source coverage

The USA Structures selection contains 58,311 footprints. The source supplied 13 usable heights. The lidar passes supplied another 57,011 estimates.

- [USGS 3DEP NY_FEMAR2_Central_3_2018](https://usgs-lidar-public.s3.amazonaws.com/NY_FEMAR2_Central_3_2018/ept.json) at octree depth 10 for missing heights in the windows listed in the register.
- [USGS 3DEP NY_FEMAR2_Central_3_2018](https://usgs-lidar-public.s3.amazonaws.com/NY_FEMAR2_Central_3_2018/ept.json) at octree depth 9 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 1,287 records (2.2%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=rochester`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
