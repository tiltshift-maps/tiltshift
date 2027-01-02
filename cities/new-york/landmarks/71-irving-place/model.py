"""71 Irving Place. Local +X faces the street, +Y runs towards 19th."""
from math import cos, sin, pi
from art import brick, metal, room_window, glass, warm

PLACE = dict(name="71 Irving Place", at=[-73.98699292, 40.73683028],
             angle=-29.06, group="building", view=[9.4, 0, 8.1, 20.65, 61, -54],
             detail=52, replace=[[0, 0, 2, 2]])

F = 10.17
R = -4.45
B = -10.169
W = 3.524
iron = metal("302d33")
stone = "ae7966"
trim = "523e3a"
roof = "979394"


def build(m):
    box = m.box
    # Main house and shallower garden extension.
    box((F+R)/2, 0, 0, F-R, 2*W, 16, brick("a34539"), top=roof)
    box((B+R)/2, 0, 0, R-B, 2*W, 8.2, brick("915746"), top="837d7d")
    for x, end, h in [(B, R, 8.2), (R, F, 16)]:
        for s in (-1, 1):
            box((x+end)/2, s*(W-.09), h, end-x, .18, .23, trim, top="bab0a3")
        box(x+.09, 0, h, .18, 2*W-.36, .23, trim)
    # Pale curb around a dark roof light and low exhausts.
    box(1.9, 2.26, 16, 2.1, 1.22, .36, "c7c4bb")
    box(1.9, 2.26, 16.36, 1.68, .86, .08, glass("596771"))
    for x, y, h in [(4, -2.45, 16), (-1.9, -2.45, 16), (-6.3, .9, 8.2)]:
        box(x, y, h, .82, .78, .42, "777272")
        box(x, y, h+.42, .92, .87, .09, "bcb8ad")
        m.column(x, y, h+.51, .28, .07, iron, 10 if m.detail else 6)
    if m.detail:
        box(1.9, 2.26, 16.44, .065, .88, .04, "d6d2ce")
    m.column(4.7, 1.1, 16, .14, .54, iron, 8)

    def face(y, z, w, h, depth, paint, start=0):
        box(F+start+depth/2, y, z, depth, w, h, paint)

    def rail(a, b, height, count):
        x, y, z = a
        dx, dy, dz = [q-p for p, q in zip(a, b)]
        m.wire((x, y, z+height), (b[0], b[1], b[2]+height), .038, "302b2a")
        for k in range(count+1):
            t = k/count
            u, v, h = x+t*dx, y+t*dy, z+t*dz
            m.wire((u, v, h-.18 if dz else h), (u, v, h+height), .034 if k in (0, count) else .018, "302b2a")

    # Parlor floor and upper sash. Each guard follows its own sill.
    for i, (z, h) in enumerate([(2.84, 2.66), (6.82, 2.28),
                                 (10.21, 2.05), (13.45, 1.47)]):
        for j, y in enumerate((-2.21, 0, 2.21)):
            if not i and j == 2:
                continue
            w = 1.13 if i < 3 else 1.02
            face(y, z, w+.18, h, .075, trim)
            pane = room_window(("526572", "465761", "64717a")[(i+j)%3], F, y, z)
            face(y, z+.09, w, h-.18, .035, pane, .075)
            face(y, z+h*.5, w, .066, .035, iron, .11)
            if m.detail:
                for side in (-1, 1):
                    face(y+side*w/6, z+.09, .028, h-.18, .024, iron, .11)
            face(y, z-.12, w+.37, .12, .225, stone)
            if i < 3:
                face(y, z+h, w+.34, .22, .157, stone)
                rail((F+.205, y-.64, z), (F+.205, y+.64, z),
                     .85, 9 if m.detail else 4)
            else:
                n = 10 if m.detail else 6
                curve = [(F+.12+.45*sin(pi*k/n), y-.72*cos(pi*k/n), z)
                         for k in range(n+1)]
                m.prism([(x,u) for x,u,_ in curve], z-.08, z, iron, bottom=True)
                for k, (x, u, _) in enumerate(curve):
                    m.wire((x, u, z), (x, u, z+.86), .024, "302b2a")
                    if k:
                        m.wire((*curve[k-1][:2], z+.86), (x, u, z+.86), .038, "302b2a")
                    if k in (0, n):
                        m.wire((F, u, z+.86), (x, u, z+.86), .038, "302b2a")
                for s in (-1, 1):
                    u = y+s*.45
                    m.wire((F, u, z-.44), (F+.41, u, z-.06), .04, "322d2d")
                if j:
                    face(y, z+.1, .68, .42, .29, "aca9a0", .11)
                    if m.detail:
                        for k in range(4):
                            face(y, z+.17+k*.08, .54, .034, .02, iron, .4)

    # Frieze, modillions and stepped metal crown.
    for z, h, d, paint in [(14.92,.14,.22,iron), (15.06,.62,.16,trim),
                            (15.68,.2,.54,iron), (15.88,.22,.44,trim),
                            (16.10,.2,.62,iron)]:
        face(0, z, 7.04, h, d, paint)
    for k in range(13):
        y = (k-6)*.54
        face(y, 15.23, .17, .45, .29, iron, .16)
        if m.detail:
            face(y, 15.08, .115, .15, .17, iron, .16)
            face(y, 15.92, .22, .13, .07, "76645c", .44)

    # Garden level. Condense below-grade shop openings above map terrain.
    face(-.02, 0, 6.99, 2.26, .055, "dfcbbc")
    face(-.02, 2.26, 6.99, .14, .135, stone)
    for y, z, w in [(-2.18, .22, 1.49), (0, .04, 1.24)]:
        face(y, z, w, 1.88-z, .07, iron, .055)
        face(y, z+.12, w-.17, 1.65-z, .032, glass("35434a"), .125)
        if m.detail:
            for k in (1, 2):
                face(y, z+k*.51, w-.17, .045, .03, iron, .157)
            face(y, z+.12, .045, 1.65-z, .03, iron, .157)
    for y in (-3.14, .96):
        face(y, 1.82, .11, .11, .24, iron, .055)
        m.column(F+.295, y, 1.86, .115, .19, warm("ffe3a9"), 8)
    # High stone stoop and paneled double door.
    face(2.21, 2.16, 1.69, 3.49, .122, "c3a18a", .055)
    face(2.21, 2.16, 1.36, 3.28, .058, iron, .177)
    face(2.21, 4.87, 1.21, .49, .037, glass("47535c"), .235)
    face(2.21, 5.65, 1.94, .21, .34, "d0b5a1")
    for y in (1.89, 2.53):
        for z in (2.35, 3.54):
            face(y, z, .51, 1.07, .026, trim, .235)
    face(2.21, 0, 1.94, 2.16, .96, "936254", .055)
    for k in range(11):
        face(2.21, 0, 1.94, (11-k)*.18, .267, "b98471", 1.015+k*.267)
    for y in (1.31, 3.11):
        rail((F+.15, y, 2.16), (F+1.015, y, 2.16), .86, 5)
        rail((F+1.015, y, 2.16), (F+3.948, y, .18), .86, 17 if m.detail else 7)
    rail((F+.05,-3.3,0), (F+3.1,-3.3,0), 1.03, 14 if m.detail else 6)
    rail((F+3.1,-3.3,0), (F+3.1,-.65,0), 1.03, 14 if m.detail else 6)
    # Garden-facing sash above and below the rear terrace.
    for x, levels in [(R, [10.12,13.25]), (B, [1.3,5.04])]:
        for z in levels:
            for y in (-2.08, 0, 2.08):
                box(x-.04,y,z,.08,1.22,1.93,trim)
                box(x-.1,y,z+.08,.04,1.04,1.76,room_window("54616b",x,y,z))
                if m.detail:
                    box(x-.14,y,z+.95,.04,1.05,.06,iron)
                    box(x-.1,y,z-.11,.2,1.37,.11,stone)
