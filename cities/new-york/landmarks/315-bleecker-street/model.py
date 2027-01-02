from art import brick, glass, metal, window, room_window

PLACE = dict(name="315 Bleecker Street · 50 Grove Street",
             at=[-74.00372832, 40.73290932], angle=0, group="building",
             replace=[[0, 0, 2, 2]], frame=405, view=[-1.2, -.6, 5.1, 20.27, 43, 106])

# From the Grove corner, south along Bleecker. End walls intersect tile 463.
plan = [(-11.0998, -2.0919), (-9.2062, -6.7360),
        (11.7769, 3.0064), (10.2706, 6.6234)]
iron = metal("242e31")
paint = "263c40"
edge = "426063"
stone = "c89f88"
zinc = metal("989896")


def sash(w, x, z, h, detail, ac=False):
    w.box(x, z, 1.08, .09, h, iron)
    w.panel(x, z+.075, .94, h-.15, room_window("526571", *w.pt(x, z+h*.5)), .055)
    w.box(x, z-.115, 1.23, .24, .115, stone, .05)
    w.box(x, z+h, 1.28, .15, .215, stone, .018)
    w.panel(x, z+.06, .05, h-.12, iron, .075)
    w.panel(x, z+h*.62, .98, .06, iron, .078)
    if detail:
        for dx in (-.24, .24):
            w.panel(x+dx, z+.07, .029, h-.14, iron, .073)
        for f in (.22, .42, .8):
            w.panel(x, z+h*f, .96, .03, iron, .074)
        w.box(x, z+h-.04, 1.1, .115, .04, "443336", .02)
    if ac:
        base = z+h-.49
        w.box(x, base, .72, .5, .46, "d3d1bc", .28)
        w.panel(x, base+.05, .6, .35, zinc, .54)
        if detail:
            for i in range(6):
                w.panel(x, base+.08+i*.05, .55, .021, iron, .55)


def cafe(w, length, door, detail):
    mid = length/2
    w.box(mid, .02, length, .17, 3.54, paint, .055)
    for z, h in ((.06, .09), (.69, .06), (3, .09), (3.53, .09)):
        start = 1.34 if door and z < 1 else 0
        w.box((length+start)/2, z, length-start, .12, h, edge, .152)
    if door:
        w.panel(.82, .17, .83, 2.07, glass("425459"), .16)
        w.panel(.82, 2.32, .83, .62, glass("809095"), .16)
        w.box(1.18, .97, .047, .08, .54, zinc, .19)
    left, right = (1.72 if door else .36), length-.36
    assert right-left > .6
    w.panel((right+left)/2, .78, right-left, 2.18,
            window("856e57") if door else glass("6d7673"), .16)
    for x in ([.16, 1.48, length-.16] if door else [.16, length-.16]):
        w.box(x, .15, .26, .08, 2.84, "30474a", .15)
        if detail:
            w.panel(x, .86, .19, 2.02, paint, .2)
    if detail:
        count = 3 if door else 1
        span = (right-left)/count
        for i in range(count):
            x = left+span*(i+.5)
            w.panel(x, .19, span-.05, .45, edge, .156)
            w.panel(x, .22, span-.11, .39, paint, .17)
        w.panel(mid, 3.13, length-.28, .32, "203438", .155)
    sign = length-.25 if door else .28
    w.box(sign, 3.27, .06, .89, .065, iron, .57)
    w.box(sign, 2.75, .055, .47, .52, paint, .76)


