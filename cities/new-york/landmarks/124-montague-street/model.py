from art import ashlar, metal, glass, window

PLACE = dict(name="124 Montague Street", group="building",
             at=[-73.99453123, 40.69461641], angle=-20.056174,
             view=[1, 2, 4, 20.38, 53, -110],
             replace=[[0, 0, 2, 3]])

# From the back wall, counterclockwise around Henry to Montague.
ring = [(-3.5532, -13.7433), (3.6061, -13.7433), (3.5988, 3.0219),
        (3.5948, 12.2714), (2.0019, 13.9205), (-3.5654, 13.9204),
        (-3.5627, 7.9051), (-3.5546, -10.6953)]
stone = ashlar("e6dbca")
ivory = "f5ebd8"
nickel = metal("aaaba0")
ink = "222d39"
slate = "506e8e"


def shade(m, w, x, width, z, color, reach):
    a, b = x-width/2, x+width/2
    def lip(s, drop=0):
        return w.pt(s, z-.67-drop, reach)
    m.quad(w.pt(a, z), lip(a), lip(b), w.pt(b, z), color)
    m.quad(lip(a, .19), lip(b, .19), lip(b), lip(a), color)
    if m.detail:
        for s in (a, b):
            m.beam(w.pt(s, z-.81), lip(s, .12), .022, ink, 4)


def opening(m, wall, x, width, upper=False, door=False):
    z, top = (4.35, 6.65) if upper else (.04 if door else .46, 3.46)
    frame = ink if door else nickel
    # Two office bays, one display and the corner entrance stay open late.
    occupied = (wall.length < 3 and door) or (
        wall.length > 20 and ((upper and (5 < x < 7 or 19 < x < 21))
                              or (not upper and 15 < x < 18)))
    pane = (window if occupied else glass)("55747e" if upper else "405862")
    wall.panel(x, z, width, top-z, frame, .035)
    wall.panel(x, z+.07, width-.13, top-z-.14, pane, .077)
    if not door:
        wall.box(x, z-.075, width+.06, .19, .085, "ccc2b3", .055)
    n = 2 if upper or door else max(3, round(width/.96))
    if m.detail or door:
        for i in range(1, n):
            wall.panel(x+width*(i/n-.5), z+.04, .055, top-z-.08, frame, .116)
        wall.panel(x, top-.57 if upper else (2.49 if door else .82),
                   width, .06, frame, .12)
        if door:
            for dx in (-.14, .14):
                wall.box(x+dx, .88, .04, .13, .64, "d6b577", .14)


def facade(m, wall, bays, margin, end):
    L = wall.length
    step = (L-margin-end)/bays
    wall.box(L/2, 7.83, L, .22, .095, "c3b9a9")
    wall.box(L/2, 3.61, L, .145, .31, "d0c5b6")
    if m.detail:
        wall.box(L/2, 7.59, L, .13, .08, ivory)
        count = round(L/.43)
        for i in range(count):
            s, t = i*L/count, (i+1)*L/count
            for a, b, za, zb in [(s, (s+t)/2, 3.68, 3.81),
                                 ((s+t)/2, t, 3.81, 3.68)]:
                wall.panel((a+b)/2, 3.64, b-a, .24, "daceba", .092)
                m.quad(wall.pt(a, za, .126), wall.pt(b, zb, .126),
                       wall.pt(b, zb+.062, .126), wall.pt(a, za+.062, .126), ivory)
    for i in range(bays):
        x = margin+(i+.5)*step
        opening(m, wall, x, step-.39, True)
        shade(m, wall, x, step-.42, 6.65, slate, .81)
    for i in range(bays+1):
        x = margin+i*step
        if x < .25 or x > L-.25:
            continue
        wall.box(x, 4.08, .34, .19, 2.83, ivory, .035)
        if m.detail:
            for dx in (-.092, 0, .092):
                wall.panel(x+dx, 4.39, .032, 2.21, "bcae98", .166)
            for z in (4.24, 6.65):
                wall.box(x, z, .38, .25, .10, "d4c5ae", .06)
    if bays == 2:
        opening(m, wall, L/2-.02, L-1.12)
        shade(m, wall, L/2-.02, L-1.14, 3.48, ink, 1.08)
    else:
        # Wider rear display, side entrance, then successive shop windows.
        edges = [.65, margin+1.45*step, margin+2*step, margin+3*step,
                 margin+4*step, margin+5*step, margin+6*step, L-.48]
        for i, (a, b) in enumerate(zip(edges, edges[1:])):
            opening(m, wall, (a+b)/2, b-a-.32, door=i in (1, 2))
            if i != 1:
                shade(m, wall, (a+b)/2, b-a-.34, 3.48, slate if not i else ink, 1)
            if m.detail:
                wall.box(a, 3.13, .14, .22, .19, nickel, .09)
                m.column(*wall.xy(a, .22), 3.14, .112, .17, ivory, 8)


