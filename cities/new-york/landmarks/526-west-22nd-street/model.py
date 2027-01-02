"""The narrow gabled gallery on the south side of West 22nd."""
from math import sin, cos, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="Matthew Marks Gallery — 526 West 22nd Street",
             at=[-74.00601798, 40.74735624], angle=-29, group="building",
             replace=[[0, 0, 1.5, 1.5]], frame=350, view=[0, 13.2, 4.1, 21.5, 34, -161])

F = 15.031
BREAK = -7.67
WALL = brick("46494b")
STONE = "626361"
IRON = metal("30383d")
ALLOY = metal("d6d4c9")


def build(m):
    # Follow the slight taper of the two quantized party walls.
    a, b = -3.893, 3.884
    c, d = -3.901, 3.898
    m.prism([(c, BREAK), (d, BREAK), (b, F), (a, F)], 0, 7.15, WALL, False)
    m.prism([(-3.898, -F), (3.898, -F), (d, BREAK), (c, BREAK)],
            0, 4, brick("666361"), "aaa59a")
    m.tri((b, F, 7.15), (a, F, 7.15), (0, F, 8.3), WALL)
    m.tri((c, BREAK, 7.15), (d, BREAK, 7.15), (0, BREAK, 8.3), WALL)
    for x, u, v in ((-1, a, c), (1, b, d)):
        roof = [(0, BREAK, 8.3), (v, BREAK, 7.15), (u, F, 7.15), (0, F, 8.3)]
        m.quad(*(roof if x > 0 else roof[::-1]), "aaa9a2")
        m.box(x*3.78, 3.68, 7.04, .16, 22.68, .28, "686965")
        m.box(x*3.76, -11.34, 4, .17, 7.34, .24, "716e69")
        if m.detail:
            for i in range(1, 6):
                t = .62*i
                m.box(x*t, 3.66, 8.26-.295*t, .045, 22.62, .075, "858580")

    # Three roof lights down the spine and a service cluster to the west.
    for y in (10.7, 4.25, -2.3):
        m.box(0, y, 7.77, 3.04, 1.95, .59, "686963")
        m.box(0, y, 8.36, 2.84, 1.76, .09, glass("607985"))
        if m.detail:
            for j in range(-3, 4):
                m.box(j*.46, y, 8.43, .055, 1.78, .06, "afb3af")
        m.box(0, y, 8.44, 2.86, .05, .07, IRON)
    m.box(-2.61, .7, 7.21, 1.13, 1.65, .74, "888983")
    m.box(-2.61, .7, 7.95, 1.18, 1.69, .12, "c2bfb5")
    if m.detail:
        for y in (.35, 1.05):
            m.column(-2.61, y, 8.07, .29, .06, IRON, 10)
    m.box(-2.8, -9.2, 4, 1.45, 2.2, .77, "83817a")
    m.box(-2.8, -9.2, 4.77, 1.53, 2.26, .1, "bbb8ab")

    # Relief on the gable. Profiles are CCW in x,z, facing north.
    def relief(points, depth, paint, start=-.02):
        assert depth > start
        front = [(x, F+depth, z) for x, z in points]
        for i in range(1, len(front)-1):
            m.tri(front[0], front[i+1], front[i], paint)
        for i, p in enumerate(front):
            q = front[i-1]
            m.quad(q, p, (p[0], F+start, p[2]), (q[0], F+start, q[2]), paint)

    def strip(x, z, w, h, out, paint, back=-.015):
        assert min(w, h, out-back) > 0
        m.box(x, F+(out+back)/2, z, w, out-back, h, paint)

    def arc(x, z, radius, width, depth, paint, rise=1, keyed=False):
        n = (24 if radius > 1 else 16) if m.detail else 10
        assert radius > 0 and width > 0
        def pt(i, r):
            return (x+r*cos(pi*i/n), z+rise*r*sin(pi*i/n))
        for i in range(n):
            points = [pt(i, radius), pt(i, radius+width),
                      pt(i+1, radius+width), pt(i+1, radius)]
            relief(points, depth, "555654" if keyed and m.detail and i%3 == 1 else paint)
        if keyed:
            h = z+radius*rise
            w = width*.4
            relief([(x-w, h-.035), (x+w, h-.035), (x+1.5*w, h+width+.03),
                    (x-1.5*w, h+width+.03)], depth+.065, STONE, depth-.05)

    def opening(x, sill, spring, r, upper, arched):
        tint = room_window("425661" if upper else "344955", x, 15.05, sill)
        frame = ALLOY if upper else metal("bcbcb5")
        h = spring-sill
        assert min(h, r) > .12
        strip(x, sill, 2*r, h, .046, tint)
        if arched:
            n = 24 if m.detail else 10
            for i in range(n):
                def edge(j):
                    return (x+r*cos(pi*j/n), F+.046, spring+r*sin(pi*j/n))
                m.tri((x, F+.046, spring), edge(i+1), edge(i), tint)
            arc(x, spring, r, .065, .081, frame)
            arc(x, spring, r+.065, .23 if x == 0 else .17, .157, brick("515252"), keyed=True)
        else:
            strip(x, spring, 2*r+.14, .07, .081, frame)
        for s in (-1, 1):
            strip(x+s*(r+.033), sill, .066, h, .081, frame)
            strip(x+s*(r+.12), sill, .108, h, .13, WALL)
        strip(x, sill-.065, 2*r+.13, .065, .09, frame)
        if upper:
            strip(x, sill, .051, h+(r if arched else 0), .105, ALLOY, .03)
        elif x:
            strip(x, spring-.1, 2*r, .1, .096, frame)
            if m.detail:
                strip(x-(.38 if x > 0 else -.38), 1.03, .19, .042, .166, IRON, .035)

    opening(0, .1, 2.29, 1.29, False, True)
    opening(0, 4.15, 5.61, .65, True, True)
    arc(0, 5.66, 1.81, .305, .236, brick("505251"), .86, True)
    for side in (-1, 1):
        x = side*2.7
        opening(x, .1, 2.29, .48, False, True)
        opening(x, 4.15, 5.65, .5, True, False)
        strip(side*2.84, 5.71, 1.8, .2, .245, STONE)
        strip(side*3.67, 3.53 if side < 0 else 5.56, .38,
              3.83 if side < 0 else 1.8, .202, WALL)
        strip(side*3.67, 7.36, .41, .08, .24, STONE)
        if m.detail:
            for t in (1.97, 3.46):
                strip(side*t, 5.57, .23, .14, .22, STONE)
                strip(side*t, 5.52, .18, .05, .19, IRON)
        for offset, thickness, out, color in ((-.5, .115, .12, WALL),
                                               (-.16, .1, .225, IRON),
                                               (-.06, .11, .29, metal("797c79"))):
            z = 8.3+offset
            l, r = sorted((0, side*3.55))
            zl, zr = z-.295*abs(l), z-.295*abs(r)
            relief([(l, zl), (r, zr), (r, zr+thickness), (l, zl+thickness)], out, color)
        if m.detail:
            for i in range(13):
                t = .16+i*.261
                strip(side*t, 8.01-.295*t, .142, .16, .192, STONE)
    strip(0, 3.96, 7.01, .127, .21, STONE)
    if m.detail:
        strip(0, 3.91, 6.94, .05, .149, IRON)
        strip(0, 6.73, .21, .135, .32, IRON)
        strip(0, 6.733, .18, .052, .33, "eee2cc", .28)
        strip(-3.39, 1.42, .115, .212, .092, IRON)
