# University of Virginia, VA building survey

The [University of Virginia register](../../compiler/city_surveys/university-of-virginia.json) uses University of Virginia CDP in VA (Census GEOID `5180165`).  The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — The Rotunda, University of Virginia · University Chapel.

## Source coverage

The USA Structures selection contains 420 footprints. The source supplied 0 usable heights. The lidar passes supplied another 363 estimates.

- [USGS 3DEP VA_ChesapeakeBaySouth_2015](https://usgs-lidar-public.s3.amazonaws.com/VA_ChesapeakeBaySouth_2015/ept.json) at octree depth 12 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 57 records (13.6%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=university-of-virginia`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
