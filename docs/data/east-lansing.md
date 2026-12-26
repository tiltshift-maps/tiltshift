# East Lansing, MI building survey

The [East Lansing register](../../compiler/city_surveys/east-lansing.json) uses East Lansing city in MI (Census GEOID `2624120`).  The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Spartan Stadium, Beaumont Tower.

## Source coverage

The USA Structures selection contains 8,775 footprints. The source supplied 1,316 usable heights. The lidar passes supplied another 7,109 estimates.

- [USGS 3DEP ARRA-MI_TriCounty_2010](https://usgs-lidar-public.s3.amazonaws.com/ARRA-MI_TriCounty_2010/ept.json) at octree depth 8 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 350 records (4.0%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=east-lansing`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
