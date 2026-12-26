# New Orleans, LA building survey

The [New Orleans register](../../compiler/city_surveys/new-orleans.json) uses New Orleans city in LA (Census GEOID `2255000`). The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Each entry in `retainedWings` pairs a USA Structures roof ID with one landmark. Only these records are clipped 0.6 m beyond the building masks in the local frame. The selected portions have individual section IDs under the shared source ID. A missing roof, insufficient overlap or a small residual stops the full build. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Caesars Superdome, Smoothie King Center, Gibson Hall.

## Source coverage

The USA Structures selection contains 131,253 footprints. The source supplied 117,108 usable heights. The lidar passes supplied another 12,274 estimates.

- [USGS 3DEP LA_2021GNO_1_C22](https://usgs-lidar-public.s3.amazonaws.com/LA_2021GNO_1_C22/ept.json) at octree depth 10 for missing heights in the windows listed in the register.
- [USGS 3DEP LA_2021GNO_1_C22](https://usgs-lidar-public.s3.amazonaws.com/LA_2021GNO_1_C22/ept.json) at octree depth 9 for missing heights in the selected area.
- [USGS 3DEP LA_CoastalLouisiana_1_2020](https://usgs-lidar-public.s3.amazonaws.com/LA_CoastalLouisiana_1_2020/ept.json) at octree depth 9 for missing heights in the windows listed in the register.

Before filtering tiny polygons and replacing overlaps with custom models, 1,871 records (1.4%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Adjoining roofs

One survey outline joins the two arenas and the decks around the Superdome. Keep the two west deck levels and split the lower east decks north and south of the entrance. The windows stop outside the connecting walks and clear the entire Smoothie King Center. They simplify the slopes of the deck ramps.

The survey uses the point returns from `USGS 3DEP LA_2021GNO_1_C22` at the same depth as the city pass. All overlapping block digests were verified against the original city receipts. The reviewed WGS84 windows in `wingSections` select portions of the source outlines. They cannot extend a footprint or cover a building mask. After the 0.6 m landmark setback the compiler clips the windows in order, giving earlier sections priority and omitting unselected areas.

| Model | Section ID | Interior samples | Median height |
| --- | --- | ---: | ---: |
| caesars-superdome | 56398088/west-outer | 5,350 | 7.6 m |
| caesars-superdome | 56398088/west-inner | 8,375 | 6.1 m |
| caesars-superdome | 56398088/northeast-inner | 686 | 6.2 m |
| caesars-superdome | 56398088/northeast-outer | 2,473 | 4.3 m |
| caesars-superdome | 56398088/southeast-inner | 564 | 6.0 m |
| caesars-superdome | 56398088/southeast-outer | 1,935 | 4.2 m |

Each estimate is the median height of non-ground returns in the source footprint at least 2 m inside the selected window and away from the model and any preceding sections. Ground elevation at each return comes from the median of its nearest eight classified ground samples. The outlines and heights simplify roof slopes and rooftop equipment. The full-grid audit checks all listed section IDs and heights. Splitting a roof leaves the source count unchanged.

Additional lidar blocks and their SHA-256 digests

- `ept-data/10-735-499-511.laz` · `5ad4f8acd8ce44b699aca5522af1f580674d9ee7f7d4ccecbf34d84ce3c1621c`
- `ept-data/10-736-495-511.laz` · `14064660557190a762cacc1d9886c0724fbcc4fd492cdc01339fb0750b2bdcb4`
- `ept-data/10-736-499-511.laz` · `1a149f1f73b95267532b60d02be1d5ea1daa92f2e07f457084ce10a054e27c1d`
- `ept-data/10-737-499-511.laz` · `14a7155a4b0dcfebde16d5d5b91a56ed324f79eefc3e12963d1ea2cd4c3d16bd`

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=new-orleans`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
