# Atlanta, GA building survey

The [Atlanta register](../../compiler/city_surveys/atlanta.json) uses Atlanta city in GA (Census GEOID `1304000`). The catalog also separates host footprints under the landmark roofs so they do not obscure the custom meshes. Each entry in `retainedWings` pairs a USA Structures roof ID with one landmark. Only these records are clipped 0.6 m beyond the building masks in the local frame. The selected portions have individual section IDs under the shared source ID. A missing roof, insufficient overlap or a small residual stops the full build. Existing trees are reprojected at both detail levels. Trees too close to a new building or an authored tree are omitted. [Tree import and source details](us-city-surveys.md#preserve-campus-and-venue-trees).

The survey retains these custom models — State Farm Arena, Mercedes-Benz Stadium, Candler Library, Michael C. Carlos Museum, Bobby Dodd Stadium, Tech Tower, Graves Hall, Sisters Chapel.

## Source coverage

The USA Structures selection contains 116,180 footprints. The source supplied 104,190 usable heights. The lidar passes supplied another 4,266 estimates.

- [USGS 3DEP GA_Statewide_B2_2018](https://usgs-lidar-public.s3.amazonaws.com/GA_Statewide_B2_2018/ept.json) at octree depth 8 for missing heights in the selected area.
- [USGS 3DEP GA_Statewide_B3_2018](https://usgs-lidar-public.s3.amazonaws.com/GA_Statewide_B3_2018/ept.json) at octree depth 9 for missing heights in the selected area.

Before filtering tiny polygons and replacing overlaps with custom models, 7,724 records (6.6%) still lack a height. Those records use a footprint-based estimate if retained. Source dates can differ. The façade materials and window layouts are illustrative.

## Adjoining roofs

Two source outlines span separate buildings. The Emory survey keeps Candler Library and picks up a rounded roof and the taller block to its south. The downtown survey preserves the arena while separating the tiered complex on the east, the tower to its north and the much lower southern roof. Narrow bridges without enough interior samples are omitted.

The Emory windows use `GA_Statewide_B3_2018` at depth 9 and the arena windows use `GA_Statewide_B2_2018` at depth 8. Both USGS 3DEP datasets are credited in the register. The source record already had a height at Emory, so reviewing its sections required four additional lidar blocks. Their SHA-256 digests are listed below. All overlapping blocks were checked against the city receipts. The reviewed WGS84 windows in `wingSections` select portions of the source outlines. They cannot extend a footprint or cover a building mask. After the 0.6 m landmark setback the compiler clips the windows in order, giving earlier sections priority and omitting unselected areas.

| Model | Section ID | Interior samples | Median height |
| --- | --- | ---: | ---: |
| candler-library | 36167689/south | 657 | 38.1 m |
| candler-library | 36167689/rotunda | 442 | 18.7 m |
| state-farm-arena | 35952835/tower | 200 | 83.7 m |
| state-farm-arena | 35952835/north-base | 160 | 19.6 m |
| state-farm-arena | 35952835/east | 206 | 56.8 m |
| state-farm-arena | 35952835/center | 700 | 61.0 m |
| state-farm-arena | 35952835/south | 1,316 | 13.7 m |

Each estimate is the median height of non-ground returns in the source footprint at least 2 m inside the selected window and away from the model and any preceding sections. Ground elevation at each return comes from the median of its nearest eight classified ground samples. The outlines and heights simplify roof slopes and rooftop equipment. The full-grid audit checks all listed section IDs and heights. Splitting a roof leaves the source count unchanged.

Additional blocks relative to the B3 survey root

- `ept-data/8-91-46-127.laz` · `0b3e0a2f7bba48e0818e1acbb2b5929a43b5a381893829e6d5db6ef996e2f835`
- `ept-data/8-92-46-127.laz` · `8fb9b97fcb079482c3103bdb60c73b2ef76398a34501c8a1978cc537b1cd97cc`
- `ept-data/9-183-93-254.laz` · `6c809007ed90ad1093f16c3c8a15ab159b1aa9423b614863ca5cd32e72521aa0`
- `ept-data/9-184-93-254.laz` · `d81ee810afb4e70b528d05909e1839de910175e3c7d2eb466e52ffd467583626`

## Mercedes-Benz Stadium

One 694.5 m² USA Structures strip, `35644031`, follows the southeast side of the stadium. Its 63.71 m height is consistent with returns from the stadium roof. Its centroid falls outside the authored mask, so the normal replacement test leaves a tall block protruding through the entrance. The `landmarkFragments` register omits just that record. It overlaps the mask by 188.8 m² (27.2% of the strip). The footprint and height still count in the input coverage statistics.

Each entry pairs one verified source ID with a specific landmark. The compiler requires a building mask, at least 10% overlap with the fragment and a fragment no larger than half the mask. A missing or changed source fails the full build. The tile audit excludes these IDs from the set of allowed commands.

## Rebuild and inspect

Follow the [US reader instructions](us-city-surveys.md) with `city=atlanta`, then [compile the city, verify every tile and capture both themes](city-surveys.md#compile-check-and-photograph). The register includes source links, digests and credits for each input. The source selection and the imported landmark licenses travel with the catalog.
