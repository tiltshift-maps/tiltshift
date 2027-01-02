"""Spring and Greene. Local +Y follows Greene toward Prince.

The central mask removes command 294. Only the inward strip of the
generated west neighbor crosses the shared line inside this footprint."""
from art import brick, glass, metal, room_window

PLACE = dict(name="89 Greene Street (127 Spring Street)", group="building",
             at=[-74.00033391, 40.72403013], angle=-32.399,
             replace=[[0, 0, 2, 2]],
             view=[1, -5, 11.25, 20.03, 53, 10], frame=420)

X, Y = 4.0645, 15.034
red = brick("ae5040")
stone = "97483b"
iron = metal("383438")
bronze = metal("71603e")
slate = metal("686468")
escape = metal("473735")
sills = (5.52, 9.28, 13.04, 16.8)


def lofts(m, wall, short):
    L = wall.length
    openings = [1.62, X, L-1.62] if short else [
        1.55, 3.92, 7.46, 11.24, Y, L-11.24, L-7.46, L-3.92, L-1.55]
    for row, z in enumerate(sills):
        for j, s in enumerate(openings):
            paired = short or j in (0, 1, 7, 8)
            w = 1.83 if short else 1.64 if paired else 1.28
            h = (2.92, 2.76, 2.68, 2.43)[row]
            paint = room_window(("54717a", "708788", "475d66")[(row+j)%3],
                                *wall.pt(s, z+h/2))
            wall.panel(s, z, w, h, iron, .034)
            wall.panel(s, z+.09, w-.18, h-.18, paint, .072)
            if not paired:
                wall.box(s, z-.13, w+.22, .23, .13, stone, .105)
            if m.detail:
                wall.box(s, z+h, w+.23, .116, .26, stone, .05)
                for sign in (-1, 1):
                    wall.box(s+sign*(w/2+.043), z, .086, .146, h, "803d35", .065)
                wall.panel(s, z+h*.51, w-.12, .095, iron, .11)
                if paired:
                    wall.panel(s, z+.06, .052, h-.12, iron, .14)
        for c, width in ([(X, 7.26)] if short else [(2.73, 4.69), (L-2.73, 4.69)]):
            wall.box(c, z-.16, width, .29, .16, "ad5948", .13)
        if m.detail and not short:
            wall.panel(Y, z+1.38, 18.8, .11, "bc6551", .018)
    for s in ([.21, L-.21] if short else [.21, 5.26, L-5.26, L-.21]):
        wall.box(s, 5.09, .4, .18, 14.64, red, .08)
        if m.detail:
            for z in sills:
                wall.box(s, z-.15, .42, .22, .14, stone, .09)


def storefront(m, wall, short):
    L = wall.length
    bays = [(1.57, 2.06), (X, 1.94), (L-1.57, 2.06)] if short else [
        (1.54, 1.91), (3.96, 1.9)]
    for j, (s, w) in enumerate(bays):
        door = short and j == 1
        wall.panel(s, .04, w+.24, 4.06, iron, .04)
        wall.panel(s, .35 if door else .74, w, 3.25 if door else 2.86,
                   glass("344854" if door else "47606a"), .08)
        if door:
            wall.box(s, 0, 2.27, .62, .22, "96857a", .30)
            wall.panel(s, .25, .09, 3.3, iron, .12)
        if m.detail:
            wall.box(s, 3.05, w+.12, .22, .12, iron, .1)
            wall.box(s, .26 if door else .63, w+.15, .23, .1, slate, .11)
            if door:
                for u in (s-.16, s+.16):
                    wall.box(u, 1.34, .045, .19, .49, bronze, .09)
    for s in ([.27, 2.84, L-2.84, L-.27] if short else [.28, 2.74, 5.2]):
        for z, width, d, h in [(0, .61, .38, .76), (.76, .45, .27, 2.73),
                               (3.49, .56, .36, .33), (3.82, .68, .44, .22)]:
            wall.box(s, z, width, d, h, iron, d/2-.02)
        if m.detail:
            for u in (-.14, 0, .14):
                wall.box(s+u, .84, .055, .065, 2.57, slate, .26)
                wall.box(s+u, 3.56, .10, .16, .18, slate, .36)
            wall.box(s, .76, .54, .35, .08, slate, .166)
    if not short:
        for j in range(7):
            s = 7.21+j*3.01
            wall.panel(s, .12, 2.21, 3.94, iron)
            if j == 6:
                wall.panel(s, .33, 1.81, 3.42, glass("37494d"), .08)
            else:
                wall.panel(s, 1.69, 2.01, 2.14, glass("485964"), .08)
                wall.box(s, .82, 2.31, .21, .67, red, .1)
                wall.box(s, 1.49, 2.42, .32, .17, slate, .15)
            if m.detail:
                wall.panel(s, 1.68, .1, 2.14, iron, .12)
                wall.panel(s, .12, .16, .7, slate, .115)
                for k in range(6):
                    wall.box(s-1.5, .39+k*.6, .72, .12, .106, "bf8265", .05)
    wall.box(L/2, 4.04, L, .41, .34, iron, .19)
    wall.box(L/2, 4.95, L, .38, .14, stone, .17)


