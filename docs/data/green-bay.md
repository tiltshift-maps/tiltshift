# Green Bay, WI building survey

The [Green Bay register](../../compiler/city_surveys/green-bay.json) uses Green Bay city in WI (Census GEOID `5531000`).  The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Lambeau Field.

## Source coverage

The USA Structures selection contains 40,117 footprints. The source supplied 0 usable heights. The lidar passes supplied another 38,546 estimates.

- [USGS 3DEP ARRA-WI_BrownCo_2010](https://usgs-lidar-public.s3.amazonaws.com/ARRA-WI_BrownCo_2010/ept.json) at octree depth 7 for missing heights in the windows listed in the register.
- [USGS 3DEP ARRA-WI_BrownCo_2010](https://usgs-lidar-public.s3.amazonaws.com/ARRA-WI_BrownCo_2010/ept.json) at octree depth 6 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 1,571 records (3.9%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=green-bay`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
