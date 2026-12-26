# Eugene, OR building survey

The [Eugene register](../../compiler/city_surveys/eugene.json) uses Eugene city in OR (Census GEOID `4123850`).  The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Knight Library.

## Source coverage

The USA Structures selection contains 55,955 footprints. The source supplied 0 usable heights. The lidar passes supplied another 53,649 estimates.

- [Oregon Lidar Consortium, Lane County 2013–2015](https://noaa-nos-coastal-lidar-pds.s3.amazonaws.com/entwine/geoid18/8866/ept.json) at octree depth 10 for missing heights in the windows listed in the register.
- [Oregon Lidar Consortium, Lane County 2013–2015](https://noaa-nos-coastal-lidar-pds.s3.amazonaws.com/entwine/geoid18/8866/ept.json) at octree depth 9 for missing heights in the selected area.
- [Oregon DOGAMI, Willamette Valley 2008–2009](https://noaa-nos-coastal-lidar-pds.s3.amazonaws.com/entwine/geoid18/1078/ept.json) at octree depth 9 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 2,306 records (4.1%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=eugene`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
