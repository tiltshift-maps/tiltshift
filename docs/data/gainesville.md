# Gainesville, FL building survey

The [Gainesville register](../../compiler/city_surveys/gainesville.json) uses Gainesville city in FL (Census GEOID `1225175`).  The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Ben Hill Griffin Stadium, Century Tower.

## Source coverage

The USA Structures selection contains 28,047 footprints. The source supplied 0 usable heights. The lidar passes supplied another 27,235 estimates.

- [USGS 3DEP FL_Peninsular_FDEM_Alachua_2018](https://usgs-lidar-public.s3.amazonaws.com/FL_Peninsular_FDEM_Alachua_2018/ept.json) at octree depth 8 for missing heights in the windows listed in the register.
- [USGS 3DEP FL_Peninsular_FDEM_Alachua_2018](https://usgs-lidar-public.s3.amazonaws.com/FL_Peninsular_FDEM_Alachua_2018/ept.json) at octree depth 7 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 812 records (2.9%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Stadium entrance

USA Structures record `26812579` has two parts on the south side of Ben Hill Griffin Stadium. About 70% of its combined area overlaps the authored masks. The larger part falls fully under the stadium but the second has a centroid outside, leaving a 17.02 m block across the approach.

The review used 12 blocks from the same depth-8 USGS lidar pass, checking their hashes against the city receipt. The median return height inside the stadium mask and its 0.6 m setback was 16 m. Outside that area the median was 3.9 m across 82 non-ground returns, with only 13 returns above 10 m. Each estimate uses the median of eight nearby ground samples. The reviewed `landmarkFragments` entry omits this one survey record and keeps the custom entrance. Its source height still counts toward input coverage.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=gainesville`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
