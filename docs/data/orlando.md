# Orlando, FL building survey

The [Orlando register](../../compiler/city_surveys/orlando.json) uses Orlando city in FL (Census GEOID `1253000`). The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Each entry in `retainedWings` pairs a USA Structures roof ID with one landmark. Only these records are clipped 0.6 m beyond the building masks in the local frame. The selected portions have individual section IDs under the shared source ID. A missing roof, insufficient overlap or a small residual stops the full build. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Kia Center.

## Source coverage

The USA Structures selection contains 62,892 footprints. The source supplied 50,010 usable heights. The lidar passes supplied another 10,990 estimates.

- [USGS 3DEP FL_Peninsular_FDEM_Orange_2018](https://usgs-lidar-public.s3.amazonaws.com/FL_Peninsular_FDEM_Orange_2018/ept.json) at octree depth 8 for missing heights in the windows listed in the register.
- [USGS 3DEP FL_Peninsular_FDEM_Orange_2018](https://usgs-lidar-public.s3.amazonaws.com/FL_Peninsular_FDEM_Orange_2018/ept.json) at octree depth 7 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 1,892 records (3.0%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Adjoining roofs

One footprint combines Kia Center, a narrow elevated walkway and a second roof across the street. Keep the custom arena. Use the lidar returns south of the walkway to recover the adjoining block at its own height and leave the street open.

The survey uses the point returns from `USGS 3DEP FL_Peninsular_FDEM_Orange_2018` at the same depth as the city pass. Each block digest was checked against the city receipt. The reviewed WGS84 windows in `wingSections` select portions of the source outlines. They cannot extend a footprint or cover a building mask. After the 0.6 m landmark setback the compiler clips the windows in order, giving earlier sections priority and omitting unselected areas.

| Model | Section ID | Interior samples | Median height |
| --- | --- | ---: | ---: |
| kia-center | 26934278/south-block | 5,231 | 22.6 m |

Each estimate is the median height of non-ground returns in the source footprint at least 2 m inside the selected window and away from the model and any preceding sections. Ground elevation at each return comes from the median of its nearest eight classified ground samples. The outlines and heights simplify roof slopes and rooftop equipment. The full-grid audit checks all listed section IDs and heights. Splitting a roof leaves the source count unchanged.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=orlando`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
