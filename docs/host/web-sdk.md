# Web SDK

<a href="#open-a-card-on-click"><img src="sdk/popover.webp" width="24%" alt="Flatiron Building highlighted in coral with a rooftop popover"></a>
<a href="#draw-routes-and-neighborhoods"><img src="sdk/route.webp" width="24%" alt="A route on Fifth Avenue changing from blue to pink"></a>
<a href="#change-the-navigation-model"><img src="sdk/night.webp" width="24%" alt="A yellow 3D taxi following a blue line at night"></a>
<a href="#draw-routes-and-neighborhoods"><img src="sdk/area.webp" width="24%" alt="A translucent teal district around Madison Square Park"></a>

Start with [a working map](#run-the-examples), [install Tiltshift](#install-the-package) in a web app or [attach the city layer](#use-an-existing-maplibre-map) to a map you already have.

| I want to… | Start with | Live example after `npm start` |
| --- | --- | --- |
| Color a building | [`highlightBuilding`](#pick-and-highlight-buildings) | [Change the tint](http://localhost:4827/?example=highlight#code) |
| Inspect a roof on click | [`inspectBuildings`](#open-a-card-on-click) | [Select a building](http://localhost:4827/?example=popover#code) |
| Color a polyline by distance | [`addPolyline`](#draw-routes-and-neighborhoods) | [Scrub a route](http://localhost:4827/?example=route#code) |
| Shade a neighborhood | [`highlightArea`](#draw-routes-and-neighborhoods) | [Adjust the wash](http://localhost:4827/?example=area#code) |
| Replace the arrow | [`positionMarker`](#change-the-navigation-model) | [Swap the model](http://localhost:4827/?example=model#code) |
| Fly, set the light or place a pin | [Camera and anchors](#move-the-camera-and-pin-a-point) | [Fly](http://localhost:4827/?example=fly#code) · [Light](http://localhost:4827/?example=night#code) |

## Run the examples

Use Node.js 22.16 or later in the Tiltshift checkout.

```sh
npm ci
npm run tiles
npm start
```

Open [the playground](http://localhost:4827/#code). Choose **Include setup** to copy the full JavaScript, or **Download HTML** for a complete, editable map. The downloaded file needs internet access for city data. Its WebGL renderer and TypeScript decoder run without a local server.

The [interactive reference](http://localhost:4827/home/sdk/) has searchable topics, defaults and copy buttons. This guide covers the main `@tiltshift-maps/sdk` entry. The smaller `@tiltshift-maps/sdk/scene` entry uses its own camera and does not expose these MapLibre bindings.

## Install the package

Install the SDK. npm 7 and later also installs MapLibre GL JS, or keeps the compatible version your app already has.

```sh
npm install @tiltshift-maps/sdk
```

To try a change to the SDK itself, run `npm pack` in a prepared checkout and install the tarball it writes instead.

If you want to check the installation first, [run one HTML file](#test-the-install-without-a-bundler). In a bundled app, add a container with a real height. Supply its ID without a leading `#`, or pass the element itself.

```html
<div id="map" style="height: 480px"></div>
```

Use the following code in a browser module. The CSS and JSON imports assume a bundler. `tiles.json` names the hosted city data that this version was built with. To use your own copy, [serve the tiles](#serve-the-tiles).

```js
import { createMap } from '@tiltshift-maps/sdk'
import release from '@tiltshift-maps/sdk/tiles.json'
import 'maplibre-gl/dist/maplibre-gl.css'

const map = await createMap({
  container: 'map',
  place: 'flatiron',
  tiles: `${release.url}p/${release.id}/`,
  world: false,
  labels: false,
  onError: error => console.error(error)
})

const city = map.tiltshift
city.popover('flatiron')
const stop = city.inspectBuildings()
```

The returned `map` is a MapLibre map. Use it for controls, events and native layers. The examples below use `city` for the 3D layer. Coordinates always use `[longitude, latitude]`. Screen points use `[x, y]` in CSS pixels from the top left. Heights are metres above local ground.

**Bundling.** Vite leaves MapLibre’s worker out of a production build, so the city draws but the map never finishes loading. Add this before `createMap`.

```js
import { setWorkerUrl } from 'maplibre-gl'
import worker from 'maplibre-gl/dist/maplibre-gl-worker.mjs?worker&url'

setWorkerUrl(worker)
```

If another bundler leaves MapLibre’s worker URL relative to an emitted chunk, copy `maplibre-gl-worker.mjs` and `maplibre-gl-shared.mjs` from `node_modules/maplibre-gl/dist/` beside that chunk. To serve the worker at another path, import `setWorkerUrl` from `maplibre-gl` and call `setWorkerUrl('/assets/maplibre-gl-worker.mjs')` before `createMap`.

### Test the install without a bundler

In a new app directory, install the SDK as shown above. The city data loads online.

Save this as `index.html` in that directory.

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>My first Tiltshift map</title>
<link rel="stylesheet" href="./node_modules/maplibre-gl/dist/maplibre-gl.css">
<style>html, body, #map { height: 100%; margin: 0; }</style>
<div id="map"></div>
<script type="importmap">
{
  "imports": {
    "@tiltshift-maps/sdk": "./node_modules/@tiltshift-maps/sdk/dist/map.js",
    "maplibre-gl": "./node_modules/maplibre-gl/dist/maplibre-gl.mjs"
  }
}
</script>
<script type="module">
  import { createMap } from '@tiltshift-maps/sdk'
  const release = await fetch('./node_modules/@tiltshift-maps/sdk/tiles.json').then(response => response.json())
  const map = await createMap({
    container: 'map',
    place: 'flatiron',
    tiles: new URL('p/' + release.id + '/', release.url).href,
    world: false,
    labels: false
  })
  map.tiltshift.popover('flatiron')
  map.tiltshift.inspectBuildings()
</script>
</html>
```

Serve the app on localhost. For example, if Python 3 is installed, run `python3 -m http.server 8000 --bind 127.0.0.1` in this directory. Open [your map](http://127.0.0.1:8000/) and click another building. Keep this direct `node_modules` setup local. For deployment, bundle your app or copy the runtime files you use to your public assets directory.

## US land cover

Pass `landCover: true` to `createMap` to use Tiltshift’s public worldwide tiles. No API key is needed. Omit the option or pass `false` to skip the layer. A string selects your own copy of the release. The hosted explorer enables it by default. Its `?local` mode disables both the external world map and the land color layer.

```js
const map = await createMap({
  container: 'map',
  center: [-122.4785, 37.8181],
  zoom: 13.6,
  pitch: 46,
  bearing: 65,
  landCover: true
})
```

The stock style draws color beneath roads and water. In 3D cities, a projected texture fills unclassified ground. A custom MapLibre style keeps control of its own basemap. A `TiltshiftLayer` on an existing map uses only the city texture. The optional color layer is independent of `world`, which selects the vector basemap. For a completely self-hosted map, use `world: false` or your own source and set both `tiles` and `landCover` to local directories.

[ESA WorldCover](https://doi.org/10.5281/zenodo.7254221) shows land cover in 2021. The [CC BY 4.0 license](https://creativecommons.org/licenses/by/4.0/) allows commercial use. Keep the [attribution, license and change notice](../../NOTICE.md#us-land-cover) visible through a map credit. If you disable the normal attribution control, add `map.tiltshift.landCoverAttribution` to your own credits along with any other required sources.

The [tile index](https://cover.tiltshiftmaps.com/index.json) is independent of the 3D catalog. The 1024-pixel indexed PNG files use XYZ coordinates and zooms 4–12. Overzoom the last level. The hosted `index.json` is version 2. Its `grid` marks the 3° source files that hold land, one hexadecimal digit for every four files from west to east, starting in the north. Version 1, used by self-hosted US builds, lists populated tiles in `rows[z][y]` as inclusive pairs of x coordinates. `cities.json` lists the two image sizes and geographic transform for each supported 3D survey.

The hosted tiles come from a [Worker](../integration/land-cover.md) that draws each place on demand. To host a copy of the US tiles, [build the web assets](../sources.md#us-land-cover) and serve the resulting `tiles/` directory under a versioned URL, including `credits.txt`, `index.json`, `cities.json` and `cities/`. Allow cross-origin GET requests if the tile server has a different origin. The client fetches just the visible national tiles or a matching city image. The raw source files stay off the web server.

## Use an existing MapLibre map

When your map already owns its style, add a `TiltshiftLayer` directly. Use that instance for all calls in this guide.

```js
import { AttributionControl } from 'maplibre-gl'
import { TiltshiftLayer } from '@tiltshift-maps/sdk'

if (!map.isStyleLoaded()) await map.once('idle')
const city = new TiltshiftLayer({ tiles: '/tiles/' })
map.addLayer(city)
map.addControl(new AttributionControl({ customAttribution: city.dataAttribution }))
await city.ready
city.show('flatiron', { duration: 0 })
const stop = city.inspectBuildings()
```

The control shows the credit that the city data requires. Create the map with `attributionControl: false` so that it has just this one.

To keep your own labels above the city, pass their first layer ID as the second argument to `addLayer`. For an app that replaces the entire style, add the city again and recreate your handles after the new style loads. To remove only the city, call `map.removeLayer(city.id)`.

### Place a standalone lot on terrain

On a map with a MapLibre `raster-dem` source, a [standalone lot](../../.agents/skills/tiltshift-model/references/lot.md) takes its elevation from the model's anchor. Panning uphill changes the camera's elevation while the building stays put. The SDK follows the host's terrain exaggeration and updates when higher resolution tiles arrive. Lots near each other share a scene, and each stands at its own elevation.

```js
import { createMap, lotRegion } from '@tiltshift-maps/sdk'

const lot = await fetch('/lot.json').then(r => r.json())
const map = await createMap({
  container: 'map', centerClampedToGround: true,
  catalog: { version: 1, cities: [lotRegion(lot, '/tiles/')] },
  center: lot.place.center, zoom: lot.place.zoom, pitch: lot.place.pitch
})
map.addSource('ground', {
  type: 'raster-dem', encoding: 'mapbox', tileSize: 512,
  tiles: [location.origin + '/dem/{z}/{x}/{y}.png']
})
map.setTerrain({ source: 'ground' })
```

Supply your own elevation tiles and match the source settings to their format. The building and its paving stay rigid. On a steep site, model the foundation to meet the slope. City packs keep their own relief. This works on WebGL 2, and on WebGPU with the [bundled MapLibre build](../webgpu.md#us-terrain).

## Pick and highlight buildings

Use a catalog ID for a named landmark. For any detailed building, pass the object from `buildingAt`.

```js
const mark = city.highlightBuilding('flatiron', {
  color: '#ff6038',
  opacity: 0.82
})

mark.update({ color: '#146eff' })
```

A selection tints the material while preserving light, shadow and facade detail. `mark.remove()` reveals any earlier selection or district wash. Call `update` to change just the properties you supply. Removal is safe to repeat. Colors accept opaque `#rgb` or `#rrggbb` strings and opacities range from 0 to 1.

**Which building did I hit?** `city.buildingAt(event.point)` accepts a MapLibre event point or `[x, y]`. Each hit has `city`, `center` and an approximate `height`. Named models also provide `id` and `name`. Store the full hit for an ordinary building during the session. Only catalog IDs are persistent.

Picking uses a sampled height grid, so roof edges, narrow structures and overhangs can be ambiguous. At a distance, the city uses a cheaper overview. Zoom in and wait for local detail before selecting ordinary buildings. Empty space or unavailable detail can return `undefined`. Use `city.landmarkAt([x, y])` when you specifically want catalog places, including park boundaries.

## Open a card on click

Use `city.inspectBuildings()` for a complete tap and click interaction. Call the returned `stop()` to turn it off. Pass options or a callback to customize the title and tint for each hit. Return `false` from the callback to keep the current card unchanged. Tap empty space to dismiss the card, including one you opened before starting inspection.

```js
const stop = city.inspectBuildings(building => ({
  title: building.name ?? 'Building',
  description: Math.round(building.height) + ' m above the street',
  color: '#146eff'
}))
```

For your own selection logic, replace inspection mode with a normal MapLibre listener.

```js
function select({ point }) {
  const building = city.buildingAt(point)
  if (!building) return city.closePopover()
  city.popover(building, { highlight: true })
}
map.on('click', select)
```

`city.popover(target, options)` accepts a landmark ID, a building hit, or a coordinate. A card follows its projected roof as you tilt and orbit. Coordinates default to ground level. For a point of interest, set an explicit altitude.

```js
const visit = document.createElement('button')
visit.textContent = 'Return to Flatiron'
visit.onclick = () => city.show('flatiron')

const card = city.popover([-73.989652, 40.741016], {
  altitude: 95,
  title: 'Meeting point',
  description: 'Fifth Avenue and Broadway',
  content: visit,
  occlude: true
})
```

Titles and descriptions are text. `content` takes a trusted DOM element and moves it into the card. `card.element` gives access to the panel. Use `card.update({description: 'See you at noon'})` or `card.remove()`. A layer shows one card at a time. Its temporary tint ends on replacement, close or Escape while the map is focused. Pass `highlight: false` to leave existing colors alone.

## Draw routes and neighborhoods

Supply line coordinates from your routing provider, or start with these points on Fifth Avenue and East 22nd Street. For GeoJSON, pass the feature’s `geometry.coordinates`.

```js
const line = city.addPolyline([
  [-73.987748, 40.744074],
  [-73.988966, 40.742387],
  [-73.989320, 40.741922],
  [-73.990071, 40.740888],
  [-73.986902, 40.739551]
], {
  color: ['#00a3ff', '#603cff', '#ff2368'],
  width: 9,
  casingColor: '#fff',
  casingWidth: 1.5,
  remainingColor: '#899bb5',
  progress: 0.65
})

line.update({ progress: 0.8 })
```

A single color draws a solid line. Multiple colors interpolate at equal intervals across the whole projected line. `progress` controls the fraction in color, from 0 to 1. Change the path with `line.update({coordinates: nextPath})`. Default width is 6 px with a 1.5 px casing on each side. Set `casingWidth: 0` to remove it.

Use an outer ring or an array of rings for a neighborhood. The SDK closes open rings. With holes, use `[outer, hole1, hole2]`. This example shows a few blocks near Flatiron.

```js
const district = city.highlightArea([
  [-73.992023, 40.740907],
  [-73.990266, 40.743336],
  [-73.988503, 40.742598],
  [-73.988817, 40.742165],
  [-73.986774, 40.741310],
  [-73.988217, 40.739314]
], {
  color: '#008f84',
  opacity: 0.22,
  buildingOpacity: 0.24,
  outlineWidth: 2
})
```

`opacity` affects the street surface. `buildingOpacity` defaults to 0 and affects models whose anchor falls inside the boundary and outside any holes. Individual selections take priority. `outlineColor` defaults to the fill color. `outlineOpacity` defaults to 0.82. Set `outlineWidth: 0` to hide the edge and halo.

Areas sit beneath SDK lines. Both follow the street under the 3D scene. To use existing MapLibre layers, call `city.drape(['rim', 'path'])` in paint order. `city.drape([])` clears your manual list. Each SDK handle owns its own layers and source.

## Change the navigation model

At street scale, give an attached MapLibre marker a heading in degrees clockwise from north.

```js
import { Marker } from 'maplibre-gl'

map.jumpTo({
  center: [-73.989061, 40.742260],
  bearing: -127, pitch: 54, zoom: 20.02, elevation: 1
})

const marker = new Marker({ anchor: 'center' })
  .setLngLat([-73.989067, 40.742252])
  .setRotation(210)
  .addTo(map)

const icon = city.positionMarker(marker, {
  model: 'taxi',
  size: 70,
  maxWidth: 5.5
})
```

Keep using `marker.setLngLat` and `marker.setRotation`, or pass a [route follower](camera.md#follow-a-route) as `follow`. Use `icon.update({model: 'arrow'})` for the original arrow, `'taxi'` for the cab or pass a mesh. To try your own model, open [3D marker](http://localhost:4827/?example=model#code) and choose **Open OBJ**. The file stays in your browser. The HTML download includes the model.

### Use a Wavefront OBJ

Send the file’s text as `obj`. A file picker can use `await file.text()`. For a model served with your app, fetch it once and update the existing marker.

```js
const response = await fetch('/models/van.obj')
if (!response.ok) throw new Error('Could not load the van')
icon.update({
  model: { obj: await response.text(), color: '#146eff', up: 'y' }
})
```

Export triangles or convex faces. The default orientation is Y up and −Z forward. For a model with Z up and +Y forward, use `up: 'z'`. Keep OBJ files under 2 MiB. The loader reads positions and faces and uses a single color. It ignores textures, material libraries and external references. An invalid model throws before the current marker changes.

### Build a mesh in code

For more than one color, pass triangle parts. This small paper plane uses one indexed part.

```js
icon.update({
  model: {
    parts: [{
      color: '#e12b75',
      positions: [
        0, 1, 0.16,  -0.62, -1, 0,
        0, -0.55, 0.46,  0.62, -1, 0,
        0, -0.85, 0
      ],
      indices: [0, 1, 2, 0, 2, 3, 0, 4, 1, 0, 3, 4, 1, 4, 2, 2, 4, 3]
    }]
  }
})
```

Use one part per color, with optional `emissive: true` for lights. Each vertex is an XYZ triple. Positive X points right, positive Y forward and positive Z up. Wind faces counterclockwise when viewed from outside. Omit `indices` for three consecutive vertices per triangle. Arrays and typed arrays work.

The SDK centers, grounds and fits the mesh uniformly. Keep the total at or below 20,000 triangles. Navigation defaults to a 31 px size limit and a maximum width of 4.4 m. Street clearance and perspective can shrink it further. At overview scale it becomes a dot. One position binding can be active per layer. `icon.remove()` restores the marker and `marker.remove()` removes it.

## Move the camera and pin a point

```js
const catalog = await city.ready
const places = catalog.cities.flatMap(region => region.places)
console.table(places.map(({ id, name }) => ({ id, name })))

city.show('empire-state', { duration: 2600 })
city.setTheme('night', { duration: 900 })
```

`city.viewFor(id)` returns the framed view. Use `show(id, {duration: 0})` to jump instantly. The camera uses the host’s normal events. For custom views, call `map.flyTo` or `map.jumpTo`.

For a normal MapLibre pin, `const detach = city.anchor(marker, {altitude: 95})` tracks a point 95 m above ground. Set `occlude: false` to keep the pin visible through obstructions. Use `detach()` to release it. For a custom UI, `city.project([lng, lat], altitude)` gives the point in CSS pixels.

## Serve the tiles

Use a server that exposes the full `tiles/` folder, including `catalog.json`, the city directories and their binary files. The same files are available at the hosted root that the package's `tiles.json` names, `url` + `p/` + `id` + `/`. A release never changes, so that address keeps working after an update.

Pass the URL as `tiles`. For your own host, permit cross-origin reads if the origin differs from the app. Keep [data credits and licenses](../../NOTICE.md) with your distribution. `createMap` adds a link to them. If you pass `attributionControl: false`, show `map.tiltshift.dataAttribution` yourself. Detailed coverage currently includes New York, Boston and San Francisco. By default the world basemap also requests external data. `world: false` uses the included overview and city packs.

The decoder uses a blob worker by default. If required by your content security policy, copy `dist/worker.js` to your origin and pass its path as `workerURL`. MapLibre has a separate worker. Serve `dist/mesh.bin` beside the emitted SDK module for optional WebAssembly acceleration. Put `dist/models.bin` there too. It reads smaller copies of landmarks on a slow connection. A strict policy may require `'wasm-unsafe-eval'` for both. The map looks the same without them.

## Readiness and cleanup

- `await createMap(options)` resolves once you can add MapLibre layers and controls. Catch initialization failures and pass `onError` to observe later city errors.
- `await city.ready` resolves with the catalog. `await city.whenIdle()` waits for local detail and final rendering. Check the returned stats for `errors`. If other layers matter, also use `if (!map.loaded()) await map.once('idle')`.
- On cleanup, unregister your listeners with `map.off('click', select)` and call the relevant handles’ `remove()` or `stop()` functions. Call `map.remove()` when the component owns the whole map. If initialization finishes after unmount, remove the newly resolved map too.
- For a blank map, verify a nonzero container height, WebGL 2 support, the CSS import, the catalog response and both workers. If your model is a dot, zoom in on a road. If your route disappears behind buildings, lower the pitch.

See [camera and navigation](camera.md), [label priorities and safe areas](../labels/README.md), [fast startup](../loading/instant.md) and [experimental WebGPU](../webgpu.md).
