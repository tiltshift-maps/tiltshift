# Coral Gables, FL building survey

The [Coral Gables register](../../compiler/city_surveys/coral-gables.json) uses Coral Gables city in FL (Census GEOID `1214250`).  The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Otto G. Richter Library.

## Source coverage

The USA Structures selection contains 13,750 footprints. The source supplied 12,938 usable heights. The lidar passes supplied another 384 estimates.

- [Miami-Dade County ITD lidar 2021](https://noaa-nos-coastal-lidar-pds.s3.amazonaws.com/entwine/geoid18/10338/ept.json) at octree depth 8 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 428 records (3.1%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=coral-gables`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
