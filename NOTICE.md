# Sources and credits

[MIT](https://github.com/tiltshift-maps/tiltshift/blob/main/LICENSE) covers the SDK, compiler, original art and documentation, and the contributors' rights in the generated packs. It does not change third-party rights or remove source credits. Use the [source list](https://github.com/tiltshift-maps/tiltshift/blob/main/docs/sources.md), the per-object `source.json` files and the visible credits together. The cities and agencies do not endorse this project.

## Bundled maps

The pinned example packs use government data and original geometry. The separately hosted Monterrey survey also uses the OpenStreetMap extracts described below. Public-domain inputs, local open data terms and third-party notices remain separate from MIT.

* **Globe imagery** · NASA Earth Observatory. [Blue Marble Next Generation](https://science.nasa.gov/earth/earth-observatory/blue-marble-next-generation/base-map/) by Reto Stöckli, NASA Goddard Space Flight Center, January and July 2004. [Black Marble 2016](https://science.nasa.gov/earth/earth-observatory/earth-at-night/maps/) by Joshua Stevens using Suomi NPP VIIRS data from Miguel Román, NASA Goddard Space Flight Center. Tiltshift blended, recolored, shaded and tiled the imagery and added a glow to the lights. Keep the source credit. See [NASA’s use guidelines](https://science.nasa.gov/earth/faq/). No endorsement is implied.
* **Globe relief** · NOAA National Centers for Environmental Information. 2022. [ETOPO 2022 15 Arc-Second Global Relief Model](https://doi.org/10.25921/fd45-gt74). NOAA National Centers for Environmental Information. Accessed 23 December 2026. Tiltshift used the 60 arc-second surface grid for terrain shading and ocean colors. [CC0 1.0 and citation](https://www.ncei.noaa.gov/metadata/geoportal/rest/metadata/item/gov.noaa.ngdc.mgg.dem%3Aetopo_2022/html).
* **Globe boundaries, shores and names** · Made with [Natural Earth](https://www.naturalearthdata.com/about/terms-of-use/), public domain. See the [source notes](https://github.com/tiltshift-maps/tiltshift/blob/main/docs/sources.md#world-at-low-zoom) for the transformations and scale.
* **Regional context** · [U.S. Census Bureau TIGER/Line 2025](https://www.census.gov/geographies/mapping-files/2025/geo/tiger-line-file.html), public data for roads, rail, water and parks.
* **USGS credit** · Data available from U.S. Geological Survey, National Geospatial Program. See [The National Map terms](https://www.usgs.gov/faqs/what-are-terms-uselicensing-map-services-and-data-national-map).
* **Relief** · [USGS 3D Elevation Program](https://www.usgs.gov/3d-elevation-program/about-3dep-products-services), [1/3 arc-second elevation models](https://data.usgs.gov/datacatalog/data/USGS%3A3a81321b-c153-416f-98b7-cc8e5f0e17c3), sampled into a coarser local grid.
* **Roof estimates and canopy** · [USGS 3DEP public point clouds](https://registry.opendata.aws/usgs-lidar/) sampled from NY_NewYorkCity, MA_CentralEastern_1_2021 and CA_SanFrancisco_1_B23. Tiltshift fits roof shapes to subsets of laser returns and estimates additional Boston canopies. The USGS does not provide these fitted models.
* **Hudson County** · The New York pack uses [USGS northeast New Jersey lidar](https://rockyweb.usgs.gov/vdelivery/Datasets/Staged/Elevation/LPC/Projects/NJ_NE6County_B23/NJ_NE6Co_2_B23/LAZ/) and the [USGS 2014 Post-Sandy survey via NOAA](https://www.fisheries.noaa.gov/inport/item/49867). Credit to the U.S. Geological Survey and NOAA Office for Coastal Management. Tiltshift estimates roof tiers and canopy points. Older sheets miss some redevelopment. See [the sheet list](https://github.com/tiltshift-maps/tiltshift/blob/main/cities/new-york/source.json) for coverage.
* **Bridge decks and local terrain** · [2017 NYC Topobathymetric LiDAR via NOAA](https://noaa-nos-coastal-lidar-pds.s3.amazonaws.com/laz/geoid18/9306/index.html) in New York ([survey report](https://noaa-nos-coastal-lidar-pds.s3.amazonaws.com/laz/geoid18/9306/supplemental/New_York_City_2017_Topobathymetric_LiDAR_Report_FINAL.pdf)) and the USGS surveys above in Boston and San Francisco. Deck elevations are fitted along mapped roads. The New York survey also supplies ground and lake elevations around Central Park. We also consulted [MassGIS 2025 imagery](https://www.mass.gov/info-details/massgis-data-2025-aerial-imagery) for visual checks in Boston.
* **Austin** · City of Austin Watershed Protection Department [2023 footprints and surfaces](https://maps.austintexas.gov/arcgis/rest/services/Shared/PlanimetricsSurvey_1/MapServer), Austin Technology Services (GIS) [address points](https://datahub.austintexas.gov/d/9s7j-tygf), Austin Parks and Recreation [park boundaries](https://datahub.austintexas.gov/d/v8hw-gz65), and Austin Climate Action and Resilience [Tree Inventory](https://datahub.austintexas.gov/d/wrik-xasw). [City open data terms](https://datahub.austintexas.gov/stories/s/ranj-cccq) apply. For geographic reference only. The City provides no warranty. The [local input register](https://github.com/tiltshift-maps/tiltshift/blob/main/cities/austin/source.json) also credits federal survey data. TIGER/Line® is a registered trademark of the U.S. Census Bureau.
* **New York City** · [Building footprints](https://data.cityofnewyork.us/d/5zhs-2jue), [3-D Building Model](https://data.cityofnewyork.us/d/tnru-abg2), [PLUTO](https://data.cityofnewyork.us/d/64uk-42ks), [Forestry tree points](https://data.cityofnewyork.us/d/hn5i-inap), [2017 six-inch land cover](https://data.cityofnewyork.us/d/he6d-2qns), [Sidewalks](https://data.cityofnewyork.us/d/52n9-sdep), [Planimetric Roadbed](https://data.cityofnewyork.us/d/i36f-5ih7), [Medians](https://data.cityofnewyork.us/d/ees7-4ufv), [Cooling Towers](https://data.cityofnewyork.us/d/x748-37q7) and [Drinking Water Tank Inspection Results](https://data.cityofnewyork.us/d/gjm4-k24g) via [NYC Open Data](https://opendata.cityofnewyork.us/). We also used [NYC OTI 2024 orthophotography](https://tiles.arcgis.com/tiles/yG5s3afENB5iO9fj/arcgis/rest/services/NYC_Orthos_2024/MapServer) for visual checks. See [NYC terms](https://www.nyc.gov/home/terms-of-use.page).
* **Boston** · City of Boston Planning Department [3D Smart Model](https://www.bostonplans.org/3d-data-maps/3d-smart-model/3d-data-download), June 2026 OBJ collection and planimetric DXF sheets, Parks and Recreation [tree inventory](https://data.boston.gov/dataset/bprd-trees) and Public Works [streetlight locations](https://data.boston.gov/dataset/streetlight-locations) via Analyze Boston, under [PDDL](https://opendatacommons.org/licenses/pddl/1-0/).
* **San Francisco** · [Building footprints](https://data.sf.gov/d/ynuv-fyni) and [Street Tree List](https://data.sf.gov/d/tkzw-k3nq) via [DataSF](https://data.sf.gov/).
* **Washington, DC** · Adapted from [Open Data DC](https://opendata.dc.gov/) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [layer and agency list](https://github.com/tiltshift-maps/tiltshift/blob/main/cities/washington-dc/source.json) identifies the surveys. Tiltshift selected, joined, reprojected and simplified these inputs into map tiles, plantings and original landmark models. District data is supplied without warranty. See the [coverage notes](https://github.com/tiltshift-maps/tiltshift/blob/main/docs/sources.md#washington-dc) for survey dates and estimates.

* **Monterrey metropolitan area** · Fuente: INEGI, Marco Geoestadístico, Encuesta Intercensal 2025, Nuevo León, Directorio Estadístico Nacional de Unidades Económicas, noviembre 2026, and Modelos Digitales de Elevación de superficie y terreno a 1.5 m (2016 and 2017 imagery, 2020, 2021 and 2026 editions) and 5 m LiDAR (2007 and 2008 observations, 2011 and 2012 editions). Station names and facility checks also use the 2021 topographic vector datasets G14C15 and G14C27 at 1:50,000. Under the [INEGI terms of use](https://www.inegi.org.mx/inegi/terminos.html), preserve credits and retain metadata with copies of the inputs. Tiltshift contributors matched sites, projected block records and compared surface and terrain to estimate position, orientation and simplified building measurements. These interpretations are independent of INEGI and imply no official endorsement. See individual source records for the exact products and selections.

* **Monterrey, regional terrain and transport** · Fuente: INEGI, Continuo de Elevaciones Mexicano 3.0, Nuevo León and Coahuila, 15 m. Tiltshift reprojected, mosaicked and resampled the relief for display. The regional survey also registers the [Red Nacional de Caminos 2025](https://www.inegi.org.mx/app/biblioteca/ficha.html?upc=794551163030) and uses the Conjunto de Datos Vectoriales de Información Topográfica at 1:50,000 for parks, water and public spaces. Sheets G14C16, G14C25 and G14C36 are from 2019, G14C15, G14C26 and G14C27 from 2021, and G14C17 from 2022. [INEGI terms](https://www.inegi.org.mx/inegi/terminos.html) apply. The selection, reprojection and simplification of features are Tiltshift’s work.

* **Monterrey, regional buildings** · Google Research, [Open Buildings v3](https://sites.research.google/gr/open-buildings/), S2 tile 867, under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Tiltshift filtered, reprojected and simplified predicted footprints, then combined them with separate height estimates for 3D display. See the city source register for the exact input files and credits.

* **Monterrey, recent buildings** · Where credited, height and presence estimates adapted for approximate placement from Google Research, [Open Buildings 2.5D Temporal v1](https://sites.research.google/gr/open-buildings/temporal/), tiles 8662c and 86634, 2023. Used under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Uses Copernicus Sentinel data (2016–2023) processed by the European Space Agency. Supplied without warranty. Neither the authors nor the publishers endorse this work.

* **Massachusetts** · [MassGIS building structures](https://www.mass.gov/info-details/massgis-data-building-structures-2-d). Credit to MassGIS (Bureau of Geographic Information), Commonwealth of Massachusetts EOTSS. See [MassGIS terms](https://www.mass.gov/info-details/about-massgis).
* **Subway and light rail stops** · Adapted from [National Transit Map Stops](https://doi.org/10.21949/1529049) and [Routes](https://doi.org/10.21949/1529048), U.S. Department of Transportation, Bureau of Transportation Statistics, National Transportation Atlas Database, compiled September 23, 2026, under [CC BY 3.0 US](https://creativecommons.org/licenses/by/3.0/us/). Tiltshift selected the stops of MTA, PATH, MBTA, BART, Muni Metro, CapMetro and WMATA inside its cities, chose one platform to mark each station, shortened some names and matched stations to the colors of their lines. The daytime lines and transfers in New York come from [MTA Subway Stations](https://data.ny.gov/d/39hk-dx4f), Metropolitan Transportation Authority, via data.ny.gov. No endorsement is implied. The data is supplied without warranty.
* **Other municipal tables** · See [the complete table list](https://github.com/tiltshift-maps/tiltshift/blob/main/docs/sources.md) and [compiler/sources.py](https://github.com/tiltshift-maps/tiltshift/blob/main/compiler/sources.py) for the selected fields and download paths.

Some surveys predate redevelopment. Heights, terrain, canopies, colors, lights and facade details are generalized or inferred. This is an illustrated map, unsuitable for surveying or safety decisions.

## Land cover

Tiltshift uses the classification for US coverage and adapts tile N24W102 as an independent background color layer in metropolitan Monterrey. Tree positions are inferred by Tiltshift from paired INEGI elevations or illustrated within mapped parks and woodlands where the paired survey is missing.

© ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium

Zanaga, D. et al. (2022), [ESA WorldCover 10 m 2021 v200](https://doi.org/10.5281/zenodo.7254221). [ESA’s attribution guidance](https://esa-worldcover.org/en/data-access) applies. The source and Tiltshift’s adapted land cover tiles are available under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/).

Tiltshift clipped the data to the 50 states and Washington, DC using the [US Census Bureau 2025 TIGER/Line® state boundaries](https://www.census.gov/geographies/mapping-files/2025/geo/tiger-line-file.html). We reprojected, resampled, recolored and tiled the data for the web. Built-up areas, permanent water and missing data are transparent. TIGER/Line is a registered trademark of the U.S. Census Bureau.

Tiles outside the US, and along its border, are drawn from the same source without that clipping. Their [full notice](https://cover.tiltshiftmaps.com/credits.txt) describes the changes.

When sharing the layer, keep the attribution, source, license link and change notice, and indicate further changes. A visible map credit can link to the [full notice](https://tiles.tiltshiftmaps.com/cover/us-2021-v200/20261223-2/credits.txt). Keep that notice alongside self-hosted tiles. No endorsement is implied. The data is supplied without warranty.

## Network layers

The Monterrey landscape database incorporates © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright) via [OpenFreeMap](https://openfreemap.org/) and [OpenMapTiles](https://openmaptiles.org/). Tiltshift clipped parks, paths and basins, adapted plazas and generated illustrative vegetation and lights. For the landscape clearance masks we use [Google Research Open Buildings v3](https://sites.research.google/gr/open-buildings/) under its ODbL option. The separate building and ground-color layers retain their source terms. [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) applies to this database. Individual contents retain the source terms above. [Request a free machine-readable copy](https://github.com/tiltshift-maps/tiltshift/issues/new?title=Monterrey%20landscape%20data%20request) with the release address if known. Landmark meshes and code are separate.

The world example can request live [OpenFreeMap](https://openfreemap.org/) tiles, including [OpenMapTiles](https://openmaptiles.org/) and © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright). Those tiles are outside this repository. The OSM database is licensed under [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/). Retain attribution and check database obligations before distributing extracts or changes. See the [attribution guidance](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines). The OpenMapTiles schema and design have [their own attribution terms](https://github.com/openmaptiles/openmaptiles/blob/master/LICENSE.md). Set `world: false` to disable the default network source or use a provider for which you have rights.

MapLibre GL JS is a separate peer dependency, not part of the SDK files, under [BSD-3-Clause](https://github.com/maplibre/maplibre-gl-js/blob/main/LICENSE.txt). The website build writes its notice to `dist/maplibre-license.txt`, together with those of the packages compiled into it. Keep that file with redistributions. The optional WebGPU build in `dist/maplibre-webgpu` is a modified copy of [MapLibre GL JS 6.23.0](https://github.com/maplibre/maplibre-gl-js/tree/09dcd1c14) (commit `09dcd1c14`) under the same license. Its notices and a README on the changes are next to it. The standalone city scene does not load MapLibre.

The address search on tiltshiftmaps.com is powered by [Geoapify](https://www.geoapify.com/), with data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright). It is a live service of the website. The SDK and self-hosted maps do not contact it, and no results are distributed here. See [address search](https://github.com/tiltshift-maps/tiltshift/blob/main/docs/integration/address-search.md).

## Font

The website uses a Latin subset of [Geist](https://github.com/vercel/geist-font) under the [SIL Open Font License 1.1](https://github.com/tiltshift-maps/tiltshift/blob/main/site/home/font/OFL.txt). Keep the license with the font. The font cannot be sold on its own.

## Visit counts

tiltshiftmaps.com uses [posthog-js](https://github.com/PostHog/posthog-js) under the Apache License 2.0 and MIT. Its notice is at the top of the script it is compiled into. The SDK and self-hosted maps do not contain it. See [what is counted](https://github.com/tiltshift-maps/tiltshift/blob/main/docs/integration/analytics.md).

## Triangulation

The web bundle and its worker include [Earcut](https://github.com/mapbox/earcut). `wasm/src/earcut.rs` is a port of it to Rust, compiled into `wasm/mesh.wasm` and `dist/mesh.bin`. Its notice follows.

ISC License

Copyright (c) 2026, Mapbox

Permission to use, copy, modify, and/or distribute this software for any purpose
with or without fee is hereby granted, provided that the above copyright notice
and this permission notice appear in all copies.

THE SOFTWARE IS PROVIDED "AS IS" AND THE AUTHOR DISCLAIMS ALL WARRANTIES WITH
REGARD TO THIS SOFTWARE INCLUDING ALL IMPLIED WARRANTIES OF MERCHANTABILITY AND
FITNESS. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR ANY SPECIAL, DIRECT,
INDIRECT, OR CONSEQUENTIAL DAMAGES OR ANY DAMAGES WHATSOEVER RESULTING FROM LOSS
OF USE, DATA OR PROFITS, WHETHER IN AN ACTION OF CONTRACT, NEGLIGENCE OR OTHER
TORTIOUS ACTION, ARISING OUT OF OR IN CONNECTION WITH THE USE OR PERFORMANCE OF
THIS SOFTWARE.

## Cancún regional survey proposal

The separate [Cancún survey](docs/data/cancun.md) uses the following adapted layers. Its [input register](surveys/cancun/source.json) lists each publisher, use, terms, attribution and file fingerprint. Map coordinates, shapes, inferred heights and vegetation are approximate.

* Fuente: INEGI. [Términos de libre uso](https://www.inegi.org.mx/inegi/terminos.html). Marco Geoestadístico 2025 and DENUE November 2026 for Quintana Roo, topographic sheets F16D41 and F16D51, and CEM 3.0 elevation data. Tiltshift reprojected and simplified the shoreline, hydrography, roads, docks, airport and terrain. DENUE supports site identification. INEGI has not endorsed this adaptation.
* Google Research, [Open Buildings v3](https://sites.research.google/gr/open-buildings/) tile 8f5 and [Open Buildings 2.5D Temporal](https://sites.research.google/gr/open-buildings/temporal/) June 2023, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Tiltshift selected, filtered and adapted polygons, presence and height estimates to build contextual roofs.
* © ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium. [WorldCover 2021 v200](https://doi.org/10.5281/zenodo.7254221), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Tiltshift resampled and generalized the cover classes to estimate coastal sand, woodland, mangrove canopy and grass.

Overhead photographs and appearance references remain with their publishers. No reference imagery is distributed in this contribution.
