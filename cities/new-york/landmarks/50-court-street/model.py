"""Terminal Building, southwest corner of Joralemon and Court."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="Terminal Building (50 Court Street)", group="building",
             at=[-73.99149178, 40.69241811], angle=0,
             replace=[[0, 0, 2, 2]], view=[4, 0, 24, 18.52, 58, -122])

# Counterclockwise, starting at the joint with 52 Court.
PLAN = [(19.967, -10.293), (26.464, 7.672), (-12.351, 15.200),
        (-16.956, .579), (-15.019, -.122), (-16.500, -4.217),
        (-18.805, -3.382), (-24.577, -19.345), (-23.385, -19.777),
        (-23.801, -20.927), (-18.705, -22.772), (-14.393, -10.848),
        (-7.155, -13.469), (-2.999, -1.977)]
LIME = ashlar("e2d4b9")
CLAY = "f2e5d0"
BLUE = "485779"
SHADE = "524946"
SASH = metal("433f3e")
ROWS = [6.87] + [11.1 + 3.7*i for i in range(7)] + [37.04, 40.82, 44.83]


def shops(w, court, close):
    length = w.length
    w.panel(length/2, 0, length, 6.04, ashlar("494849"), .025)
    cuts = [0, 3.9, 9.7, 13.5, length] if court else [length*i/8 for i in range(9)]
    for i, (a, b) in enumerate(zip(cuts, cuts[1:])):
        entry = court and not i
        x, span = (a+b)/2, b-a-.77
        z = .05 if entry else .34
        w.panel(x, z, span, 4.14-z, SASH, .06)
        w.panel(x, z+.05, span-.2, 3.98-z, glass("51656a"), .1)
        w.panel(x, 3.02, span, .12, SASH, .14)
        if close:
            for side in (-1, 1):
                w.panel(x+side*span*.21, z, .09, 4-z, SASH, .15)
        if entry:
            w.box(x, 3.34, span+.34, 1.72, .29, metal("989691"), .8)
            w.panel(x, 3.4, span+.21, .15, BLUE, 1.69)
            for side in (-1, 1):
                w.box(x+side*(span/2+.19), 1.8, .15, .21, .71, CLAY, .1)


def street(m, w, court):
    n = 7 if court else 15
    length = w.length
    step = (length-.8)/n
    shops(w, court, m.detail)
    for z, top, paint in [(6.04, 10.35, LIME), (10.35, 40, brick("c7b69c")),
                          (40, 49.7, ashlar("e9dfcf"))]:
        w.panel(length/2, z, length, top-z, paint, .023)
    for z, h, depth in [(6, .38, .53), (10.05, .32, .42), (36.04, .19, .24),
                        (39.64, .38, .49), (48.72, .19, .25), (49.33, .37, .44)]:
        w.box(length/2, z, length-.08, depth+.04, h, LIME, depth/2-.02)
        if m.detail:
            w.panel(length/2, z-.12, length-.1, .105, SHADE, .09)
    for j in range(n+1):
        x = .4+j*step
        w.panel(x, 10.38, .53 if j in (0, n) else .34, 25.63,
                LIME if j in (0, n) else brick("cbbba2"), .051)
        w.box(x, 40.04, .39, .23, 8.66, CLAY, .09)
        for z in (39, 46.65, 48.98):
            w.panel(x, z, .32, .51 if z < 48 else .28, BLUE, .24)
        if m.detail:
            w.box(x, 46.22, .68, .34, .32, LIME, .15)
            w.panel(x, 47.29, .18, 1.34, BLUE, .25)
            w.panel(x, 38.9, .56, .72, CLAY, .15)
    for i in range(n):
        x = .4+(i+.5)*step
        for k, z in enumerate(ROWS):
            arch = k == 10
            width = 1.51 if arch else 1.32
            h = 2.98 if arch else 2.34
            pane = room_window("485967", *w.pt(x, z))
            if arch:
                w.arch(x, z-.14, 2.14, h+.48, LIME, .063, 8)
                w.arch(x, z-.07, 1.78, h+.2, SASH, .105, 8)
                w.arch(x, z, width, h, pane, .14, 8)
                w.panel(x, z+2.16, width, .09, SASH, .18)
                w.panel(x, 43.81, .48, .51, BLUE, .12)
                if m.detail:
                    w.box(x, 47.95, .27, .27, .56, CLAY, .12)
                    for side in (-1, 1):
                        w.panel(x+side*.51, 43.89, .31, .34, LIME, .13)
            else:
                if m.detail:
                    w.panel(x, z-.08, width+.19, h+.22, SHADE, .083)
                    w.box(x, z-.15, width+.33, .26, .14, LIME, .11)
                w.panel(x, z, width, h, pane, .123)
            if m.detail:
                w.panel(x, z+1.18, width, .085, SASH, .177)
        if m.detail:
            for d in (-.84, -.28, .28, .84):
                w.box(x+d, 5.74, .2, .39, .26, LIME, .17)
                w.panel(x+d, 9.76, .21, .22, CLAY, .12)


def plant(m):
    # Surveyed high roof, seated just inside the party line.
    house = [(.56, -3.12), (11.13, -6.94), (13.39, -1.02), (2.09, 1.3)]
    m.prism(house, 49.7, 53.3, brick("805d51"), "555659")
    vent = m.wall(house[0], house[1])
    for x in (2, 5.5, 9):
        vent.panel(x, 50.3, 2.4, 2.1, "303738", .05)
        if m.detail:
            for i in range(5):
                vent.panel(x, 50.45+i*.4, 2.38, .09, "81898a", .09)
    # Full circular seat under the stave tank.
    x, y = -3.85, 1.24
    sides = 16 if m.detail else 10
    m.column(x, y, 49.7, 1.91, 1.72, "595353", sides)
    m.column(x, y, 51.42, 1.79, 3.58, "ad8261", sides, cap=False)
    m.column(x, y, 55, 1.79, .89, "886850", sides, upper=.15)
    if m.detail:
        for z in (51.56, 52.53, 53.5, 54.73):
            m.column(x, y, z, 1.83, .1, "473f39", sides)
    m.column(-7, 2, 49.7, .57, 4.55, brick("91685a"), 8)
    m.column(-7, 2, 54.25, .67, .31, SHADE, 8)
    for a, b in [(-10, -6), (4, 5), (16, -4), (-18, -15), (-11, 7)]:
        m.box(a, b, 49.7, 3.6, 1.94, 1.24, metal("999b97"), -.19)
        if m.detail:
            for d in (-.8, .8):
                m.column(a+d, b-.19*d, 50.94, .61, .12, "4f5659", 8)


def build(m):
    m.prism(PLAN, 0, 49.7, brick("aa785f"), "c4bcb0")
    walls = list(m.walls(PLAN))
    street(m, walls[0], True)
    street(m, walls[1], False)
    # Light courts, rear wing and wall exposed above the four-storey shop.
    for index, count, first in [(5, 1, 1), (6, 3, 1), (9, 2, 1), (10, 4, 1),
                                 (11, 2, 1), (12, 4, 1), (13, 8, 3)]:
        w = walls[index]
        for i in range(count):
            s = (i+.5)*w.length/count
            if index == 6:
                s = (1.4, 12.8, 15.35)[i]
            for z in ROWS[first:]:
                w.panel(s, z, 1.07, 2.04, room_window("404d54", *w.pt(s, z)), .065)
                if m.detail:
                    w.panel(s, z+.97, 1.08, .09, SASH, .114)
                    w.panel(s, z+2.05, 1.27, .19, "844e41", .085)
    for w in walls:
        if w.length > 1:
            w.box(w.length/2, 49.7, w.length-.24, .22, .42, "91867b", -.14)
    plant(m)
