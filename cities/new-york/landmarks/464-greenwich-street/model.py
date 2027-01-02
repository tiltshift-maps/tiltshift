"""The four-bay former coffee works, looking west from Greenwich."""
from art import brick, metal, room_window, leaf, glass

PLACE = dict(name="464 Greenwich Street", at=[-74.0096731, 40.723925],
             angle=82.283, group="building", replace=[[0, 0, 2, 2]],
             frame=320, view=[0, -5.7, 7.5, 20.12, 34, -75])

W, D = 7.518, 16.61448
F = -D/2
CLAY = brick("b55e40")
IRON = metal("31393b")
EDGE = metal("505656")
STONE = "ae8062"
BAYS = (-2.52, -.84, .84, 2.52)


def build(m):
    def front(x, z, w, h, paint, inner, outer):
        assert w > 0 and h > 0 and outer > inner
        m.box(x, F-(inner+outer)/2, z, w, outer-inner, h, paint)

    # Recess the full cast iron front and the sash pockets independently.
    m.box(0, .22, 0, W, D-.44, 4.2, IRON, top=False)
    m.box(0, .09, 4.2, W, D-.18, 15.78, brick("994f39"), top="948979")
    front(0, 4.2, W, .24, CLAY, -.18, 0)
    for row, z in enumerate((4.44, 8.31, 12.1, 15.8)):
        h = (2.65, 2.42, 2.34, 2.28)[row]
        above = (8.31, 12.1, 15.8, 19.98)[row]
        front(0, z+h, W, above-z-h, CLAY, -.18, 0)
        front(0, z-.14, W-.02, .14, STONE, 0, .125)
        for j, x in enumerate((-3.432, -1.68, 0, 1.68, 3.432)):
            width = .654 if j in (0, 4) else .51
            front(x, z, width, h, CLAY, -.18, 0)
            if m.detail:
                front(x, z+h-.09, width-.02, .085, "9e523a", 0, .045)
        for j, x in enumerate(BAYS):
            pane = room_window(("41505a", "52616a", "394850")[(j+row)%3], x, F, z)
            front(x, z, 1.17, h, IRON, -.18, -.125)
            front(x, z+.07, 1.04, h-.14, pane, -.125, -.10)
            front(x, z+h*.47, 1.1, .075, IRON, -.10, -.045)
            # Splayed brick lintel with three rock-faced stones.
            a = z+h
            def wedge(s, lo, hi, color, out):
                def points(y):
                    return [(s-lo, y, a), (s+lo, y, a),
                            (s+hi, y, a+.44), (s-hi, y, a+.44)]
                p, q = points(F-out), points(F)
                m.quad(*p, color)
                if m.detail:
                    for k in range(4):
                        m.quad(p[k-1], q[k-1], q[k], p[k], color)
            wedge(x, .14, .195, "c39673", .13)
            if m.detail:
                for sign in (-1, 1):
                    wedge(x+sign*.586, .24, .153, STONE, .09)
                    front(x+sign*.54, z+.04, .045, h-.08, EDGE, -.12, -.065)
                front(x, a+.115, .145, .2, "af805d", .13, .16)
                front(x, a-.085, 1.16, .085, "22262a", -.125, -.035)

    # Recessed frieze fields between projecting console brackets.
    for z, h, projection, tint in (
        (18.98, .12, .11, "904a34"), (19.1, .54, .065, "aa5235"),
        (19.64, .13, .23, "924c35"), (19.77, .14, .34, "ce8155"),
        (19.91, .11, .42, EDGE)):
        front(0, z, W-.03, h, tint, 0, projection)
    for x in (-3.42, -1.71, 0, 1.71, 3.42):
        front(x, 19.04, .22, .60, "bc6946", .06, .245)
        if m.detail:
            front(x, 19.46, .35, .18, "d88b60", .07, .33)
            front(x, 19.15, .29, .09, "954534", .07, .28)
    if m.detail:
        for i in range(38):
            front((i-18.5)*.195, 19.62, .09, .1, "d69065", .19, .28)
        for x in BAYS:
            front(x, 19.23, 1.2, .29, "8d472e", .065, .08)

    # Paired leaves, overhead lights and ribbed end piers.
    front(0, 3.53, W, .47, metal("39433f"), -.44, .22)
    front(0, 4, W, .20, IRON, -.44, .36)
    front(0, 4.2, W-.04, .07, EDGE, 0, .43)
    for x in (-3.3895, -1.61, 0, 1.61, 3.3895):
        end = abs(x) > 3
        w = .739 if end else .17
        front(x, .25, w, 3.28, IRON, -.44, .12)
        if m.detail:
            for z, h in ((.27, .21), (1.27, .065), (1.44, .08), (2.83, .08), (3.41, .12)):
                front(x, z, w+.035, h, EDGE, .12, .18)
            if end:
                for i in range(-3, 4):
                    front(x+i*.085, 1.52, .037, 1.31, EDGE, .12, .156)
    for j, x in enumerate((-2.3575, -.805, .805, 2.3575)):
        w = 1.325 if j in (0, 3) else 1.44
        tint = room_window("536064", x, F, 1.35)
        for sign in (-1, 1):
            s = x+sign*w/4
            front(s, .94, w/2-.11, 1.46, tint, -.44, -.395)
            front(s, 2.59, w/2-.11, .84, tint, -.44, -.395)
            if m.detail:
                front(s, 1.66, w/2-.08, .036, EDGE, -.395, -.365)
                front(s, .43, w/2-.14, .38, "24292c", -.44, -.406)
                if j == 1:
                    front(x+sign*.115, 1.06, .12, .035, "b09464", -.4, -.32)
        if m.detail:
            m.column(x, F-.06, 2.59, .021, .94, IRON, 6)
            m.column(x, F-.06, 2.55, .17, .11, EDGE, 10, upper=.041)
    front(0, 0, W, .28, "47474a", -.44, 1.06)
    front(-.805, 0, 1.64, .14, EDGE, 1.06, 1.38)
    for x in (-2.45, 2.45):
        m.box(x, F-.61, .28, .82, .78, .58, IRON)
        m.ellipsoid(x, F-.61, .88, .45, .4, .22, leaf("657942"), 8, 4)
        if m.detail:
            m.column(x, F-.61, .86, .04, 1.14, "705542", 6)
            for dx in (-.22, 0, .22):
                m.ellipsoid(x+dx, F-.61, 2.03-abs(dx), .32, .32, .46, leaf("87945c"), 7, 4)

    rear = m.wall((W/2, -F), (-W/2, -F))
    for z in (1, 4.92, 8.75, 12.54, 16.24):
        for s in (1.62, 3.76, 5.9):
            rear.box(s, z, 1.29, .06, 1.98, IRON, .03)
            rear.panel(s, z+.08, 1.13, 1.82, room_window("435058", *rear.pt(s,z)), .085)
            if m.detail:
                rear.panel(s, z+.96, 1.14, .075, EDGE, .11)
                rear.box(s, z-.12, 1.49, .19, .12, STONE, .085)

    # Bright terrace facing Greenwich and service court behind.
    m.box(0, -2.71, 19.98, 6.94, 9.92, .10, "e2d6bf")
    for side in (-1, 1):
        m.box(side*3.656, 0, 19.98, .2, D, .62, CLAY, top="ceb095")
        m.box(0, side*8.18, 19.98, 7.21, .24, .63, CLAY, top="ceb095")
    m.box(-1.78, 4.23, 19.98, 3.13, 3.61, 2.42, brick("956144"))
    m.box(-1.78, 4.23, 22.4, 3.28, 3.76, .14, EDGE, top="b5aca0")
    m.box(-1.42, 2.40, 19.98, 1.07, .05, 2.14, IRON)
    m.box(-1.42, 2.36, 20.88, .81, .03, 1.05, glass("526873"))
    for i in range(3):
        y = 3.56+i*1.57
        m.box(2.6, y, 19.98, 1.41, 1.37, .86, "aca69a")
        m.column(2.6, y, 20.84, .47, .07, IRON, 10)
        if m.detail:
            for j in range(-3, 4):
                m.box(2.6, y+j*.11, 20.91, .62, .035, .032, EDGE)
    if m.detail:
        for j in range(1, 11):
            m.box(0, -7.67+j*.90, 20.08, 6.93, .025, .015, "bcb19f")
        for j in range(-3, 4):
            m.box(j*.89, -2.71, 20.08, .023, 9.91, .021, "c6bda9")
