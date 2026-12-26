# Ho Chi Minh City building survey

The [city register](../../compiler/city_surveys/ho-chi-minh-city.json) covers central Ho Chi Minh City, the contiguous urban area and parts of adjacent suburbs. It omits distant administrative territory. The release has 2,047,535 building polygons before custom landmark replacement. The city compiler retains all six existing landmark models.

## Reproduce the extract

Use the compiler’s Python environment at the repository root. The footprint archive needs 1.91 GB, plus space for the extracts. Keep source files and audit receipts outside Git. The commands download only selected raster windows.

```sh
export PYTHONPATH=compiler
mkdir -p .cache
work=$(mktemp -d .cache/ho-chi-minh-city.XXXXXX)
city=ho-chi-minh-city
curl -fL --retry 3 "https://storage.googleapis.com/open-buildings-data/v3/polygons_s2_level_4_gzip/317_buildings.csv.gz" -o "$work/317.csv.gz"
python compiler/city_surveys/open_buildings.py --city "$city" "$work/317.csv.gz" "$work/base.geojsonl.gz"
python compiler/city_surveys/temporal_towers.py --city "$city" "$work/base.geojsonl.gz" "$work/survey.geojsonl.gz"
python -m unittest discover -s tests/data -p 'test_open_buildings.py'
python -m unittest discover -s tests/data -p 'test_temporal_towers.py'
```

Continue with [compile, check and photograph](city-surveys.md#compile-check-and-photograph). A fresh output from the first command with `--bbox 106.695 10.765 106.712 10.785` is useful for inspection. Only the complete base extract with its adjacent audit file passes the second command’s checks.

### Match the reviewed landmarks

The eight original replacement rings separate host map footprints under the six models from surrounding buildings. This keeps the tower and spire of Landmark 81 visible. The camera opens at Tân Định Church. This inventory includes the [Museum of Ho Chi Minh City](https://github.com/tiltshift-maps/tiltshift/pull/253) added after the shared survey branch. If using an older branch, fetch main and replace the shared asset staging step with these commands. They read the reviewed lot directory and tile release into the temporary work folder.

```sh
repo="$PWD"
git archive 4b9970060f82524da9fcc27f8c2ca6d431ade0ae site/ui/lots.json tiles.json | tar -x -C "$work"
(cd "$work" && node "$repo/compiler/city_surveys/assets.mjs" ho-chi-minh-city assets)
```

Then run the compiler and verification commands in the [shared workflow](city-surveys.md#compile-check-and-photograph).

## Base survey

The reader selects [Open Buildings v3](https://sites.research.google/gr/open-buildings/) tile 317 detections with an area of at least 15 m² and score of at least 0.70. From [Open Buildings Temporal 2023](https://sites.research.google/gr/open-buildings/temporal/), it uses the median of supported interior height predictions. The South and Southeast Asia building presence threshold is 0.34, following [Sirko et al., Table 11](https://arxiv.org/abs/2310.11622). Outlines scoring below 0.85 need support under at least half the sampled area. Detection scores are uncalibrated.

The audit records 196 windows from 24 EPSG:32648 rasters. Of 2,412,069 candidate polygons, 2,047,515 had sufficient height evidence. The reader samples 2 m overview pixels. The [effective resolution is about 4 m](https://developers.google.com/earth-engine/datasets/catalog/GOOGLE_Research_open-buildings-temporal_v1). Dense blocks can merge, newer buildings can be absent and tall towers may appear too short. The source caps heights at 100 m. Existing custom models include Landmark 81 and Bitexco Financial Tower.

A second check compared predictions in a 6 km downtown square. It excluded roofs that crossed the edge of a 5 km processing cell. Across 86,257 base footprints with usable predictions in both 2022 and 2023, the median absolute difference was 1.0 m. For the 188 that reached at least 55 m in either year, the median difference was 12.66 m. These comparisons reflect model variability and changes on the ground.

## Supplemental tower estimates

The second command checks the base digest and raster receipt before adding 20 estimates in a 6 km square around the centre. It preserves every base polygon. These additional outlines trace compact regions of high predicted height and building presence. Their shapes represent the high part of a building and can omit lower podiums, terraces and setbacks. The median 2023 estimate is used without extrapolating above the model’s limit.

- The starting mask requires a predicted height of at least 55 m and a presence score of at least 0.45. The reader removes narrow connections using two iterations of binary opening. It discards holes, clipped edges and regions outside 300–4,000 m². Each shape must occupy at least 65% of its oriented bounding rectangle, span at least 12 m and have an aspect ratio of at most 3 to 1.
- A second mask at 65 m and 0.55 must retain one connected core containing at least 55% of the initial area. At 45 m and 0.35, the enclosing region may occupy at most 160% of the original area. This rejects many cases where adjacent towers merge.
- The gap between the 10th and 90th height percentiles cannot exceed 30 m. A 2.25 m simplification must preserve at least 84% intersection over union with the starting contour. The reader rejects any estimate within 2 m of an existing base outline or a neighboring estimate.
- In the same location in the 2022 Temporal raster, at least 75% of the starting pixels must reach 45 m height and 0.40 presence. The median among those pixels must be within 20 m of the 2023 median. The two annual outputs share a model and can share errors. Agreement is evidence of persistence. It cannot establish surveyed accuracy.

The two-year review left 74 candidates. The clearance check excluded 54 of them without removing any existing outline. The 20 accepted estimates range from 66.3 to 96.7 m. The smallest fraction supported in 2022 was 80.5%, and the median absolute difference between the two annual estimates was 3.2 m. The selection explicitly favors persistent shapes. Each accepted row carries the source label `estimated-tower+temporal-2023` and no polygon detection confidence. Its audit records pixel counts, height distribution and area. Keep the digest pins in the register synchronized with the reviewed base, additional input windows and final survey.

## Credits

Google Research Open Buildings v3 and Open Buildings Temporal 2022 and 2023, filtered and adapted for approximate 3D display under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Contains modified Copernicus Sentinel data 2022 and 2023.

Source licensing and local publication requirements are separate considerations. Review [Vietnam's survey and mapping framework](https://vanban.chinhphu.vn/?docid=206110&pageid=27160) where applicable before distribution.
