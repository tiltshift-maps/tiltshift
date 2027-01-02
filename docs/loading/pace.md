# Pacing and nearby tiles

The loader has two ways to behave during a gesture, and picks one from the downloads it has just seen.

- **On a slow link** it keeps the wire for what is under the fingers. See the [Central Park checks](park.md).
- **On a quick link** it requests everything the view needs while the map is still moving.

[pace.ts](../../src/tiles/pace.ts) holds the number of transfers that can share the link. A tile of at least 12 kB that arrives on time adds one, up to eight. Past that, each one within 80 ms plus its size at 3.2 Mbps adds two, up to 24, and any other takes two away again, down to eight. A tile that is late, or given up on, halves it, down to two. Files from the browser cache do not count. Six or more counts as quick. "On time" is 120 ms plus the size at about 1.6 Mbps, so a 1.5 Mbps connection with 150 ms of latency never qualifies. The city overview gives an early estimate where the browser exposes resource timing.

## Ahead of a pan

[predictor.ts](../../src/tiles/predictor.ts) guesses the view that a gesture is about to reach, up to 185 ms ahead. On a slow link only the blocks around its middle are requested. On a quick link the pan is extended to twice that distance and the whole incoming edge is requested, behind blocks that are as near on screen. Zoom and rotation are not extended. A programmatic flight keeps to the blocks around its destination.

These blocks can't be evicted while they are wanted, so the edge waits once the resident meshes reach the memory budget.

Landmarks usually rank ahead of the blocks beneath them, and Manhattan shows more of them than the link has transfers. During a pan on a quick link they hold at most a third of the transfers while ground is waiting. A landmark may appear a little later so that the edge of the screen doesn't stay coarse.

## Returning to a street

A hit in the compressed cache still requires decoding and a GPU upload. When the geometry arrives over several frames, the detail fade also runs again. Keeping the uploaded mesh lets a return visit draw the finished street immediately.

In automatic quality, a window at least 960 CSS pixels wide with hover and a fine pointer can keep additional landmark meshes. The browser's [device memory hint](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/deviceMemory) describes approximate system RAM. It cannot tell us how much GPU memory is free.

| Map | Ordinary budget | Extra room at 8 GB | Extra room at 16 GB or more |
| --- | ---: | ---: | ---: |
| Desktop | 112 MiB | 48 MiB | 160 MiB |
| Compact map in a desktop window | 44 MiB | 48 MiB | 48 MiB |

Only resident landmark bytes count toward this allowance. Nothing is allocated in advance. High quality can retain up to 24 MiB of landmarks above its 310 MiB budget on the same desktop configuration with at least 16 GB of reported memory. Low quality, a missing or low memory hint, a coarse pointer or a narrower window keeps the ordinary budget. The pan predictor still stops requesting the full edge at the ordinary threshold.

These are eviction thresholds per stream. Visible, requested and pinned meshes and the overview can exceed them. When a model is evicted, its contribution to the allowance goes away in the same pass. Run `node --test tests/loading/residency.test.mjs` to check the limits and the behavior on resize.

The compressed response cache is separate. It holds up to 6 MiB on compact maps in automatic quality, 3 MiB in low quality and 12 MiB otherwise. A cached response saves a download but still needs decoding and a GPU upload. On a touch device the automatic geometry budget stays at 44 MiB.

## Many buildings at rest

A small model can spend more time waiting for a round trip than sending data. After the first ground mesh, the loader can overlap more of those requests while the camera is still. A separate limit starts at 24. Models usually have only a few kB, and a limit that has to grow first is no use on a distant host, where every answer looks slow.

The quickest recent answer, up to 600 ms, counts as the round trip. Each answer can raise it by up to 10 ms, so one from the browser cache, or a move to a slower network, doesn't count for good. A file that takes longer than that plus twice its usual allowance halves the limit, down to six. So does a file that was given up on. Each model smaller than 12 kB that takes at least 20 ms, and no longer than the round trip plus its allowance, adds one again. A cache hit does not increase it.

The models beyond the usual limit are extra, and must hold up no one:

- They are only sent while no ground tile is on its way.
- They don't count against the usual limit. A tile that becomes urgent, or the first request of a gesture, goes out as if they weren't there.
- They are sent last and wait longest, so a slow one never narrows a limit. Other files get 40 ms more for each extra model that shared the wire before they count as late.

A browser opens only six connections to a host on HTTP/1.1, and more requests would just queue there. Once resource timing shows that protocol, the limit stays at six for that host until the page closes, even after the browser's timing log is full. Resource timing hides the protocol of a host on another origin that sends no `Timing-Allow-Origin`. There the next tile can wait for up to three more round trips. The public tile host sends no such header, but it uses HTTP/2.

The extra models have the same fetch priority as other files. With a low one, Chrome held them back in about half of the test runs until the other models had arrived.

Only models at the front of the queue can use the extra slots. The upload limit, the opening streets and the transfer budget during a gesture stay the same. Resident buildings keep their place in the view and the cache without recalculating a request priority.

A full map with at least six eligible survey tiles waiting can also start its low-priority decoder download after the first ground mesh. It keeps fetching ordinary tiles until the worker is ready. Four missing or damaged packed tiles switch the queue back to ordinary files. A dropped connection counts once for all the downloads it takes along, and four of those only matter if no packed tile arrives in between. The preview needs no decoder download.

[Packed landmarks](../codec/packed-models.md) need another decoder, a download of 25 kB. The stream asks for it only when at least 48 landmarks still wait at rest, on a link that six downloads have not shown to be quick.

Run `CHANNEL=chrome node tests/loading/packed.mjs` after a build to compare plain, packed, damaged and unavailable cases in the same view. The fixture delays model requests to give the worker a chance to start. It checks what was drawn and fetched, without making timing a pass condition. `tests/loading/packed-models.mjs` does the same for packed landmarks.

## Around the screen

After 240 ms at rest on a quick link, the loader fetches the compressed tiles that a drag of 0.7 screens in each direction would need. They stay compressed in memory and are decoded only when they come into view. One stop can start fetches until 256 kB on a phone or 1 MB on a larger screen has arrived. The two transfers in progress may go slightly over. A tile that comes into view waits at most a second for its early download, then asks again. Nothing is fetched ahead in a hidden tab or when the browser asks to save data.

## Startup

The pages in `site/` read the small catalog first when a link has a camera or a place but no city. They then request that city's files while the map library is still loading. WebGL shaders compile during the same wait.

## Drawing

- New tiles share a shadow redraw for up to 100 ms of a gesture. The last one is always drawn once the camera stops.
- Street names on a wide screen are reused from an atlas of up to 6 MiB instead of being drawn again in each frame.
- The sight line that hides a name behind a building skips blocks of low roofs. It tests the same samples as before.

`node --test tests/loading/pace.test.mjs` covers the pacing limits, shadow redraws and sight lines. `tests/loading/lookahead.test.mjs` covers what a pan requests ahead of time.
