# Bloomington, IN building survey

The [Bloomington register](../../compiler/city_surveys/bloomington.json) uses Bloomington city in IN (Census GEOID `1805860`). The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Each entry in `retainedWings` pairs a USA Structures roof ID with one landmark. Only these records are clipped 0.6 m beyond the building masks in the local frame. The selected portions have individual section IDs under the shared source ID. A missing roof, insufficient overlap or a small residual stops the full build. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Indiana Memorial Union, Sample Gates.

## Source coverage

The USA Structures selection contains 15,837 footprints. The source supplied 0 usable heights. The lidar passes supplied another 15,611 estimates.

- [USGS 3DEP IN_Statewide_Opt2_B4_2017](https://usgs-lidar-public.s3.amazonaws.com/IN_Statewide_Opt2_B4_2017/ept.json) at octree depth 9 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 226 records (1.4%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Adjoining roofs

The survey includes an L-shaped roof behind the Indiana Memorial Union. Keep this lower north wing while leaving its open court and the modeled main building clear.

The survey uses the point returns from `USGS 3DEP IN_Statewide_Opt2_B4_2017` at the same depth as the city pass. Each block digest was checked against the city receipt. The reviewed WGS84 windows in `wingSections` select portions of the source outlines. They cannot extend a footprint or cover a building mask. After the 0.6 m landmark setback the compiler clips the windows in order, giving earlier sections priority and omitting unselected areas.

| Model | Section ID | Interior samples | Median height |
| --- | --- | ---: | ---: |
| indiana-memorial-union | 46163788/north | 2,285 | 8.0 m |

Each estimate is the median height of non-ground returns in the source footprint at least 2 m inside the selected window and away from the model and any preceding sections. Ground elevation at each return comes from the median of its nearest eight classified ground samples. The outlines and heights simplify roof slopes and rooftop equipment. The full-grid audit checks all listed section IDs and heights. Splitting a roof leaves the source count unchanged.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=bloomington`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
