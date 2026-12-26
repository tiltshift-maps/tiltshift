# Speedway, IN building survey

The [Speedway register](../../compiler/city_surveys/speedway.json) uses Speedway town in IN (Census GEOID `1871828`).  The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Indianapolis Motor Speedway Pagoda.

## Source coverage

The USA Structures selection contains 5,401 footprints. The source supplied 4,661 usable heights. The lidar passes supplied another 643 estimates.

- [USGS 3DEP USGS_LPC_IN_Central_MarionCo_2016_LAS_2018](https://usgs-lidar-public.s3.amazonaws.com/USGS_LPC_IN_Central_MarionCo_2016_LAS_2018/ept.json) at octree depth 6 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 97 records (1.8%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=speedway`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
