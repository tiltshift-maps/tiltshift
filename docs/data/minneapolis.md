# Minneapolis, MN building survey

The [Minneapolis register](../../compiler/city_surveys/minneapolis.json) uses Minneapolis city in MN (Census GEOID `2743000`). The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Each entry in `retainedWings` pairs a USA Structures roof ID with one landmark. Only these records are clipped 0.6 m beyond the building masks in the local frame. The selected portions have individual section IDs under the shared source ID. A missing roof, insufficient overlap or a small residual stops the full build. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — Target Field, Huntington Bank Stadium, Northrop Auditorium, U.S. Bank Stadium.

## Source coverage

The USA Structures selection contains 132,043 footprints. The source supplied 15,395 usable heights. The lidar passes supplied another 116,007 estimates.

- [USGS 3DEP MN_CentralMissRiver_4_B22](https://usgs-lidar-public.s3.amazonaws.com/MN_CentralMissRiver_4_B22/ept.json) at octree depth 8 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 641 records (0.5%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Separating the downtown skyways

USA Structures record `67969451` is one connected 62 ha polygon. It includes Target Field, skyways and much of the downtown business district, extending about 1.5 km south. Its single estimated height of 38.81 m would make a continuous wall across multiple streets. Omitting it would remove survey coverage for most of the central skyline.

The reviewed windows use the same `MN_CentralMissRiver_4_B22` USGS point cloud as the city pass. A check against the receipt confirmed all 73 contributing blocks. The ballpark keeps its own model. After removing the ballpark footprint, a 5.25 m inward and outward offset separates narrow connections from the main blocks. Each reviewed window is clipped to the original survey footprint. The selected 63 lower blocks use the 65th percentile of ordinary non-ground returns within a 2 m inset, after excluding the higher sections. Areas with sparse or ambiguous returns are left to the basemap. The skyways are not extruded as solid walls.

### Tall buildings

The 2022 lidar flags many tall roof returns as high noise and withholds them from ordinary height fitting. The general fitter continues to exclude these points. For this one shared outline the review separately identified level clusters above 75 m and checked them against nearby building records from the [FAA Daily Digital Obstacle File](https://www.faa.gov/air_traffic/flight_info/aeronav/digital_products/dailydof/). A cluster needed at least 40 occupied square metres sampled within 4 m of a common height, a hull of at least 180 m² and an independently listed building within 23 m with a compatible height. The reviewed estimates below use the median of that lidar cluster, with one sample per square metre. The FAA positions and obstruction heights served as a cross-check only. Obstruction heights can include antennas.

The 15 separate upper sections are visual estimates. Their rectangular windows approximate the roof plates and have priority over the lower blocks. These shapes are unsuitable for measurement or navigation. The full tile audit verifies each listed height and section ID.

| Section | Occupied m² sampled | Roof estimate | FAA check ID |
| --- | ---: | ---: | --- |
| tower-24 | 668 | 235.4 m | 27-000387 |
| tower-18 | 379 | 228.8 m | 27-001025 |
| tower-25 | 309 | 224.2 m | 27-001130 |
| tower-3 | 565 | 197.6 m | 27-000849 |
| tower-37 | 472 | 162.1 m | 27-000759 |
| tower-19 | 394 | 161.1 m | 27-001263 |
| tower-47 | 403 | 147.1 m | 27-001030 |
| tower-15 | 439 | 133.0 m | 27-001141 |
| tower-4 | 355 | 130.3 m | 27-000947 |
| tower-56 | 330 | 122.8 m | 27-001267 |
| tower-48 | 879 | 120.4 m | 27-000997 |
| tower-3-b | 311 | 114.5 m | 27-000994 |
| tower-60 | 524 | 92.6 m | 27-000762 |
| tower-35 | 729 | 80.1 m | 27-001269 |
| tower-61 | 230 | 78.8 m | 27-001268 |

The [FAA reference](https://www.faa.gov/air_traffic/flight_info/aeronav/obst_data/doffaqs/) is public domain. The original Daily DOF CSV ZIP used for verification has SHA-256 `d3a87f528b0f2e9c1a75532577f25fa87ba9b14a62e0344ae8025756f2251a0c`. No FAA data file is distributed with the map. The section geometry and lidar estimates are recorded in the city register.

## South edge of U.S. Bank Stadium

A separate review caught a 9.83 m roof fragment at the stadium entrance. USA Structures record `70288924` covers 548 m² with a third of the outline inside the authored model. The check reused 15 verified blocks from the same Minnesota survey. Inside the stadium mask plus a 0.6 m setback the 183 non-ground samples have a median height of 32.1 m. The 54 outside have a median height of 4.0 m and none exceed 10 m. The compiler omits this fragment to avoid projecting the stadium wall across the approach. This change affects the drawn geometry only.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=minneapolis`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
