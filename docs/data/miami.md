# Miami building survey

The reviewed extract contains 70,489 distinct USA Structures IDs inside Census place 1245000. The targeted 3DEP pass revised 83 heights. 66,579 footprints have a usable height before polygon repair and landmark matching.

Use the City of Miami boundary. The nearby Miami Beach survey is separate. The optional pack ID is `miami-city` to avoid colliding with the University of Miami campus already published under `miami`. The 79 landmarks include the downtown and arena regions. The high-resolution downtown pass uses the 2019 Florida lidar snapshot. Port buildings and newer towers can differ from the scan.

The [shared city workflow](city-surveys.md) records which 512 m cells contain roofs before adding the display margin. This ensures actual island buildings on the western Venetian Islands and near PortMiami outrank the faded Miami Beach margin. Checks against both Florida catalogs in either order included every source center and all 113 landmark views.

## Reproduce the extract

Use the existing compiler environment from the repository root. Save the two source receipts and their corresponding extracts together. Service revisions may change the fingerprints. Inspect changed rows, terms and credits before repinning.

```sh
export PYTHONPATH=compiler
mkdir -p .cache
work=$(mktemp -d .cache/miami.XXXXXX)
city=miami
python compiler/city_surveys/usa_structures.py "$city" "$work/raw.geojsonl.gz"
python compiler/city_surveys/usgs_roofs.py "$city" "$work/raw.geojsonl.gz" "$work/survey.geojsonl.gz"
```

Continue with [compile, check and photograph](city-surveys.md#compile-check-and-photograph). Run `PYTHONPATH=compiler python -m unittest discover -s tests/data` for the offline checks.

## Sources and limitations

- [USA Structures](https://www.arcgis.com/home/item.html?id=0ec8512ad21e4bb987d7e848d14e7e24) from Oak Ridge National Laboratory and the FEMA Geospatial Response Office. Adapted for 3D display under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The reader requests only shape, ID, height and broad occupancy class. The service targets structures larger than 450 square feet and can merge attached buildings.
- [U.S. Census Bureau TIGERweb](https://tigerweb.geo.census.gov/arcgis/rest/services/TIGERweb/Places_CouSub_ConCity_SubMCD/MapServer/4) supplies the municipality. The bounding-box center determines ownership. Keep the rest of the polygon even when it crosses the boundary.
- [USGS 3DEP Florida 2019](https://usgs-lidar-public.s3.amazonaws.com/FL_TopobathyFLKeysNOAA_Hydroflattened_2019/ept.json). Map services and data available from the U.S. Geological Survey, National Geospatial Program. See [USGS use terms](https://www.usgs.gov/faqs/what-are-terms-uselicensing-map-services-and-data-national-map). The reader raises a source estimate only with a broad band of elevated returns and consistent nearby ground. It rejects narrow peaks, poles, neighboring walls and ambiguous roof mixes. The published window, depth, source digests and credits are in the [city register](../../compiler/city_surveys/miami.json).
