# Offscreen map experiment

The page owns the explorer DOM, browser input, menus and URL. A dedicated module worker creates the actual MapLibre and Tiltshift instances, the WebGPU device, the transferred map canvas and the transferred label canvas. Its normal animation clock is the worker's requestAnimationFrame. The map spawns its own vector worker and the SDK starts separate decoding workers. The render worker still coordinates resource requests and receives their results.

The FTLC C++ painting trial supplies the frame passes, layer decisions, label and geometry kernels, resource management and command replay. The camera patch adds forward Mercator projection and inverse pixel rays. pacing.cpp runs in a separate reactor per rendering worker. The browser APIs, event bridge, some projection, style, placement and draw logic remain JavaScript. This experiment targets the desktop WebGPU explorer. It does not expose a general synchronous MapLibre Map on the page.

## Rebuild

Start with the parent interaction instructions including painting.patch. In the MapLibre checkout apply this directory's camera.patch after painting.patch. Run the painting build, rebuild the production ESM bundles, and set MAPLIBRE_DIR, FTLC_WASM and WASM_OPT as in the parent guide. The SDK preview needs the normal built explorer and local tiles.

From the SDK root run

```sh
npm run build
export FTLC_PAINT=1 FTLC_INTERACTION=1 FTLC_WORKER=1
sh benchmarks/ftlc/interaction/build.sh
sh benchmarks/ftlc/interaction/worker/build.sh
node --test benchmarks/ftlc/interaction/{settle.test.mjs,worker/worker.test.mjs,worker/motion.test.mjs}
node benchmarks/ftlc/preview.mjs
```

The worker uses refresh-driven pan interpolation by default. Add deferInput=1 to the initial URL to use ordinary worker animation callbacks only. Add normalInput=1 to disable raw mouse updates. Use mainThread=1 to select the main-thread version. The explorer rewrites URLs after movement. Preserve the original URL when comparing reloads.

The host forwards pointer updates and suppresses duplicate mouse events. Ordinary primary-button and single-finger pans retain their latest real endpoint. Before MapLibre runs its render tasks, the C++ FTLC module compares input spacing with the measured refresh period. When two refreshes fit, it samples the midpoint followed by the exact endpoint. Slow frames, stale samples and input near the display rate use the real position directly. The browser schedules all renders. Pending coordinates are dispatched before release, cancellation, resize or a change of gesture. MapLibre owns projection, constraints and inertia. This prioritizes camera handling inside a frame and cannot preempt a running JavaScript task.

## Isolated comparison

After the worker build, run from the SDK root with the existing Wrangler CLI.

```sh
node benchmarks/ftlc/interaction/worker/package-preview.mjs
wrangler deploy --dry-run --config .cache/auth/wrangler.jsonc
wrangler dev --local --port 8796 --config .cache/auth/wrangler.jsonc
```

In another terminal run `node benchmarks/ftlc/interaction/worker/smoke.mjs`
with a WebGPU-capable Chrome. The check exercises rapid pans, wheel, resize,
injected renderer loss, a blocked Wasm request, WebGL2 and mobile emulation.

Open http://127.0.0.1:8796/ for independent live and preview maps.
Use the standalone links for timing. Both panes share the same device.
The preview has separate stock and worker bundles, uses the SDK tile pin,
and forwards only public search queries to the live search endpoint.
No production routes, storage bindings or credentials are part of the build.
Each package run selects a fresh directory under .cache/auth.

## Verification

```sh
ROUNDS=3 OUT=.cache/worker-samples node benchmarks/ftlc/interaction/worker/bench.mjs
node benchmarks/ftlc/interaction/worker/report.mjs .cache/worker-samples/*.json
```

Timing runs alternate main and interpolating worker. Each opens New York, switches to Philadelphia, moves to Z15.5, waits for a ground tile and building geometry, then sends twelve drags on a fixed timeline. Check before/after counts, input and final positions since the browser can combine multiple packets. Live downloads change the amount of visible work. Network timings count completed requests seen by Playwright started during input.

Frame p50, worst and release gaps refer to consecutive callbacks on the renderer's clock. UI gaps use the window clock. Input time runs from the mouse event timestamp through the first associated render return per timestamp. Camera intervals count only changed center, zoom, bearing or pitch at render return. Draws can also occur between animation callbacks. Neither callbacks nor render returns prove presentation to the screen.

## Limits

The worker adapter provides a viewport and event targets for the pinned engine. It has no browser DOM. The page caches only the selected place's projection and click result. Use map.command for asynchronous queries. DOM controls and third-party layers that expect synchronous access need the regular map. The location control reopens the normal renderer. Address pinning and tram rides require the normal preview. Initial worker failure falls back before the map is exposed. Fatal runtime failures reopen the standard renderer at the last reported view.
Address pin and tram requests transfer to the standard page via history state. Mobile, WebGL and unsupported desktop configurations should use the normal path. The full worker is an opt-in experiment and the public SDK is unchanged.

## Chrome presentation sampling

Set `PRESENTATION=1` on the benchmark command to use a visible Chrome window and capture a compressed trace beside each render log. Keep the window visible. Run `python3 benchmarks/ftlc/interaction/worker/presentation.py .cache/worker-samples/fast0.json` to summarize a run.

The analyzer pairs Chrome draw and swap events with display feedback, checks the active map surface against the aggregation list and combines callbacks inside a 1 ms refresh slot. The worker map has a separate surface from its labels. The regular page can also update for unrelated UI changes. These measurements require the Chrome trace events and canvas layer names used by this experiment.

Camera timing is an estimate. Match an activation to the latest render return within a 0.5 ms clock tolerance, then ignore unchanged center, zoom, pitch and bearing. The drag-only series also excludes intervals between the twelve scheduled gestures. The full series retains releases and direction changes. Neither series is a pixel capture or a measure of physical panel latency. Network and tracing overhead vary between runs.
