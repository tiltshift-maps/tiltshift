"""Bankers Federal Savings and Loan, now the Greenwich Village branch."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window, window

PLACE = dict(name="Chase Bank · Greenwich Village", at=[-74.00059209, 40.73173763],
             angle=-32.819267, group="building", replace=[[0, 0, 2, 2]],
             frame=330, view=[-1, -1, 5.3, 20.1, 49, 99])

# Stationing from the Sixth Avenue corner, eastward along West Fourth.
def p(x, y):
    return x - 9.74878, y - 9.47821


buff = brick("ddc7ab")
nickel = metal("c0c9cc")
edge = metal("88929b")
rubber = "39424a"
stone = "433d3b"
roof = "b4afa5"


def build(m):
    def wall(a, b):
        return m.wall(p(*a), p(*b))

    def box(x, y, z, w, d, h, color):
        assert min(w, d, h) > 0
        m.box(*p(x, y), z, w, d, h, color)

    sw, se, ne, nw = (0, 0), (20.459, 0), (19.1856, 19.6821), (-1.1172, 18.4549)
    shoulder, notch = (20.459, 9.811), (19.1866, 9.811)
    base = [p(*a) for a in (sw, se, shoulder, notch, ne, nw)]
    m.prism(base, 0, .77, stone, cap=False)
    m.prism(base, .77, 7.4, buff, cap="92897c")
    fourth, sixth = wall(sw, se), wall(nw, sw)
    for w, end in ((fourth, 15.49), (sixth, sixth.length)):
        w.box(end/2, 7.37, end, .18, .13, "e8dfcf", -.035)
        if m.detail:
            w.box(end/2, .69, end, .079, .08, "645c55")

    def frame(w, s, z, width, height, mat):
        assert width > .18 and height > .18
        w.box(s, z, width, .095, height, edge, .025)
        w.panel(s, z+.07, width-.14, height-.14, mat, .089)

    # Tall banking hall glazing. The last pair of Sixth Avenue lights
    # share a door head and the bottom row drops to the threshold.
    def hall(w, start, end, n, entry):
        step = (end-start)/n
        assert step > .4
        mid = (start+end)/2
        w.box(mid, .81, end-start, .10, 5.05, nickel, .025)
        for j, z in enumerate((.81, 2.49, 4.17)):
            for i in range(n):
                s = start + step*(i+.5)
                if entry and j == 0 and i >= n-2:
                    continue
                tint = ("435667", "506878", "657e8b")[j]
                if not entry and i >= n-2:
                    mat = glass("abb9b9" if j < 2 else "8397a0")
                else:
                    mat = room_window(tint, *w.pt(s, z))
                w.panel(s, z+.036, step-.072, 1.607, mat, .09)
                if m.detail:
                    w.panel(s, z+1.585, step-.08, .058, rubber, .102)
                    w.panel(s-step/2+.057, z+.05, .037, 1.522, "76818a", .105)
        for s in (start, end):
            w.box(s, .78, .095, .19, 5.09, edge, .055)
        w.box(mid, 5.87, end-start+.16, .23, .106, nickel, .074)
        sill = end-2*step if entry else end
        w.box((start+sill)/2, .76, sill-start+.08, .27, .09, nickel, .08)
        if m.detail:
            for i in range(1, n):
                w.box(start+i*step, .84, .048, .086, 4.99, nickel, .086)
            for z in (2.49, 4.17):
                w.box(mid, z-.023, end-start, .085, .046, edge, .108)
        if entry:
            s = end-step
            w.box(s, .025, 2*step, .205, 2.46, nickel, .066)
            w.panel(s, 1.99, 2*step-.18, .4, glass("4c606d"), .184)
            for sign in (-1, 1):
                u = s+sign*step*.5
                w.panel(u, .16, step-.15, 1.72, window("495f6e"), .188)
                if m.detail:
                    w.box(u, .89, step-.08, .107, .076, nickel, .18)
                    w.box(s+sign*.123, .72, .046, .14, .59, nickel, .236)
        # Unlettered backing plates on both sides of the corner.
        w.box(end-2.39 if entry else start+2.23, 6.22, 4.35, .135, .85, "cbb397", .05)

    hall(sixth, 1.37, 16.99, 12, True)
    hall(fourth, 2.2, 15.39, 10, False)

    # Freestanding clock hands and hour indexes on the brick pier.
    for i in range(12):
        a = i*pi/6
        fourth.box(1.15+.405*sin(a), 6.58+.405*cos(a), .053, .115, .068, stone, .05)
    for dx, dz in ((-.185, .18), (.343, -.165)):
        m.beam(fourth.pt(1.15, 6.61, .077), fourth.pt(1.15+dx, 6.61+dz, .077),
               .042, rubber, 6)
    fourth.box(1.15, 6.55, .12, .18, .12, stone, .082)
    fourth.box(1.31, 2.76, 1.02, .09, .98, rubber, .03)
    for i in range(8):
        fourth.box(.844+i*.133, 2.74, .057, .14, 1.03, nickel, .062)
    fourth.box(18.04, .015, 1.29, .1, 2.26, "28292a", .041)
    if m.detail:
        fourth.panel(18.04, .1, 1.09, 2.08, "423d39", .108)
        fourth.box(17.68, .88, .065, .18, .32, nickel, .106)
        for i in range(5):
            fourth.box(.88+i*.16, .19, .08, .06, .13, "242429", .02)
    for z in (4.16, 8.09):
        frame(fourth, 18.01, z, 1.03, 1.51, room_window("5a6974", *fourth.pt(18, z)))
        fourth.box(18.01, z+.68, 1.01, .1, .052, edge, .07)

    # The stair bay reaches the street. The office ribbon steps back
    # around the corner, then jogs twice at the north end.
    a, b, c, d = (.775, 1.155), (15.49, 1.155), (15.49, 0), (19.1864, 12.183)
    e, f, g = (.406, 12.183), (.36, 11.81), (-.09, 11.81)
    shell = [p(*t) for t in (a, b, c, se, shoulder, notch, d, e, f, g)]
    m.prism(shell, 7.4, 11.19, buff, cap=roof)
    m.prism(shell, 11.19, 11.3, "ede6da", cap="d6d0c4")
    # Recessed steel sash in ribbed cladding.
    def offices(w, groups, margin, gap, reverse=False):
        length = w.length
        width = (length-2*margin-(groups-1)*gap)/groups
        w.box(length/2, 7.41, length, .078, 3.49, metal("b5b9bb"), .017)
        for j in range(groups):
            left = margin+j*(width+gap)
            center = left+width/2
            w.box(center, 7.89, width, .132, 2.29, nickel, .044)
            frac = (.25, .5, .25) if reverse and j == 0 else (.36, .26, .38)
            x = left
            for i, part in enumerate(frac):
                span = width*part
                assert span > .18
                s = x+span/2
                tint = ("627e93", "516e82", "708da1")[(i+j)%3]
                mat = room_window(tint, *w.pt(s, 8))
                for z in (7.95, 9.07):
                    w.panel(s, z, span-.085, 1.035, mat, .128)
                x += span
            if m.detail:
                w.box(center, 10.18, width+.08, .215, .066, edge, .067)
                w.box(center, 7.825, width+.09, .241, .065, nickel, .08)
        if m.detail:
            for i in range(1, int(length/.145)):
                w.panel(i*.145, 10.28, .026, .59, edge, .073)
        w.box(length/2, 10.92, length+.16, .37, .35, nickel, .131)
        if m.detail:
            w.box(length/2, 11.035, length+.11, .09, .053, edge, .307)
        posts = groups*3
        for j in range(posts+1):
            w.box(.08+(length-.16)*j/posts, 11.29, .054, .059, .33, edge, -.094)
        w.box(length/2, 11.6, length-.11, .068, .053, nickel, -.094)

    offices(wall(a, b), 3, .52, .54)
    offices(wall(g, a), 2, .34, 1.13, True)
    back = wall(d, e)
    for j in range(4):
        frame(back, 3.0+3.63*j, 8.24, 2.49, 1.52,
              room_window("5b7181", *back.pt(3.0+3.63*j, 8.24)))
    # Low parapet around the service court and the roof plant.
    box(18.97, 15.84, 7.38, .24, 7.2, .28, "ded4c3")
    box(10.91, 6.16, 11.28, 5.25, .88, .46, edge)
    box(10.18, 6.16, 11.29, 2.05, 3.24, 1.07, metal("a39f93"))
    for j in (-1, 1):
        m.column(*p(10.18, 6.16+.726*j), 12.345, .61, .085, rubber, 12)
        if m.detail:
            m.column(*p(10.18, 6.16+.726*j), 12.396, .23, .034, edge, 10)
    for x, y in ((4.46, 5.9), (5.19, 7.51), (6.12, 5.42), (13.76, 8.61), (17.37, 3.35)):
        box(x, y, 11.29, .63, .67, .19, edge)
        m.column(*p(x, y), 11.46, .194, .68, nickel, 8)
        m.column(*p(x, y), 12.115, .283, .11, "d9d5ca", 8)
    box(16.88, 4.76, 11.28, .7, 3.12, .44, "999484")
    box(17.69, 7.19, 11.29, 1.38, 1.88, .79, edge)
    if m.detail:
        for j in range(6):
            box(17.69, 6.49+j*.26, 12.067, 1.21, .131, .05, nickel)
