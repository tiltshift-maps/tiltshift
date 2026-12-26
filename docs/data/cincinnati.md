# Cincinnati, OH building survey

The [Cincinnati register](../../compiler/city_surveys/cincinnati.json) uses Cincinnati city in OH (Census GEOID `3915000`). The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Each entry in `retainedWings` pairs a USA Structures roof ID with one landmark. Only these records are clipped 0.6 m beyond the building masks in the local frame. The selected portions have individual section IDs under the shared source ID. A missing roof, insufficient overlap or a small residual stops the full build. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Paycor Stadium, Great American Ball Park.

## Source coverage

The USA Structures selection contains 94,311 footprints. The source supplied 83,539 usable heights. The lidar passes supplied another 7,023 estimates.

- [USGS 3DEP OH_StatewideP3_6_B21](https://usgs-lidar-public.s3.amazonaws.com/OH_StatewideP3_6_B21/ept.json) at octree depth 9 for missing heights in the windows listed in the register.
- [USGS 3DEP OH_StatewideP3_6_B21](https://usgs-lidar-public.s3.amazonaws.com/OH_StatewideP3_6_B21/ept.json) at octree depth 8 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 3,749 records (4.0%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Adjoining roofs

The source joins the ballpark to an adjacent arena, parking and the riverfront approaches. The roof returns separate the higher arena from its lower apron and the garage to its northeast. Retain these roofs and two low western buildings without enclosing the connecting spans, the outfield or the entrances.

The survey uses the point returns from `USGS 3DEP OH_StatewideP3_6_B21` at the same depth as the city pass. Each block digest was checked against the city receipt. The reviewed WGS84 windows in `wingSections` select portions of the source outlines. They cannot extend a footprint or cover a building mask. After the 0.6 m landmark setback the compiler clips the windows in order, giving earlier sections priority and omitting unselected areas.

| Model | Section ID | Interior samples | Median height |
| --- | --- | ---: | ---: |
| great-american-ball-park | 98245717/arena | 4,207 | 31.4 m |
| great-american-ball-park | 98245717/garage | 2,316 | 12.9 m |
| great-american-ball-park | 98245717/apron | 1,036 | 13.4 m |
| great-american-ball-park | 98245717/west | 1,515 | 14.4 m |
| great-american-ball-park | 98245717/northwest | 1,704 | 15.2 m |

Each estimate is the median height of non-ground returns in the source footprint at least 2 m inside the selected window and away from the model and any preceding sections. Ground elevation at each return comes from the median of its nearest eight classified ground samples. The outlines and heights simplify roof slopes and rooftop equipment. The full-grid audit checks all listed section IDs and heights. Splitting a roof leaves the source count unchanged.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=cincinnati`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
