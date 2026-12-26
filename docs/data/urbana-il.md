# Urbana, IL building survey

The [Urbana register](../../compiler/city_surveys/urbana-il.json) uses Urbana city in IL (Census GEOID `1777005`).  The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Foellinger Auditorium, Illini Union.

## Source coverage

The USA Structures selection contains 10,476 footprints. The source supplied 0 usable heights. The lidar passes supplied another 10,032 estimates.

- [USGS 3DEP IL_8County_PlusChampaign_B1_2019](https://usgs-lidar-public.s3.amazonaws.com/IL_8County_PlusChampaign_B1_2019/ept.json) at octree depth 8 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 444 records (4.2%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=urbana-il`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
