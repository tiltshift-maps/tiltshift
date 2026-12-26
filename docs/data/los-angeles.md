# Los Angeles building survey

Use the existing offline compiler environment. Replay the pinned Los Angeles survey in a fresh directory.

```sh
mkdir -p .cache
dir=$(mktemp -d .cache/los-angeles.XXXXXX)
python compiler/city_surveys/los_angeles.py "$dir/buildings.geojsonl.gz"
node compiler/city_surveys/assets.mjs los-angeles "$dir/assets"
python compiler/city_survey.py los-angeles "$dir/buildings.geojsonl.gz" "$dir/pack" --assets "$dir/assets"
python tests/data/verify_city_survey.py los-angeles "$dir/buildings.geojsonl.gz" "$dir/pack" --assets "$dir/assets"
node scripts/build.mjs --model-review
node tests/data/survey-views.mjs "$dir/assets" "$dir/pack" "$dir/shots"
PYTHONPATH=compiler python tests/data/test_los_angeles.py
```

County of Los Angeles, LARIAC, Pictometry and EagleView. [Countywide Building Outlines (2020)](https://www.arcgis.com/home/item.html?id=e6a1e375e12a4fe6849d896a26ec028a) and [DPW City Boundaries](https://services.arcgis.com/RmCCgQtiZLDCtblq/arcgis/rest/services/eGIS_Boundaries_Political/FeatureServer/4). County of Los Angeles, California, Enterprise GIS Repository, accessed December 26, 2026. Adapted for illustrative geometry and height. The [County eGIS terms](https://egis-lacounty.hub.arcgis.com/pages/terms-of-use) permit commercial adaptation and distribution subject to their conditions. No county endorsement is implied. This build uses the public 2020 layer. The separate members-only 2023 building service is excluded.

The county layer contains 3,293,177 source features, including 34,364 courtyards and 142,846 freestanding solar structures. Keep only `CODE = 'Building'` records touching land or piers in Los Angeles, Beverly Hills or West Hollywood. The latter two jurisdictions contain four additional landmarks. Preserve the entire roof when it crosses a city boundary. Deduplicate outlines by county OBJECTID across overlapping ArcGIS responses. The extractor converts [HEIGHT in feet](https://apps.gis.lacounty.gov/static/hub/lariac_documents/LARIAC4_Presentation-1-LA-County-Status-and-User-Group-Meeting-9-18-2014.pdf#page=32) at 1,200/3,937 metres per US survey foot. The source’s survey date is unrelated to construction year and is omitted. Post-2020 development and fire damage may differ.

Three height readings were rejected after checking implied grade against neighboring roofs in the same county layer. The three `ELEV - HEIGHT` values clustered at 553.18–553.19 ft, despite local median grades of 448.04 m, 362.22 m and 231.20 m. The extractor preserves those footprints and uses the ordinary height fallback only when both the object identifier and the suspect value match.

| OBJECTID | Rejected height (ft) | Neighbors within 120 m | Grade discrepancy (m) |
| --- | ---: | ---: | ---: |
| 1644934 | 923.62 | 64 | 279.43 |
| 1652899 | 631.73 | 44 | 193.60 |
| 1623186 | 214.70 | 9 | 62.59 |

The adjacent JSON receipt records raw boundaries, ID-list and sorted feature-page digests. ArcGIS can reorder raw ID lists. The compiler checks the normalized gzip digest in [los-angeles.json](../../compiler/city_surveys/los-angeles.json). To inspect a small unpinned sample, pass `--bbox -118.27 34.039 -118.235 34.068` to the extractor.

See the [shared workflow](city-surveys.md) for renderer behavior and audit files. The reviewed extract has 1,105,218 distinct footprint IDs. After minimum-size checks, polygon repair and matching against 118 custom landmarks, 1,095,267 full-detail survey sections remain.
