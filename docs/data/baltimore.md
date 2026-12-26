# Baltimore, MD building survey

The [Baltimore register](../../compiler/city_surveys/baltimore.json) uses Baltimore city in MD (Census GEOID `2404000`). The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Each entry in `retainedWings` pairs a USA Structures roof ID with one landmark. Only these records are clipped 0.6 m beyond the building masks in the local frame. The selected portions have individual section IDs under the shared source ID. A missing roof, insufficient overlap or a small residual stops the full build. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — M&T Bank Stadium, Oriole Park at Camden Yards, Gilman Hall, Homewood Museum.

## Source coverage

The USA Structures selection contains 78,028 footprints. The source supplied 69,146 usable heights. The lidar passes supplied another 6,872 estimates.

- [USGS 3DEP USGS_LPC_MD_PA_SandySupp_2014_LAS_2016](https://usgs-lidar-public.s3.amazonaws.com/USGS_LPC_MD_PA_SandySupp_2014_LAS_2016/ept.json) at octree depth 9 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 2,010 records (2.6%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Adjoining roofs

The source outline joins five neighboring campus buildings to Gilman Hall with covered walks. The four ranges face one another across the lawn and a fifth wraps around a court to the southeast. Keep their individual roof heights while leaving the walks and lawn open. A second outline also connects Oriole Park to the long warehouse to the east. Recover the warehouse as a separate roof along the survey edge and keep Eutaw Street open.

The survey uses the point returns from `USGS 3DEP USGS_LPC_MD_PA_SandySupp_2014_LAS_2016` at the same depth as the city pass. Each block digest was checked against the city receipt. The reviewed WGS84 windows in `wingSections` select portions of the source outlines. They cannot extend a footprint or cover a building mask. After the 0.6 m landmark setback the compiler clips the windows in order, giving earlier sections priority and omitting unselected areas.

| Model | Section ID | Interior samples | Median height |
| --- | --- | ---: | ---: |
| gilman-hall | 59541486/northwest | 607 | 18.1 m |
| gilman-hall | 59541486/northeast | 743 | 15.5 m |
| gilman-hall | 59541486/southwest | 553 | 12.6 m |
| gilman-hall | 59541486/southeast | 580 | 15.0 m |
| gilman-hall | 59541486/southeast-link | 145 | 15.4 m |
| gilman-hall | 59541486/south-east-range | 242 | 9.1 m |
| gilman-hall | 59541486/south-court | 519 | 17.5 m |
| oriole-park | 59644642/warehouse | 1,126 | 27.2 m |

Each estimate is the median height of non-ground returns in the source footprint at least 2 m inside the selected window and away from the model and any preceding sections. Ground elevation at each return comes from the median of its nearest eight classified ground samples. The outlines and heights simplify roof slopes and rooftop equipment. The full-grid audit checks all listed section IDs and heights. Splitting a roof leaves the source count unchanged.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=baltimore`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
