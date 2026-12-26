# Cleveland, OH building survey

The [Cleveland register](../../compiler/city_surveys/cleveland.json) uses Cleveland city in OH (Census GEOID `3916000`). The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Each entry in `retainedWings` pairs a USA Structures roof ID with one landmark. Only these records are clipped 0.6 m beyond the building masks in the local frame. The selected portions have individual section IDs under the shared source ID. A missing roof, insufficient overlap or a small residual stops the full build. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Huntington Bank Field, Progressive Field.

## Source coverage

The USA Structures selection contains 168,566 footprints. The source supplied 132,340 usable heights. The lidar passes supplied another 34,694 estimates.

- [USGS 3DEP OH_Statewide_Phase1_1_2019](https://usgs-lidar-public.s3.amazonaws.com/OH_Statewide_Phase1_1_2019/ept.json) at octree depth 10 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 1,532 records (0.9%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Adjoining roofs

The source connects Progressive Field to another arena and the surrounding parking structures by narrow elevated walkways. The model covers the ballpark only. The separate arena has a higher central roof and a lower perimeter. The two garage wings and the block farther west use their own measured height samples. The bridge spans are left open to avoid walls across the roads.

The survey uses the point returns from `USGS 3DEP OH_Statewide_Phase1_1_2019` at the same depth as the city pass. Each block digest was checked against the city receipt. The reviewed WGS84 windows in `wingSections` select portions of the source outlines. They cannot extend a footprint or cover a building mask. After the 0.6 m landmark setback the compiler clips the windows in order, giving earlier sections priority and omitting unselected areas.

| Model | Section ID | Interior samples | Median height |
| --- | --- | ---: | ---: |
| progressive-field | 101599671/arena-upper | 1,878 | 35.4 m |
| progressive-field | 101599671/arena | 6,425 | 25.6 m |
| progressive-field | 101599671/west-block | 2,204 | 17.0 m |
| progressive-field | 101599671/garage-north | 2,915 | 14.4 m |
| progressive-field | 101599671/garage-east | 2,710 | 12.1 m |

Each estimate is the median height of non-ground returns in the source footprint at least 2 m inside the selected window and away from the model and any preceding sections. Ground elevation at each return comes from the median of its nearest eight classified ground samples. The outlines and heights simplify roof slopes and rooftop equipment. The full-grid audit checks all listed section IDs and heights. Splitting a roof leaves the source count unchanged.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=cleveland`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
