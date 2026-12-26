# Ann Arbor, MI building survey

The [Ann Arbor register](../../compiler/city_surveys/ann-arbor.json) uses Ann Arbor city in MI (Census GEOID `2603000`). The survey combines the two Michigan campus and stadium regions with the standalone Burton Memorial Tower model. The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Michigan Union, Michigan Stadium, Burton Memorial Tower.

## Source coverage

The USA Structures selection contains 29,292 footprints. The source supplied 0 usable heights. The lidar passes supplied another 28,986 estimates.

- [USGS 3DEP USGS_LPC_MI_31Co_Washtenaw_2016_LAS_2019](https://usgs-lidar-public.s3.amazonaws.com/USGS_LPC_MI_31Co_Washtenaw_2016_LAS_2019/ept.json) at octree depth 8 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 306 records (1.0%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=ann-arbor`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
