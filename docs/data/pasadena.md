# Pasadena, CA building survey

The [Pasadena register](../../compiler/city_surveys/pasadena.json) uses Pasadena city in CA (Census GEOID `0656000`).  The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Beckman Auditorium, Caltech Hall, Rose Bowl Stadium.

## Source coverage

The USA Structures selection contains 42,177 footprints. The source supplied 12,778 usable heights. The lidar passes supplied another 28,960 estimates.

- [USGS 3DEP CA_LosAngeles_1_B23](https://usgs-lidar-public.s3.amazonaws.com/CA_LosAngeles_1_B23/ept.json) at octree depth 10 for missing heights in the windows listed in the register.
- [USGS 3DEP CA_LosAngeles_1_B23](https://usgs-lidar-public.s3.amazonaws.com/CA_LosAngeles_1_B23/ept.json) at octree depth 9 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 439 records (1.0%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=pasadena`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
