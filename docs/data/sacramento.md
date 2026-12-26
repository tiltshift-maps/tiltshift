# Sacramento, CA building survey

The [Sacramento register](../../compiler/city_surveys/sacramento.json) uses Sacramento city in CA (Census GEOID `0664000`). The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Each entry in `retainedWings` pairs a USA Structures roof ID with one landmark. Only these records are clipped 0.6 m beyond the building masks in the local frame. The selected portions have individual section IDs under the shared source ID. A missing roof, insufficient overlap or a small residual stops the full build. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Golden 1 Center.

## Source coverage

The USA Structures selection contains 163,480 footprints. The source supplied 32,343 usable heights. The lidar passes supplied another 114,371 estimates.

- [USGS 3DEP USGS_LPC_CA_NoCAL_Wildfires_B5a_2018](https://usgs-lidar-public.s3.amazonaws.com/USGS_LPC_CA_NoCAL_Wildfires_B5a_2018/ept.json) at octree depth 9 for missing heights in the windows listed in the register.
- [USGS 3DEP USGS_LPC_CA_NoCAL_Wildfires_B5a_2018](https://usgs-lidar-public.s3.amazonaws.com/USGS_LPC_CA_NoCAL_Wildfires_B5a_2018/ept.json) at octree depth 8 for missing heights in the selected area.
- [USGS 3DEP CA_UpperSouthAmerican_Eldorado_2019](https://usgs-lidar-public.s3.amazonaws.com/CA_UpperSouthAmerican_Eldorado_2019/ept.json) at octree depth 10 for missing heights in the windows listed in the register.
- [USGS 3DEP CA_FEMALevee_1_D23](https://usgs-lidar-public.s3.amazonaws.com/CA_FEMALevee_1_D23/ept.json) at octree depth 8 for missing heights in the windows listed in the register.

Before filtering tiny polygons and replacing overlaps with custom models, 16,766 records (10.3%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Adjoining roofs

USA Structures joins Golden 1 Center to multiple blocks of Downtown Commons. Keep the authored arena and restore the west blocks, the narrow high-rise and podium to the north, and the two lower roofs to the northeast. Gaps in the point returns along the middle of the complex keep the pedestrian approaches open.

The survey uses the point returns from `USGS 3DEP USGS_LPC_CA_NoCAL_Wildfires_B5a_2018` at the same depth as the city pass. Each block digest was checked against the city receipt. The reviewed WGS84 windows in `wingSections` select portions of the source outlines. They cannot extend a footprint or cover a building mask. After the 0.6 m landmark setback the compiler clips the windows in order, giving earlier sections priority and omitting unselected areas.

| Model | Section ID | Interior samples | Median height |
| --- | --- | ---: | ---: |
| golden-1-center | 11911726/high-rise | 834 | 60.9 m |
| golden-1-center | 11911726/terrace | 115 | 21.4 m |
| golden-1-center | 11911726/north-base | 1,133 | 15.9 m |
| golden-1-center | 11911726/north-east | 1,461 | 16.0 m |
| golden-1-center | 11911726/east-base | 1,429 | 10.2 m |
| golden-1-center | 11911726/west-top | 676 | 20.0 m |
| golden-1-center | 11911726/west-centre | 2,390 | 13.1 m |
| golden-1-center | 11911726/west-link | 197 | 10.8 m |
| golden-1-center | 11911726/west-south | 3,629 | 17.5 m |
| golden-1-center | 11911726/west-entry | 159 | 10.8 m |

Each estimate is the median height of non-ground returns in the source footprint at least 2 m inside the selected window and away from the model and any preceding sections. Ground elevation at each return comes from the median of its nearest eight classified ground samples. The outlines and heights simplify roof slopes and rooftop equipment. The full-grid audit checks all listed section IDs and heights. Splitting a roof leaves the source count unchanged.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=sacramento`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
