# Buffalo, NY building survey

The [Buffalo register](../../compiler/city_surveys/buffalo.json) uses Buffalo city in NY (Census GEOID `3611000`).  The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. The reviewed `retainedWings` entry pairs a single USA Structures roof ID with a landmark. Only this roof is clipped 0.6 m beyond the building masks in the local frame. The selected portions have individual section IDs under the shared source ID. A missing roof, insufficient overlap or a small residual stops the full build. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — KeyBank Center.

## Source coverage

The USA Structures selection contains 92,945 footprints. The source supplied 44,011 usable heights. The lidar passes supplied another 48,353 estimates.

- [USGS 3DEP NY_3County_2019](https://usgs-lidar-public.s3.amazonaws.com/NY_3County_2019/ept.json) at octree depth 9 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 581 records (0.6%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## KeyBank Center and adjoining roofs

USA Structures record `92657334` combines the arena, the complex to its north and the garage to its east. Its single 45.2 m estimate would leave both a tall block over the garage and a short one over the hotel. The arena keeps its existing 3D model. To recover the other roofs, the compiler first cuts out the model with a 0.6 m setback. It then intersects the remaining footprint with four manually reviewed WGS84 windows in `wingSections`. Earlier windows have priority. Unselected gaps remain clear. A section without a height would inherit the source height.

The windows follow breaks in the 2019 USGS point cloud. The survey used the same 22 depth-9 and ancestor blocks from `NY_3County_2019` as the city pass, checking each against its recorded digest. Of the 18,953 non-ground returns inside the source footprint, the table counts those at least 2 m inside each section after excluding higher priority windows. Each estimate is the median of the return elevations relative to the median of the nearest eight classified ground samples. These are roof estimates, with sloped surfaces and mechanical equipment simplified.

| Section | Interior samples | Median height |
| --- | ---: | ---: |
| tower | 1,138 | 59.7 m |
| upper-rink | 845 | 33.9 m |
| podium | 1,470 | 27.6 m |
| garage | 2,059 | 16.8 m |

Each section has a separate record ID under `92657334/`. The full-grid audit checks that every section reaches the tiles and retains its listed height. The four sections come from one source feature and leave the source count unchanged.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=buffalo`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
