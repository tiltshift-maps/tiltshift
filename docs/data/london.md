# London building survey

The [London register](../../compiler/city_surveys/london.json) covers a rectangular window over Greater London with parts of nearby counties. The reader loads the TQ and TL squares of [OS OpenMap Local](https://osdatahub.os.uk/downloads/open/OpenMapLocal) in EPSG:27700. It reconciles the common boundary by ID and geometry. A repeated identifier with two different shapes stops the build.

## Reproduce the extract

Use the compiler’s existing Python 3.13 environment. Leave the two shapefile ZIPs intact. Remote raster reads can transfer several GB. The `--jobs` setting limits concurrent windows. Use a fresh output directory per build.

```sh
export PYTHONPATH=compiler
export PROJ_NETWORK=OFF
mkdir -p .cache
work=$(mktemp -d .cache/london.XXXXXX)
city=london
for square in TQ TL
do
  curl -fL --retry 3 "https://api.os.uk/downloads/v1/products/OpenMapLocal/downloads?area=${square}&format=ESRI%C2%AE+Shapefile&redirect" \
    -o "$work/$square.zip"
done
python compiler/city_surveys/london.py "$work/TQ.zip" "$work/survey.geojsonl.gz" \
  --north "$work/TL.zip" --jobs 2
```

Continue with [compile, check and photograph](city-surveys.md#compile-check-and-photograph). The reference run used pyproj 3.8.0 and its bundled grids with network lookup off. It used the inverse of OSGB36 to WGS 84 (6), then British National Grid. Changing the available grids can change coordinates and the resulting fingerprint.

## Heights and review

Subtract the [Environment Agency](https://www.data.gov.uk/dataset/f0db0249-f17b-4036-9e65-309148c97ce4/national-lidar-programme) bare terrain from first-return surface height using the [Rebalance Earth conversion](https://data.source.coop/rebalance-earth/ea-dem/README.md). Use the median of reliable interior samples. The 130 cells give 260 terrain and surface windows. Out of 957,005 candidates, 895,208 have a usable height. Unreliable samples leave the host map in place. One footprint can cover an entire terrace. Lidar may include trees, equipment or an older building.

The common raster reader fetches 2 m overview windows over HTTP, checks the projected grid, and records the archive, band, projected window, URL and SHA-256 of each decoded float32 window. The aggregate hash covers these ordered records in compact sorted-key JSON. A full run verifies all input and output fingerprints. Keep the adjacent audit file and source archives outside Git. Use `--bbox W S E N` only for inspection. A partial extract cannot pass the full compiler digest check.

Contains Ordnance Survey data © Crown copyright and database right 2026. Building outlines adapted for 3D display. © Environment Agency copyright and/or database right 2022. All rights reserved. Heights estimated from lidar. GeoTIFF conversion by Robin Wilson at Rebalance Earth. Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).
