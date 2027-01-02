# Runtime building matcher experiment

Use the parent worker build with FTLC_MATCHER=1 exported during both build and preview. Select the cpp benchmark mode or append cppMatcher=1 to a worker preview URL. The original worker stays on TypeScript by default. Both runtime modes require a legacy survey without buildingGrid.

Run from the SDK root with the existing FTLC and Binaryen paths configured.

```sh
sh benchmarks/ftlc/interaction/worker/matcher/build.sh
node --test benchmarks/ftlc/interaction/worker/matcher/matcher.test.mjs
```

The SDK build applies instrument.mjs only in the temporary benchmark copy. The worker loads a separate optimized reactor. The adapter owns a single packed geometry cache keyed by the active shape map. It copies resident height fields before each comparison and asks the host about finer page masks. It falls back to the reference matcher on input larger than its 64 MiB arena. Source queries, projection, dirty field tracking, retained wall uploads and MapLibre setFilter remain JavaScript.

For a same-input diagnostic, assign the result of verify(match, record) from verify.mjs to globalThis.__roofTrial instead of {match}. That runs both paths and checks hidden ID order and retained wall object identity. Do not pool these timings with standalone frame measurements.
