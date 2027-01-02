# MapLibre GL JS with a WebGPU backend

An experimental build of [MapLibre GL JS](https://github.com/maplibre/maplibre-gl-js). `npm run build` copies `bundle` to `dist/maplibre-webgpu`. The site loads this build for both WebGPU and WebGL 2. Phones and tablets default to WebGL 2. SDK consumers can still use `maplibre-gl` from npm.

* **Base** · upstream `main` at `09dcd1c14` (6.23.0, 18 December 2026).
* **Changes** · `maplibre-webgpu.patch`, a `git format-patch` series on that commit. It is in `vendor/maplibre-webgpu` of the [Tiltshift repository](https://github.com/tiltshift-maps/tiltshift).
* **License** · BSD-3-Clause, see `LICENSE.txt`. The notices in the bundles are intact. `npm run build` adds the notices of the npm packages compiled into the bundles. They match those in the `maplibre-gl` package, checked against the lockfile at `09dcd1c14`. Check again after a rebuild.

Rebuild the three files from a clean checkout:

```sh
git clone https://github.com/maplibre/maplibre-gl-js.git
cd maplibre-gl-js
git switch -c tiltshift/webgpu 09dcd1c14
git am /path/to/tiltshift/vendor/maplibre-webgpu/maplibre-webgpu.patch
npm ci --ignore-scripts
npm run codegen
npm run build-prod
```

Copy `dist/maplibre-gl.mjs`, `dist/maplibre-gl-worker.mjs` and `dist/maplibre-gl-shared.mjs` to `bundle` here, without the `sourceMappingURL` comments. Keep the three names together in one directory. The main file looks for the worker next to itself.
