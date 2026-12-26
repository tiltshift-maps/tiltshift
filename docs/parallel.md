# Parallel development

Give each contributor one job and a directory. A Git worktree gives them an independent branch, build, cache and preview. The Git objects are shared. The checked-out files are separate. Git ignores the built `tiles` folder, so `start` and `combine` copy it from the base checkout.

## Start two jobs

From the default `main` checkout, with Node 22.16+ and npm installed, run the following.

```sh
npm run work -- start labels road-spacing --install
npm run work -- start loading slow-pan --install
npm run work -- status
```

Open the two printed folders in separate sessions. If the repo is named `tiltshift`, they are `../tiltshift-work/labels` and `../tiltshift-work/loading`. The first branch is `ts/labels/road-spacing`. Starting a second task in an occupied area leaves the existing checkout untouched. `status` lists local assignments. Separate machines need to coordinate branch and area names.

The command starts from local `main` without fetching or switching the current checkout. Set `TILTSHIFT_BASE` to another reviewed commit or branch if needed. Use the same value for checks and combined reviews. The optional `--install` runs a locked npm install with lifecycle scripts disabled. Model work also uses uv and a local Python 3.13 interpreter with the pinned object dependencies. Without `--install`, use your normal checkout setup. See [objects](objects.md) for the Python commands. Keep `TILTSHIFT_OUT` and `TILTSHIFT_CACHE` unset for standard isolated previews.

## Who owns what

| Area | Source and responsibility | Useful checks |
| --- | --- | --- |
| `loading` | `src/stream.ts`, `src/tiles/`, `src/quality.ts`, speed test. Tile priority, retention, memory and mobile budgets | `npm run test:mobile`, `node tests/sweep.mjs` |
| `render` | `src/gl/` except host composition, world orbit and draped routes. Shaders, tree instances and lighting | `npm run test:browser` |
| `labels` | `src/labels.ts`, `src/labels/`. Type, density and occlusion | `node --test tests/labels.test.mjs`, both themes |
| `world` | `src/world.ts`, `src/catalog.ts`, signs, coverage shader, globe projection and `compiler/world.py` | Pan across a survey edge and out to the globe |
| `navigation` | `src/anchors.ts`, `src/gl/surface.ts`, navigation and replay demos | `npm run test:drive` |
| `codec` | Worker, decoder, mesh, terrain, wire format and matching compiler encoders | `npm run test:tiles` |
| `host` | Public API, MapLibre lifecycle, camera paths and route framing in `src/camera/`, gestures, visibility and picking | `npm run test:browser`, `npm run test:drive` |
| `web` | Explorer, controls, gallery and deep links | `npm run test:views` |
| `ios` | `ios/`, `Package.swift`, `Sources/` and `Tests/` for native work | Build and test the targets you add |
| `models` | Shared primitives, compilers, importers and the modeling skill | Check existing fixtures and object sizes |
| `data` | Survey preparation and source ledger | Verify provenance and decode affected city tiles |
| `city/CITY` | One city definition and its coverage metadata | Coordinate a new ground pack with data and integration |
| `object/CITY/ID` | Exactly one model folder, including sources and local helpers | Model checks, shots and a close and wide preview |
| `story` | Article, film and their assets | Check media, credits and mobile layout |
| `integration` | Worktree scripts, shared builds, distribution, docs and test utilities | Combined preview and distribution checks |

The exact path map lives in [areas.mjs](../scripts/areas.mjs). Ask it directly with `npm run work -- owner src/layer.ts src/gl/surface.ts`. New focused tests and notes can go in `tests/AREA/` and `docs/AREA/` for a top-level area. Model work stays in the object folder.

## How the map fits together

```text
public surveys → Python compiler → compressed city files ┐
individual object folders → model compiler → models      ├→ city catalog
                                                      ┘
city view → stream selection → decoder worker → GPU batches → lighting and depth
                                                                       ↓
world map and native overlays → MapLibre host → 3D composite → text and markers
```

The catalog locates city packs. The stream selects visible cells and keeps an overview beneath late tiles. The worker converts bytes into transferable geometry. The renderer uses one depth buffer for the local scene. The host uses it to place route paint. A separate canvas settles street names. For a shared change, agree on the interface first. For example, the codec author updates both sides of a new tile format while the loading author works against the existing job shape.

## In the task checkout

```sh
npm run work -- check
npm test
npm run preview
```

The scope check includes committed, staged, unstaged and untracked paths. A rename counts as removing one path and adding another. It reports conflicts and makes no edits. The unit suite builds the SDK. Use the relevant browser and visual checks above. Playwright can use an installed Chrome with `CHANNEL=chrome`, or set `BROWSER=webkit` where installed. The preview chooses a free loopback port and prints the URL. Rebuild after source edits.

For a single object, choose its ID before starting. Existing objects can be improved directly.

```sh
npm run work -- start object/boston/fenway-park outfield --install
# In the printed object checkout
npm run model -- check boston fenway-park
npm run model -- shots boston fenway-park
npm run model -- preview boston fenway-park
```

Use [the modeling skill](../.agents/skills/tiltshift-model/SKILL.md) for new objects and animation. Each contributor checks in only that object’s source folder. Shared files under `tiles/` are release outputs. A new city definition also needs a corresponding ground pack before object previews can run there.

## Review together

Check the diffs, including model scripts, before executing contributed code. Have each contributor commit intended changes on their task branch. From the base checkout, combine at least two local branches.

```sh
npm run work -- combine trial ts/labels/road-spacing ts/loading/slow-pan --install
# In the printed review checkout
npm test
npm run preview
```

For a review containing trusted object contributions, use `npm run preview -- --objects`. This compiles all recipes into a fresh directory under `.cache/`, writes one temporary catalog and serves it above the existing survey tiles. Restart this preview after edits. Individual previews and the released files stay intact.

The review folder contains an uncommitted merge. Inputs and the base branch stay unchanged, even on conflicts. Use normal reviewed pull requests into `main` for the actual changes. After review, discard only the temporary combination with `git merge --abort` in the review checkout. Once each task is landed, remove its clean, unused checkout with `git worktree remove PATH` from the base. Branches remain available. No command here publishes work or changes repository visibility.

## Built tiles

`tiles.json` pins one tile release by the hash of its file list. `npm run tiles` downloads missing or changed files and checks each one. It never deletes extra local files. `npm run tiles -- check` compares without changing anything.

Releases live in the `tiltshift-tiles` R2 bucket at `https://tiles.tiltshiftmaps.com/p/ID/`. A release never changes, so browsers and the CDN can keep it for a year. `npm run tiles -- publish` uploads only the files that changed, checks the public copy and then updates `tiles.json`. The new `city.json` leads to older releases for the rest, so keep all of them. It also uploads a smaller copy of each new [tile](codec/packed.md) under `k/` and of each new [landmark](codec/packed-models.md) under `l/`. `npm run site -- deploy` builds tiltshiftmaps.com against the pinned release. Follow [the publishing steps](../.agents/skills/tiltshift-model/references/publish.md).

## The npm package

The SDK is [`@tiltshift-maps/sdk`](https://www.npmjs.com/package/@tiltshift-maps/sdk). Raise the version with `npm version --no-git-tag-version` in a pull request. Once it is merged, publish from a clean checkout of `main` as a member of the npm organization.

```sh
npm ci --ignore-scripts
npm run tiles
npm test
node tests/website/package.mjs
npm publish
```

`npm publish` builds the SDK again. A published version can never change, so try the tarball from `npm pack` in an empty app first.
