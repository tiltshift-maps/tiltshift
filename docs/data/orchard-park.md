# Orchard Park, NY building survey

The [Orchard Park register](../../compiler/city_surveys/orchard-park.json) uses Orchard Park town in NY (Census GEOID `3602955277`).  The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Highmark Stadium.

## Source coverage

The USA Structures selection contains 13,820 footprints. The source supplied 602 usable heights. The lidar passes supplied another 12,716 estimates.

- [USGS 3DEP NY_3County_2019](https://usgs-lidar-public.s3.amazonaws.com/NY_3County_2019/ept.json) at octree depth 9 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 502 records (3.6%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=orchard-park`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
