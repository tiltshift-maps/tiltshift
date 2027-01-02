"""15 Old Fulton. Local x increases toward No. 17."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window

F = -13.073
PLACE = dict(name="15 Old Fulton Street", at=[-73.99354104, 40.7028745],
             angle=-36.543884, group="building", view=[.09, -11.8, 7.15, 21, 60, 46],
             replace=[[0, 0, 2, 2]])

lime = "e1d9c6"
sash = "f1ecdc"
jade = "244943"
iron = metal("373636")
brickwork = brick("ac6250")


def build(m):
    # Keep the six survey vertices, including the nearly straight intermediate
    # points. The upper storey ends short of the skew back wall.
    left, right = (-3.408, 9.92), (3.581, 9.92)
    plan = [(-3.396, F), (3.593, F), right, (3.581, 10.961),
            (.878, 12.551), (-3.411, 15.075), left, (-3.405, 3.482)]
    m.prism(plan, 0, 10.2, brickwork, cap=False)
    m.cap(plan[2:7], 10.2, "b9b5a8")
    m.prism(plan[:3]+plan[6:], 10.2, 12.9, brickwork, cap="e6e2d7")

    def face(x, z, w, h, out, paint, start=-.015):
        m.box(x, F-(out+start)/2, z, w, out-start, h, paint)

    # Triplets of six-over-six sash. Keep the lights behind a heavier meeting rail.
    for row, (z, h) in enumerate([(4.05, 2.02), (7.12, 1.83), (10.12, 1.67)]):
        for i, x in enumerate((-2.18, .09, 2.36)):
            pane = room_window(("465c65", "596d74", "344955")[(row+i)%3], x, F, z)
            face(x, z, 1.17, h, .046, "483a36")
            face(x, z+.026, 1.065, h-.052, .077, sash, .032)
            face(x, z+.092, .942, h-.184, .102, pane, .065)
            face(x, z+h/2-.034, .97, .068, .142, sash, .09)
            face(x, z+h, 1.36, .184, .127, lime)
            face(x, z-.115, 1.27, .115, .184, "cfc4af")
            if m.detail:
                for dx in (-.157, .157):
                    face(x+dx, z+.08, .028, h-.16, .123, sash, .096)
                for k in (-1, 1):
                    face(x, z+h/2+k*(h-.184)/4-.013, .95, .032, .129, sash, .091)
                face(x, z-.115, 1.32, .036, .203, "ad9986")
        if m.detail:
            # Small iron tie plates, staggered against the jambs.
            for x in (-3.16, 3.36):
                cz = z+.36
                points = [(x+r*sin(j*pi/5), F-.032, cz+r*cos(j*pi/5))
                          for j in range(10) for r in [.15 if j%2 == 0 else .063]]
                for a, b in zip(points, points[1:]+points[:1]):
                    m.tri((x, F-.07, cz), b, a, iron)
                face(x, cz-.037, .074, .074, .082, iron)

    # Stone shop surround, narrow house entry, display, shop door and return bay.
    face(.098, 0, 6.98, 3.17, .052, "213331")
    face(.098, 3.17, 6.98, .535, .182, lime)
    face(.098, 3.705, 6.98, .104, .273, "faf2dd")
    for x in (-3.19, -1.62, 1.54, 3.382):
        face(x, .03, .395, 3.14, .193, lime)
        if m.detail:
            face(x, .018, .41, .242, .244, "bcaf9c")
            face(x, 3.004, .419, .15, .235, "d5cbb8")
            face(x, 3.077, .42, .076, .26, sash)
    for i, (x, w, door) in enumerate([(-2.405, 1.16, True), (-.599, 1.62, False),
                                      (.786, 1.096, True), (2.46, 1.42, False)]):
        tint = room_window("2d4447", x, F, .59)
        face(x, .04, w, 3.11, .117, jade, .03)
        face(x, .61, w-.18, 1.72, .142, tint, .103)
        face(x, 2.464, w-.18, .544, .143, tint, .103)
        if m.detail:
            for k in (-1, 1):
                face(x+k*(w-.18)/6, .6, .038, 1.74, .174, jade, .13)
                face(x+k*(w-.18)/6, 2.45, .04, .566, .174, jade, .13)
            face(x, 1.451, w-.16, .052, .167, jade, .115)
            face(x, 2.345, w, .09, .185, "183430", .113)
            face(x, .149, w-.21, .336, .133, "34554f", .11)
            if door:
                face(x+w*.38, .81, .045, .37, .209, metal("caa974"), .1)
        if door:
            face(x, 0, w, .084, .316, "968a7a")
        else:
            face(x, .49, w, .103, .214, "385750")

    # Thin dark eave with projecting lip and a pale membrane behind it.
    face(.098, 12.59, 6.98, .27, .235, iron)
    face(.098, 12.86, 6.98, .106, .367, metal("50483e"))
    if m.detail:
        face(.098, 12.54, 6.98, .05, .161, "7c6150")
        face(.098, 12.77, 6.98, .049, .282, "695949", .22)
    for x in (-3.30, 3.477):
        m.box(x, -1.58, 12.9, .18, 22.95, .185, "c5b7a4")
    m.box(.09, 9.79, 12.9, 6.55, .2, .19, "c4b6a6")
    # Rear step and low service cluster. The back wall faces 11 Front.
    for x in (-2.14, .09, 2.32):
        m.box(x, 9.94, 10.68, 1.21, .09, 1.64, lime)
        m.box(x, 9.99, 10.77, 1.04, .055, 1.46, room_window("516064", x, 9.92, 10.77))
        if m.detail:
            m.box(x, 10.02, 11.47, 1.07, .05, .066, sash)
    for x, y, width, depth, base in [(-1.18, -2.55, 2.14, 1.79, 12.9),
                          (1.16, -.87, 1.24, 1.36, 12.9),
                          (-.61, -9.25, .72, .94, 12.9)]:
        m.box(x, y, base, width, depth, .255, metal("afa79a"))
        m.box(x, y, base+.255, width-.15, depth-.15, .047, glass("657579"))
        if m.detail:
            for sign in (-1, 1):
                m.box(x+sign*width/6, y, base+.29, .043, depth-.12, .049, "d6cebf")
    for x, y, z in [(-2.13, 7.33, 12.9), (.34, 6.97, 12.9), (-1.84, 11.32, 10.2)]:
        m.box(x, y, z, 1.03, 1.24, .48, metal("aaa69c"))
        m.column(x, y, z+.48, .369, .078, iron, 10)
        if m.detail:
            for k in range(-3, 4):
                m.box(x, y+k*.086, z+.55, .61, .026, .035, "c3bdb4")
    if m.detail:
        for y in (-11, -7, -4, 1, 4, 8.7):
            m.box(.09, y, 12.89, 6.62, .036, .028, "cdc9bc")
