# Chicago, IL building survey

The [Chicago register](../../compiler/city_surveys/chicago.json) uses Chicago city in IL (Census GEOID `1714000`). The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Each entry in `retainedWings` pairs a USA Structures roof ID with one landmark. Only these records are clipped 0.6 m beyond the building masks in the local frame. The selected portions have individual section IDs under the shared source ID. A missing roof, insufficient overlap or a small residual stops the full build. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Soldier Field, Rate Field, Rockefeller Memorial Chapel, Harper Memorial Library, United Center, Wrigley Field.

## Source coverage

The USA Structures selection contains 625,754 footprints. The source supplied 481,334 usable heights. The lidar passes supplied another 124,533 estimates.

- [USGS 3DEP USGS_LPC_IL_4County_Cook_2017_LAS_2019](https://usgs-lidar-public.s3.amazonaws.com/USGS_LPC_IL_4County_Cook_2017_LAS_2019/ept.json) at octree depth 9 for missing heights in the windows listed in the register.
- [USGS 3DEP USGS_LPC_IL_4County_Cook_2017_LAS_2019](https://usgs-lidar-public.s3.amazonaws.com/USGS_LPC_IL_4County_Cook_2017_LAS_2019/ept.json) at octree depth 7 for missing heights in the selected area.
- [USGS 3DEP USGS_LPC_IL_4County_Cook_2017_LAS_2019](https://usgs-lidar-public.s3.amazonaws.com/USGS_LPC_IL_4County_Cook_2017_LAS_2019/ept.json) at octree depth 8 for missing heights in the windows listed in the register.
- [USGS 3DEP USGS_LPC_IL_4County_Cook_2017_LAS_2019](https://usgs-lidar-public.s3.amazonaws.com/USGS_LPC_IL_4County_Cook_2017_LAS_2019/ept.json) at octree depth 8 for missing heights in the windows listed in the register.
- [USGS 3DEP USGS_LPC_IL_4County_Cook_2017_LAS_2019](https://usgs-lidar-public.s3.amazonaws.com/USGS_LPC_IL_4County_Cook_2017_LAS_2019/ept.json) at octree depth 8 for missing heights in the windows listed in the register.

Before filtering tiny polygons and replacing overlaps with custom models, 19,887 records (3.2%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Large selections

The full bounding rectangle contains 1,023,856 candidates. The reader splits a large query along its longer axis and compares the union of child IDs with an independent count. The first split shares 727 IDs along the seam. Each ID is fetched once, in sorted order, before clipping the selection to the city. An incomplete response stops the build.

## Adjoining roofs

A single USA Structures outline wraps around two courtyards and joins several neighboring wings to Harper Memorial Library. Keep the custom library and recover the attached north, east and west roofs at the heights of the respective lidar groups. The two open courts stay unbuilt.

The survey uses the point returns from `USGS 3DEP USGS_LPC_IL_4County_Cook_2017_LAS_2019` at the same depth as the city pass. Each block digest was checked against the city receipt. The reviewed WGS84 windows in `wingSections` select portions of the source outlines. They cannot extend a footprint or cover a building mask. After the 0.6 m landmark setback the compiler clips the windows in order, giving earlier sections priority and omitting unselected areas.

| Model | Section ID | Interior samples | Median height |
| --- | --- | ---: | ---: |
| harper-memorial-library | 41128387/west-north | 55 | 22.0 m |
| harper-memorial-library | 41128387/west | 57 | 19.0 m |
| harper-memorial-library | 41128387/west-base | 99 | 19.7 m |
| harper-memorial-library | 41128387/inner-west | 34 | 17.3 m |
| harper-memorial-library | 41128387/inner-east | 43 | 23.1 m |
| harper-memorial-library | 41128387/north | 96 | 19.9 m |
| harper-memorial-library | 41128387/east-north | 20 | 24.3 m |
| harper-memorial-library | 41128387/east | 52 | 19.1 m |
| harper-memorial-library | 41128387/east-base | 70 | 21.4 m |

Each estimate is the median height of non-ground returns in the source footprint at least 2 m inside the selected window and away from the model and any preceding sections. Ground elevation at each return comes from the median of its nearest eight classified ground samples. The outlines and heights simplify roof slopes and rooftop equipment. The full-grid audit checks all listed section IDs and heights. Splitting a roof leaves the source count unchanged.

## Stadium edge and secondary heights

Source polygon `42888104` is a narrow strip on the northwest edge of Soldier Field. It overlaps the stadium mask. Of 172 nearby non-ground returns in its source footprint, 141 are below 2 m above local ground. The higher returns are concentrated on the edge of the stadium. The reviewed fragment rule keeps this strip from becoming a separate 9.4 m wall.

The three finer Cook County passes filled another 97,844 missing heights. Comparing all 625,754 records against the preceding extract confirmed that the coordinates, identifiers and every previously populated height stayed unchanged.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=chicago`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
