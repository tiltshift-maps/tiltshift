# New Haven, CT building survey

The [New Haven register](../../compiler/city_surveys/new-haven.json) uses New Haven city in CT (Census GEOID `0952000`).  The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Harkness Tower and Memorial Quadrangle, Sterling Memorial Library.

## Source coverage

The USA Structures selection contains 24,655 footprints. The source supplied 7,411 usable heights. The lidar passes supplied another 16,842 estimates.

- [USGS 3DEP CT_Statewide_B1_2016](https://usgs-lidar-public.s3.amazonaws.com/CT_Statewide_B1_2016/ept.json) at octree depth 8 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 402 records (1.6%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=new-haven`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
