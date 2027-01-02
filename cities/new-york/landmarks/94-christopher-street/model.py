"""Christopher Street, second house west of the corner."""
from art import brick, glass, metal, window

PLACE = dict(name="94 Christopher Street", group="building",
             at=[-74.0045084, 40.73320057], angle=203.78473,
             replace=[[0, 0, 1.4, 1.4]], view=[-.1, -9, 7.6, 20.88, 36, 194],
             frame=340)

iron = metal("353134")
wood = "573934"
edge = "80554a"
stone = "b09885"
sash = "503b39"
wall = brick("b76953")


def openings(m, w, rear=False):
    for level, (z, height) in enumerate(((4.25, 2.46), (7.96, 1.89), (11.03, 1.66))):
        french = not rear and level == 0
        h = height if not rear else min(height, 1.82)
        bottom = z + height - h
        for bay, x in enumerate((.94, 2.81, 4.68)):
            lit = (level, bay) in (((0, 1), (2, 2)) if rear else ((1, 0), (2, 1)))
            tint = ("556976", "465964", "536573")[(level+bay*2) % 3]
            pane = window(tint) if lit else glass(tint)
            b = 1.07 if french else .96
            w.panel(x, bottom, b+.16, h, sash, .028)
            w.panel(x, bottom+.08, b, h-.16, pane, .055)
            w.box(x, bottom-.115, b+.28, .21, .115, stone, .064)
            w.box(x, bottom+h, b+.28, .135, .205, stone, .042)
            w.panel(x, bottom+h*(.79 if french else .47), b, .068, sash, .083)
            if m.detail:
                w.panel(x, bottom+.07, .041, h-.14, sash, .092)
                for q in (-1, 1):
                    w.box(x+q*(b/2+.034), bottom, .063, .084, h, wood, .061)
                w.panel(x, bottom+h+.15, b+.26, .032, "d2bdab", .125)
                if french:
                    for y in (.7, 1.34):
                        w.panel(x, bottom+y, b, .034, wood, .084)
            if french and bay < 2:
                guard(m, w, x, bottom, 1.3, .2, .7, True)


def guard(m, w, x, z, width, depth, height, ornate=False):
    for dz in (0, height):
        w.box(x, z+dz, width, .056, .052, iron, depth)
        for side in (-1, 1):
            w.box(x+side*(width/2-.025), z+dz, .05, depth-.028, .052,
                  iron, (depth-.028)/2)
    n = 10 if m.detail else 4
    for i in range(n+1):
        s = x+(i/n-.5)*(width-.05)
        w.box(s, z+.052, .037, .039, height-.052, iron, depth)
        if ornate and m.detail and i % 2:
            for sign in (-1, 1):
                mid = w.pt(s+sign*.105, z+.36, depth)
                for end in (.14, .58):
                    m.wire(mid, w.pt(s, z+end, depth), .016, iron)


def escape(m, w):
    # Only the landing ends on this property. The stair is on the 96 side.
    for z in (4.13, 7.54, 10.65):
        w.box(4.85, z-.105, 1.62, .94, .105, iron, .46)
        guard(m, w, 4.85, z, 1.62, .91, .88)
        for x in (4.12, 5.5):
            m.beam(w.pt(x, z-.62), w.pt(x, z-.09, .82), .038, iron, 4)
        if m.detail:
            for i in range(7):
                w.box(4.85, z, 1.5, .038, .018, "605457", .11+i*.105)


