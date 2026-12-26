# San Diego, CA building survey

The [San Diego register](../../compiler/city_surveys/san-diego.json) uses San Diego city in CA (Census GEOID `0666000`). The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Each entry in `retainedWings` pairs a USA Structures roof ID with one landmark. Only these records are clipped 0.6 m beyond the building masks in the local frame. The selected portions have individual section IDs under the shared source ID. A missing roof, insufficient overlap or a small residual stops the full build. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Petco Park, Hardy Memorial Tower, Hepner Hall, Price Center.

## Source coverage

The USA Structures selection contains 310,375 footprints. The source supplied 62,470 usable heights. The lidar passes supplied another 219,099 estimates.

- [USGS 3DEP CA_SanDiegoQL2_2014](https://usgs-lidar-public.s3.amazonaws.com/CA_SanDiegoQL2_2014/ept.json) at octree depth 9 for missing heights in the windows listed in the register.
- [USGS 3DEP CA_SanDiegoQL2_2014](https://usgs-lidar-public.s3.amazonaws.com/CA_SanDiegoQL2_2014/ept.json) at octree depth 7 for missing heights in the selected area.
- [USGS 3DEP CA_SanDiegoQL2_2014](https://usgs-lidar-public.s3.amazonaws.com/CA_SanDiegoQL2_2014/ept.json) at octree depth 8 for missing heights in the windows listed in the register.
- [USGS 3DEP CA_SanDiegoQL2_2014](https://usgs-lidar-public.s3.amazonaws.com/CA_SanDiegoQL2_2014/ept.json) at octree depth 8 for missing heights in the windows listed in the register.
- [USGS 3DEP CA_SanDiegoQL2_2014](https://usgs-lidar-public.s3.amazonaws.com/CA_SanDiegoQL2_2014/ept.json) at octree depth 8 for missing heights in the windows listed in the register.

Before filtering tiny polygons and replacing overlaps with custom models, 28,806 records (9.3%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Adjoining roofs

The source combines Hardy Memorial Tower and Hepner Hall with the surrounding campus. The northern cut follows the tower mask. The southern windows stop outside Hepner Hall, leaving its entry and court open. A second record joins the west side of Petco Park to a separate high-rise, lower terrace and podium. Only the neighboring block is selected there.

The survey uses the point returns from `USGS 3DEP CA_SanDiegoQL2_2014` at the same depth as the city pass. Each block digest was checked against the city receipt. The reviewed WGS84 windows in `wingSections` select portions of the source outlines. They cannot extend a footprint or cover a building mask. After the 0.6 m landmark setback the compiler clips the windows in order, giving earlier sections priority and omitting unselected areas.

| Model | Section ID | Interior samples | Median height |
| --- | --- | ---: | ---: |
| hardy-memorial-tower | 16608287/north-tower | 697 | 20.4 m |
| hardy-memorial-tower | 16608287/north-hall | 1,955 | 16.5 m |
| hardy-memorial-tower | 16608287/west-hall | 1,919 | 10.3 m |
| hardy-memorial-tower | 16608287/west-link | 320 | 8.4 m |
| hardy-memorial-tower | 16608287/east-hall | 1,805 | 9.0 m |
| hardy-memorial-tower | 16608287/east-arcade | 641 | 5.0 m |
| hardy-memorial-tower | 16608287/east-center | 915 | 9.4 m |
| hardy-memorial-tower | 16608287/east-labs | 1,020 | 7.4 m |
| hardy-memorial-tower | 16608287/southeast | 1,471 | 10.1 m |
| hardy-memorial-tower | 16608287/central-link | 423 | 5.0 m |
| hardy-memorial-tower | 16608287/southeast-link | 250 | 3.4 m |
| hardy-memorial-tower | 16608287/southwest-link | 2,595 | 7.3 m |
| hardy-memorial-tower | 16608287/southwest-hall | 3,632 | 9.5 m |
| petco-park | 8626127/west-tower | 2,309 | 108.9 m |
| petco-park | 8626127/north-terrace | 1,403 | 64.9 m |
| petco-park | 8626127/podium-east | 759 | 24.5 m |
| petco-park | 8626127/podium-west | 718 | 18.6 m |

Each estimate is the median height of non-ground returns in the source footprint at least 2 m inside the selected window and away from the model and any preceding sections. Ground elevation at each return comes from the median of its nearest eight classified ground samples. The outlines and heights simplify roof slopes and rooftop equipment. The full-grid audit checks all listed section IDs and heights. Splitting a roof leaves the source count unchanged.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=san-diego`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
