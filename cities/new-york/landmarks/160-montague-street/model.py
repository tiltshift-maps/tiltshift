"""Montague Street commercial condominium. Local north faces the church."""
from math import cos, sin, pi, sqrt
from art import brick, metal, room_window, glass

PLACE = dict(name="160 Montague Street", at=[-73.99291135, 40.6941767],
             angle=-19.94, group="building", view=[0, 12.8, 9, 20.95, 53, 190],
             frame=320, detail=58, replace=[[0, 0, 2, 2]])

stone, ivory, honey = "dac8ab", "f3e6cf", "c3a47c"
iron = metal("353636")
zinc = metal("737677")


def build(m):
    # Survey extents rounded to centimetres. Recess the backing at the street.
    b = m.box
    b(0, -10.19, 0, 7.14, 6.12, 8, brick("99796a"), top="c6beb0")
    b(0, 2.93, 0, 7.14, 20.12, 17.3, brick("aa9180"), top="aaa398")

    def front(x, z, w, h, color, face=13.25, back=12.97):
        assert min(w, h, face-back) > 0
        b(x, (face+back)/2, z, w, face-back, h, color)

    # Three continuous vertical reveals, with shallow stone spandrels.
    front(0, 0, 7.12, 6.84, ivory, 13.06)
    for x in (-2.97, 2.97):
        front(x, 6.84, 1.20, 9.08, stone)
    for x in (-.85, .85):
        front(x, 6.84, .36, 9.08, "e7d7bb")
    for x in (-1.7, 0, 1.7):
        for j, z in enumerate((7.1, 10.2, 13.3)):
            front(x, z-.26, 1.34, .23, ivory, 13.21)
            front(x, z-.03, 1.34, 2.16, iron, 13.09)
            front(x, z, 1.17, 2.05, room_window("496071", x, 13.1, z), 13.13, 13.07)
            front(x, z+1.56, 1.21, .09, iron, 13.18, 13.11)
            front(x, z+2.13, 1.34, .71 if j < 2 else .49, stone, 13.16)
            if m.detail:
                front(x, z, .055, 1.56, iron, 13.17, 13.10)
                front(x, z-.11, 1.33, .08, honey, 13.29, 13.19)
                for dx in (-.625, .625):
                    front(x+dx, z+.01, .05, 2.06, zinc, 13.14, 13.08)
                if j == 1:
                    # Abstract curved moulding below the top sills.
                    for i in range(-4, 4):
                        def point(k):
                            return x+k*.117, 13.17, 12.48+.018*k*k
                        m.beam(point(i), point(i+1), .034, honey, 5)

    front(0, 15.92, 7.12, 2.18, stone)
    for z, w, h, depth, tint in (
        (6.35, 7.1, .07, 13.29, honey), (6.57, 7.12, .19, 13.36, stone),
        (6.76, 7.13, .12, 13.49, ivory), (16.51, 7.08, .18, 13.34, honey),
        (16.89, 7.11, .13, 13.44, stone), (17.02, 7.12, .18, 13.55, zinc),
        (18.1, 7.13, .09, 13.34, ivory)):
        front(0, z, w, h, tint)
    if m.detail:
        for i in range(-23, 24):
            front(.147*i, 16.69, .087, .2, ivory, 13.39, 13.22)

    # Recessed shop window, paired side doors and four pilasters.
    front(0, .14, 3.05, .44, honey, 13.22)
    front(0, .58, 3.05, 3.07, glass("40545b"), 13.11)
    for s in (-1, 1):
        x = 2.49*s
        front(x, .04, 1.13, 2.39, iron, 13.12)
        front(x, .29, .88, 1.91, glass("394b50"), 13.16, 13.10)
        front(x, 2.43, 1.13, 1.22, stone, 13.26)
        front(x, 3.65, 2.05, .16, honey, 13.42)
        for u in (1.72, 3.28):
            front(s*u, 0, .43, 3.65, "e6c99f", 13.32)
            if m.detail:
                front(s*u, .04, .50, .17, honey, 13.41, 13.23)
                front(s*u, 2.87, .48, .35, ivory, 13.38, 13.20)
        if m.detail:
            front(x, 2.55, .95, .52, honey, 13.30, 13.24)
            front(x, 2.61, .83, .4, "e6c99f", 13.34, 13.28)
            front(x, 3.22, 2.09, .12, ivory, 13.39)
            front(x, 1.04, .86, .048, iron, 13.20, 13.14)
    if m.detail:
        for x in (-1, 0, 1):
            front(x, .22, .87, .21, iron, 13.26, 13.19)
        front(0, .58, .045, 2.59, honey, 13.16, 13.09)

    def arc(x, z, r, a, y):
        return (x+r*cos(a), y, z+r*sin(a))

    def arch(x, z, radius, outer, count, total, pane, trim):
        for i in range(count):
            a, c = total*i/count, total*(i+1)/count
            p, q = (arc(x, z, radius, t, 13.14) for t in (a, c))
            m.tri((x, 13.14, z), q, p, pane)
            for r, y, R, Y, color in (
                    (radius, 13.12, radius, 13.33, honey),
                    (radius, 13.33, outer, 13.33, trim),
                    (outer, 13.33, outer, 13.04, stone)):
                m.quad(arc(x,z,r,a,y), arc(x,z,r,c,y),
                       arc(x,z,R,c,Y), arc(x,z,R,a,Y), color)

    arch(0, 3.65, 1.49, 1.81, 24 if m.detail else 12, pi, glass("536468"), ivory)
    front(0, 5.21, .31, .47, stone, 13.43, 13.24)
    for i in range(-3, 4):
        x = i*.34
        front(x, 3.65, .043, sqrt(1.49**2-x*x), stone, 13.2, 13.12)
    if m.detail:
        front(0, 4.36, 2.61, .043, stone, 13.23, 13.13)
        for x in (-2.59, 2.59):
            arch(x, 5.02, .39, .46, 20, 2*pi, stone, ivory)

    # Folded dark canvas with a vertical valance.
    shade = "394353"
    m.quad((-1.46,13.05,3.63), (-1.46,14.36,3.08),
           (1.46,14.36,3.08), (1.46,13.05,3.63), shade)
    front(0, 2.84, 2.92, .24, shade, 14.36, 14.28)
    for s in (-1, 1):
        m.beam((s*1.4,13.04,2.91), (s*1.4,14.33,3), .035, iron)

    for y, z0, floors in ((-7.13, 8.7, 3), (-13.25, 1.05, 2)):
        for i in range(floors):
            z = z0+3.1*i
            for x in (-2, 0, 2):
                b(x, y, z, 1.16, .14, 1.81, room_window("48606a", x, y, z))
                if m.detail:
                    b(x, y-.035, z-.12, 1.36, .29, .12, stone)
                    b(x, y-.07, z+.94, 1.19, .07, .07, iron)

    # Roof edge, east dogleg and plant.
    for x in (-3.48, 3.48):
        b(x, 2.93, 17.3, .18, 20.12, .46, stone)
    b(0, -7.04, 17.3, 6.78, .18, .46, stone)
    m.prism([(.39,-3), (3.57,-3), (3.57,2.89), (1.66,2.89),
             (1.66,1.41), (.39,1.41)], 17.3, 22, "928578", cap="cfc5b4")
    b(0, 10.28, 17.3, 5, 1.24, .43, iron)
    for x in (-1.83, -.64, .55, 1.74):
        b(x, 10.28, 17.73, 1.09, 1, 1.36, "bcbcb5")
        if m.detail:
            b(x, 10.78, 17.91, .87, .09, 1, zinc)
            for j in range(6):
                b(x, 10.83, 18+j*.15, .81, .055, .043, iron)
            m.column(x, 10.28, 19.09, .38, .07, iron, 12)
    for x, y in ((-1.53, 4), (-1.67, -4.72)):
        b(x, y, 17.3, 1.57, 2.28, .28, zinc)
        b(x, y, 17.58, 1.37, 2.08, .17, glass("869799"))
    b(.3, -9, 8, 5.5, .53, .42, "978877")
