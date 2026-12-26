# Tuscaloosa, AL building survey

The [Tuscaloosa register](../../compiler/city_surveys/tuscaloosa.json) uses Tuscaloosa city in AL (Census GEOID `0177256`).  The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Bryant–Denny Stadium, Denny Chimes.

## Source coverage

The USA Structures selection contains 27,763 footprints. The source supplied 0 usable heights. The lidar passes supplied another 27,015 estimates.

- [USGS 3DEP AL_SWCentral_1_B22](https://usgs-lidar-public.s3.amazonaws.com/AL_SWCentral_1_B22/ept.json) at octree depth 11 for missing heights in the windows listed in the register.
- [USGS 3DEP AL_SWCentral_1_B22](https://usgs-lidar-public.s3.amazonaws.com/AL_SWCentral_1_B22/ept.json) at octree depth 10 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 748 records (2.7%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=tuscaloosa`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
