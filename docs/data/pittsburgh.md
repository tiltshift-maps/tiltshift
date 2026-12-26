# Pittsburgh, PA building survey

The [Pittsburgh register](../../compiler/city_surveys/pittsburgh.json) uses Pittsburgh city in PA (Census GEOID `4261000`). The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Each entry in `retainedWings` pairs a USA Structures roof ID with one landmark. Only these records are clipped 0.6 m beyond the building masks in the local frame. The selected portions have individual section IDs under the shared source ID. A missing roof, insufficient overlap or a small residual stops the full build. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Hamerschlag Hall, Hunt Library, Cathedral of Learning, PPG Paints Arena, PNC Park, Acrisure Stadium.

## Source coverage

The USA Structures selection contains 92,558 footprints. The source supplied 87,004 usable heights. The lidar passes supplied another 4,884 estimates.

- [USGS 3DEP PA_WesternPA_2_2019](https://usgs-lidar-public.s3.amazonaws.com/PA_WesternPA_2_2019/ept.json) at octree depth 9 for missing heights in the selected area.
- [USGS 3DEP PA_WesternPA_1_2019](https://usgs-lidar-public.s3.amazonaws.com/PA_WesternPA_1_2019/ept.json) at octree depth 10 for missing heights in the windows listed in the register.

Before filtering tiny polygons and replacing overlaps with custom models, 670 records (0.7%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Adjoining roofs

Two USA Structures outlines span adjoining roofs. One combines Hamerschlag Hall with the connecting passage and the long building to the west. The other captures PPG Paints Arena and distinct roofs east of the arena. Only the measured adjoining sections remain in the survey. The tower and the arena keep their existing custom meshes.

The survey uses the point returns from `USGS 3DEP PA_WesternPA_2_2019` at the same depth as the city pass. Each block digest was checked against the city receipt. The reviewed WGS84 windows in `wingSections` select portions of the source outlines. They cannot extend a footprint or cover a building mask. After the 0.6 m landmark setback the compiler clips the windows in order, giving earlier sections priority and omitting unselected areas.

| Model | Section ID | Interior samples | Median height |
| --- | --- | ---: | ---: |
| hamerschlag-hall | 107371506/west | 519 | 20.4 m |
| hamerschlag-hall | 107371506/south | 77 | 12.9 m |
| ppg-paints-arena | 106692470/north | 416 | 23.0 m |
| ppg-paints-arena | 106692470/northeast | 188 | 22.3 m |
| ppg-paints-arena | 106692470/east | 471 | 16.3 m |
| ppg-paints-arena | 106692470/lower | 163 | 13.1 m |

Each estimate is the median height of non-ground returns in the source footprint at least 2 m inside the selected window and away from the model and any preceding sections. Ground elevation at each return comes from the median of its nearest eight classified ground samples. The outlines and heights simplify roof slopes and rooftop equipment. The full-grid audit checks all listed section IDs and heights. Splitting a roof leaves the source count unchanged.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=pittsburgh`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
