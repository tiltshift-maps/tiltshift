"""175 Kent. Local x follows North Third toward Wythe."""
from art import glass, metal, room_window

PLACE = dict(name="175 Kent Apartments", group="building",
             at=[-73.96347331, 40.71805201], angle=-39.45,
             replace=[[0, 0, 3, 3]], view=[-8, -4, 11, 18.45, 55, 78],
             # Only under the full-height Kent wing. The open deck follows
             # the uncut generated faces of 73 and 74 below.
             buildingCut=[[(-35.5, 20), (-5.71, 20), (-5.71, 21.11), (-35.5, 21.24)]])

base = [(-37.65, -25.54), (24.28, -25.48), (24.25, 1.52), (25.44, 1.55),
        (48.91, 1.66), (48.92, 5.87), (49.17, 5.87), (49.197, 20.251),
        (32.439, 20.325), (21.651, 20.352), (-5.71, 20.515), (-5.71, 21.11),
        (-36.05, 21.25), (-36.05, 21.26), (-37.71, 21.26)]
court = [(-20.4, -8.26), (10.35, -8.24), (10.35, -3.42),
         (2.05, -3.4), (2.06, 2.12), (-20.41, 2.18)]
upper = [*base[:3], (24.24, 4.73), (11.72, 4.71), (11.73, -8.24),
         court[0], court[-1], (-17.93, 2.17), (-17.92, 10.6),
         (-5.72, 10.59), (-5.71, 21.11), base[-1]]
ivory, fog, zinc, sill = "f0efe9", "aaa9a8", "777376", metal("dae1e0")
pitch = 3.62


