from art import brick, glass, metal, room_window, along

PLACE = dict(name="140–152 Plymouth Street", group="building",
             at=[-73.98786138, 40.7035923], angle=0,
             replace=[[0, 0, 4, 4]], frame=360, view=[8, 0, 5, 19.63, 47, -56])

SW, SE, NE, NW = (-8.48, -20.36), (16.43, -21.45), (18.10, 16.57), (-24.77, 18.45)
N = along(NE, NW, .82)
W = along(NW, SW, .162)
red = brick("ae5843")
cream = brick("e6dac6")
iron = metal("433938")
stone = "c2ab90"
tar = "48444a"
sash = metal("29292b")


def light(w, s, z, width, height, arch=True, split=False):
    m = w.model
    pane = room_window("455963", *w.pt(s, z))
    w.panel(s, z, width, height, sash, .05)
    w.panel(s, z+.09, width-.16, height-.17, pane, .085)
    if arch:
        # Low segmental heads behind a curved ring of soldier brick.
        def point(t, rise, out):
            return w.pt(s+t*width/2, z+height+.14*(1-t*t)+rise, out)
        for i in range(4):
            a, b = i*.5-1, i*.5-.5
            m.quad(w.pt(s+a*width/2, z+height-.02, .06), w.pt(s+b*width/2, z+height-.02, .06),
                   point(b, 0, .06), point(a, 0, .06), sash)
            if m.detail:
                m.quad(point(a, 0, .08), point(b, 0, .08),
                       point(b, .22, .08), point(a, .22, .08), "844536")
    if m.detail:
        w.box(s, z-.105, width+.23, .26, .13, stone, .08)
        w.panel(s, z+height*.49, width, .08, sash, .13)
        if split:
            for dx in [-.24, 0, .24]:
                w.panel(s+dx*width, z, .06, height, sash, .13)
        else:
            w.panel(s, z, .047, height, sash, .13)
    else:
        w.panel(s, z-.1, width+.18, .12, stone, .09)


def shop(w, s, width, door=False, high=3.55):
    trim = metal("cbc5b7")
    sill = .06 if door else .32
    w.panel(s, sill, width, high-sill, iron, .07)
    w.panel(s, sill+.08, width-.17, high-sill-.15,
            room_window("526568", *w.pt(s, sill)), .1)
    w.panel(s, high-.86, width, .087, trim, .15)
    w.panel(s, sill, .085, high-sill, trim, .15)
    if w.model.detail:
        w.box(s, high, width+.35, .19, .24, iron, .055)
        for side in [-1, 1]:
            w.panel(s+side*(width/2-.05), sill, .09, high-sill, trim, .15)
            if door:
                w.panel(s+side*.53, sill, .08, high-.86-sill, trim, .15)
                w.box(s+side*.12, 1, .04, .12, .48, stone, .2)
        w.box(s, sill-.08, width, .32, .12, stone, .09)


def dock(w, s, width, color):
    w.panel(s, 0, width+.2, 3.77, iron, .05)
    w.panel(s, .12, width, 3.45, metal(color), .09)
    w.box(s, 3.58, width+.34, .54, .46, metal("655951"), .21)
    if w.model.detail:
        for i in range(1, 10):
            w.panel(s, .11+i*.35, width, .042, iron, .12)
        w.box(s, 4.04, width+.4, .62, .07, stone, .21)


def edge(m, a, b, z):
    w = m.wall(a, b)
    w.box(w.length/2, z, w.length, .24, .29, brick("814e41"), -.13)
    if m.detail:
        w.box(w.length/2, z+.29, w.length, .34, .075, stone, -.13)


