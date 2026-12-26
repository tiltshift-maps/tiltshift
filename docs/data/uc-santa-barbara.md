# University of California, Santa Barbara, CA building survey

The [University of California, Santa Barbara register](../../compiler/city_surveys/uc-santa-barbara.json) uses University of California-Santa Barbara CDP in CA (Census GEOID `0681316`).  The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Davidson Library, Storke Tower.

## Source coverage

The USA Structures selection contains 443 footprints. The source supplied 0 usable heights. The lidar passes supplied another 425 estimates.

- [USGS 3DEP USGS_LPC_CA_SoCal_Wildfires_B4_2018_LAS_2019](https://usgs-lidar-public.s3.amazonaws.com/USGS_LPC_CA_SoCal_Wildfires_B4_2018_LAS_2019/ept.json) at octree depth 9 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 18 records (4.1%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=uc-santa-barbara`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
