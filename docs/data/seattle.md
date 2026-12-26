# Seattle building survey

Run from the repository root with the [compiler environment](city-surveys.md#run-toronto). The source reader downloads several thousand lidar files. Keep the resulting extract and its receipt together outside Git.

```sh
mkdir -p .cache
dir=$(mktemp -d .cache/seattle.XXXXXX)
python compiler/city_surveys/seattle.py "$dir/buildings.geojsonl.gz" --depth 8
node compiler/city_surveys/assets.mjs seattle "$dir/assets"
python compiler/city_survey.py seattle "$dir/buildings.geojsonl.gz" "$dir/pack" --assets "$dir/assets"
python tests/data/verify_city_survey.py seattle "$dir/buildings.geojsonl.gz" "$dir/pack" --assets "$dir/assets"
node scripts/build.mjs --model-review
node tests/data/survey-views.mjs "$dir/assets" "$dir/pack" "$dir/shots"
PYTHONPATH=compiler python -m unittest discover -s tests/data
```

## Coverage

The reviewed extract has 217,815 height estimates for 222,349 unique outlines. Depth 8 gives 32,422 more estimates than depth 7. A replay of 693 records across neighborhood and tower samples matched the reviewed file. The source dates and sampling method limit accuracy even when the results are repeatable.

## Data and method

[City of Seattle, Enterprise Data, Building Outlines 2023](https://www.arcgis.com/home/item.html?id=1ea2f226716e417e8a554476f4337c51) provides the 222,349 polygons traced by Eagleview from King County imagery. Keep only geometry and the integer feature identifier. The [City’s GeoData portal](https://data-seattlecitygis.opendata.arcgis.com/) permits use and sharing under the [Seattle Open Data terms](https://data.seattle.gov/stories/s/Data-Policy/6ukr-wvup/). The commercial-use restriction on lists of people does not describe these polygon records. Seattle disclaims accuracy. No parcel identifiers or names are imported.

The layer contains no heights. The extractor samples [2021 King County USGS 3DEP lidar](https://usgs-lidar-public.s3.amazonaws.com/WA_KingCo_1_2021/ept.json) through depth 8 of the public EPT octree. It measures elevations above a local median of the twelve nearest bare-earth returns. A higher percentile for tall buildings limits the influence of wall samples. On houses, the estimator favors the middle of the distribution to reduce the effect of isolated canopy returns. Too little evidence yields height zero for the compiler’s procedural fallback.

A mast or construction crane can account for much of the sample count while spanning little of the roof. At 45 m and above, check the convex hull of returns in the upper half of the height estimate. If it spans less than one eighth of the outline area, use a low roof only if at least twelve returns span 60% of the area. Otherwise mark that peak unknown. In outline 123467, the upper half spanned just 8% of the outline. The estimate for the broader roof is 6.81 m instead of 160.20 m.

Heights are illustrative estimates. The two-year gap between surveys matters on redevelopment sites, and a single roof outline may span several wings or towers. Data available from U.S. Geological Survey, National Geospatial Program. See the [USGS public-domain terms](https://www.usgs.gov/faqs/what-are-terms-uselicensing-map-services-and-data-national-map).

The adjacent JSON receipt records raw ArcGIS response hashes and the exact EPT metadata, hierarchy and point-node digests. The compiler checks the normalized gzip digest in [seattle.json](../../compiler/city_surveys/seattle.json). The reduced depth 7 option and `--bbox W S E N` are available to inspect smaller samples independently of that pin.
