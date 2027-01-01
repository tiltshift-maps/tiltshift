"""100 Eleventh Avenue. Local x runs up West 19th toward the High Line."""
from art import brick, metal, room_window, clear_glass, glass

PLACE = dict(name="100 Eleventh Avenue", at=[-74.00759114, 40.74619102],
             angle=-29, group="building", replace=[[0, 0, 4, 4]],
             view=[0, 0, 39, 18.51, 61, 68])

# Footprint in the street frame, starting at the north end of the avenue.
front = [(-23.937, 10.811), (-17.146, -5.981), (-16.25, -8.236),
         (-14.486, -9.892), (-11.89, -11.18), (-8.939, -11.891),
         (19.33, -11.917)]
base = front + [(19.264, 10.864)]
middle = front + [(19.30, -.9), (1.7, -.9), (-8.8, 3.6), (-8.8, 10.83)]
crown = front[:-1] + [(18.3, -11.916), (18.3, -7), (15.8, -7),
                      (15.8, -.95), (1.7, -.95), (-15.7, 6.7), (-15.7, 10.82)]
frame = metal("b5bec0")
dark = metal("4d565d")
masonry = brick("433f41")
deck = "dfdbce"
tones = ("738693", "a2afb5", "85939b", "586975", "b8c2c4", "8fa2a8")


def mosaic(m, w, count, widths, start, end):
    # Mix tall lites, low transoms and offset vertical splits. Each grouping
    # shares its occupancy even when its reflected sky tones differ.
    for f in range(start, end):
        z = 4.6 + (f-1)*3.6 if f else .12
        h = 3.6 if f else 4.48
        pattern = widths[f % len(widths)]
        x = 0
        for j in range(count):
            d = w.length * pattern[j] / sum(pattern)
            k = (j*37 + f*19 + j*f*13 + f*f*3) % 101
            paint = room_window(tones[k % 6], *w.pt(x+d/2, z))
            gap = .15

            def pane(a, b, y, t, offset):
                tint = paint if paint.kind == 67 and offset == 0 else glass(tones[(k+offset) % 6])
                w.panel(x+(a+b)*d/2, z+y*h+gap/2, (b-a)*d-gap, (t-y)*h-gap, tint, .115)

            # Preserve the mosaic at a distance. Simplify only the secondary
            # split on dark flat-wall bays, keeping every corner pane and light.
            split = m.detail or paint.kind == 67 or count == 1
            a = (.32, .6, .47)[k % 3]
            t = (.29, .55, .48, .36)[k % 4]
            if k % 5 < 2:
                pane(0, 1, 0, t, 0)
                if split:
                    pane(0, a, t, 1, 1)
                    pane(a, 1, t, 1, 3)
                else:
                    pane(0, 1, t, 1, 3 if a < .5 else 1)
            else:
                pane(0, a, 0, 1, 0)
                if split:
                    pane(a, 1, 0, t, 2)
                    pane(a, 1, t, 1, 4)
                else:
                    pane(a, 1, 0, 1, 4 if t < .5 else 2)
            x += d


