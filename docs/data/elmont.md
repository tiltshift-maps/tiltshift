# Elmont, NY building survey

The [Elmont register](../../compiler/city_surveys/elmont.json) uses Elmont CDP in NY (Census GEOID `3624273`).  The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — UBS Arena.

## Source coverage

The USA Structures selection contains 8,997 footprints. The source supplied 6,452 usable heights. The lidar passes supplied another 2,474 estimates.

- [USGS 3DEP USGS_LPC_NY_LongIsland_Z18_2014_LAS_2015](https://usgs-lidar-public.s3.amazonaws.com/USGS_LPC_NY_LongIsland_Z18_2014_LAS_2015/ept.json) at octree depth 8 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 71 records (0.8%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=elmont`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
