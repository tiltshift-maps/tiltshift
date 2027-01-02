"""Montague storefront and offices, with the street at local north."""
from art import brick, glass, metal, room_window, window

PLACE = dict(name="158 Montague Street", group="building",
             at=[-73.99299001, 40.69420374], angle=-19.94,
             replace=[[0, 0, 1, 1]], view=[0, 12, 8.6, 20.25, 53, -130],
             frame=365)

stone = "e5d5b8"
edge = "f5e7cd"
shadow = "b79d81"
iron = metal("273439")
lead = metal("646c70")
red = brick("a14c38")


def build(m):
    box = m.box
    # Two CityGML roof zones registered to the footprint.
    box(0, 5.34, 0, 7.4, 14.72, 16.82, red)
    box(0, -7.36, 0, 7.4, 10.68, 7.1, brick("966453"))
    for y, depth, z, rise, tint in [(5.34, 14.72, 16.82, .34, "918e89"),
                                   (-7.36, 10.68, 7.1, .1, "aba9a1")]:
        box(0, y, z, 7.4, depth, rise, tint)
        for x in (-3.61, 3.61):
            box(x, y, z+rise, .18, depth, .36, "988679")
            if m.detail:
                box(x, y, z+rise+.36, .18, depth, .06, lead)
        box(0, y-depth/2+.085, z+rise, 7.04, .17, .3, "928579")

    def face(x, z, w, h, paint, out, y=12.7, sign=1):
        assert min(w, h) > 0
        u = y+sign*out
        a, b = x+sign*w/2, x-sign*w/2
        m.quad((a,u,z), (b,u,z), (b,u,z+h), (a,u,z+h), paint)

    # Rusticated limestone piers around the two-storey-height shop glazing.
    for side in (-1, 1):
        x = side*3.24
        box(x, 12.77, 0, .92, .14, 4.56, shadow)
        for j in range(10):
            box(x, 12.87, j*.45, .92, .22, .41, stone)
        box(x, 12.91, 0, .92, .36, .42, "c6b39c")
        box(x, 12.9, 4.4, 1.08, .4, .16, edge)
    box(0, 12.8, 4.56, 7.4, .23, .62, stone)
    box(0, 12.89, 5.18, 7.4, .44, .17, edge)
    box(0, 12.93, 5.35, 7.4, .53, .07, lead)
    if m.detail:
        for i in range(-13, 14):
            box(i*.265, 12.98, 5.04, .14, .16, .14, shadow)
        box(-3.24, 13, 1.5, .44, .07, .26, iron)
    box(0, 12.74, 0, 5.56, .08, 4.56, iron)
    for i, x in enumerate((-2.18, -1.1, 0, 1.1, 2.18)):
        face(x, .2, .97, 2.48, window("547076") if i == 3 else glass("354e59"), .15)
        if m.detail:
            box(x+.37, 12.9, 1, .045, .18, .47, lead)
    for x, w in [(-2.18, .97), (0, 3.22), (2.18, .97)]:
        face(x, 2.87, w, 1.57, glass("415961"), .15)
    if m.detail:
        for x in (-2.3, 0, 2.3):
            box(x, 12.97, 4.39, .31, .29, .15, iron)
            face(x, 4.42, .23, .09, "e6debf", .45)

    for side in (-1, 1):
        for j in range(27):
            w = .48 if j%2 else .71
            box(side*(3.7-w/2), 12.75, 5.42+j*.373, w, .14, .35, stone)
    for z in (8.58, 11.98):
        box(0, 12.8, z, 7.4, .26, .17, stone)
        if m.detail:
            box(0, 12.84, z+.17, 7.4, .33, .07, edge)

    for row, z in enumerate((5.65, 9.05, 12.45)):
        for x in (-2.03, 0, 2.03):
            w = 1.68 if not x else 1.02
            face(x, z-.08, w+.15, 2.27, "482d26", .035)
            face(x, z, w, 2.1, room_window("455964", x, 12.7, z), .07)
            box(x, 12.79, z-.13, w+.2, .21, .13, stone)
            box(x, 12.74, z+2.2, w+.32, .11, .37, brick("8e3c2b"))
            face(x, z+1, w, .075, "1f2c31", .12)
            if m.detail:
                for k in range(1, 6 if not x else 3):
                    n = 6 if not x else 3
                    face(x-w/2+w*k/n, z, .031, 2.1, "86908a", .16)
                for dz in (.51, 1.55):
                    face(x, z+dz, w, .033, "818784", .13)
                for j in range(-3, 4):
                    face(x+j*(w+.24)/7, z+2.21, .036, .35, "bc6951", .14)
                if (row, x) in [(0, 2.03), (1, -2.03), (2, -2.03)]:
                    base = z+1.38 if row == 0 else z
                    box(x, 12.87, base, .61, .48, .43, "d1cdc0")
                    for j in range(4):
                        face(x, base+.06+j*.09, .49, .045, "525555", .45)

    # Projecting metal cornice, pierced balustrade and abstract central cartouche.
    box(0, 12.78, 15.47, 7.4, .22, .25, "825d38")
    box(0, 12.85, 15.72, 7.4, .55, .2, iron)
    box(0, 12.86, 15.92, 7.4, .63, .09, lead)
    if m.detail:
        for j in range(-20, 21):
            box(j*.176, 12.93, 15.52, .09, .14, .2, "d2a366")
    box(0, 12.7, 16.01, 7.4, .45, .44, stone)
    # Dark reveals in the masonry below roof level.
    box(0, 12.69, 16.45, 7.4, .27, .76, "605650")
    for x, w in [(0,2.56), (-3.23,.94), (3.23,.94)]:
        box(x, 12.88, 16.45, w, .25, .76, stone)
    for side in (-1, 1):
        for j in range(5):
            x = side*(1.46+j*.28)
            box(x, 12.91, 16.45, .12, .21, .76, edge)
            if m.detail:
                m.column(x, 12.93, 16.55, .124, .27, stone, 8, upper=.08)
                m.column(x, 12.93, 16.82, .08, .24, stone, 8, upper=.118)
    box(0, 12.73, 17.21, 7.4, .61, .28, edge)
    box(0, 13, 16.06, .68, .31, 1.64, shadow)
    box(0, 13.13, 16.31, .5, .23, 1.19, stone)
    box(0, 13.06, 17.55, 1.04, .49, .22, stone)
    if m.detail:
        for side in (-1, 1):
            for j in range(3):
                m.ellipsoid(side*(.33+j*.08), 13.12, 16.56+j*.36,
                            .155, .17, .26, edge, 8, 4)

    # Yard windows and service wing.
    for y, levels in [(-2.02, (9, 12.4)), (-12.7, (1, 4.35))]:
        for z in levels:
            for x in (-2.18, 0, 2.18):
                face(x, z, 1.18, 1.92, room_window("556772",x,y,z), .06, y, -1)
                if m.detail:
                    box(x, y-.08, z-.12, 1.43, .23, .12, shadow)
                    face(x, z+.95, 1.18, .065, "303436", .1, y, -1)
    for x, y, z, w, d in [(1.62, 5.7, 17.16, 1.35, 2.1),
                           (-1.46, 4, 17.16, 1.35, 1.35),
                           (.25, -6, 7.2, 1.6, 2.4)]:
        box(x, y, z, w, d, .27, lead)
        box(x, y, z+.27, w-.15, d-.15, .17, "b5b4a8")
        if m.detail:
            box(x, y, z+.44, w-.24, d-.24, .05, glass("747e80"))
    for x,y,z in [(-2.7, .1, 17.16), (2.5, -8.2, 7.2), (2.5, -9.2, 7.2)]:
        m.column(x, y, z, .25, .42, lead, 8)
        m.column(x, y, z+.42, .33, .14, "c5c2b9", 8)
