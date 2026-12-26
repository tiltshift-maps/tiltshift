# College Station, TX building survey

The [College Station register](../../compiler/city_surveys/college-station.json) uses College Station city in TX (Census GEOID `4815976`). The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Each entry in `retainedWings` pairs a USA Structures roof ID with one landmark. Only these records are clipped 0.6 m beyond the building masks in the local frame. The selected portions have individual section IDs under the shared source ID. A missing roof, insufficient overlap or a small residual stops the full build. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Kyle Field.

## Source coverage

The USA Structures selection contains 25,188 footprints. The source supplied 0 usable heights. The lidar passes supplied another 25,023 estimates.

- [USGS 3DEP USGS_LPC_TX_RedRiver_3Area_B2_2018_LAS_2019](https://usgs-lidar-public.s3.amazonaws.com/USGS_LPC_TX_RedRiver_3Area_B2_2018_LAS_2019/ept.json) at octree depth 9 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 165 records (0.7%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Adjoining roofs

USA Structures groups Kyle Field and the lower roofs to the southeast into one record. Applying the stadium height of 53.74 m to the entire outline would raise the extension nearly to the top of the stands. The three windows retain the two lower tiers and a separate annex. The stadium keeps its authored model.

The survey uses the point returns from `USGS 3DEP USGS_LPC_TX_RedRiver_3Area_B2_2018_LAS_2019` at the same depth as the city pass. Each block digest was checked against the city receipt. The reviewed WGS84 windows in `wingSections` select portions of the source outlines. They cannot extend a footprint or cover a building mask. After the 0.6 m landmark setback the compiler clips the windows in order, giving earlier sections priority and omitting unselected areas.

| Model | Section ID | Interior samples | Median height |
| --- | --- | ---: | ---: |
| kyle-field | 131519867/upper | 466 | 22.2 m |
| kyle-field | 131519867/lower | 1,749 | 12.3 m |
| kyle-field | 131519867/annex | 747 | 10.8 m |

Each estimate is the median height of non-ground returns in the source footprint at least 2 m inside the selected window and away from the model and any preceding sections. Ground elevation at each return comes from the median of its nearest eight classified ground samples. The outlines and heights simplify roof slopes and rooftop equipment. The full-grid audit checks all listed section IDs and heights. Splitting a roof leaves the source count unchanged.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=college-station`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
