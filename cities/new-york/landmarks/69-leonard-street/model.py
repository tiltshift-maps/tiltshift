"""Two linked loft ranges around a separate, taller corner property."""
from art import brick, glass, metal, room_window

PLACE = dict(name="69 Leonard Street / 251 Church Street",
             at=[-74.00538506, 40.71772794], angle=-30.84, group="building",
             replace=[[0, 0, 1.1, 1.1]], anchor=[3.9, -10, 18],
             view=[-11.28, 5.52, 9.8, 21.12, 32, 114], frame=382)

# Walk from Leonard to the light well and around Church. Only the west
# party wall of the Leonard range is inset to fit the standing corner.
PLAN = [(.46, -13.614), (7.428, -13.618), (7.433, 7.032),
        (-.37, 7.036), (-.369, 9.553), (-11.808, 9.557),
        (-11.81, 1.496), (-.144, 1.489), (-.143, 2.705),
        (1.7, 2.704), (1.699, -2.627), (.46, -2.626)]
IRON = metal("303439")
RIM = metal("535353")
STONE = "aa8470"
ZINC = metal("949997")
TIERS = [(4.94, 2.39), (8.45, 2.13), (11.64, 1.94), (14.53, 1.55)]


def escape(m, wall):
    """Outer rail, side returns, knee braces and open flights."""
    c = wall.length / 2
    left, right = c - 2.04, c + 2.04

    def rod(x, d, z, xx, dd, zz, r=.023):
        m.wire(wall.pt(x, z, d), wall.pt(xx, zz, dd), r, IRON)

    for k, (sill, _) in enumerate(TIERS):
        z = sill - .16
        wall.box(c, z-.11, 4.2, 1.14, .11, IRON, .56)
        wall.box(c, z+.91, 4.16, .065, .065, IRON, 1.08)
        n = 24 if m.detail else 8
        for i in range(n+1):
            x = left + 4.08*i/n
            rod(x, 1.08, z, x, 1.08, z+.94, .02 if i % 4 else .036)
        for x in (left, right):
            rod(x, 0, z+.94, x, 1.08, z+.94, .033)
            rod(x, .54, z, x, .54, z+.94)
            rod(x, 0, z-.72, x, .98, z-.08, .044)
        if k:
            low = TIERS[k-1][0] - .16
            for d in (.3, .89):
                m.beam(wall.pt(c-1, low, d), wall.pt(c+1, z, d), .057, IRON, 4)
            for i in range(1, 13 if m.detail else 7):
                f = i/(13 if m.detail else 7)
                x, h = c-1+2*f, low+(z-low)*f
                rod(x, .3, h, x, .89, h, .036)
        if m.detail:
            rod(left, 1.08, z+.2, right, 1.08, z+.2)
    for x in (left, left+.46):
        rod(x, 1.16, 3.14, x, 1.16, 8.6, .031)
        rod(x, 1.16, 8.6, x, 1.08, 8.6)
    for i in range(18):
        z = 3.22 + .3*i
        rod(left, 1.16, z, left+.46, 1.16, z)


def loft(m, w, church):
    c = w.length/2
    bays = [(-2.91, 1.12), (0, 3.03), (2.91, 1.12)] if church else [
        (-2.53, 1.02), (-.86, 1.05), (.86, 1.05), (2.53, 1.02)]
    lintel = "d2c8b7" if church else STONE
    for row, (z, h) in enumerate(TIERS):
        for j, (offset, width) in enumerate(bays):
            x = c+offset
            pane = room_window(("506474", "364957", "586a71")[(row+j)%3],
                               *w.pt(x, z if church else z+h*0.5))
            w.panel(x, z, width+.15, h, IRON, .026)
            w.panel(x, z+.06, width-.04, h-.12, pane, .053)
            w.box(x, z-.12, width+.29, .23, .12, lintel, .078)
            w.box(x, z+h, width+.25, .18, .2, lintel, .067)
            w.panel(x, z+h*.48, width, .066, IRON, .079)
            if width > 2:
                for shift in (-.51, .51):
                    w.box(x+shift, z, .082, .11, h, IRON, .061)
            if m.detail:
                w.box(x, z+h+.2, width+.37, .24, .061, lintel, .094)
                for side in (-1, 1):
                    w.box(x+side*(width/2+.058), z, .063, .115, h, RIM, .055)
                if width < 2:
                    w.panel(x, z+.06, .034, h-.12, RIM, .092)
    # Stepped frieze and sheet metal crown with exposed modillions.
    for z, h, depth, tint in [(16.48,.09,.16,RIM), (16.57,.6,.12,IRON),
                              (17.17,.17,.4,RIM), (17.34,.16,.53,IRON)]:
        w.box(c, z, w.length-.1, depth+.04, h, tint, depth/2-.02)
    if m.detail:
        for i in range(16):
            w.box(.28+(w.length-.56)*i/15, 16.89, .14, .26, .28, RIM, .22)
        w.box(c, 16.71, w.length-.14, .09, .06, RIM, .14)
    escape(m, w)