def build(m):
    m.sides(base, 0, base, 3.8, zinc)
    hole = court[::-1]
    m.sides(hole, 0, hole, 3.8, zinc)
    m.cap(base, 3.8, "797b80", [hole])
    m.prism(upper, 3.8, 4.6, zinc)
    m.prism(upper, 4.6, 19.08, fog)

    # Cut back the top storey between projecting white window stacks.
    third, kent = m.wall(*base[:2]), m.wall(base[-1], base[0])
    crown = []

    def pane(w, x, z, width, height, divisions, out, tint):
        w.panel(x, z, width, height, tint, out)
        if m.detail:
            for j in range(1, divisions):
                w.panel(x+width*(j/divisions-.5), z, .075, height, sill, out+.045)
            w.panel(x, z+height*.71, width, .075, sill, out+.085)

    def street(w, breaks, heights, counts, depth):
        for i, (a, b, n) in enumerate(zip(breaks, breaks[1:], counts)):
            wide = i % 2 == 0
            mid, length = (a+b)/2, b-a
            top = 22.7 if wide else heights[i//2]
            inset = 0 if wide else -depth
            crown.extend([w.xy(a, inset), w.xy(b, inset)])
            if wide:
                w.panel(mid, 4.6, length, 18.1, ivory, .065)
                w.box(mid, 22.44, length+.34, .66, .26, ivory, .13)
                if m.detail:
                    for side in (a+.18, b-.18):
                        w.box(side, 4.6, .18, .21, 17.84, "e4e4e0", .09)
            else:
                w.box(mid, 19.08, length, .22, top-19.08, fog, -.11)
                w.box(mid, top, length, .31, .11, sill, -.1)
                for f in range(4):
                    w.panel(mid, 4.6+pitch*f, length, .33, "d9d7d3", .055)
            for f in range(5):
                z = 4.6+pitch*f
                t = inset if f == 4 else 0
                if m.detail:
                    w.panel(mid, z+.36, length, .052, "838486", t+.11)
                for j in range(n):
                    span = length/n
                    x = a+span*(j+.5)
                    width = span-.39 if wide else (2.33 if j%2 else 1.64)
                    bottom = z+(.54 if wide else .98)
                    tint = room_window("537080" if wide else "698493", *w.pt(x, bottom, t))
                    pane(w, x, bottom, width, 2.66 if wide else 1.91,
                         max(3, round(span/.88)) if wide else 2, t+.155, tint)
                    if m.detail:
                        w.box(x, bottom-.09, width+.13, .32, .09, sill, t+.135)
                        w.panel(x, z+.39, 1.03, .36 if not wide else .12, "464e53", t+.19)
                        if not wide:
                            w.panel(x, z+.53, 1, .05, "889091", t+.235)

    street(third, [0, 7.55, 19.92, 30.06, 35.95, 46.43, 56.37, third.length],
           [19.4, 19.8, 19.6], [2, 3, 2, 2, 2, 3, 1], 4.25)
    crown.extend(upper[2:])
    street(kent, [0, 5.91, 15.85, 26.54, 36.77, kent.length],
           [19.1, 19.2], [1, 3, 2, 3, 2], 6.18)
    ring = crown[:-1]
    # Remove duplicate corners at the two street returns.
    ring = [p for i, p in enumerate(ring) if i == 0 or p != ring[i-1]]
    m.prism(ring, 19.08, 22.7, "bbb9b6", "b9b3aa")

    def shops(w, start, end, count):
        span = (end-start)/count
        for i in range(count):
            x = start+(i+.5)*span
            pane(w, x, .22, span-.25, 3.25, 3, .09, room_window("405a65", *w.pt(x, .22)))
            if m.detail:
                w.box(x-span/2, 0, .2, .25, 3.7, sill, .05)
        w.box((start+end)/2, 3.47, end-start, .33, .19, sill, .08)

    shops(third, .2, 19, 5)
    shops(third, 25, 51, 7)
    shops(kent, 1, 20, 5)
    shops(kent, 25, kent.length-.2, 6)
    # Garage mouth, service door and sheltered lobby.
    third.panel(58.73, 0, 5.65, 3.46, "292932", .08)
    third.panel(53.83, 0, 1.87, 3.21, "524f53", .08)
    for w, x in ((kent, 22.5), (third, 22)):
        pane(w, x, 0, 4.3, 3.39, 4, .11, glass("314753"))
        w.box(x, 3.4, 5.42, 1.72, .27, metal("525a61"), .78)
        for dx in (-2.22, 2.22):
            w.box(x+dx, 0, .19, .42, 3.4, sill, .17)
    if m.detail:
        for w in (kent, third):
            w.box(w.length/2, 4.46, w.length, .46, .14, ivory, .13)
            for i in range(10):
                w.panel(2+i*1.46, 3.89, 1.32, .32, "46474b", .07)
        for x in (56.3, 61.14):
            third.box(x, 0, .15, .32, 1.14, "dcab54", .31)
            third.box(x, 1.14, .15, .52, .1, zinc, .24)

    # Plainer courtyard elevations and exposed end wall.
    for i, n in [(1, 6), (3, 3), (4, 3), (5, 8), (6, 3), (8, 2), (9, 3), (10, 2)]:
        w = m.wall(upper[i], upper[i+1])
        for f in range(5):
            z = 5.57+pitch*f
            if m.detail:
                w.panel(w.length/2, z-.83, w.length, .13, "999798", .045)
            for j in range(n):
                x = (j+.5)*w.length/n
                pane(w, x, z, 1.84, 1.85, 2, .11, room_window("637e87", *w.pt(x, z)))
                if m.detail:
                    w.panel(x, z-.49, 1.1, .34, "4b5052", .1)

    # Three surveyed bulkheads, including the split-height lift enclosure.
    for x, y, dx, dy, z in [(-25.37, 13.27, 2.8, 5.64, 25.5),
                            (-23.63, -13.04, 2.8, 6.3, 25.8),
                            (-20.41, -13.04, 3.64, 6.3, 29.9),
                            (13.72, -14.72, 5.64, 2.85, 25.5)]:
        m.box(x, y, 22.7, dx, dy, z-22.86, "a09c97")
        m.box(x, y, z-.16, dx+.2, dy+.2, .16, ivory)
    m.box(-28, -1.2, 22.7, 7, 6.8, .09, "759456")
    m.prism([(-16, 13), (-9, 12), (-7, 14), (-8, 18.7), (-14, 19), (-16, 17)],
            22.7, 22.81, "809958")
    m.box(-2, -11.66, 22.7, 17, 4.76, .08, "ac9177")
    for w in m.walls(ring):
        if w.length > .5:
            w.box(w.length/2, 22.7, w.length, .18, .37, ivory, -.095)
    if m.detail:
        for i in range(7):
            m.box(-9+i*2.23, -10.7, 22.78, .82, 1.86, .3, "d7be96")
        for x, y in [(-32, 7), (-32, 11), (-28, -14), (18, -13), (-12, 12), (-5, -16)]:
            m.box(x, y, 22.7, 2.4, .94, .47, "946f58")
            m.box(x, y, 23.17, 2.22, .79, .55, "607952")
        for x in (-33, -31, 17, 19, 21):
            m.column(x, -18, 22.7, .48, .83, zinc, 8, cap=sill)
        for x in range(15, 47, 3):
            for y in (6, 17):
                m.box(x, y, 3.8, .09, 4.6, .04, "c9c8bb")
        for x in (12, 24, 36, 46):
            m.box(x, 9, 3.8, 1.6, 1.1, .57, "b2b0aa")
