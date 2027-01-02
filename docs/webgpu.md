# WebGPU

On desktop browsers the SDK defaults to WebGPU when the page loads a compatible MapLibre build. Everything else uses WebGL 2. The WebGPU renderer draws the city and the host map on one GPU device.

```js
const map = await createMap({container: 'map'}) // renderer: 'auto'
map.tiltshift.backend // 'webgpu' or 'webgl2'
```

`renderer: 'webgl2'` or `'webgpu'` overrides the choice. `'auto'` means WebGPU when all of these hold:

* The browser has `navigator.gpu` and a hardware adapter answers within three seconds.
* The main pointer is a mouse or trackpad. Phones and tablets stay on WebGL 2, since WebGPU was no faster there at night.
* The browser is not Firefox, where this has not been tested.
* Safari is 27.3 or later. In 27.2 the map could go blank and slow after zooming out and in. Safari 27.3 [fixes a GPU hang](https://developer.apple.com/documentation/safari-release-notes/safari-27_3-release-notes) with repeated indirect draws, which the trees use and which is the likely cause. Apps with their own web view also stay on WebGL 2.
* The map has no `style` or `canvasContextAttributes` of its own, which may rely on WebGL.

## World terrain

The explorer uses the same terrain on both renderers. SDK callers can opt in with `createMap({container: 'map', worldTerrain: 'global'})` on the stock world style. Use `'us'` to limit it to US views. A custom style manages its own terrain. Use the bundled fork for WebGPU or the npm MapLibre build for WebGL 2.

At zoom 9 and closer, the camera follows [Mapzen elevation](sources.md#world-terrain) with 1.25× vertical exaggeration. The map checks the view after movement ends. The `'us'` bounds include neighboring areas across borders. City pack rectangles retain their local relief. Standalone models remain rigid and use elevation at their anchor, so the entire footprint need not meet a steep slope. The existing `terrain` option controls local city relief independently.

Outside the United States much of this elevation comes from radar, which records treetops and roofs. From level 12 up, [broad-ground.ts](../src/broad-ground.ts) replaces those bumps with a surface averaged over about 150 m, so level streets do not rise over low buildings. Ground steeper than 35% keeps its full detail, with a blend from 15%. On such hills a slope can still cover part of a wide, low building. The bare ground surveys of the United States stay as they are.

## Terrain rendering

Both backends share MapLibre's DEM selection, camera, terrain mesh and picking. The WebGPU backend draws each stack of roads, fills and imagery into mipmapped textures. A displaced grid drapes them over the DEM. The depth pass handles label visibility. Buildings use centroid elevation and extend ground-level walls below the surface.

Run `node tests/host/lot-terrain.mjs` with and without `RENDERER=webgpu` to check late DEM loading, named views, projection, picking, exaggeration and removal. Custom WebGL callbacks that supply a height texture or draw directly into a terrain tile still require WebGL 2.

## Using WebGPU

Custom layers from other libraries draw with WebGL and get no context on WebGPU. Pass `renderer: 'webgl2'` if you add one.

WebGPU needs the MapLibre build in [vendor/maplibre-webgpu](../vendor/maplibre-webgpu/README.md), since upstream has no WebGPU backend yet. Point the import map or bundler at `dist/maplibre-webgpu/maplibre-gl.mjs`. With the npm package, without a suitable GPU, when the shaders fail to load or compile and after a lost device the map uses WebGL 2.

A bundler needs an alias and the worker of the same build. With Vite:

```js
// vite.config.js
export default {resolve: {alias: [{find: /^maplibre-gl$/, replacement: '@tiltshift-maps/sdk/maplibre-webgpu/maplibre-gl.mjs'}]}}

// Before the first map
import {setWorkerUrl} from 'maplibre-gl'
import worker from '@tiltshift-maps/sdk/maplibre-webgpu/maplibre-gl-worker.mjs?worker&url'
setWorkerUrl(worker)
```

The CSS still comes from the `maplibre-gl` package.

The site loads the bundled MapLibre fork for both renderers, including WebGL 2 on phones and tablets. The explorer, world, navigation and speed pages set their import map in `site/ui/host.js`. The SDK selects the renderer in `src/backend.ts`. Add `?renderer=webgl2` or `?renderer=webgpu` to `/map`, `/world.html`, `/navigation.html` or `/speed.html` to compare. The explorer still shows its WebGL preview first and hands over to either renderer. The standalone scene (`TiltshiftMap`) has no WebGPU path.

## Structure

* `src/gl/scene.ts` has the interface that both renderers implement.
* `src/gpu` has the WebGPU renderer. It ships as `dist/webgpu.js`, which only a WebGPU map downloads.
* `src/gpu/shading.ts` is generated. Edit the GLSL in `src/gl` and run `node scripts/wgsl.mjs`. `npm test` fails while the two differ.
* `src/gpu/programs.ts` compiles variants for day, night and views without a mirror, in the background. The general pipeline draws until a variant is ready.
* Trees, street furniture and lights are selected in a compute shader (`src/gpu/crowd.ts`). Its limits match `src/gl/instances.ts`. Change both together.
* The position arrow and dot are in `src/gpu/pointer.ts`. `src/gl/pointer/pose.ts` works out their size, place and light for both renderers.

## Limits

The MapLibre build skips these with a console warning: hillshade, color relief, heatmaps, patterns, dashed gradients, layer opacity groups and blend modes, and debug views. It also skips a layer that needs more vertex buffers than the device allows, usually 8. Most data-driven paint properties take one each, so a dashed line can have about five. `getStats().triangles` leaves out instanced objects on WebGPU, because only the GPU knows their number.

`npm run test:webgpu` compares both renderers on the same views and on the drive, and then takes the GPU device away. It also covers host labels, a jump between cities, broken shaders and a crash of the GPU process. It needs a real GPU and a network connection. `node tests/host/renderer.mjs` checks what each page picks by itself and how it falls back, also with `BROWSER=webkit`. Other browser tests use WebGL 2 unless told otherwise. They run on this renderer with `RENDERER=webgpu`, for example `RENDERER=webgpu node tests/drive.mjs`.