def build(m):
    levels = [(base, 0, 55, 0, 15), (middle, 55, 65.8, 15, 18),
              (crown, 65.8, 76.7, 18, 21)]
    for ring, lo, hi, first, last in levels:
        m.prism(ring, lo, hi, masonry, deck)
        for i, w in enumerate(m.walls(ring)):
            if i < 6:
                w.panel(w.length/2, lo, w.length, hi-lo, frame, .04)
                if i == 0:
                    pattern = [(3, 4, 3, 5, 3), (4, 3, 5, 2, 4), (2, 4, 4, 5, 3)]
                elif i == 5:
                    pattern = [(3, 2, 4, 3, 3, 4, 2, 3, 4),
                               (4, 3, 2, 4, 2, 4, 3, 4, 2),
                               (2, 4, 3, 4, 4, 2, 4, 2, 3)]
                else:
                    pattern = [(1,)]
                mosaic(m, w, len(pattern[0]), pattern, first, last)
                if m.detail:
                    w.box(w.length/2, hi-.14, w.length, .19, .14, frame)
                continue

            bays = max(1, round(w.length/2.65))
            for f in range(max(first, 1), last):
                for j in range(bays):
                    k = (31*j+13*f+7*i+j*f*3) % 47
                    if k % 6 == 0:
                        continue
                    x = (j+.5)*w.length/bays
                    z = 4.6+(f-1)*3.6
                    if first == 18 and i == 6:
                        if j == 0:
                            w.panel(2.18, z+.15, 4.12, 3.3, glass("24333e"), .05)
                            w.box(2.18, z, 4.2, .84, .19, frame, .32)
                            w.panel(2.18, z+.19, 4.1, .92, clear_glass("79959b"), .72)
                        continue
                    a = min(w.length/bays-.32, (.6, 1.2, 1.7, .87)[k % 4])
                    h = (.85, 2.45, 1.5, .62, 1.95)[k % 5]
                    sill = z+(3.6-h)*(.3 if k%2 else .68)
                    if m.detail:
                        w.panel(x, sill-.10, a+.2, h+.2, "27272b", .035)
                    w.panel(x, sill, a, h, room_window(tones[k % 4], *w.pt(x, sill)), .085)

    # Open-ended suspended garden screen, independent of the curved wall.
    for p, q, n in [((-24, 8), (-17.5, -16), 5), ((-17.5, -16), (19.2, -16), 8)]:
        w = m.wall(p, q)
        d = w.length/n
        for j in range(n+1):
            w.box(j*d, 0, .17, .24, 24, frame)
            if n == 8 and j >= 2:
                w.box(j*d, 23.62, .17, 4.1, .26, frame, -2.05)
            elif n == 5 and 0 < j < 5:
                length = (0, 3.2, 3.8, 4.4, 5.6)[j]
                w.box(j*d, 23.62, .17, length, .26, frame, -length/2)
        for f in range(7):
            z = 4.6+3.2*f
            w.box(w.length/2, z-.14, w.length, .24, .14, frame)
            for j in range(n):
                x = (j+.5)*d
                if f or j != 5:
                    w.panel(x, z-3.2 if f else .1, d-.19, 3 if f else 4.25,
                            clear_glass("9cb5b9"), .015)
                if m.detail and f:
                    w.panel(x+(.58 if (j+f)%2 else -.63), z-3.2, .09, 3.1, frame, .07)
                    w.panel(x, z-(1 if j%2 else 2), d, .09, frame, .07)
        if n == 8:
            x = d*5.5
            w.box(x, 3.7, d+.5, 2, .25, dark, .48)
            for s in (-1, 1):
                w.box(x+s*1.95, 0, .32, .6, 3.7, frame)
                w.panel(x+s*.86, .1, 1.65, 3.54, glass("324857"), -.24)
            for j, z in ((2, 7.8), (4, 14.2), (6, 11)):
                w.box(d*j, z, 4, 3.75, .48, dark, -2.35)
                w.box(d*j, z+.48, 3.5, 1.2, .67, "576e4b", -1.4)

    # Oblique stair enclosure and tall perimeter screen around the fan court.
    core = [(-8.8, -4.6), (-2.1, -7.5), (1, -.6), (-5.8, 2.3)]
    m.prism(core, 76.7, 81.8, dark, "aba9a1")
    m.box(10.35, -3.95, 76.7, 10.7, 5.95, .5, dark)
    for w in m.walls([(5,-6.94), (15.7,-6.94), (15.7,-1), (5,-1)]):
        w.box(w.length/2, 77.2, w.length, .3, 3, masonry, -.15, frame)
    for x in (9.6, 12.9):
        m.column(x, -4, 77.2, 1.42, 2.73, frame, 12)
        m.column(x, -4, 79.93, 1.19, .08, dark, 12)
        if m.detail:
            m.column(x, -4, 80.01, .3, .12, frame, 8)
    m.box(-17.6, 5, 76.7, 1.95, 7, 1.42, frame, .36)
    if m.detail:
        for w in list(m.walls(crown))[:6]:
            w.box(w.length/2, 76.7, w.length, .16, .59, dark, -.24)