def entrance(m, w):
    x = w.length/2
    opening(m, w, x, 1.89, door=True)
    w.box(x, 2.6, 1.94, .23, .89, ink, .083)
    opening(m, w, x, 1.83, True)
    shade(m, w, x, 1.8, 6.65, slate, .72)
    w.box(x, 6.7, w.length, .68, 2.37, ivory, -.29)
    w.box(x, 9.07, w.length+.06, .78, .12, "ccc3b1", -.29)
    for i in range(5):
        s = x-.91+i*.364
        for a, b, u, v, color in [(s, s+.182, .055, .16, "ded4c1"),
                                   (s+.182, s+.364, .16, .055, ivory)]:
            m.quad(w.pt(a, 6.88, u), w.pt(b, 6.88, v),
                   w.pt(b, 8.98, v), w.pt(a, 8.98, u), color)
        m.tri(w.pt(s, 6.88, .055), w.pt(s+.182, 6.74, .055),
              w.pt(s+.364, 6.88, .055), "c6bba9")
    for s in (.107, w.length-.107):
        w.box(s, 4.15, .21, .32, 4.91, "dfb884", -.037)


def build(m):
    m.prism(ring, 0, 7.66, stone, "c9c6b9")
    henry = m.wall(ring[1], ring[3])
    front = m.wall(ring[4], ring[5])
    facade(m, henry, 7, .49, .69)
    facade(m, front, 2, .67, .32)
    entrance(m, m.wall(ring[3], ring[4]))
    for wall, s in [(henry, henry.length-.275), (front, .275)]:
        wall.box(s, 4.15, .55, .47, 4.88, "dfbc8f", -.15)
        if m.detail:
            for j in range(25):
                wall.panel(s, 4.26+.19*j, .54, .026, "af8f6c", .12)
    for wall in (henry, front, m.wall(ring[0], ring[1]),
                 m.wall(ring[5], ring[0])):
        wall.box(wall.length/2, 7.66, wall.length, .17, .17, "ded5c6", -.09)
    m.box(0, -1.45, 7.66, 6.96, .16, .21, "a39e92")
    # Low equipment curbs and a run of rectangular air duct.
    for x, y, width, depth, h in [(-1.84, -3.42, 1.96, 2.42, 1.05),
                                  (.56, -5.1, 1.55, 2, .77),
                                  (-1.53, -7.74, 1.52, 1.57, .52)]:
        m.box(x, y, 7.66, width+.18, depth+.18, .19, "696962")
        m.box(x, y, 7.85, width, depth, h, metal("a5aaa6"), top="d9d8cd")
        if m.detail:
            m.column(x, y, 7.85+h, .49, .065, "545e60", 12)
            m.column(x, y, 7.915+h, .17, .04, nickel, 8)
            for j in range(4):
                m.box(x+width/2, y, 7.96+.10*j, .045, depth*.76, .045, "626a6a")
    m.box(-1.56, -5.8, 7.66, .65, 2.43, .44, "939791")
    m.box(-.78, -5.35, 7.66, 1.24, .63, .36, "b1b6b2")
    m.box(.22, -10.99, 7.66, 3.78, 2.44, .18, "93948b")
    m.box(.22, -10.99, 7.84, 3.51, 2.16, .10, "b5b6ac")
