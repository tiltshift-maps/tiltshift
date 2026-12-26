# Notre Dame, IN building survey

The [Notre Dame register](../../compiler/city_surveys/notre-dame.json) uses Notre Dame CDP in IN (Census GEOID `1855386`).  The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Main Building, Basilica of the Sacred Heart.

## Source coverage

The USA Structures selection contains 181 footprints. The source supplied 0 usable heights. The lidar passes supplied another 173 estimates.

- [USGS 3DEP IN_Statewide_Opt1_B1_2017](https://usgs-lidar-public.s3.amazonaws.com/IN_Statewide_Opt1_B1_2017/ept.json) at octree depth 9 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 8 records (4.4%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=notre-dame`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
