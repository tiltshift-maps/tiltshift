# Kaʻūpūlehu, HI building survey

The [Kaʻūpūlehu register](../../compiler/city_surveys/kaupulehu.json) uses North Kona CCD in HI (Census GEOID `1500192610`). For Kaʻūpūlehu the survey uses the broader North Kona Census County Division. The camera opens near the resort.

The survey retains these custom models — Four Seasons Resort Hualālai · Guest Bungalow.

## Source coverage

The USA Structures selection contains 20,456 footprints. The source supplied 0 usable heights. The 3DEP passes supplied another 15,402 estimates.

- [USGS 3DEP HI_Hawaii_Island_2017](https://usgs-lidar-public.s3.amazonaws.com/HI_Hawaii_Island_2017/ept.json) at octree depth 9 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 5,054 records (24.7%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=kaupulehu`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