def store(m, w, church):
    c = w.length/2
    frame = "245598" if church else IRON
    w.box(c, 0, w.length-.12, .12, 4.06, "e2ded1" if church else IRON, .04)
    w.box(c, 4.06, w.length-.08, .31, .18, RIM, .12)
    w.box(c, 4.24, w.length-.06, .38, .09, "dad3c2", .15)
    if church:
        spans = [(.85,2.07), (2.07,3.64), (3.64,4.9), (4.9,6.1), (6.1,7.3)]
    else:
        spans = [(.22,1.28), (1.44,3.16), (3.36,5.04), (5.2,6.78)]
    for i, (a, b) in enumerate(spans):
        x, width = (a+b)/2, b-a
        door = i == 1 or (not church and i == 0)
        sill = .24 if door else .64
        w.box(x, .04, width, .104, 3.16, frame, .143)
        w.panel(x, sill, width-.16, 3.08-sill, glass("435563"), .224)
        if door:
            w.panel(x, 2.44, width-.13, .095, frame, .249)
            w.box(x, -.06, width+.06, .53, .23, "93877b", .25)
        if not church and i:
            w.panel(x, sill+.02, width-.18, 1.76-sill, glass("9da9a6"), .253)
        if i == 1:
            w.box(x, .18, .092, .116, 2.31, frame, .234)
            for shift in (-.115, .115):
                w.box(x+shift, .94, .036, .086, 1.13, ZINC, .275)
        if m.detail and not door:
            w.box(x, .53, width-.02, .134, .09, frame, .203)
            if church:
                for j in range(9):
                    w.panel(a+.11+j*(width-.22)/8, .08, .028, .4, IRON, .22)
        if m.detail and not church:
            for p in (a, b):
                w.box(p, .17, .09, .2, 3.15, IRON, .18)
                w.box(p, 3.32, .14, .235, .12, RIM, .19)
    if not church:
        w.box(c, 3.5, w.length-.23, .13, .49, "d6ccba", .155)


def roof(m):
    for i, p in enumerate(PLAN):
        edge = m.wall(p, PLAN[(i+1)%len(PLAN)])
        edge.box(edge.length/2, 17.08, edge.length, .16, .42, "b6a69a", -.08)
    # Dark service head and three low glazed hatches.
    m.box(5.68, -11.68, 17.08, 2.43, 2.79, 2.23, brick("80594b"))
    m.box(5.68, -11.68, 19.31, 2.61, 2.96, .14, RIM)
    for x, y in [(2.1,-9.5), (3.65,2.26), (-6.3,6.3)]:
        m.box(x, y, 17.08, 1.44, 1.88, .35, "c2bdb2")
        m.box(x, y, 17.43, 1.31, 1.76, .11, glass("697c83"))
        if m.detail:
            for t in (-.32, 0, .32):
                m.box(x+t, y, 17.54, .045, 1.76, .04, ZINC)
    for x, y in [(5.84,1.7), (5.84,3.24), (3.45,-5.2), (-2.1,6.95), (-3.32,6.95)]:
        m.box(x, y, 17.08, 1, 1.18, .69, ZINC)
        m.column(x, y, 17.77, .36, .09, IRON, 10)
        if m.detail:
            m.column(x, y, 17.86, .125, .04, ZINC, 8)
    m.box(-7.53, 3.43, 17.08, 5.76, .51, .42, "cecac2")
    for y in (-7.4,-3.9,-.72):
        m.column(4.83, y, 17.08, .2, .84, RIM, 8)
        m.column(4.83, y, 17.92, .29, .13, ZINC, 8)


def build(m):
    m.prism(PLAN, -.48, 17.08, brick("9a5946"), cap="d7d3c8")
    for i in (0, 5):
        w = m.wall(PLAN[i], PLAN[i+1])
        if i == 5:
            w.panel(w.length/2, 4.33, w.length, 12.15, brick("e1dbcd"), .01)
        store(m, w, i == 5)
        loft(m, w, i == 5)
    for i in (2, 6, 9):
        w = m.wall(PLAN[i], PLAN[i+1])
        for z, h in TIERS:
            for j in range(2 if i == 9 else 3):
                x = (j+.5)*2.23
                w.panel(x, z, 1.12, h, IRON)
                w.panel(x, z+.08, .97, h-.16, room_window("455762", *w.pt(x,z)), .06)
                if m.detail:
                    w.box(x, z-.11, 1.26, .15, .11, STONE, .05)
                    w.panel(x, z+h/2, 1, .06, IRON, .09)
    roof(m)
