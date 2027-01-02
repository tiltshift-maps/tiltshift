"""Through loft, West Broadway at negative Y and Wooster at positive Y."""
from art import circle, brick, glass, metal, room_window

PLACE = dict(name="375 West Broadway", group="building",
             at=[-74.00228615, 40.7234395], angle=-122.66423,
             replace=[[0, 0, 2, 2]], view=[0, -24, 12, 19.65, 54, 109])

# City footprint corners in the street frame. The intermediate vertices
# along each party wall fall on these lines to within a millimetre.
PLAN = [(-8.3302, -30.0638), (8.3176, -30.0638),
        (8.3305, 30.0633), (-8.3174, 30.0633)]
STONE = "ead8b8"
EDGE = "fff0d5"
IRON = metal("393e40")
BRICK = brick("a65441")


def front(m, wall, west):
    fine = m.detail
    body = "b6a588" if west else "e3d9c9"
    trim = "dac9a7" if west else "fff3df"
    mid = wall.length / 2

    def band(z, h, d, color):
        wall.box(mid, z, 16.56, d, h, color, d/2-.02)

    # Stone hoods, paired sill consoles and two-over-two sash.
    for floor, (z, h) in enumerate(((6.45, 3.48), (11.05, 2.98),
                                    (15.18, 2.90), (19.22, 2.74))):
        for i in range(6):
            s = mid+(i-2.5)*2.56
            tint = room_window(("405e70", "587484", "4a6379")[(i+floor)%3],
                               *wall.pt(s, z))
            wall.panel(s, z, 1.68, h, IRON, .036)
            wall.panel(s, z+.065, 1.52, h-.13, tint, .068)
            wall.panel(s, z+h*.5, 1.56, .092, IRON, .102)
            wall.box(s, z+h, 1.94, .23, .32, STONE, .10)
            if floor:
                wall.box(s, z-.16, 1.83, .29, .16, EDGE, .12)
            if fine:
                wall.panel(s, z+.06, .045, h-.12, IRON, .114)
                wall.box(s, z+h+.27, 2.11, .36, .105, EDGE, .14)
                wall.box(s, z+h+.18, 2.02, .29, .075, "c9b393", .13)
                for sign in (-1, 1):
                    if floor:
                        wall.box(s+sign*.71, z-.32, .2, .22, .16, STONE, .09)
                    wall.box(s+sign*.83, z, .078, .135, h, IRON, .06)

    for s in (.31, wall.length-.31):
        wall.box(s, 6.44, .55, .13, 16.25, BRICK, .05)
        for j in range(17):
            wall.panel(s, 6.92+j*.96, .56, .18, STONE, .142)
        if fine:
            wall.box(s+.15, 6.44, .072, .10, 16.24, body, .156)

    band(22.69, .19, .29, STONE)
    band(22.88, .88, .21, body)
    band(23.76, .23, .62, trim)
    band(23.99, .26, .81, body)
    for j in range(7):
        s = mid+(j-3)*2.62
        wall.box(s, 22.53, .34, .54, 1.23, body, .34)
        if fine:
            wall.box(s, 23.42, .49, .69, .29, trim, .39)
            wall.box(s, 22.74, .24, .23, .51, STONE, .56)
    if fine:
        for j in range(42):
            wall.box(mid+(j-20.5)*.385, 23.54, .17, .24, .22, STONE, .29)

    # Shopfront. Raised bookstore in opening three and office at the
    # south jamb on Broadway. Wooster has white ironwork and east steps.
    band(0, 5.38, .084, body)
    band(5.38, .16, .39, trim)
    band(5.54, .66, .28, body)
    band(6.20, .25, .53, trim)
    for i in range(7):
        s = mid+(i-3)*2.65
        wall.box(s, 0, .45, .48, .83, STONE, .24)
        wall.box(s, .83, .32, .39, 4.26, body, .195)
        wall.box(s, 5.09, .49, .46, .29, trim, .23)
        if fine:
            wall.box(s, .88, .19, .09, 4.13, trim, .38)
            wall.box(s, 4.94, .42, .5, .12, body, .25)
            for dz in (-.17, .17):
                for sign in (-1, 1):
                    m.beam(wall.pt(s, 2.91+dz, .43),
                           wall.pt(s+sign*.145, 2.91, .43), .035, body, 4)
    for i in range(6):
        s = mid+(i-2.5)*2.65
        door = i in ((2, 5) if west else (0, 5))
        sill = (1.22 if i == 2 else .06) if west and door else (.67 if door else (1.47 if west else 1.03))
        head = 4.01 if i != 5 or not west else 2.92
        assert head-sill > .45 and 5.08-head > .12
        tint = room_window("435960", *wall.pt(s, sill))
        wall.panel(s, sill, 2.19, head-sill, tint, .115)
        wall.panel(s, head+.12, 2.19, 5.08-head, glass("68777a"), .117)
        wall.box(s, head, 2.31, .21, .12, trim, .155)
        wall.box(s, sill, .097, .13, 5.19-sill, trim, .115)
        if door:
            wall.box(s, sill, 2.22, .14, .37, trim, .12)
            if fine:
                for sign in (-1, 1):
                    wall.box(s+sign*.117, sill+1, .05, .12, .4, metal("b99450"), .22)
            if sill > .5:
                count = (7 if west else 4) if fine else 3
                for j in range(count):
                    wall.box(s, j*sill/count, 2.31, .45+(count-j)*1.38/count,
                             sill/count, "655f59", .19+(count-j)*.69/count)
                for side in (-1, 1):
                    u = s+side*1.11
                    for d, z in ((.37, sill), (1.7, sill/count)):
                        wall.box(u, z-.05, .07, .07, .99, IRON, d)
                    m.beam(wall.pt(u, sill+.91, .37), wall.pt(u, sill/count+.91, 1.7), .05, IRON, 4)
        elif west and i == 3:
            wall.panel(s, .015, 1.31, 1.26, "302924", .19)
            wall.box(s, 1.29, 2.29, .26, .18, trim, .16)
            for sign in (-1, 1):
                u = s+sign*.68
                wall.box(u, 0, .07, .07, .87, IRON, .84)
                m.beam(wall.pt(u, 1.04, .044), wall.pt(u, .85, .84), .045, IRON, 4)
        elif fine:
            wall.box(s, sill-.11, 2.29, .26, .11, trim, .16)
            for sign in (-1, 1):
                wall.panel(s+sign*.55, .14, .94, sill-.39, "988d78" if west else "c3b8aa", .105)
        if fine and not west and i in (1, 5):
            for k in range(10):
                wall.panel(s, head+.16+k*.1, 2.17, .055, trim, .215)


