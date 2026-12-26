# Kansas City, MO building survey

The [Kansas City register](../../compiler/city_surveys/kansas-city.json) uses Kansas City city in MO (Census GEOID `2938000`).  The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Arrowhead Stadium, Kauffman Stadium.

## Source coverage

The USA Structures selection contains 187,065 footprints. The source supplied 135,970 usable heights. The lidar passes supplied another 28,581 estimates.

- [USGS 3DEP MO_FEMANRCS_1_2020](https://usgs-lidar-public.s3.amazonaws.com/MO_FEMANRCS_1_2020/ept.json) at octree depth 11 for missing heights in the windows listed in the register.
- [USGS 3DEP MO_FEMANRCS_1_2020](https://usgs-lidar-public.s3.amazonaws.com/MO_FEMANRCS_1_2020/ept.json) at octree depth 9 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 22,514 records (12.0%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=kansas-city`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
