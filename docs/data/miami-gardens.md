# Miami Gardens, FL building survey

The [Miami Gardens register](../../compiler/city_surveys/miami-gardens.json) uses Miami Gardens city in FL (Census GEOID `1245060`).  The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Hard Rock Stadium.

## Source coverage

The USA Structures selection contains 27,631 footprints. The source supplied 26,382 usable heights. The lidar passes supplied another 694 estimates.

- [Miami-Dade County ITD lidar 2021](https://noaa-nos-coastal-lidar-pds.s3.amazonaws.com/entwine/geoid18/10338/ept.json) at octree depth 8 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 555 records (2.0%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=miami-gardens`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