def build(m):
    m.prism([SW, SE, NE, NW], -.5, 8.9, red, tar)
    # The narrow former store turns the acute corner onto Anchorage Place.
    corner = [N, NW, W, (-20.63, 11.93), (-15.76, -.38), (-11.32, -.57),
              (-11.32, .62), (-6.95, .43), (-6.7, 6.5), (-3.82, 6.37),
              (-3.51, 13.56), (-10.51, 13.81), (-10.38, 15.87), (-17.13, 16.18)]
    m.prism(corner, 8.9, 12.5, cream, tar)
    for a, b, z in [(SE, NE, 8.9), (NE, N, 8.9), (W, SW, 8.9),
                    (N, NW, 12.5), (NW, W, 12.5)]:
        edge(m, a, b, z)

    ply, pearl, loading = m.wall(NE, N), m.wall(SE, NE), m.wall(W, SW)
    for i in range(17):
        light(ply, 1.43+i*2.02, 5.03, 1.08, 2.29)
    for s, width, door in [(2.2, 3.07, False), (6, 3.05, True), (10.65, 2.95, True),
                           (16.05, 4.05, True), (21.33, 4, False), (26.43, 3.93, True)]:
        shop(ply, s, width, door)
    light(ply, 8.47, 1.24, .71, 2.15)
    light(ply, 13, 2.51, .78, 1)
    dock(ply, 31.93, 4.26, "716860")
    if m.detail:
        for s in [5.46, 17.5]:
            ply.box(s, 5.17, .92, .56, .48, metal("aaa28b"), .25)
            ply.panel(s, 5.23, .72, .31, iron, .56)

    # Painted upper brick wraps Pearl above the oxide-red loading floor.
    pearl.panel(19, 4.37, 38, 4.53, cream, .023)
    for group in range(5):
        for j in [-1, 0, 1]:
            light(pearl, 3.87+7.56*group+j*2.06, 5.08, 1.16, 2.25)
    shop(pearl, 35.88, 3.13)
    for s in [1.3, 3.4, 22.4]:
        light(pearl, s, 1.37, 1.21, 2.32)
    for s, width in [(10.68, 5.27), (27.1, 4.18), (31.18, 2.18)]:
        dock(pearl, s, width, "837d74")
    for s in [6.18, 15.33]:
        shop(pearl, s, 1.62, True, 3.13)
    loading.panel(loading.length/2, 4.14, loading.length, 4.76, cream, .025)
    for i in range(5):
        s = 3.42+i*6.97
        light(loading, s, 5.02, 3.42, 2.44, False, True)
        dock(loading, s+.3, 4.65, "948676")

    for a, b in [(N, NW), (NW, W)]:
        w = m.wall(a, b)
        w.panel(w.length/2, 4, w.length, 4.91, cream, .026)
        for i in range(3):
            s = (i+.5)*w.length/3
            for z in [4.86, 8.62]:
                light(w, s, z, 1.04, 2.07, False)
                w.box(s, z+2.08, 1.4, .29, .19, stone, .07)
                if m.detail and z > 8:
                    w.box(s, z+2.02, .27, .38, .36, "e3ccb0", .09)
        w.box(w.length/2, 3.94, w.length, .24, .18, brick("884532"))
        if a == N:
            shop(w, 2.05, 3.09, True)
            shop(w, 5.55, 2.84)
        else:
            dock(w, 4.68, 2.79, "764333")

    # Register the inset survey roofs to the current perimeter.
    for z, outline in [
        (12.2, [(10.18,12.38),(5.43,12.57),(5.25,9.38),(2.37,9.5),(2.25,6.5),
                (-1.07,6.63),(-1.25,1.38),(9.68,.88)]),
        (11.8, [(8,-.75),(1.87,-.43),(1.75,-3.25),(-1.25,-3.12),(-1.44,-7.25),
                (1.75,-7.37),(1.81,-5.5),(4.5,-5.62),(4.12,-14.18),(13.87,-14.62),
                (14.18,-7.5),(6.12,-7.12),(6.18,-5.5),(7.81,-5.56)]),
        (12.1, [(-5.82,-9),(-9.69,-8.87),(-9.88,-12.87),(-6,-13)])]:
        ring = [(x-.13, y+.93) for x,y in outline]
        m.prism(ring, 8.9, z-.17, metal("635c57"))
        m.prism(ring, z-.17, z, metal("302e32"), "514e52")
        if m.detail:
            for wall in m.walls(ring):
                if wall.length > 4:
                    for j in range(5):
                        wall.panel(1.5, 10+j*.15, 1.6, .09, iron, .055)
    m.prism([(-12.4,-6.8),(-2.5,-7.24),(-2.4,-4),(-13.75,-3.5)],
            8.9, 8.97, "bca991")
    m.box(-17.95, 14.93, 12.5, 1.35, 2.34, .39, metal("92897c"), -.044)
    m.box(-7.8, 10.8, 12.5, 3.73, 2.9, .19, glass("989891"), -.044)
    if m.detail:
        for i in range(5):
            m.box(-9.58+i*.89, 10.87-i*.039, 12.69, .065, 2.94, .055, stone, -.044)
    m.box(-.47, 15.81, 8.9, .94, 1.16, 4.68, red)
    m.box(-.47, 15.81, 13.58, 1.11, 1.28, .17, stone)
    for x, y, z in [(13.5,7,8.9), (8,-9,11.8), (5.78,-6.85,11.8), (-8,-10,12.1)]:
        m.box(x, y, z, 1.67, 1.23, .83, metal("928c81"), -.044)
        if m.detail:
            m.column(x, y, z+.83, .45, .08, iron, 10)
