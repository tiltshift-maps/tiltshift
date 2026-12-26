# Arlington, VA building survey

The [Arlington register](../../compiler/city_surveys/arlington-va.json) uses Arlington CDP in VA (Census GEOID `5103000`).  The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. The existing DC catalog lists the Pentagon outside its survey coverage. The Arlington register uses the same origin and scale as DC. `regionLandmarks` selects only the Pentagon and stages both of its published meshes. When assembling these two surveys keep the DC region, omit only the Pentagon from its list of places, and use the Arlington entry for that destination. Keep all other DC place links. This branch does not alter the published DC data.

The survey retains these custom models — The Pentagon.

## Source coverage

The USA Structures selection contains 35,061 footprints. The source supplied 33,501 usable heights. The lidar passes supplied another 1,332 estimates.

- [USGS 3DEP VA_NorthernVA_1_B22](https://usgs-lidar-public.s3.amazonaws.com/VA_NorthernVA_1_B22/ept.json) at octree depth 9 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 228 records (0.7%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=arlington-va`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
