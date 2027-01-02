from art import brick, glass, metal, window

PLACE = dict(name="489 Fulton Street", group="building",
             at=[-73.98567672, 40.69102824], angle=0,
             replace=[[.03, -.02, 1, 1]], frame=320, view=[-.54, -10.7, 5.7, 21.14, 34, 18])

# Fulton corners, registered roof break, then contact with command 65.
A, B = (-3.742, -10.067), (2.469, -13.429)
C, D = (3.320, 4.2), (-3.038, 4.505)
E, F = (3.636, 10.737), (-2.723, 11.042)


def build(m):
    stucco, side = "c7c3bc", brick("987768")
    zinc, dark = metal("aba69c"), metal("353238")
    membrane = "514e50"
    w = m.wall(A, B)
    mid = w.length/2

    # Two roof plates with open sky above the service wing.
    m.prism([A, B, C, D], 0, 10.67, side, cap=membrane)
    m.prism([D, C, E, F], 0, 6.62, side, cap="575456")
    for a, b, z, h in [(B, C, 10.67, 1.13), (C, D, 10.67, 1.13),
                        (D, A, 10.67, 1.13), (C, E, 6.62, .28),
                        (F, D, 6.62, .28)]:
        edge = m.wall(a, b)
        length = edge.length - (.11 if a == D else 0)
        edge.box(length/2, z, length, .19, h-.09, side, -.095)
        edge.box(length/2, z+h-.09, length, .23, .09, zinc, -.115)

    # Smooth rendered face, with a shallow stepped coping and three vent bays.
    w.box(mid, 0, w.length-.04, .10, 10.64, stucco, .025)
    w.box(mid, 10.64, w.length-.15, .25, 1.04, stucco, -.045)
    w.box(mid, 11.68, w.length-.12, .31, .12, zinc, -.05)
    for s in (mid-2.22, mid, mid+2.22):
        w.box(s, 6.37, 1.16, .08, 2.05, "99918a", .10)
        w.panel(s, 6.44, 1.02, 1.91, "37383b", .155)
        w.box(s, 6.30, 1.26, .21, .09, zinc, .14)
        if m.detail:
            for i in range(17):
                w.box(s, 6.50+i*.108, 1.03, .068, .034, metal("777475"), .17)
    if m.detail:
        for z in (6.02, 9.45, 10.59):
            w.panel(mid, z, w.length-.1, .036, "aba59d", .084)
        for s in (.24, w.length-.24):
            w.panel(s, 4.22, .035, 6.34, "aea89f", .087)

    # Shop glazing. Keep the right display occupied at both distances.
    w.box(mid, .02, 6.59, .14, 3.12, dark, .12)
    silver = metal("b7b1ab")
    for left, right, paint in [(.38, 2.74, glass("766d7c")),
                               (2.82, 4.11, glass("48404c")),
                               (4.19, 6.68, window("a08583"))]:
        span = right-left
        s = (left+right)/2
        w.panel(s, .12, span, 2.89, paint, .215)
        if m.detail:
            w.box(s, 2.45, span, .063, .043, silver, .213)
            if span > 2:
                w.box(s, .08, span, .11, .27, "55465e", .235)
                w.panel(s, .37, span-.25, .22, "b09198", .241)
                w.box(s, .62, span-.18, .098, .05, silver, .22)
            else:
                w.box(right-.13, .89, .046, .14, .79, silver, .25)
    for s in (.33, 2.78, 4.15, 6.73):
        w.box(s, .03, .075, .13, 3.05, silver, .193)
    w.box(mid, 3.11, 6.81, .43, .29, dark, .225)

    # Sloping purple fabric, short valance, end cheeks and projecting blade.
    purple = "563887"
    w.box(mid, 3.35, 6.88, 1.08, .25, "443071", .595)
    l, r = mid-3.44, mid+3.44
    p, q = w.pt(l, 3.6, 1.135), w.pt(r, 3.6, 1.135)
    u, v = w.pt(l, 4.22, .06), w.pt(r, 4.22, .06)
    m.quad(p, q, v, u, purple)
    m.tri(p, u, w.pt(l, 3.6, .06), purple)
    m.tri(q, w.pt(r, 3.6, .06), v, purple)
    w.box(.46, 4.29, .13, 1.01, .46, "514079", .67)
    w.box(.46, 4.4, .09, .22, .17, dark, .15)
    if m.detail:
        w.box(mid, 3.35, 6.91, .055, .044, "8470aa", 1.134)
        for s in (1.34, 3.52, 5.69):
            w.box(s, 3.324, .33, .2, .035, "f4dcc1", .81)

    # Long dark raised roof cover, flashing, vent pipe and low rear plant.
    def roofbox(x, y, z, width, depth, height, color):
        m.box(x, y, z, width, depth, height, color, -.0482)

    roofbox(-.43, -2.65, 10.67, 3.66, 5.04, .52, "706768")
    roofbox(-.43, -2.65, 11.19, 3.78, 5.16, .13, "39383d")
    roofbox(1.32, -2.74, 11.32, .14, 5.12, .08, zinc)
    m.column(-1.91, -7.72, 10.67, .24, .76, dark, 10)
    m.column(-1.91, -7.72, 11.43, .32, .12, zinc, 10)
    roofbox(.49, 8.45, 6.62, 2.47, 1.46, .23, dark)
    roofbox(.49, 8.45, 6.85, 2.31, 1.29, .83, metal("98918a"))
    for x in (-.02, 1):
        y = 8.45-(x-.49)*.048
        m.column(x, y, 7.68, .43, .08, dark, 12)
        if m.detail:
            m.column(x, y, 7.76, .12, .055, zinc, 8)
            for i in range(-2, 3):
                roofbox(x+.12*i, y, 7.76, .026, .65, .03, zinc)
    if m.detail:
        for i in range(4):
            roofbox(-.43+(i-1.5)*.86, -2.65, 11.32, .043, 5.03, .04, "555057")
        for i in range(3):
            roofbox(-.68+i*.53, -8.42, 10.67, .31, .38, .15, "77716a")