def provisions(m, w):
    # Canted shopfront beneath the projecting valance.
    w.box(1.54, 0, 1.12, .16, 3.23, iron, .04)
    w.panel(1.54, .16, .91, 2.25, glass("584d45"), .14)
    w.panel(1.54, 2.54, .76, .53, zinc, .14)
    outline = [w.xy(x, d) for x, d in
               [(2.1, .04), (2.79, .36), (4.3, .36), (4.99, .04)]]
    m.prism(outline+[w.xy(4.99, -.05), w.xy(2.1, -.05)], 0, 3.21, iron)
    for i, (a, b) in enumerate(zip(outline, outline[1:])):
        face = m.wall(a, b)
        width = face.length
        assert width > .16
        pane = window("936f4d") if i == 1 else glass("61524b")
        face.panel(width/2, .53, width-.09, 1.79, pane, .02)
        face.panel(width/2, 2.39, width-.09, .67, pane, .02)
        face.panel(width/2, 1.42, width, .05, iron, .035)
        if m.detail:
            face.panel(width/2, 2.7, width, .035, iron, .04)
            n = 4 if i == 1 else 2
            for j in range(1, n):
                face.panel(width*j/n, 2.37, .035, .72, iron, .04)
    if m.detail:
        for i in range(1, 5):
            w.panel(1.04+i*.2, .16, .027, 2.26, iron, .16)
        for i in range(9):
            w.panel(1.54, .35+i*.24, .95, .024, iron, .165)
    w.box(3, 3.23, 4.62, 1.05, .09, iron, .51)
    w.box(3, 2.94, 4.62, .08, .31, "292831", 1.01)
    if m.detail:
        for j in range(14):
            x = .69+j*.33
            for a, b, za, zb in [(x, x+.165, 2.95, 2.89), (x+.165, x+.33, 2.89, 2.95)]:
                m.quad(w.pt(a, za, 1.055), w.pt(b, zb, 1.055),
                       w.pt(b, zb+.024, 1.055), w.pt(a, za+.024, 1.055), "e4d4ae")


def build(m):
    b, south, rear, g = m.walls(plan)
    m.prism(plan, 0, 10.27, brick("92493f"), cap="b6b3a9")
    for w in (b, south, rear, g):
        w.box(w.length/2, 10.27, w.length, .16, .32, "ded5bf", -.08)
    for w, xs in [(b, (1.44, 3.76)), (g, (1.54, 3.87, 6.27, 9.14, 11.48,
                                         14.43, 16.73, 19.38, 21.85))]:
        for z, height in [(9.92, .18), (10.28, .17)]:
            w.box(w.length/2 + (.125 if w is g else -.125), z, w.length+.25, .32, height, "523333", .095)
        if m.detail:
            w.box(w.length/2, 10.17, w.length, .21, .055, "b36c55", .065)
        for i, x in enumerate(xs):
            sash(w, x, 4.42, 2.04, m.detail, w is g and i in (2, 8))
            sash(w, x, 7.69, 1.7, m.detail, i == 1)
    cafe(b, 5, True, m.detail)
    cafe(m.wall(g.xy(g.length-2.12), g.b), 2.12, False, m.detail)
    provisions(m, g)
    for x in (6.27, 11.48, 14.43):
        sash(g, x, 1.34, 1.55, m.detail)
    g.box(9.14, 0, 1.49, .15, 3.14, iron)
    g.panel(9.14, .16, 1.19, 2.29, "563932", .09)
    g.panel(9.14, 2.56, 1.19, .44, glass("53666b"), .09)
    g.box(9.14, 3.14, 1.72, .34, .18, stone)
    if m.detail:
        for x in (8.86, 9.42):
            g.panel(x, .37, .47, .51, "342928", .11)
            g.panel(x, 1, .47, 1.33, glass("334451"), .11)
        g.box(9.56, .91, .06, .13, .34, "cca469", .13)
    # Light roof with low boxed rear curb, hatch and vent pipes.
    g.box(3.25, 10.27, 5.13, 2.26, .32, "938c81", -1.93)
    g.box(3.25, 10.59, 5.28, 2.4, .11, "ccc6b9", -1.93)
    g.box(10.2, 10.27, 1.65, 1.12, .11, zinc, -2.45)
    g.box(10.2, 10.38, 1.47, .94, .08, "dedbd1", -2.45)
    for x, d in ((6.34, 1), (7.69, 2.91), (17.03, .61), (18.3, 3.42)):
        m.column(*g.xy(x, -d), 10.27, .133, .48, iron, 8)
        if m.detail:
            m.column(*g.xy(x, -d), 10.75, .17, .065, zinc, 8)
        else:
            m.column(*g.xy(x, -d), 10.75, .17, .065, zinc, 5)
