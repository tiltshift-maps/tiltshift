# Chapel Hill, NC building survey

The [Chapel Hill register](../../compiler/city_surveys/chapel-hill.json) uses Chapel Hill town in NC (Census GEOID `3711800`).  The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Old Well.

## Source coverage

The USA Structures selection contains 13,131 footprints. The source supplied 9,026 usable heights. The lidar passes supplied another 2,770 estimates.

- [North Carolina statewide lidar 2015, phase 3](https://noaa-nos-coastal-lidar-pds.s3.amazonaws.com/entwine/geoid18/6209/ept.json) at octree depth 10 for missing heights in the windows listed in the register.
- [North Carolina statewide lidar 2015, phase 3](https://noaa-nos-coastal-lidar-pds.s3.amazonaws.com/entwine/geoid18/6209/ept.json) at octree depth 9 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 1,335 records (10.2%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=chapel-hill`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
