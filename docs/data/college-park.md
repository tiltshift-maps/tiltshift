# College Park, MD building survey

The [College Park register](../../compiler/city_surveys/college-park.json) uses College Park city in MD (Census GEOID `2418750`).  The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Memorial Chapel, McKeldin Library.

## Source coverage

The USA Structures selection contains 5,387 footprints. The source supplied 4,942 usable heights. The lidar passes supplied another 357 estimates.

- [USGS 3DEP USGS_LPC_MD_VA_Sandy_NCR_2014_LAS_2015](https://usgs-lidar-public.s3.amazonaws.com/USGS_LPC_MD_VA_Sandy_NCR_2014_LAS_2015/ept.json) at octree depth 8 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 88 records (1.6%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=college-park`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
