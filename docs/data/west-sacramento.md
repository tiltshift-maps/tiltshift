# West Sacramento, CA building survey

The [West Sacramento register](../../compiler/city_surveys/west-sacramento.json) uses West Sacramento city in CA (Census GEOID `0684816`).  The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Sutter Health Park.

## Source coverage

The USA Structures selection contains 18,524 footprints. The source supplied 3,524 usable heights. The lidar passes supplied another 14,436 estimates.

- [USGS 3DEP USGS_LPC_CA_NoCAL_Wildfires_B5a_2018](https://usgs-lidar-public.s3.amazonaws.com/USGS_LPC_CA_NoCAL_Wildfires_B5a_2018/ept.json) at octree depth 9 for missing heights in the selected area.
- [California DWR, Sacramento Delta lidar 2017–2018](https://noaa-nos-coastal-lidar-pds.s3.amazonaws.com/entwine/geoid18/8834/ept.json) at octree depth 8 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 564 records (3.0%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

### Sacramento Delta lidar

West Sacramento uses [California Department of Water Resources and USGS Sacramento Delta lidar](https://www.fisheries.noaa.gov/inport/item/65524/full-list) to fill gaps left by USA Structures and the USGS Northern California Wildfires B5a survey. Woolpert collected the data from December 9, 2017 through January 21, 2018. The [NOAA Digital Coast EPT distribution](https://noaa-nos-coastal-lidar-pds.s3.amazonaws.com/entwine/geoid18/8834/ept.json) specifies NAD83(NSRS2007) / UTM zone 10N (EPSG 3717) and NAVD88 (EPSG 5703), both in metres. Read the projection from the distributed EPT metadata and use metre distances directly. The source register pins both the metadata and the exact hierarchy and point blocks.

The [NOAA public data terms](https://registry.opendata.aws/noaa-coastal-lidar/) permit reuse. The catalog requests care with dated surfaces and critical applications. Credits name Woolpert, the California Department of Water Resources, the U.S. Geological Survey and NOAA Digital Coast. The displayed heights are derived estimates. No agency endorsement is implied.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=west-sacramento`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
