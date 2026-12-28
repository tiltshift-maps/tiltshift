"""Paired Fifth Avenue lofts. Local X points out to Fifth, Y uptown."""
from art import brick, glass, metal, room_window

PLACE = dict(name="168 Fifth Avenue", at=[-73.99054953, 40.74081927],
             angle=-28.84, group="building", replace=[[0, 0, 5, 4]],
             view=[14, -.74, 9.7, 20.56, 57, -51], anchor=[15, -.74, 18.6])

iron = metal("393439")
cream = "e9dec7"
ochre = brick("c18a58")
coping = metal("857974")


def frontage(m):
    f = m.wall((17.15, -8.745), (17.15, 7.255))
    # The two wide showrooms below are each three openings above.
    f.panel(8, 0, 15.97, 7.52, cream, .03)
    for x in (.32, 8, 15.68):
        f.box(x, 0, .57, .35, 7.51, cream, .12)
        f.box(x, 0, .59, .38, .43, iron, .12)
        if m.detail:
            for i in range(1, 14):
                f.panel(x, .54*i, .56, .018, "b9ac98", .31)
    for x in (4.16, 11.84):
        f.box(x, 3.38, 7.18, .33, .65, "e1d4bb", .12)
        if m.detail:
            for z in (3.41, 3.92, 4.01):
                f.box(x, z, 7.18, .13, .06, cream, .29)
        f.panel(x, 4.05, 7.17, 3.18, iron, .07)
        for i in range(6):
            u = x+(i-2.5)*1.16
            f.panel(u, 4.18, 1.083, 2.93, room_window("54616a", *f.pt(u, 4.18)), .105)
        f.box(x, 6.28, 7.12, .12, .125, iron, .13)
        f.panel(x, 0, 7.17, 3.4, iron, .06)
    # Shop windows, lobby just right of the middle pier and inset doors.
    for x, w, door in [(2.47, 3.53, False), (5.02, 1.35, True), (6.72, 1.82, False),
                       (9.16, 1.46, True), (10.74, 1.34, True), (13.42, 3.74, False)]:
        z = .17 if door else .49
        d = .09 if door else .17
        pane = room_window("48575f", *f.pt(x, z))
        f.panel(x, z, w, 2.63-z, pane, d)
        f.panel(x, 2.75, w, .53, pane, d)
        if m.detail:
            f.box(x, 2.63, w+.09, .14, .11, iron, .15)
            if door:
                f.box(x+w*.32, .82, .043, .09, 1.12, metal("c5a673"), .19)
                for side in (-1, 1):
                    f.box(x+side*(w/2+.04), 0, .08, .19, 3.36, iron, .15)
            else:
                for i in range(5):
                    f.panel(x, .1+i*.062, w-.08, .023, "675d53", .1)

    for z, h, depth, paint in [(7.21, .24, .38, cream), (7.45, .1, .51, "fcf0d9"),
                               (7.55, .28, .29, "ad7144"), (7.83, .09, .39, "dbab74"),
                               (17.9, .55, .28, ochre), (18.45, .09, .38, coping)]:
        f.box(8, z, 15.95, depth, h, paint)
    for offset in (0, 7.68):
        for x in (2.29, 6.03):
            f.box(x+offset, 7.89, .27, .23, 8.96, ochre, .055)
        for u, n in [(1.35, 2), (4.16, 4), (6.97, 2)]:
            x = offset+u
            w = .785*n
            for j, z in enumerate((8.13, 11.24, 14.46)):
                h = (2.55, 2.36, 2.37)[j]
                f.panel(x, z, w+.13, h+.07, iron, .046)
                tint = room_window(("475462", "586571", "596e83")[j], *f.pt(x, z))
                for k in range(n):
                    f.panel(x+(k-(n-1)/2)*.785, z+.08, .714, h-.105, tint, .08)
                f.panel(x, z+h-.68, w, .096, iron, .115)
                f.box(x, z-.075, w+.19, .32, .105, coping, .032)
                if m.detail:
                    f.box(x, z+h+.06, w+.16, .22, .13, "d29a64", .04)
                    if j:
                        f.panel(x, z-.34, w-.27, .062, "976339", .063)
                        f.panel(x, z-.278, w-.27, .043, "dfab77", .064)


def build(m):
    # CityGML deck breaks over a continuous two-storey base.
    a, b, c, d = (-16.07, -8.65), (17.15, -8.745), (17.15, 7.255), (-16.07, 7.25)
    e, g, h, i = (-4.76, -8.68), (-4.8, -.37), (-12.07, -.38), (-12.07, 7.25)
    j, k = (8.96, -8.72), (6.84, 7.253)
    step = [j, (8.95, -7.07), (7.1, -7.09), (7.09, -1.88), (13.39, -1.91),
            (13.42, 1.53), (10.37, 1.49), (10.42, 1.02), (6.84, 1.04), k]
    common = brick("96755f")
    m.prism([a, b, c, d], 0, 7.6, common, cap=False)
    m.cap([a, e, g, h, i, d], 7.6, "9b9992")
    m.prism([e, b, c, i, h, g], 7.6, 17.9, ochre, cap=False)
    m.cap([b, c]+step[::-1], 17.9, "dcd6ca")
    m.prism([e]+step+[i, h, g], 17.9, 21.7, "b8ad9d", cap="e6e0d6")
    frontage(m)

    for p, q, count, levels in [(d, a, 6, (1, 4.5)), (i, h, 3, (8.4, 11.6, 14.8)),
                                (g, e, 3, (8.4, 11.6, 14.8)), (h, g, 2, (8.4, 11.6, 14.8))]:
        wall = m.wall(p, q)
        for z in levels:
            for r in range(count):
                x = (r+.5)*wall.length/count
                wall.panel(x, z, 1.53, 2.17, iron)
                wall.panel(x, z+.09, 1.34, 1.96, room_window("56646c", *wall.pt(x, z)), .067)
                if m.detail:
                    wall.panel(x, z+1.17, 1.42, .088, iron, .1)
                    wall.box(x, z-.09, 1.7, .26, .1, "cdbda4")

    for p, q, z in [(d, a, 7.6), (i, h, 21.7), (g, e, 21.7), (h, g, 21.7)]:
        w = m.wall(p, q)
        w.box(w.length/2, z, w.length, .19, .26, coping, -.11)
    for y, length in [(-8.54, 8.09), (7.09, 10.25)]:
        m.box(17.14-length/2, y, 17.9, length, .22, .5, "c2b09c")
    # Raised rectangular curb, skylights and ventilation cluster.
    m.box(1, -4.28, 21.7, 4.56, 2.4, 1.45, "aca399", top="ece4d3")
    for x, y, z, width in [(-4, 4, 21.7, 1.8), (11.9, 3.9, 17.9, 2.1),
                            (-9, -4, 7.6, 2.4)]:
        m.box(x, y, z, width, 1.72, .34, coping)
        m.box(x, y, z+.34, width-.22, 1.5, .095, glass("768892"))
        if m.detail:
            m.box(x, y, z+.44, .075, 1.58, .052, cream)
    for x, y, z in [(5.71, 2, 21.7), (5.71, 3.6, 21.7), (5.71, 5.2, 21.7),
                    (9, -3.14, 17.9), (11, -3.14, 17.9)]:
        m.box(x, y, z, 1.35, 1.24, .76, metal("aaa9a1"))
        if m.detail:
            m.column(x, y, z+.76, .43, .09, iron, 10)
            for t in range(4):
                m.box(x+.69, y, z+.14+t*.13, .04, 1, .05, coping)
