"""Schaefer Landing's east rental wing and its two steps down to Kent."""
from art import glass, metal, room_window

# West end meets 446 on the NYC footprint line. Clip only the small
# overrun of the old generated wall up to its north end.
SW, NW = (-32.43, -15.84), (-30.83, 1.84)
PLACE = dict(name="Schaefer Landing East Tower", group="building",
             at=[-73.96882155, 40.70889361], angle=0,
             view=[0, 0, 21, 18.95, 59, -117], detail=105,
             replace=[[0, 0, 3, 3]],
             buildingCut=[[SW, (-32.20, -15.86), (-30.73, .93), (-30.91, .946)]])

stone = "dabfad"
cream = "ecddca"
pewter = metal("889b9e")
jade = metal("63888c")
frame = metal("344e56")
roof = "bab7ae"


def build(m):
    elbow = (-2.2, -.76)
    south, step, back = (15.90, -20.23), (14.83, 10.26), (-2.62, 9.54)
    tip, end, notch = (-3.41, 28.95), (14.13, 29.57), (14.36, 23.18)
    toe, edge = (20.50, -20.65), (18.94, 23.35)
    high = [SW, south, step, back, elbow, NW]
    mid = [back, step, notch, end, tip]
    base = [south, toe, edge, notch, step]
    for ring, h, paint in [(high, 41.8, stone), (mid, 16.2, pewter), (base, 7.3, cream)]:
        m.prism(ring, 0, h, paint, cap=roof)

    # Panelized apartment elevations. Pair two storeys between piers
    # in the centre stacks and wrap the outside corners in sea glass.
    def elevation(a, b, bays, corners, start=0, stop=15, low=False):
        w = m.wall(a, b)
        L = w.length
        pitch = L/bays
        def level(i):
            return (0, 3.95)[i] if i < 2 else 7.3+(i-2)*2.64
        if not low:
            w.panel(L/2, level(11), L, 41.8-level(11), pewter, .04)
            w.panel(L/2, level(11), L, 2.64, jade, .08)
            w.box(L/2, 41.76, L, .24, .61, jade, -.09, cream)
            if m.detail:
                w.box(L/2, level(11)-.12, L, .24, .14, cream)
        else:
            w.box(L/2, 16.96, L, .32, .33, pewter)
        for j in range(bays):
            x = pitch*(j+.5)
            corner = j in corners
            paired = j in (bays//2-1, bays//2)
            width = pitch*(.94 if corner else .72)
            if corner:
                w.panel(x, level(start), pitch, level(stop)-level(start), jade, .11)
            if low:
                w.box(j*pitch+.14, 16.2, .28, .32, .76, pewter)
            if m.detail and (low or paired):
                w.box(j*pitch+.07, level(start), .14, .16,
                      level(stop)-level(start), pewter if low else cream, .05)
            for i in range(start, stop):
                z = level(i)
                tall = i < 2
                sill = z+(.36 if tall else .48)
                h = (level(i+1)-z-.72) if tall else 1.77
                if paired and i in (3, 5, 7, 9, 13) and not low:
                    w.panel(x, sill-1.02, width, 1.05, jade, .13)
                pane = room_window("729ca9" if corner or i == 11 else "496b7b",
                                   *w.pt(x, sill))
                w.panel(x, sill, width, h, pane, .19)
                if m.detail:
                    w.panel(x, sill-.075, width+.16, h+.15, frame, .15)
                    w.panel(x, sill, .085, h, frame, .23)
                    w.panel(x, sill+.32*h, width, .075, frame, .24)
                    if not corner:
                        w.panel(x, sill-.12, width+.20, .09, cream, .21)
                if m.detail and not corner and (low or i in (2, 4, 6, 8, 10, 12)):
                    w.panel(x, z+.08, pitch-.06, .06, "a79586", .055)

    elevation(SW, south, 16, (15,))
    elevation(south, step, 10, (0, 9), 2)
    elevation(step, back, 6, (0, 5), 5)
    elevation(back, elbow, 3, (0,))
    elevation(elbow, NW, 10, ())
    elevation(step, notch, 4, (), 2, 5, True)
    elevation(notch, end, 2, (1,), 0, 5, True)
    elevation(end, tip, 6, (0, 5), 0, 5, True)
    elevation(tip, back, 6, (0,), 0, 5, True)

    # Projecting two-level street gallery with a deep fascia, pale
    # pylons and a dark transom over the double doors at the north.
    for a, b, n in [(toe, edge, 8), (edge, notch, 1), (south, toe, 1)]:
        w = m.wall(a, b)
        span = w.length/n
        w.box(w.length/2, 7.24, w.length, .38, .34, cream)
        for j in range(n):
            x = span*(j+.5)
            w.box(j*span+.27, 0, .54, .44, 6.06, cream, .12)
            w.panel(x, .12, span-.46, 5.91, frame, .05)
            w.panel(x, 2.94, span-.5, 1.23, jade, .11)
            for k in range(4):
                u = x+(k-1.5)*(span-.54)/4
                door = n == 8 and j == 7 and k in (1, 2)
                w.panel(u, .12 if door else .47, (span-.54)/4-.1,
                        2.72 if door else 2.37, glass("345360" if door else "71939b"), .15)
                w.panel(u, 4.22, (span-.54)/4-.1, 1.69, glass("527584"), .15)
            if n == 8 and j == 7:
                w.box(x, 2.96, 3.6, 1.42, .17, frame, .64)
                if m.detail:
                    for dx in (-.2, .2):
                        w.box(x+dx, .94, .06, .09, .76, cream, .22)

    # Two surveyed lift / stair volumes, with a vent bank to the east.
    m.prism([(.14,-12.35), (6.33,-12.10), (6.02,-5.35), (-.11,-5.60),
             (-.11,-6.35)], 41.8, 48.4, pewter, cap="dbd8ce")
    m.prism([(6.02,-5.35), (5.89,-2.41), (-1.86,-2.79), (-1.73,-6.41),
             (-.11,-6.35), (-.11,-5.6)], 41.8, 45.3, jade, cap=roof)
    m.box(8.9, -1.5, 41.8, 4, 3, 1.44, pewter, .04, cream)
    m.box(10.5, -4.4, 41.8, 1, 3, .93, cream)
    m.box(8.7, -6, 41.8, 4.6, 1, .93, cream)
    if m.detail:
        for x in (8, 9.8):
            m.column(x, -1.5, 43.24, .66, .11, frame, 10)
        for x, y in [(-29,-10), (-25,-5), (-22,-14), (-18,-7), (-13,-6),
                     (-10,-12), (-6,-5), (-4,-14), (2,6), (11,5), (12,-16)]:
            m.column(x, y, 41.8, .31, .95, pewter, 6)
            m.column(x, y, 42.75, .43, .14, cream, 6)
