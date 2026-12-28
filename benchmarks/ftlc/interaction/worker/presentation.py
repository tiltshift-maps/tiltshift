"""Estimate camera changes from worker samples and Chrome presentation feedback."""
from bisect import bisect_right
from collections import Counter, defaultdict, deque
import gzip
import json
from math import ceil
import re
import statistics
import sys


def sink_id(text):
    return re.search(r'FrameSinkId\((\d+, \d+)\)', text).group(1)


def map_surface(events, worker):
    if not worker:
        # Live composites map, labels and controls into the same page surface.
        activations = Counter(sink_id(e['args']['SurfaceId']) for e in events
                              if e['name'] == 'Surface::ActivateFrame')
        return activations.most_common(1)[0][0]
    for event in events:
        if event['name'] != 'LayerTreeHostImpl:snapshot':
            continue
        tree = event['args'].get('snapshot', {}).get('active_tree', {})
        layers = [layer for layer in tree.get('layers', [])
                  if 'surface_range' in layer and 'CANVAS' in layer.get('layer_name', '')]
        maps = [layer for layer in layers if 'tiltshift-labels' not in layer['layer_name']]
        if len(maps) == 1 and len(layers) == 2:
            return sink_id(maps[0]['surface_range'])
    raise ValueError('Trace lacks an unambiguous worker canvas layer snapshot')


def presentations(events, sink, begin, end):
    pending = defaultdict(deque)
    feedback = Counter()
    slots = []
    active = frame = None
    included = False
    for event in events:
        t, name = event['ts'], event['name']
        pipeline = event['args'].get('chrome_graphics_pipeline', {})
        step = pipeline.get('step')
        if step == 'STEP_RECEIVE_COMPOSITOR_FRAME':
            source = pipeline['frame_sink_id']
            if f"{source['frame_sink_client_id']}, {source['frame_sink_id']}" == sink:
                frame = pipeline['surface_frame_trace_id']
        if step == 'STEP_SURFACE_AGGREGATION':
            included = frame in pipeline['aggregated_surface_frame_trace_ids']
        if name == 'Surface::ActivateFrame' and sink_id(event['args']['SurfaceId']) == sink:
            active = t
        if name == 'Display::FrameDisplayed':
            feedback[t] += 1
        if name != 'Graphics.Pipeline.DrawAndSwap':
            continue
        queue = pending[event['pid'], event['id2']['local']]
        if event['ph'] == 'b':
            queue.append((t, active if included else None))
        elif event['ph'] == 'e' and queue:
            draw, surface = queue.popleft()
            if surface is not None:
                slots.append((t, draw, surface))

    # Several swaps can target the same display refresh. Use the last draw.
    distinct = []
    for t, draw, surface in sorted(slots):
        if not begin <= t < end:
            continue
        if not feedback[t]:
            raise ValueError('Missing display feedback')
        feedback[t] -= 1
        if distinct and t - distinct[-1][0] < 1000:
            if draw > distinct[-1][1]:
                distinct[-1] = (distinct[-1][0], draw, surface)
        else:
            distinct.append((t, draw, surface))
    return distinct


def analyze(data, events):
    events.sort(key=lambda e: e['ts'])
    begin, end = [e['ts'] for e in events if e['name'] in ('loop-start', 'loop-end')]
    if len(data['poses']) != len(data['cpu']):
        raise ValueError('Camera and render samples are misaligned')
    sink = map_surface(events, 'nested' in data)
    frames = presentations(events, sink, begin, end)
    finishes = [t + elapsed for t, elapsed in data['cpu']]
    inputs = {round(t + elapsed, 2): t for t, elapsed in data['input']}
    # A later render can repeat the same camera pose without a new input.
    # Keep the original packet association across such repaints.
    sources = []
    for i, pose in enumerate(data['poses']):
        source = inputs.get(round(finishes[i], 2))
        if source is None and i and data['poses'][i-1] == pose:
            source = sources[-1]
        sources.append(source)
    changed, held, surfaces = [], [], []
    last_pose = last_surface = None
    for presented, _, active in frames:
        if active == last_surface:
            continue
        last_surface = active
        surfaces.append(presented)
        # Allow 0.5 ms for clock precision and the end of the render wrapper.
        index = bisect_right(finishes, data['start'] + (active - begin) / 1000 + .5) - 1
        if index < 0 or data['poses'][index] == last_pose:
            continue
        last_pose = data['poses'][index]
        changed.append(presented)
        input_time = sources[index]
        if input_time is not None:
            # gestures.mjs starts a new gesture every 14 driver ticks.
            gesture = int((input_time - data['start']) * 60 / 14000)
            held.append((gesture, presented))

    def summary(gaps):
        values = sorted(round(gap / 1000, 3) for gap in gaps)
        if not values:
            raise ValueError('No usable intervals')
        return dict(n=len(values), p50=statistics.median(values), p95=values[ceil(.95*len(values))-1],
                    worst=values[-1], overBudget=sum(v > 16.7 for v in values))

    return dict(sink=sink, surface=summary(y-x for x, y in zip(surfaces, surfaces[1:])),
                estimatedCamera=summary(y-x for x, y in zip(changed, changed[1:])),
                estimatedDrag=summary(y-x for (i, x), (j, y) in zip(held, held[1:]) if i == j))


if __name__ == '__main__':
    with open(sys.argv[1]) as log, gzip.open(sys.argv[2] if len(sys.argv) > 2 else sys.argv[1]+'.gz') as trace:
        print(json.dumps(analyze(json.load(log), json.load(trace)['traceEvents']), indent=2))