def roof(m):
    # Registered survey bulkhead, long axis across the building.
    m.box(3.09, 18.76, 24.25, 10.39, 3.71, 3.21, "d2c9b9")
    m.box(3.09, 18.76, 27.46, 10.42, 3.95, .14, "f2ecdd")
    for x in (-8.18, 8.18):
        m.box(x, 0, 24.25, .24, 59.95, .42, "b48b72")
    for y in (-29.91, 29.91):
        m.box(0, y, 24.25, 16.07, .25, .42, STONE)
    m.box(0, -22.27, 24.25, 15.98, 14.92, .05, "867972")
    for y in (-10.8, -3.8, 4.1, 11.1):
        m.box(-2.7, y, 24.25, 2.28, 2.04, .54, "aaa398")
        m.box(-2.7, y, 24.79, 2.52, 2.3, .15, metal("ede5d5"))
        m.box(-2.7, y, 24.94, 2.13, 1.9, .08, glass("697f87"))
        if m.detail:
            m.box(-2.7, y, 25.02, .07, 1.94, .06, STONE)
    for x, y in ((5, -19), (4, 9), (1, 23), (-4, 19)):
        m.box(x, y, 24.25, 2.5, 3.5, .28, IRON)
        m.box(x, y, 24.53, 2.27, 3.25, 1.13, metal("babbb0"))
        if m.detail:
            for dy in (-.75, .75):
                m.column(x, y+dy, 25.66, .59, .11, IRON, 10)
            for j in range(4):
                m.box(x, y-1.63, 24.71+j*.19, 1.9, .08, .08, IRON)

    # Timber reservoir on braced steelwork near the Wooster end.
    x, y = -5.15, 25.8
    for dx in (-1.22, 1.22):
        for dy in (-1.22, 1.22):
            m.box(x+dx, y+dy, 24.25, .22, .22, 2.8, IRON)
            if m.detail:
                m.beam((x+dx, y+dy, 24.3), (x-dx, y+dy, 27), .074, IRON, 4)
    m.box(x, y, 27.05, 3.98, 3.98, .31, IRON)
    n = 18 if m.detail else 10
    base = 27.36
    for z in (27.49, 28.22, 29.03, 29.94, 31.17):
        m.column(x, y, base, 1.98, z-base, "976e51", n, cap=False)
        m.column(x, y, z, 1.98, .091, IRON, n, cap=False)
        base = z+.091
    m.column(x, y, base, 1.98, 31.44-base, "976e51", n, cap=False)
    rim = circle(x, y, 2.11, n, 0)
    for a, b in zip(rim, rim[1:]+rim[:1]):
        m.tri((x, y, 31.44), (*b, 31.44), (*a, 31.44), IRON)
    m.column(x, y, 31.44, 2.11, .8, metal("867161"), n, upper=.17)


def build(m):
    m.prism(PLAN, 0, 24.25, BRICK, cap="ddd8ca")
    front(m, m.wall(PLAN[0], PLAN[1]), True)
    front(m, m.wall(PLAN[2], PLAN[3]), False)
    roof(m)
