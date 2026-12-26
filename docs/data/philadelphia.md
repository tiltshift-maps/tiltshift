# Philadelphia building survey

The reviewed extract contains 137,398 distinct USA Structures IDs inside Census place 4260000. The targeted 3DEP pass revised 173 heights. 128,313 footprints have a usable height before polygon repair and landmark matching.

The central Philadelphia height pass checks the 2015 Delaware Valley lidar snapshot. Skip sites with existing heights between 0 and 10 m because the older scan can predate the present low-rise building. Of 173 revisions, 151 remain visible after matching custom buildings. An independent 2022 elevation check favored 172 of the 173 revised estimates over the original height. That check covers selected roofs only. It cannot establish accuracy across the city.

The 115 existing landmarks include the Penn and Philadelphia sports packs. The regular survey compiler keeps their detailed meshes. For merged podiums it can retain an existing, substantially taller world tower when no comparable survey roof or landmark occupies the taller footprint.

## Reproduce the extract

Use the existing compiler environment from the repository root. Save the two source receipts and their corresponding extracts together. Service revisions may change the fingerprints. Inspect changed rows, terms and credits before repinning.

```sh
export PYTHONPATH=compiler
mkdir -p .cache
work=$(mktemp -d .cache/philadelphia.XXXXXX)
city=philadelphia
python compiler/city_surveys/usa_structures.py "$city" "$work/raw.geojsonl.gz"
python compiler/city_surveys/usgs_roofs.py "$city" "$work/raw.geojsonl.gz" "$work/survey.geojsonl.gz"
```

Continue with [compile, check and photograph](city-surveys.md#compile-check-and-photograph). Run `PYTHONPATH=compiler python -m unittest discover -s tests/data` for the offline checks.

## Sources and limitations

- [USA Structures](https://www.arcgis.com/home/item.html?id=0ec8512ad21e4bb987d7e848d14e7e24) from Oak Ridge National Laboratory and the FEMA Geospatial Response Office. Adapted for 3D display under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The reader requests only shape, ID, height and broad occupancy class. The service targets structures larger than 450 square feet and can merge attached buildings.
- [U.S. Census Bureau TIGERweb](https://tigerweb.geo.census.gov/arcgis/rest/services/TIGERweb/Places_CouSub_ConCity_SubMCD/MapServer/4) supplies the municipality. The bounding-box center determines ownership. Keep the rest of the polygon even when it crosses the boundary.
- [USGS 3DEP Delaware Valley 2015](https://usgs-lidar-public.s3.amazonaws.com/USGS_LPC_DE_DelawareValley_HD_2015_LAS_2017/ept.json). Map services and data available from the U.S. Geological Survey, National Geospatial Program. See [USGS use terms](https://www.usgs.gov/faqs/what-are-terms-uselicensing-map-services-and-data-national-map). The reader raises a source estimate only with a broad band of elevated returns and consistent nearby ground. It rejects narrow peaks, poles, neighboring walls and ambiguous roof mixes. The published window, depth, source digests and credits are in the [city register](../../compiler/city_surveys/philadelphia.json).
