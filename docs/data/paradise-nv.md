# Paradise, NV building survey

The [Paradise register](../../compiler/city_surveys/paradise-nv.json) uses Paradise CDP in NV (Census GEOID `3254600`).  The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Allegiant Stadium, T-Mobile Arena.

## Source coverage

The USA Structures selection contains 49,641 footprints. The source supplied 46,290 usable heights. The lidar passes supplied another 2,459 estimates.

- [USGS 3DEP NV_ClarkCo_2_B22](https://usgs-lidar-public.s3.amazonaws.com/NV_ClarkCo_2_B22/ept.json) at octree depth 9 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 892 records (1.8%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=paradise-nv`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
