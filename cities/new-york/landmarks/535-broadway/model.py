"""1852 store on Broadway. Local +x runs up Broadway, +y toward Mercer."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="535 Broadway", group="building", at=[-73.99889602, 40.72336144],
             angle=56.68448, frame=320, view=[0, -13.7, 12.2, 20.48, 31, -51],
             replace=[[0, 0, 2, 2]])

F = -14.004
B = 14.004
W = 8.04


def build(m):
    stone = ashlar("cba991")
    pale = "e0c4aa"
    rust = "997664"
    sash = metal("c6c4b1")
    iron = metal("efe7d7")
    zinc = metal("776e61")
    wall = brick("986550")
    # Fit only the north edge to the registered 537 wall on the 5 mm grid.
    south, north_f, north_b = -W/2, 3.31, 3.305
    m.prism([(south, F+.30), (north_f, F+.30), (north_b, B), (south, B)],
            0, 20, wall, cap="ad9485")

    # Keep the bay coordinates for occupancy and fit the complete composition
    # between the party walls, including the outer pier and recessed doors.
    scale = (north_f-south)/W

    def front(x, z, width, height, tint, out=0, back=-.30):
        assert width > 0 and height > 0 and out > back
        m.box(south+(x-south)*scale, F-(out+back)/2, z,
              width*scale, out-back, height, tint)

    # Broad display light and inset double doors on the north end.
    front(-1.04, .39, 5.16, 3.65, glass("476573"), -.12)
    front(-1.04, 0, 5.16, .39, iron)
    for x, width in [(-3.82, .4), (1.605, .13), (3.82, .4)]:
        front(x, 0, width, 4.04, iron, .06)
        if m.detail and width > .2:
            for z, h in [(0, .47), (3.82, .22)]:
                front(x, z, width, h, "d1c6b5", .115, .06)
            front(x, .56, .25, 3.14, "e2d8c7", .085, .06)
    front(2.645, 0, 1.95, 4.04, glass("344751"), -.23)
    for x in [1.72, 2.645, 3.57]:
        front(x, 0, .09, 3, iron, -.13, -.23)
    for z, h in [(0, .29), (2.96, .13)]:
        front(2.645, z, 1.95, h, iron, -.10, -.13)
    if m.detail:
        for x in [2.53, 2.76]:
            front(x, .97, .04, .54, zinc, -.08, -.23)
        front(-1.04, .39, 5.16, .06, zinc, .035, -.12)
        for z in [3.62, 3.86]:
            front(-3.58, z, .065, .05, zinc, .82, -.12)
        front(-3.58, 3.13, .085, .73, iron, .86, .18)
    front(0, 4.04, W, .99, iron, .075)
    front(0, 4.04, W, .12, "c7b9a6", .16, .075)
    front(0, 4.89, W, .14, iron, .24, .075)

    # Shallow reveals, coursed stone posts and reducing sash heights.
    bays = [-2.88, -.96, .96, 2.88]
    for floor, (base, sill, head, end) in enumerate([
            (5.03, 5.18, 8.59, 9.19), (9.19, 9.34, 12.34, 12.96),
            (12.96, 13.11, 15.88, 16.46), (16.46, 16.61, 18.61, 20)]):
        h = head-sill
        front(0, base, W, sill-base, pale, .075)
        front(0, head, W, end-head, stone)
        for i in range(5):
            x = (i-2)*1.92
            front(x, sill, .36, h, stone)
            if m.detail:
                front(x, sill+.06, .28, h-.12, "d5b59d", .026, 0)
        for i, x in enumerate(bays):
            tint = room_window(["63808c", "79909b", "506877", "90a1a4"][(i+floor*3)%4],
                               x, F, sill)
            front(x, sill, 1.56, h, tint, -.16)
            front(x, head-.105, 1.56, .105, rust, -.03, -.16)
            front(x, sill+h*.48, 1.56, .085, sash, -.06, -.16)
            if m.detail:
                for dx in [-.74, .74]:
                    front(x+dx, sill, .08, h-.105, sash, -.09, -.16)
                front(x, sill, .036, h-.105, sash, -.11, -.16)
                for f in (.24, .73):
                    front(x, sill+h*f, 1.42, .035, sash, -.10, -.16)
                front(x, head, 1.72, .105, pale, .058, 0)
                if (floor, i) in [(0, 1), (1, 1), (2, 0)]:
                    front(x, sill, .78, .4, "d1cebd", .28, -.16)
                    front(x, sill+.055, .65, .29, zinc, .31, .28)
                    for j in range(3):
                        front(x, sill+.10+j*.085, .6, .023, sash, .335, .31)
            if floor > 0:
                rear = room_window("51626a", x, B, sill)
                if i == 3:
                    x -= .30  # clear the registered wall with the full sill
                rise = 1.1 if floor == 1 else 0
                m.box(x, B+.025, sill+.2+rise, 1.12, .05, h-.35-rise, rear)
                if m.detail:
                    m.box(x, B+.065, sill+.12+rise, 1.34, .13, .09, rust)
                    m.box(x, B+.06, sill+(h+rise)*.5, 1.12, .04, .065, sash)
        if floor < 3:
            front(0, end-.24, W, .24, rust, .105, 0)
            front(0, end-.105, W, .105, pale, .19, .105)
            if m.detail:
                front(0, end-.30, W, .06, "816457", .055, 0)

    # Restrained stepped lip below a flat parapet.
    for z, h, depth, tint in [(19.24, .18, .1, rust), (19.42, .31, .19, pale),
                              (19.73, .27, .28, rust), (20, .23, .34, zinc)]:
        front(0, z, W, h, tint, depth, 0 if z < 20 else -.32)
    if m.detail:
        front(0, 19.67, W, .06, "815d4e", .25, .19)
        front(0, 19.91, W, .09, pale, .32, .28)

    m.box(-3.92, .16, 20, .20, 27.688, .32, rust, top=zinc)
    m.prism([(north_f-.20, F+.32), (north_f, F+.32), (north_b, B),
             (north_b-.20, B)], 20, 20.32, rust, cap=zinc)
    m.box((south+north_b)/2, B-.1, 20, north_b-south-.4, .20, .32, rust, top=zinc)
    # Low warm roof, raised rear access, vents and small pale curbs.
    m.box(-1.96, 10.6, 20, 3.24, 5.6, 2.18, wall, top="897a72")
    m.box(-1.96, 10.6, 22.18, 3.41, 5.79, .16, zinc)
    m.box(-1.2, 7.76, 20, 1.03, .08, 1.91, zinc)
    for x, y in [(1.55, 9.9), (1.55, 7.97), (.67, -2.4)]:
        m.box(x, y, 20, 1.38, 1.52, .27, zinc)
        m.box(x, y, 20.27, 1.22, 1.39, .52, "cebfab")
        if m.detail:
            m.column(x, y, 20.79, .45, .07, zinc, 12)
            m.column(x, y, 20.86, .13, .05, sash, 8)
    for y in [-10.5, -5, 3.8]:
        m.box(2.74, y, 20, .58, .72, .82, wall, top=pale)
        if m.detail:
            m.column(2.74, y, 20.82, .19, .29, zinc, 8)
