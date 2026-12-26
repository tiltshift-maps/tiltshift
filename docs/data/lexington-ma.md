# Lexington, MA building survey

The [Lexington register](../../compiler/city_surveys/lexington-ma.json) uses Lexington town in MA (Census GEOID `2501735215`). This is the Massachusetts survey.

The survey retains these custom models — Lexington High School, Buckman Tavern, Lexington Battle Green and Wilson Farm.

## Source coverage

The USA Structures selection contains 10,742 footprints. The source supplied 3,905 usable heights. The 3DEP passes supplied another 6,503 estimates.

- [USGS 3DEP MA_CentralEastern_1_2021](https://usgs-lidar-public.s3.amazonaws.com/MA_CentralEastern_1_2021/ept.json) at octree depth 9 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 334 records (3.1%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=lexington-ma`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.

### Match the reviewed landmarks

The four surveyed models include [Lexington Battle Green](https://github.com/tiltshift-maps/tiltshift/pull/235) and [Wilson Farm](https://github.com/tiltshift-maps/tiltshift/pull/241). Their original replacement rings prevent the host map from covering the custom buildings, including the greenhouses and nearby Buckman Tavern. If using an older branch, fetch main and replace the shared asset staging step with these commands. They read the reviewed lot directory and tile release into the temporary work folder.

```sh
repo="$PWD"
git archive 4b9970060f82524da9fcc27f8c2ca6d431ade0ae site/ui/lots.json tiles.json | tar -x -C "$work"
(cd "$work" && node "$repo/compiler/city_surveys/assets.mjs" lexington-ma assets)
```

Then run the compiler and verification commands in the [shared workflow](city-surveys.md#compile-check-and-photograph).
