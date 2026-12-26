# Mumbai building survey

This review pack covers the central city and suburbs inside the [configured window](../../compiler/city_surveys/mumbai.json). The window can include land outside the municipality. It generalizes the footprints to a 4 m projected grid, keeps the strongest coincident detection and rounds predicted heights to 4 m steps. The shapes illustrate neighborhoods. They are unsuitable for surveying, route safety or ownership decisions.

## Reproduce the extract

Use the compiler’s Python environment. Store source files and audit receipts outside Git. Rebuilding reads a large footprint archive and selected height raster windows.

```sh
export PYTHONPATH=compiler
mkdir -p .cache
work=$(mktemp -d .cache/mumbai.XXXXXX)
city=mumbai
curl -fL --retry 3 "https://storage.googleapis.com/open-buildings-data/v3/polygons_s2_level_4_gzip/3bf_buildings.csv.gz" -o "$work/3bf.csv.gz"
python compiler/city_surveys/open_buildings.py --city "$city" "$work/3bf.csv.gz" "$work/survey.geojsonl.gz"
```

Continue with [compile, check and photograph](city-surveys.md#compile-check-and-photograph). Use the verification command against the complete extract. A smaller window is only for source inspection.

## Review and credits

Google Research [Open Buildings v3](https://sites.research.google/gr/open-buildings/) outlines and [Open Buildings Temporal](https://sites.research.google/gr/open-buildings/temporal/) 2023 heights, adapted for approximate 3D geometry under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Contains modified Copernicus Sentinel data 2023.

The common reader checks the projected EPSG:32643 raster grid, the source tile and the decoded-window fingerprints. It selects outlines of at least 15 m² with detection scores of at least 0.70. Scores below 0.85 require model support across half of the sampled area. The presence threshold uses 0.34 for South and Southeast Asia from [Sirko et al., Table 11](https://arxiv.org/abs/2310.11622). The scores are uncalibrated. The height model tops out at 100 m, so the SDK keeps the existing landmarks and can preserve taller world features. Small, crowded structures and newer neighborhoods can have gaps.

The source license and the applicable regional rules are distinct. Review India’s [DST geospatial guidance](https://www.dst.gov.in/static/uploads/2025/10/2a1131b914d01d894ff991a51149ffd7.pdf), including accuracy and hosting requirements, before distributing a production pack. Generalizing these layers does not establish compliance.
