# St. Paul, MN building survey

The [St. Paul register](../../compiler/city_surveys/st-paul.json) uses St. Paul city in MN (Census GEOID `2758000`). The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Each entry in `retainedWings` pairs a USA Structures roof ID with one landmark. Only these records are clipped 0.6 m beyond the building masks in the local frame. The selected portions have individual section IDs under the shared source ID. A missing roof, insufficient overlap or a small residual stops the full build. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Grand Casino Arena.

## Source coverage

The USA Structures selection contains 101,720 footprints. The source supplied 17,099 usable heights. The lidar passes supplied another 83,255 estimates.

- [USGS 3DEP MN_CentralMissRiver_5_B22](https://usgs-lidar-public.s3.amazonaws.com/MN_CentralMissRiver_5_B22/ept.json) at octree depth 9 for missing heights in the selected area.
- [USGS 3DEP MN_CentralMissRiver_4_B22](https://usgs-lidar-public.s3.amazonaws.com/MN_CentralMissRiver_4_B22/ept.json) at octree depth 9 for missing heights in the windows listed in the register.

Before filtering tiny polygons and replacing overlaps with custom models, 1,366 records (1.3%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Adjoining roofs

USA Structures combines Grand Casino Arena with the exhibition and auditorium roofs to its east. The selected windows recover the taller central auditorium, the long raised edges and the lower halls. The arena keeps its original model. The narrow pedestrian connection south of the complex is excluded.

The survey uses the point returns from `USGS 3DEP MN_CentralMissRiver_5_B22` at the same depth as the city pass. Each block digest was checked against the city receipt. The reviewed WGS84 windows in `wingSections` select portions of the source outlines. They cannot extend a footprint or cover a building mask. After the 0.6 m landmark setback the compiler clips the windows in order, giving earlier sections priority and omitting unselected areas.

| Model | Section ID | Interior samples | Median height |
| --- | --- | ---: | ---: |
| grand-casino-arena | 68852707/auditorium | 1,581 | 28.1 m |
| grand-casino-arena | 68852707/hall | 1,451 | 20.6 m |
| grand-casino-arena | 68852707/north-ridge | 858 | 24.8 m |
| grand-casino-arena | 68852707/south-ridge | 1,267 | 23.5 m |
| grand-casino-arena | 68852707/main | 1,509 | 19.7 m |
| grand-casino-arena | 68852707/west | 529 | 13.7 m |
| grand-casino-arena | 68852707/lower | 652 | 13.7 m |

Each estimate is the median height of non-ground returns in the source footprint at least 2 m inside the selected window and away from the model and any preceding sections. Ground elevation at each return comes from the median of its nearest eight classified ground samples. The outlines and heights simplify roof slopes and rooftop equipment. The full-grid audit checks all listed section IDs and heights. Splitting a roof leaves the source count unchanged.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=st-paul`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