def crown(m, wall, short):
    L = wall.length
    for z, d, h, color in [(19.73, .29, .16, bronze), (19.89, .18, .81, iron),
                            (20.7, .59, .29, bronze), (20.99, .68, .13, "a38550"),
                            (21.12, .52, .18, bronze)]:
        wall.box(L/2, z, L, d+.02, h, color, d/2-.01)
        if short:
            m.box(X+d/2, -Y-d/2, z, d, d, h, color)
    n = 3 if short else 12
    for j in range(n+1):
        s = .22+j*(L-.44)/n
        wall.box(s, 19.89, .23, .52, .81, bronze, .24)
        if m.detail:
            wall.box(s, 20.41, .31, .27, .29, "917647", .48)
            if j < n:
                wall.box(s+(L-.44)/n/2, 20.04, (L-.44)/n-.4,
                         .23, .09, slate, .11)
                for k in range(5):
                    wall.box(s+(k+.5)*(L-.44)/n/5, 20.61, .11, .39, .09, bronze, .18)


def stairs(m, wall):
    c = 16.94
    for j, z in enumerate(sills):
        wall.box(c, z-.16, 5.38, 1.23, .16, escape, .60)
        wall.box(c, z+.92, 5.36, .075, .08, escape, 1.17)
        count = 24 if m.detail else 6
        for k in range(count+1):
            wall.box(c-2.63+5.26*k/count, z, .048, .05, .92, escape, 1.17)
        for sign in (-1, 1):
            s = c+sign*2.63
            wall.box(s, z+.92, .08, 1.16, .08, escape, .58)
            if m.detail:
                for out in (.26, .56, .86):
                    wall.box(s, z, .05, .05, .92, escape, out)
                m.beam(wall.pt(s, z-.96), wall.pt(s, z-.15, 1.12), .055, escape, 4)
        if j:
            for out in (.35, 1.04):
                m.beam(wall.pt(c-1.71, z-.12, out),
                       wall.pt(c+1.71, z-3.74, out), .088, escape, 4)
            m.beam(wall.pt(c-1.71, z+.94, 1.14),
                   wall.pt(c+1.71, z-2.81, 1.14), .045, escape, 4)
            if m.detail:
                for k in range(1, 16):
                    s = c-1.71+3.42*k/16
                    h = z-.12-3.62*k/16
                    wall.box(s, h, .24, .79, .055, escape, .695)
                    if k%2 == 0:
                        wall.box(s, h, .05, .23, 1.08, escape, 1.075)


def roof(m):
    m.prism([(-4.064, -4.52), (-3.14, -4.52), (-3.14, -7.76),
             (-1.1, -7.76), (-1.1, -4.52), (-.96, -4.52),
             (-.96, -2.22), (-4.064, -2.22)], 21.3, 23.7, slate, "92908a")
    for x in (-3.88, 3.88):
        m.box(x, 0, 21.3, .21, 29.7, .31, "968b81")
    for y in (-14.74, 14.74):
        m.box(0, y, 21.3, 7.52, .22, .31, "968b81")
    m.box(0, 11.19, 21.3, 4.6, 3.46, .51, slate, top="888782")
    for x in (-1.34, 0, 1.34):
        m.column(x, 11.82, 21.81, .64, .74, "c5c0ae", 10)
        m.column(x, 11.82, 22.55, .46, .08, iron, 10)
    m.box(-2.22, -9.65, 21.3, 2.34, 2.86, .51, slate, top=glass("617786"))
    for x, y in [(1, -11), (2.4, -6), (1.8, 3.8), (-2, 6.2)]:
        m.column(x, y, 21.3, .22, .81, slate, 8)
        m.column(x, y, 22.11, .32, .14, "b9afa2", 8)
    if m.detail:
        for x in (-3.32, -2.22, -1.12):
            m.box(x, -9.65, 21.81, .09, 2.86, .08, "bab5aa")
        for y in (-12, -8, -4, 0, 4, 8):
            m.box(1.34, y, 21.3, 4.51, .048, .035, "807a77")


def build(m):
    m.box(0, 0, 0, X*2, Y*2, 21.3, red, top="736e6c")
    spring = m.wall((-X, -Y), (X, -Y))
    greene = m.wall((X, -Y), (X, Y))
    for wall, short in [(spring, True), (greene, False)]:
        storefront(m, wall, short)
        lofts(m, wall, short)
        crown(m, wall, short)
    stairs(m, greene)
    roof(m)
