"""87–89 Leonard, with the street plane along local X."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="87 Leonard Street", at=[-74.00459195, 40.71740878],
             angle=-30.870816, group="building", replace=[[0, 0, 3, 3]],
             view=[1.94, -17.9, 11.7, 19.96, 31, 28], frame=320)

# Collinear survey vertices omitted. Fit the west edge to command 33
# and the short eastern contact to the built 91 Leonard service wing.
survey = [(-5.906, -17.566), (9.229, -17.566), (4.012, 19.382), (-7.706, 18.805)]
plan = [(-5.35, -17.566), survey[1], (9.18, -17.06), (8.594, -13.607),
        (8.49, -12.33), *survey[2:], (-7.124, 18.105), (-6.875, 13.302),
        (-6.856, 11.93), (-5.755, -9.766)]

ivory, sand, relief = "efd9b4", "d6b993", "ab8867"
sash = "674837"
iron = metal("826451")
slate = metal("596063")


def build(m):
    m.prism(plan, 0, 20.55, brick("987561"), "aa9682")
    f = m.wall(plan[0], plan[1])
    mid = f.length/2
    step = 2.31
    f.panel(mid, 0, f.length, 20.55, sand, .018)

    def arch(x, spring, r, rise):
        n = 12 if m.detail else 6
        def point(i, pad):
            a = pi*i/n
            return f.pt(x+(r+pad)*cos(a), spring+(rise+pad)*sin(a), .235)
        for i in range(n):
            m.quad(point(i, 0), point(i, .14), point(i+1, .14), point(i+1, 0), ivory)
            if m.detail:
                m.wire(point(i, .17), point(i+1, .17), .032, relief)
        f.box(x, spring+rise-.07, .19, .32, .31, ivory, .15)

    # Two stacked giant orders above a freestanding storefront order.
    for i in range(7):
        x = mid+(i-3)*step
        for base, top in [(0, 4.61), (5.23, 11.64), (13.18, 18.77)]:
            f.box(x, base, .49, .42, .58, ivory, .17)
            a, b = base+.58, top-.31
            m.column(*f.xy(x, .18), a, .208, b-a, ivory, 12 if m.detail else 6, upper=.173)
            m.column(*f.xy(x, .18), b, .18, .31, sand, 10 if m.detail else 6, upper=.29)
            if m.detail:
                f.box(x, a-.08, .54, .48, .09, sand, .19)
                f.box(x, top-.04, .58, .49, .1, ivory, .18)
                f.panel(x, base+.1, .29, .31, relief, .397)
                f.panel(x, base+.14, .23, .23, sand, .41)
                for dx in (-.16, 0, .16):
                    m.column(*f.xy(x+dx, .35), b+.08, .041, .17, ivory, 6, upper=.077)
        f.box(x, 20.37, .29, .79, .94, sand, .34)
        if m.detail:
            f.box(x, 20.88, .34, .84, .22, ivory, .36)

    for i in range(6):
        x = mid+(i-2.5)*step
        door = i in (1, 4)
        bottom = .13 if door else .63
        f.arch(x, bottom, 1.94, 4.49-bottom, sash, .052, 10)
        f.arch(x, bottom+.09, 1.76, 4.28-bottom, glass("40505a"), .08, 8)
        arch(x, 3.53, .96, .95)
        f.panel(x, bottom, .1, 3.53-bottom, sash, .112)
        for z in (2.59, 3.48):
            f.panel(x, z, 1.88, .12, sash, .115)
        f.box(x, 0, 1.89, .35, bottom, relief, .13)
        if door:
            for dx in (-.44, .44):
                f.panel(x+dx, .15, .85, .61, sash, .13)
                if m.detail:
                    f.box(x+dx*.29, 1.12, .035, .11, .48, ivory, .15)
        for j, (z, h) in enumerate(((5.32, 3.15), (9.39, 2.63), (13.26, 2.54), (16.6, 2.55))):
            rounded = j%2
            paint = room_window(("516675", "839093", "627987")[(i+2*j)%3], *f.pt(x, z))
            if rounded:
                arch(x, h+z-.38, .99, .7)
                for dx in (-.455, .455):
                    f.arch(x+dx, z, .91, h, sash, .055, 8)
                    f.arch(x+dx, z+.08, .77, h-.17, paint, .087, 7 if m.detail else 4)
            else:
                f.panel(x, z, 1.82, h, sash, .055)
                f.panel(x, z+.08, 1.66, h-.16, paint, .087)
                f.panel(x, z, .095, h, sash, .108)
            f.panel(x, z+h*.49, 1.76, .079, sash, .123)
            if m.detail:
                f.box(x, z-.06, 1.91, .24, .072, ivory, .106)
                for dx in (-.91, .91):
                    f.box(x+dx, z, .067, .155, h-.34 if rounded else h, relief, .096)
                if rounded:
                    for k in range(-2, 3):
                        f.arch(x+k*.33, z-.68, .146, .53, relief, .061, 5)
        if m.detail:
            f.panel(x, 19.95, 1.87, .44, ivory, .06)
            f.panel(x, 20.01, 1.75, .32, sand, .086)
            for k in range(-2, 3):
                f.box(x+k*.413, 20.65, .154, .47, .21, ivory, .29)

    for z, h, depth in [(4.61, .62, .52), (12.65, .53, .51), (20.46, .82, .71)]:
        f.box(mid, z, 14.48, depth, h, sand, depth/2-.04)
        f.box(mid, z+h-.12, 14.54, depth+.12, .14, ivory, depth/2)
        if m.detail:
            f.box(mid, z+.04, 14.5, depth+.06, .08, relief, depth/2)
            for k in range(-19, 20):
                f.box(mid+k*.36, z+h-.27, .125, .15, .15, ivory, depth-.048)
    escape(m, f, mid)
    back = m.wall(plan[5], plan[6])
    for j, z in enumerate((.9, 5.65, 9.63, 13.54, 17.09)):
        for i in range(5):
            x = back.length*(i+.5)/5
            back.panel(x, z, 1.53, 2.45, sash, .03)
            back.panel(x, z+.1, 1.35, 2.25, room_window("556876", *back.pt(x, z)), .057)
            if m.detail:
                back.panel(x, z+1.2, 1.38, .078, sash, .09)
                back.box(x, z-.06, 1.76, .22, .11, sand)
    terrace(m)


def escape(m, f, mid):
    def pt(x, z, out):
        return f.pt(mid+x, z, out)
    for z in (5.3, 9.37, 13.24, 16.57):
        f.box(mid, z-.09, 4.66, 1.46, .09, iron, .74)
        for side in (-2.29, 2.29):
            m.wire(pt(side, z+.91, .22), pt(side, z+.91, 1.44), .035, iron)
            m.wire(pt(side, z-.92, .18), pt(side, z, 1.36), .045, iron)
            m.wire(pt(side, z, .22), pt(side, z+.91, .22), .036, iron)
        for h in (.16, .91):
            m.wire(pt(-2.29, z+h, 1.44), pt(2.29, z+h, 1.44), .037, iron)
        count = 24 if m.detail else 6
        for k in range(count+1):
            x = -2.29+4.58*k/count
            m.wire(pt(x, z, 1.44), pt(x, z+.91, 1.44), .026, iron)
    for a, b in ((5.3, 9.37), (9.37, 13.24), (13.24, 16.57)):
        for out in (.56, 1.25):
            m.wire(pt(1.34, a, out), pt(-1.34, b, out), .068, iron)
            m.wire(pt(1.34, a+.83, out), pt(-1.34, b+.83, out), .03, iron)
            for t in (0, .5, 1):
                x, z = 1.34-2.68*t, a+(b-a)*t
                m.wire(pt(x, z, out), pt(x, z+.83, out), .03, iron)
        for k in range(1, 15):
            f.box(mid+1.34-2.68*k/15, a+(b-a)*k/15-.04, .2, .73, .054, iron, .905)
    for x in (1.55, 2.04):
        m.wire(pt(x, 16.57, .85), pt(x, 21.79, .85), .037, iron)
    for k in range(15):
        z = 16.9+k*.34
        m.wire(pt(1.55, z, .85), pt(2.04, z, .85), .029, iron)


def terrace(m):
    ring = [(-4.92, -12.2), (6.14, -12.2), (3.84, 13.5), (-6.12, 13.5)]
    m.prism(ring, 20.55, 23.8, "82766c", "b9ac96")
    for w in m.walls(ring):
        count = 6 if w.length < 15 else 10
        for i in range(count):
            s = w.length*(i+.5)/count
            width = w.length/count-.27
            w.panel(s, 20.71, width, 2.68, room_window("567180", *w.pt(s, 20.71)))
            if m.detail:
                w.panel(s, 20.7, .06, 2.71, slate, .071)
                w.panel(s, 22.8, width, .06, slate, .074)
    for start, end in [((-4.99, -17.24), (8.63, -17.24)), ((3.76, 19), (-7, 18.47)),
                       ((8.63, -17.24), (3.76, 19)), ((-7, 18.47), (-4.99, -17.24))]:
        w = m.wall(start, end)
        w.box(w.length/2, 20.55, w.length, .17, .45, sand)
        n = int(w.length/1.6)
        for i in range(n+1):
            m.wire(w.pt(w.length*i/n, 21), w.pt(w.length*i/n, 21.61), .036, slate)
        m.wire(w.pt(0, 21.61), w.pt(w.length, 21.61), .047, slate)
    m.box(-2.91, 1, 23.8, 3.83, 5.9, 2.51, "998678", top="ded8ca")
    m.box(-2.91, -3.8, 23.8, 3.22, 2.85, .46, slate, top="d3d5ca")
    m.box(2.29, 3, 23.8, 2.41, 3.38, .38, slate, top=glass("8199a2"))
    for x in (.38, 2.25):
        for i in range(4):
            y = -5.7+i*1.76
            m.box(x, y, 23.8, 1.39, 1.41, .83, slate, top="9b9d98")
            if m.detail:
                m.column(x, y, 24.63, .48, .08, "454945", 10)
    for i in range(3):
        m.column(-4+i*.94, 5, 23.8, .27, 1.51, "c6bfb4", 8)
