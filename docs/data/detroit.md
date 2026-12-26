# Detroit, MI building survey

The [Detroit register](../../compiler/city_surveys/detroit.json) uses Detroit city in MI (Census GEOID `2622000`). The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Each entry in `retainedWings` pairs a USA Structures roof ID with one landmark. Only these records are clipped 0.6 m beyond the building masks in the local frame. The selected portions have individual section IDs under the shared source ID. A missing roof, insufficient overlap or a small residual stops the full build. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Comerica Park, Ford Field.

## Source coverage

The USA Structures selection contains 292,553 footprints. The source supplied 85,559 usable heights. The lidar passes supplied another 196,200 estimates.

- [USGS 3DEP USGS_LPC_MI_WayneCo_2017_LAS_2018](https://usgs-lidar-public.s3.amazonaws.com/USGS_LPC_MI_WayneCo_2017_LAS_2018/ept.json) at octree depth 7 for missing heights in the windows listed in the register.
- [USGS 3DEP USGS_LPC_MI_WayneCo_2017_LAS_2018](https://usgs-lidar-public.s3.amazonaws.com/USGS_LPC_MI_WayneCo_2017_LAS_2018/ept.json) at octree depth 6 for missing heights in the selected area.
- [USGS 3DEP USGS_LPC_MI_31Co_Macomb_2016_LAS_2019](https://usgs-lidar-public.s3.amazonaws.com/USGS_LPC_MI_31Co_Macomb_2016_LAS_2019/ept.json) at octree depth 7 for missing heights in the windows listed in the register.

Before filtering tiny polygons and replacing overlaps with custom models, 10,794 records (3.7%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Adjoining roofs

A narrow connection ties a second building east of Ford Field to the stadium in the source outline. Keep the stadium model and restore that block as two separate roof heights. Leave the connection open at street level.

The survey uses the point returns from `USGS 3DEP USGS_LPC_MI_WayneCo_2017_LAS_2018` at the same depth as the city pass. Each block digest was checked against the city receipt. The reviewed WGS84 windows in `wingSections` select portions of the source outlines. They cannot extend a footprint or cover a building mask. After the 0.6 m landmark setback the compiler clips the windows in order, giving earlier sections priority and omitting unselected areas.

| Model | Section ID | Interior samples | Median height |
| --- | --- | ---: | ---: |
| ford-field | 65600982/east-south | 1,623 | 15.9 m |
| ford-field | 65600982/east-north | 2,815 | 13.6 m |

Each estimate is the median height of non-ground returns in the source footprint at least 2 m inside the selected window and away from the model and any preceding sections. Ground elevation at each return comes from the median of its nearest eight classified ground samples. The outlines and heights simplify roof slopes and rooftop equipment. The full-grid audit checks all listed section IDs and heights. Splitting a roof leaves the source count unchanged.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=detroit`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
