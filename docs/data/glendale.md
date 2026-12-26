# Glendale, AZ building survey

The [Glendale register](../../compiler/city_surveys/glendale.json) uses Glendale city in AZ (Census GEOID `0427820`).  The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — State Farm Stadium.

## Source coverage

The USA Structures selection contains 79,963 footprints. The source supplied 69,182 usable heights. The lidar passes supplied another 6,947 estimates.

- [USGS 3DEP AZ_MaricopaPinal_1_2020](https://usgs-lidar-public.s3.amazonaws.com/AZ_MaricopaPinal_1_2020/ept.json) at octree depth 9 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 3,834 records (4.8%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## State Farm Stadium

The stadium model includes the grass tray parked outside the southeast doors. Its top lies 8.8 m below stadium level. The apron follows the published local ground, so flattening it hides the field markings and most of the turf.

The `localDepression` setting selects the original 32 m grid from `glendale-sports` in the pinned tile release. The asset step checks the source against the release manifest. The compiler verifies the staged hashes again and translates the grid by the same offset as the model, rounded to the nearest metre for the existing BH01 format. It subtracts the height at the grid node nearest the stadium and retains only drops below that reference. The ground follows the survey to 370 m, then tapers to city grade over 180 m. All four edges have zero height so the rest of the city remains flat.

This 568-byte local grid leaves the original meshes and their positions intact. The apron follows the grid when the SDK loads terrain, its default setting. Turning terrain off flattens the apron again. The city file and the catalog both reference the same grid. The audit rebuilds its bytes and compares them with the compiled file.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=glendale`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
