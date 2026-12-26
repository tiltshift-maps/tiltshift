# Singapore building survey

The [city register](../../compiler/city_surveys/singapore.json) selects the [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) options for Google Research [Open Buildings v3](https://sites.research.google/gr/open-buildings/) and [Open Buildings Temporal](https://sites.research.google/gr/open-buildings/temporal/). Building outlines and predicted heights are adapted for display. Contains modified Copernicus Sentinel data 2023.

The reader selects footprints of at least 15 m² with detection scores of 0.70 or higher. It uses the [URA 2019 Subzone Boundary (No Sea)](https://data.gov.sg/datasets/d_8594ae9ff96d0c708bc2af633048edfb/view) to exclude nearby countries. Changed shorelines since 2019 can cause omissions. Heights use 2023 model output with an effective resolution of about 4 m. The presence threshold for South and Southeast Asia is 0.34, following [Sirko et al., Table 11](https://arxiv.org/abs/2310.11622). Footprints with a score below 0.85 need support under at least half of the sampled area. The detection scores are uncalibrated.

Use the existing compiler environment. Save the archive and receipts outside Git.

```sh
export PYTHONPATH=compiler
mkdir -p .cache/survey
work=.cache/survey
city=singapore
curl -fL --retry 3 "https://storage.googleapis.com/open-buildings-data/v3/polygons_s2_level_4_gzip/31d_buildings.csv.gz" -o "$work/31d.csv.gz"
```

## Singapore high-rise review

Run both commands from the repository root with the compiler environment. Keep the base extract and its adjacent audit file together.

```sh
python compiler/city_surveys/open_buildings.py --city singapore \
    .cache/survey/31d.csv.gz .cache/survey/singapore-base.geojsonl.gz
python compiler/city_surveys/singapore.py \
    .cache/survey/singapore-base.geojsonl.gz .cache/survey/survey.geojsonl.gz
PYTHONPATH=compiler python -m unittest discover -s tests/data -p 'test_singapore.py'
```

The second command checks the full-city base against `baseSha256`, adds 35 illustrative tower estimates and checks the result against `sha256`. Pass the second file to the city compiler. A preview cropped with `--bbox` does not satisfy the base check. Both commands use `.cache/city-surveys` for auxiliary downloads unless given `--cache`. Preserve the cached releases for reproduction because data.gov.sg can rotate the published bytes.

### What the tower data represents

The Google Temporal height model tops out at 100 m. Several tall commercial towers around Raffles Place are absent, fragmented or merged with a neighboring podium in Open Buildings. The [review table](../../compiler/city_surveys/singapore-towers.csv) describes 35 representative towers for the city compiler. All their outlines are approximations. The release has 186,074 records before custom landmark replacement. Ten heights come from reported figures, and the remaining 25 use an illustrative 4 m per storey. Review the sources in the table and the [Wikidata CC0 terms](https://www.wikidata.org/wiki/Wikidata:Licensing) when refreshing the facts. Wikidata items are recorded with revision IDs. For example, [One Raffles Place](https://www.wikidata.org/wiki/Q333305?oldid=2543048365) provides its 280 m height. The [building owner’s 62-storey description](https://www.onerafflesplace.com.sg/about-us.html) takes precedence over the Wikidata floor count. The [OCBC owner’s 50-storey description](https://www.ocbc.com/assets/pdf/media/2011/may/110520_media%20release_%20bca%20gold%20award%20for%20ocbc%20centre.pdf) is used for OCBC Centre.

- Each row selects a commercial or mixed-use site by `OBJECTID` in the [URA Master Plan 2025 Land Use Layer](https://data.gov.sg/datasets/d_a8c3546b26712e35021f3a681d0353ae/view). Zoning constrains orientation and available space. It does not describe as-built walls.
- Thirty positions come from a [BCA Green Mark Buildings](https://data.gov.sg/datasets/d_da116ef216e3fb501846e1c9faf7e683/view) address point and a matching postal code. For five sites where this layer lacks a suitable point or shares one across towers, the table records a Wikidata coordinate verified to fall inside the selected site.
- A typical floor area comes from a published floor plate in square feet when available. Otherwise divide gross floor area in the [BCA commercial energy dataset](https://data.gov.sg/datasets/d_16e7a5921aef24f610f808b16d1480ce/view) by the floor count. The `totalLevels` field accounts for the two UOB Plaza towers and [Republic Plaza’s annex](https://ir.cdl.com.sg/static-files/0f425753-e019-4d5a-81f7-69352b938552). Rentable area, average gross area and a full exterior floor plate can differ.
- The aspect ratio and corner cuts are art direction. The fit tries nearby positions up to 24 m from the address point, respects a 0.8 m inset and rejects fits retaining under 90% of the intended floor area. The output records each fitted area and displacement. These simple shapes omit many podiums and setbacks.
- Overlaps among estimates fail the build. The reviewed release removes ten intersecting Open Buildings outlines, including broad podium shapes around Marina Bay Financial Centre. The audit keeps their IDs and the new source records. A small unexpected overlap requires review. The subsequent city compiler independently checks the custom landmark masks.

Additional references include [the CapitaSpring completion notice](https://www.capitaland.com/content/dam/capitaland-newsroom/International/2022/february/capitaspring-marks-completion/220209_News_Release_CapitaSpring_marks_completion.pdf), [CapitaGreen office floor plates](https://www.capitaland.com/sg/en/lease/commercial-space-listing/capitagreen.html), [Six Battery Road](https://www.cict.com.sg/office/six-battery-road.html) and [Marina Bay Financial Centre storey counts](https://www.mbfc.com.sg/marina-bay-financial-centre/).

Keep the Google and Copernicus notices from the base extract. Keep the four Singapore dataset notices from the city config conspicuous and link the [Singapore Open Data Licence](https://data.gov.sg/open-data-licence). This cartographic interpretation is independent of the source agencies.

Continue with [compile, check and photograph](city-surveys.md#compile-check-and-photograph). The 35 supplementary towers have an individual source row each. Their fitted outlines are illustrative, and some shorter basemap shapes may remain nearby.
