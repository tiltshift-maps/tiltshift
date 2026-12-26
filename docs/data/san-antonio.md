# San Antonio, TX building survey

The [San Antonio register](../../compiler/city_surveys/san-antonio.json) uses San Antonio city in TX (Census GEOID `4865000`).  The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Frost Bank Center.

## Source coverage

The USA Structures selection contains 460,284 footprints. The source supplied 408,489 usable heights. The lidar passes supplied another 11,259 estimates.

- [USGS 3DEP USGS_LPC_TX_Central_B2_2017_LAS_2019](https://usgs-lidar-public.s3.amazonaws.com/USGS_LPC_TX_Central_B2_2017_LAS_2019/ept.json) at octree depth 8 for missing heights in the windows listed in the register.
- [USGS 3DEP USGS_LPC_TX_Central_B2_2017_LAS_2019](https://usgs-lidar-public.s3.amazonaws.com/USGS_LPC_TX_Central_B2_2017_LAS_2019/ept.json) at octree depth 6 for missing heights in the selected area.
- [USGS 3DEP TX_Hurricane_B4_2018](https://usgs-lidar-public.s3.amazonaws.com/TX_Hurricane_B4_2018/ept.json) at octree depth 10 for missing heights in the windows listed in the register.

Before filtering tiny polygons and replacing overlaps with custom models, 40,536 records (8.8%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=san-antonio`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
