"""Adams Street hotel addition. Local north follows the street."""
from art import glass, metal, room_window

PLACE = dict(name="New York Marriott at the Brooklyn Bridge – South Tower",
             at=[-73.98840647, 40.69320675], angle=-2.39843, group="building",
             view=[-2, 0, 43, 18.31, 51, 74], detail=72, replace=[[0, 0, 6, 6]])

W, E, N = -15.572, 15.495, 13.066
stone, trim, shade = "d7bc99", "eed6b2", "aa9078"
frame, bronze = metal("394450"), metal("786050")
roof = "98928a"


def south(x):
    return -12.872 - (x + 15.571) * .388 / 31.066


def build(m):
    # Each successive slab has a smaller east return. The skew party line
    # continues up the back of the central service riser.
    def slab(e, z, h):
        m.prism([(-15.571, -12.872), (e, south(e)), (e, N), (W, N)],
                z, h, stone, roof)

    slab(E, -.5, 30.9)
    slab(13.7, 30.9, 62.7)
    slab(12.85, 62.7, 72.2)
    m.prism([(W, -8.8), (-10.9, -8.8), (-10.9, south(-10.9)),
             (8.36, south(8.36)), (8.36, -9.05), (12.85, -9.05),
             (12.85, 9.55), (8.78, 9.55), (8.78, N), (-11.65, N),
             (-11.65, 9.35), (W, 9.35)], 72.2, 82.1, stone, roof)
    court = 85.2
    m.prism([(-9, -8.65), (-6.2, -8.65), (-6.2, south(-6.2)),
             (3.4, south(3.4)), (3.4, -9.1), (6.2, -9.1), (6.2, -4.1),
             (7.45, -4.1), (7.45, 4), (6.45, 4), (6.45, 9.22),
             (-8.95, 9.22), (-8.95, 4.65), (-10.25, 4.65),
             (-10.25, -4.7), (-9, -4.7)], 82.1, court, trim, roof)

    # Open plant court with dark lining, two condensers and a conical tank lid.
    for x, y, w, d in [(-1.4, 4.9, 11.9, .79), (-1.4, -4.57, 11.9, .79),
                       (-6.95, .16, .8, 8.68), (4.15, .16, .8, 8.68)]:
        m.box(x, y, court, w, d, 5.9, stone, top=trim, bottom=False)
    m.box(-3.8, .35, court, 4.55, 6.4, 4.15, metal("757472"), top="bbb8ad", bottom=False)
    for y in (-1.15, 1.85):
        m.column(-3.8, y, court+4.15, 1.37, .23, frame, 12)
        if m.detail:
            for j in range(4):
                m.box(-3.8, y, court+4.15+.23, 2.46, .21, .06, "9c9b90", j*.7854, bottom=False)
    m.column(1.05, .1, court, 2.13, 4.3, "856958", 16, cap=False)
    m.column(1.05, .1, court+4.3, 2.24, 1.36, "c39471", 16, .12)
    for y in (-4.35, 0, 4.35):
        m.box(-10.35, y, 82.1, 1.05, .75, 6.2 if y == 0 else 5.15, trim)
    for x in (-13.6, 10.75):
        for y in (-10.9, 11.23):
            m.box(x, y, 72.2, 2.4, 2.15, .64, "b3aba1", top="797873")

    west = m.wall((W, N), (W, -12.872))
    north = m.wall((12.85, N), (W, N))
    back = m.wall((-10.9, south(-10.9)), (8.36, south(8.36)))

    def window(wall, u, z, width, h, out=.075, spine=False):
        pane = room_window("395162" if spine else "526472", *wall.pt(u, z))
        if m.detail:
            wall.panel(u, z-.11, width+.23, h+.23, frame, out)
        wall.panel(u, z, width, h, pane, out+.055)
        if m.detail:
            wall.panel(u, z, .085, h, bronze, out+.11)
            if width > 3:
                for sign in (-1, 1):
                    wall.panel(u+sign*width/4, z, .085, h, frame, out+.11)
            wall.panel(u, z-.13, width+.3, .095, trim, out+.15)

    # Double height retail glazing and the lower projecting four-bay pavilion.
    for i, u in enumerate((2.32, 6.61, 10.86, 15.08, 19.34, 23.62)):
        west.panel(u, .26, 3.46, 9.28, glass("324552"))
        if m.detail:
            for z in (3.7, 4.85, 7.41):
                west.panel(u, z, 3.49, .16, bronze, .12)
            for dx in (-.86, 0, .86):
                west.panel(u+dx, .25, .11, 9.3, bronze, .15)
            west.panel(u, 3.93, 3.46, .76, frame, .16)
            if i in (1, 2, 3):
                west.panel(u, .25, 3.46, .27, "527457", .22)
                for dx in (-1.64, -.55, .55, 1.64):
                    west.panel(u+dx, .25, .15, 3.49, "527457", .23)
        window(west, u, 10.55, 3.14, 1.85)
    west.box(11, 3.73, 21.45, 1.85, .24, metal("9a5c43"), .91)
    west.box(12.98, 12.95, 17.24, .38, 15.76, stone, .18)
    for z, length, out in [(12.76, 25.92, .35), (28.55, 17.65, .83),
                            (62.32, 26, .57), (71.89, 18.32, .42), (81.87, 18.23, .32)]:
        west.box(12.98, z, length, out, .3, trim, out/2)
        if m.detail:
            west.box(12.98, z-.21, length-.12, out*.85, .19, bronze, out*.425)
    for u in (10.86, 15.08):
        for z, h, depth in [(13, 15.42, .42), (28.9, 39.88, .04), (72.45, 8.65, .04)]:
            west.panel(u, z, 3.06, h, frame, depth)
            if m.detail:
                for dx in (-1.42, -.7, 0, .7, 1.42):
                    west.panel(u+dx, z, .085, h, metal("859092"), depth+.31)

    tiers = [(13, 28.9, 5), (28.9, 62.7, 11), (62.7, 72.2, 3), (72.2, 82.1, 3)]
    rows = [(10, 3, -1)]
    for tier, (bottom, top, count) in enumerate(tiers):
        rows.extend((bottom+i*(top-bottom)/count, (top-bottom)/count, tier)
                    for i in range(count))
    for base, pitch, tier in rows:
        sill = base+.61
        if tier >= 0:
            for u in (10.86, 15.08):
                window(west, u, sill, 2.72, 1.84, .51 if tier == 0 else .12, True)
            for sign in (-1, 1):
                if tier == 1:
                    for offset in (5.42, 7.42, 9.64, 11.63):
                        window(west, 12.98+sign*offset, sill, 1.18, 1.61)
                else:
                    window(west, 12.98+sign*6.37, sill, 3.02, 1.72, .48 if tier == 0 else .08)
                    if tier < 3:
                        for offset in (9.64, 11.63):
                            window(west, 12.98+sign*offset, sill, 1.21, 1.62)
            if m.detail:
                west.panel(12.98, base+.08, 18 if tier == 3 else 25.9, .05, shade, .06)
        # Passage and service elevations. Keep south party masonry blind.
        for x in (-13.56, -10.22, -6.75, -3.2, .62, 4.36, 7.72, 11.1):
            if tier == 3 and abs(x)>11 or (tier == -1 and -4<x<0):
                continue
            window(north, 12.85-x, sill, 1.75, 1.66)
        east_x = E if base < 30.9 else (13.7 if tier == 1 else 12.85)
        east = m.wall((east_x, 0), (east_x, N))
        for y in (-11, -7.52, -4.02, 4.02, 7.52, 11):
            if tier < 3 or abs(y)<9:
                window(east, y, sill, 1.86, min(1.68, 30.7-sill) if east_x == E else 1.68)
        if base > 42:
            for x in (-9.51, -7.55, 5, 7):
                window(back, x+10.9, sill, 1.22, 1.63)
    for wall, length in [(north, 28.35), (m.wall((E, -13), (E, 13)), 26)]:
        for j in range(6):
            u = (j+.5)*length/6
            wall.panel(u, .48, 3.56, 7.87, glass("3f5158"))
            if m.detail:
                wall.panel(u, 4.28, 3.58, .27, bronze, .12)
                wall.panel(u, .48, .15, 7.87, bronze, .12)
        wall.box(length/2, 8.49, length, .3, .45, trim, .15)
    if m.detail:
        for z in (30.48, 62.28, 71.8, 81.74):
            width = 20.4 if z>72 else 28.4
            north.box(14.3, z, width, .36, .31, trim, .18)
        for z in (84, 84.45, 84.9):
            m.box(-1.4, 9.27, z, 13.8, .14, .19, bronze)

    # Glazed link spanning the pedestrian passage to the plaza's south wall.
    # Plaza glazing projects from the solid wall at y=25.21–25.23.
    end = 25.23
    mid, span = (N+end)/2, end-N
    m.box(-2, mid, 7.99, 3.3, span, 4.33, glass("334855"), top=False, bottom=False)
    for z in (7.7, 12.32):
        m.box(-2, mid, z, 3.59, span, .29, frame)
    for x in (-3.7, -.3):
        m.box(x, mid, 10, .12, span, .17, frame)
        # Shallow arch across the lower glazing, seen from Adams.
        for j in range(10):
            a, b = j/10, (j+1)/10
            def spring(t):
                return x, N+t*span, 8.3+6.4*t*(1-t)
            m.quad(spring(a), spring(b), (x, N+b*span, 10), (x, N+a*span, 10), frame)
        if m.detail:
            for j in range(1, 10):
                m.box(x, N+j*span/10, 7.99, .11, .1, 4.33, bronze)