def shop(m, w):
    w.box(2.84, 0, 5.66, .12, 3.8, wood, .055)
    for x in (.15, 3.015, 4.26, 5.51):
        w.box(x, 0, .215, .285, 3.61, wood, .137)
        if m.detail:
            w.box(x, .1, .132, .04, 3.32, edge, .286)
            w.box(x, 3.42, .27, .36, .11, edge, .165)
    # Transom and offset narrow sidelight above the wood-panelled stall riser.
    w.panel(1.63, .62, 2.63, 2.37, glass("486473"), .149)
    w.panel(1.63, 3.09, 2.63, .31, glass("778786"), .147)
    w.box(2.47, .58, .068, .1, 2.47, wood, .176)
    for z in (.54, 3.0, 3.41):
        w.box(1.59, z, 2.75, .185, .083, edge, .165)
    for x in (3.63, 4.88):
        w.box(x, .18, .97, .05, 3.18, "382929", .134)
        w.panel(x, .61, .762, 2.16, glass("394e58"), .174)
        w.panel(x, 2.88, .76, .37, glass("657477"), .174)
        w.box(x, 0, 1.17, .62, .18, stone, .31)
        if m.detail:
            w.box(x-.32, 1.19, .045, .08, .36, metal("c59a5f"), .204)
    if m.detail:
        for i in (-1, 1):
            w.panel(4.88+i*.128, .61, .032, 2.16, wood, .206)
        for j in range(1, 6):
            w.panel(4.88, .61+.36*j, .762, .036, wood, .218)
        for x in (.72, 1.56, 2.4):
            w.panel(x, .12, .73, .32, edge, .138)
        w.box(.15, 2.07, .16, .23, .33, iron, .399)
        w.box(.15, 2.4, .21, .27, .06, iron, .399)
    w.box(2.14, 3.49, 3.82, .39, .24, wood, .196)
    w.box(2.83, 3.74, 5.64, .36, .15, edge, .165)
    w.box(2.83, 3.89, 5.64, .43, .094, wood, .2)
    canvas = "216155"
    a, b = 4.12, 5.61
    w.box((a+b)/2, 2.75, b-a, .075, .19, canvas, .94)
    for x in (a, b):
        m.tri(w.pt(x, 2.91, .15), w.pt(x, 2.91, .98), w.pt(x, 3.55, .15), canvas)
    m.quad(w.pt(a, 2.91, .98), w.pt(b, 2.91, .98),
           w.pt(b, 3.55, .15), w.pt(a, 3.55, .15), "287769")


def build(m):
    # Parallel party lines, skew street, and the notch at the back of the shop.
    a, b = (-2.882, -10.278), (2.682, -11.495)
    c, d = (2.682, 2.422), (-2.882, 2.422)
    tail = [c, (2.682, 11.455), (-2.023, 11.455),
            (-2.023, 7.062), (-2.882, 7.062), d]
    m.prism([a, b]+tail[:-1], 0, 4.5, brick("915d4e"), cap=False)
    m.cap(tail, 4.5, "827973")
    m.prism([a, b, c, d], 4.5, 13.74, wall, cap="d5cfbf")
    w = m.wall(a, b)
    shop(m, w)
    openings(m, w)
    openings(m, m.wall(c, d), True)
    escape(m, w)
    for z, h, dep, paint in ((13.12, .12, .21, wood), (13.24, .27, .28, edge),
                              (13.51, .095, .39, wood), (13.605, .135, .47, "926b59")):
        w.box(2.84, z, 5.65, dep, h, paint, dep/2-.016)
    if m.detail:
        for i in range(23):
            w.box(.2+.24*i, 13.36, .106, .106, .15, wood, .301)
    for x in (-2.793, 2.593):
        y = -10.27 if x < 0 else -11.45
        m.box(x, (y+2.41)/2, 13.74, .165, 2.41-y, .36, "b9ae9c")
    w.box(2.84, 13.74, 5.34, .15, .36, "cbbfb0", -.106)
    m.box(-.1, 2.32, 13.74, 5.21, .17, .36, "aca090")
    # Roof light, flashed flue and small vent caps.
    m.box(.85, -3.38, 13.74, 1.23, 1.56, .26, "897e73")
    m.box(.85, -3.38, 14, 1.04, 1.37, .08, glass("52636b"))
    if m.detail:
        m.box(.85, -3.38, 14.08, .06, 1.4, .05, "b2ada6")
    m.box(-2.32, .71, 13.74, .62, 1.08, .86, brick("965c48"))
    m.box(-2.32, .71, 14.6, .72, 1.18, .115, stone)
    for x, y in ((1.92, .95), (-1.95, -6.7), (.3, 6.45)):
        z = 4.5 if y > 3 else 13.74
        m.column(x, y, z, .15, .51, metal("766d65"), 8)
        m.column(x, y, z+.51, .21, .09, metal("bcb7ad"), 8)
