# Pepperdine University, CA building survey

The [Pepperdine University register](../../compiler/city_surveys/pepperdine-university.json) uses Pepperdine University CDP in CA (Census GEOID `0656598`).  The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Phillips Theme Tower, Stauffer Chapel.

## Source coverage

The USA Structures selection contains 130 footprints. The source supplied 0 usable heights. The lidar passes supplied another 120 estimates.

- [USGS 3DEP CA_LosAngeles_1_B23](https://usgs-lidar-public.s3.amazonaws.com/CA_LosAngeles_1_B23/ept.json) at octree depth 10 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 10 records (7.7%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=pepperdine-university`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
