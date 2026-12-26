# Lawrence, KS building survey

The [Lawrence register](../../compiler/city_surveys/lawrence-ks.json) uses Lawrence city in KS (Census GEOID `2038900`). The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Each entry in `retainedWings` pairs a USA Structures roof ID with one landmark. Only these records are clipped 0.6 m beyond the building masks in the local frame. The selected portions have individual section IDs under the shared source ID. A missing roof, insufficient overlap or a small residual stops the full build. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Allen Fieldhouse, Campanile.

## Source coverage

The USA Structures selection contains 27,820 footprints. The source supplied 0 usable heights. The lidar passes supplied another 26,204 estimates.

- [USGS 3DEP USGS_LPC_KS_SCentral_L1_2015_LAS_2017](https://usgs-lidar-public.s3.amazonaws.com/USGS_LPC_KS_SCentral_L1_2015_LAS_2017/ept.json) at octree depth 7 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 1,616 records (5.8%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Adjoining roofs

The survey links the Allen Fieldhouse roof to buildings on the west. The west hall has a higher centre and lower sides, with another low range connecting it to the fieldhouse. The separate narrow extension to the north has few elevated returns and is excluded.

The survey uses the point returns from `USGS 3DEP USGS_LPC_KS_SCentral_L1_2015_LAS_2017` at the same depth as the city pass. Each block digest was checked against the city receipt. The reviewed WGS84 windows in `wingSections` select portions of the source outlines. They cannot extend a footprint or cover a building mask. After the 0.6 m landmark setback the compiler clips the windows in order, giving earlier sections priority and omitting unselected areas.

| Model | Section ID | Interior samples | Median height |
| --- | --- | ---: | ---: |
| allen-fieldhouse | 50703014/ridge | 988 | 16.8 m |
| allen-fieldhouse | 50703014/west | 2,078 | 10.5 m |
| allen-fieldhouse | 50703014/link | 2,095 | 9.6 m |

Each estimate is the median height of non-ground returns in the source footprint at least 2 m inside the selected window and away from the model and any preceding sections. Ground elevation at each return comes from the median of its nearest eight classified ground samples. The outlines and heights simplify roof slopes and rooftop equipment. The full-grid audit checks all listed section IDs and heights. Splitting a roof leaves the source count unchanged.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=lawrence-ks`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
