# Kaʻūpūlehu, Hawaiʻi

The [source register](../../compiler/city_surveys/kaupulehu.json) covers the North Kona Census County Division (GEOID `1500192610`). The camera opens at the custom guest bungalow at Four Seasons Resort Hualālai. The survey preserves its meshes, source credit and license.

## Roof heights

The boundary contains 20,456 USA Structures outlines. None came with a usable height. The first [USGS 3DEP pass](https://usgs-lidar-public.s3.amazonaws.com/HI_Hawaii_Island_2017/ept.json) supplied 15,402 heights. A second pass over [NOAA project 5017](https://noaa-nos-coastal-lidar-pds.s3.amazonaws.com/entwine/geoid12b/5017/ept.json) added 64 without changing any earlier estimates. Both use octree depth 9. The remaining 4,990 outlines use a footprint-based height if retained. A footprint can yield several roof sections. Façades and window layouts are illustrative.

| Distance from the bungalow | Outlines | USGS heights | After both passes | Area with a height |
| --- | ---: | ---: | ---: | ---: |
| 250 m | 35 | 29 | 31 | 96.78% → 98.00% |
| 500 m | 144 | 92 | 111 | 87.97% → 91.12% |
| 1,200 m | 513 | 262 | 322 | 74.44% → 79.60% |

## How the second pass was selected

The 2013 flight records unclassified surfaces as well as ground. A high return can come from a tree. To select the 49 geographic windows in the register, I checked the returns inside each outline against two other flights. I estimated local grade separately for each flight.

- The 2013 cloud needed at least eight points within 1.2 m of the fitted roof, accounting for at least 40% of usable returns. Their convex hull needed to span at least 15% of the footprint. The interquartile range of heights could be at most 3 m, with ground measurements within 50 m.
- An independent 2006 estimate needed to agree within 1.5 m. The newer USGS cloud also needed six or more points within 1.2 m of the 2013 height, covering at least 12% of the outline and accounting for at least 40% of usable returns.

The screen left 64 of 289 missing outlines in the review area. In a separate comparison of 150 buildings with USGS heights, the median absolute difference was 0.19 m. The flights cover different years, so a match does not establish present-day conditions.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=kaupulehu`, then [compile, verify and capture both themes](city-surveys.md#compile-check-and-photograph). The pinned windows select the reviewed outlines. The second pass accepts the project 5017 endpoint with horizontal EPSG 3712 and vertical EPSG 5703. It stores the geoid12b input separately from geoid18. The 2006 flight supplied a cross-check only.

## Coastal data acknowledgments

OCM Partners, [2013 USACE NCMP Topobathy Lidar, Big Island](https://www.fisheries.noaa.gov/inport/item/49745/full-list), accessed 26 December 2026 via NOAA Digital Coast. Credit to the U.S. Army Corps of Engineers, NCMP and the Joint Airborne Lidar Bathymetry Technical Center of Expertise (JALBTCX). The survey adapts the returns to estimated roof heights. For the independent check I used [2006 FEMA Hawaiian Islands lidar](https://www.fisheries.noaa.gov/inport/item/49743/full-list), also via NOAA Digital Coast.
