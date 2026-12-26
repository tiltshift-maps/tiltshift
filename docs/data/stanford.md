# Stanford, CA building survey

The [Stanford register](../../compiler/city_surveys/stanford.json) uses Stanford CDP in CA (Census GEOID `0673906`).  The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. The reviewed `retainedWings` entry pairs a single USA Structures roof ID with a landmark. Only this roof is clipped 0.6 m beyond the building masks in the local frame. The adjoining wings keep their original identifier and source height. A missing roof, insufficient overlap or a small residual stops the full build. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Memorial Church, Hoover Tower.

## Source coverage

The USA Structures selection contains 1,558 footprints. The source supplied 269 usable heights. The lidar passes supplied another 1,250 estimates.

- [USGS 3DEP CA_SantaClaraCounty_2020](https://usgs-lidar-public.s3.amazonaws.com/CA_SantaClaraCounty_2020/ept.json) at octree depth 9 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 39 records (2.5%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=stanford`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
