# Teton Village, WY building survey

The [Teton Village register](../../compiler/city_surveys/teton-village.json) uses Teton Village CDP in WY (Census GEOID `5675935`). The local terrain slopes steeply. Each sampled roof uses nearby ground returns to estimate its height above grade. The tram is preserved as a separate model.

The survey retains these custom models — Jackson Hole Aerial Tram.

## Source coverage

The USA Structures selection contains 596 footprints. The source supplied 0 usable heights. The 3DEP passes supplied another 569 estimates.

- [USGS 3DEP WY_NConverse_5_2020](https://usgs-lidar-public.s3.amazonaws.com/WY_NConverse_5_2020/ept.json) at octree depth 9 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 27 records (4.5%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=teton-village`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
