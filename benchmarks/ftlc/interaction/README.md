# Drag responsiveness trial

Use a clean MapLibre checkout prepared through the [FTLC baseline](../README.md). In the fork apply `symbols.patch` and then `map.patch` with `git apply`. Rebuild the production MapLibre ESM and worker bundles. Keep the SDK and fork versions together.

From the Tiltshift worktree with the same tool environment as the baseline, run

```sh
sh benchmarks/ftlc/interaction/build.sh
FTLC_INTERACTION=1 node benchmarks/ftlc/preview.mjs
FTLC_INTERACTION=1 node benchmarks/ftlc/interaction/drag.mjs
```

The drag benchmark accepts an optional full map URL for a single preview. Use a page that starts in New York. Set ROUNDS to change the number of repetitions and OUT for an empty result directory. Use one map at a time. The browser switches the city selector, tests the initial Philadelphia view, and separately loads Center City at Z15.5. Each run has twelve rapid drags. Collect the raw frames before summarizing so a single pause stays visible.

- CPU measures the synchronous MapLibre render call. Drag latency starts at the original mouse event timestamp and ends when the associated render returns. Neither captures display presentation. Frame gaps measure consecutive animation callbacks.
- Settlement requires two consecutive 50 ms polls with no camera motion, pending uploads, city refinement or outstanding map tiles. A null result means the 15 second observation window expired.
- The scheduler uses the animation timestamp and recent refresh intervals, subtracts time spent on the frame and caps uploads while moving. Each queue can force a complete job after six deferrals. Symbol updates, later texture changes and work outside these queues can still consume the frame.
- The FTLC reactor emits ordered offscreen, opaque and translucent layer indices. The host retains the immutable list until zoom, layer inputs or terrain mode change. Commands hold indices so layers and sources resolve against the current style. The host owns clipping, fog, terrain, custom callbacks, layer drawing and WebGPU calls. The normal loops handle an unavailable reactor or too many layers.
- The build compares the optimized Wasm output with 2,400 reference pass lists. This covers ordering, visibility, terrain, bounds and capacity. It does not certify visual equivalence.

## Interrupted gestures

Set `FTLC_SETTLE=1` when invoking the preview or benchmark to replace only the page's view publication listener. The helper uses the canvas's owner window and tracks individual pointers. When an incoming press interrupts a glide, the page skips publishing the transient view if a new move starts. Releasing without a new move publishes the stopped view. The final update still runs on the main thread. Use `node --test benchmarks/ftlc/interaction/settle.test.mjs` to exercise these cases.

The hosted drag comparison uses the previous FTLC + labels build with only this subscriber changed. The planner and shared budget are independent experiments. Local previews with FTLC_INTERACTION=1 include both. The page experiment requires the SDK build and the same terrain and cover inputs as the build.

## C++ painting experiment

Build the existing interaction variant first and save its output in a separate directory for comparison. Apply painting.patch after map.patch in the fork. Set FTLC_WASM and WASM_OPT as in the parent guide. From the fork root run

```sh
sh native/painting/build.sh
FTLC_PAINT=1 sh native/basemap/build.sh
node native/painting/verify.mjs
FTLC_PAINT=1 npm run build-prod
```

From the SDK root run

```sh
FTLC_PAINT=1 sh benchmarks/ftlc/interaction/build.sh
node benchmarks/ftlc/interaction/parity.mjs "$BASELINE" .cache/ftlc-interaction
FTLC_INTERACTION=1 FTLC_SETTLE=1 ROUNDS=3 OUT=.cache/paint-drag node benchmarks/ftlc/interaction/drag.mjs
```

BASELINE is the saved interaction directory containing trial.js and maplibre-webgpu. The screenshot test compares both graphics backends at three cameras with the same local GeoJSON. It checks the instrumented build enters the reactor. Run timing separately without counters.

The native frame driver handles the offscreen, opaque and translucent passes. C++ chooses style actions, packs pipeline keys, handles depth and replays the WebGPU batch. The compiler also generates C++ control flow and host callbacks for the draw routines. Host-side expressions, straight-line statements, uniforms, shader compilation, tile and style objects and custom callbacks still run in JavaScript. The trial requires the exact source and bundle pair. See native/painting/README.md in the fork for constraints.

The drag output includes wall-clock callback gaps, animation timestamps, render durations and completed requests started during input. The after-release peak is observed separately for about 3.2 seconds. A 16.7 ms callback threshold counts normal submillisecond scheduling jitter too. Keep the full distribution and inspect the slow frames.
