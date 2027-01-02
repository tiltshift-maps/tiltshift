"""Montague Street, looking south. The positive x bay is over the bistro."""
from art import ashlar, brick, glass, metal, room_window

F = 8.45209
R = -8.45240
outline = [(-3.67489, R), (3.68319, R), (3.67586, F), (-3.68223, F)]
PLACE = dict(name="118 Montague Street", at=[-73.99476253, 40.69473306],
             group="building", angle=-20.055717, view=[0, 6, 9, 20.5, 58, -146],
             replace=[[0, 0, 2, 2]],
             buildingCut=[[(-3.6748, R), (-3.20, R), (-3.20, 7.68), (-3.6818, 7.68)]])

iron = metal("343237")
copper = metal("484345")
sand = "c09072"
shade = "82594a"
trim = "ac775e"
bays = (-2.35, 0, 2.35)


def build(m):
    # The two intermediate cadastral vertices fall on the party lines.
    m.cap(outline, 17.32, "cbc6bb")
    for i, a in enumerate(outline):
        b = outline[(i+1) % 4]
        face = ashlar("ae7d66") if i == 2 else brick("926151")
        m.quad((*a, 0), (*b, 0), (*b, 17.32), (*a, 17.32), face)

    def front(x, z, w, h, d, color, inset=-.04):
        m.box(x, F+(d+inset)/2, z, w, d-inset, h, color)

    def ledge(x, z, w, d):
        front(x, z, w, .12, d, trim)
        if m.detail:
            front(x, z+.12, w+.09, .065, d+.065, sand)
            front(x, z-.07, w-.12, .07, d-.055, shade)

    for x in bays:
        # Glazing, dark sash, raised jambs and console-supported hoods.
        for z, h in ((3.12, 2.92), (7.54, 2.17), (11.19, 1.94), (14.99, 1.39)):
            attic = z > 14
            w = 1.25 if z < 4 else 1.13
            front(x, z-.08, w+.16, h+.16, .073, iron)
            front(x, z, w, h, .118, room_window("415666", x, F, z+.2))
            for s in (-1, 1):
                j = x+s*(w/2+.15)
                front(j, z-.09, .14, h+.22, .19, trim)
                if m.detail:
                    front(j+s*.045, z, .05, h, .225, sand, .16)
                if not attic:
                    front(j, z+h-.09, .21, .24, .29, trim)
                    if m.detail:
                        front(j, z+h+.08, .25, .09, .35, sand)
                        front(j, z+h-.17, .18, .08, .25, shade)
            if attic:
                front(x, z+h+.08, w+.44, .11, .19, sand)
            else:
                front(x, z+h+.15, 1.74, .17, .33, trim)
                ledge(x, z+h+.32, 1.91, .43)
            if 4 < z < 14:
                ledge(x, z-.22, 1.71, .33)
            front(x, z+h*(.74 if z < 4 else .49), w, .061, .156, iron, .091)
            if m.detail:
                front(x, z, .047, h, .164, iron, .10)
                if z < 4:
                    for k in (-.38, .38):
                        front(x+k, z, .035, h, .149, iron, .09)
                    for k in (.8, 1.58):
                        front(x, z+k, w, .04, .145, iron, .09)

            if m.detail and (x, z) in ((2.35, 7.54), (0, 14.99)):
                front(x, z, .48, .36, .43, "afa696", .08)
                for k in range(4):
                    front(x, z+.054+k*.068, .37, .036, .46, copper, .40)

        if x >= 0:
            # Segmental shop openings and two shallow iron balconies.
            front(x, .03, 1.48, 1.88, .079, iron)
            front(x, .14, 1.26, 1.72, .126, room_window("324450", x, F, .94))
            front(x, .08, .073, 1.84, .17, iron)
            front(x, 1.51, 1.31, .065, .18, iron, .10)
            if m.detail:
                front(x+.13, .73, .043, .4, .205, sand, .11)
                front(x, .11, 1.33, .18, .19, copper, .09)
            for i in range(8):
                a, b = i/4-1, (i+1)/4-1
                def arch(t, rise):
                    return (x-.74*t, F+.078, 1.90+rise*(1-t*t))
                m.quad(arch(a, 0), arch(b, 0), arch(b, .21), arch(a, .21), iron)
            ledge(x, 2.51, 1.94, .72)
            for s in (-1, 1):
                front(x+s*.76, 2.12, .14, .39, .38, shade)
                front(x+s*.86, 3.38, .065, .066, .66, iron)
            front(x, 3.38, 1.79, .066, .68, iron, .59)
            n = 12 if m.detail else 4
            for i in range(n+1):
                front(x-.86+1.72*i/n, 2.63, .049, .75, .655, iron, .601)
            if m.detail:
                front(x, 2.79, 1.76, .043, .67, iron, .58)
                front(x, 3.27, 1.75, .04, .67, iron, .58)
        else:
            # West entrance, grille and a deeper stone canopy with paired consoles.
            front(x, 0, 1.61, 2.29, .096, iron)
            front(x, .12, 1.33, 2, .14, glass("292733"))
            front(x, 0, .085, 2.19, .197, iron)
            for s in (-1, 1):
                j = x+s*.99
                front(j, 0, .32, 2.52, .27, trim)
                for k in range(3):
                    front(j, 1.89+k*.2, .34, .20, .39+.14*k, sand if k==2 else shade)
                if m.detail:
                    for k in range(1, 6):
                        front(x+s*k*.113, .17, .032, 1.91, .18, iron, .11)
                    for k in range(4):
                        front(j, k*.45, .36, .41, .32, sand)
            front(x, 2.29, 1.63, .2, .24, shade)
            front(x, 2.49, 2.46, .27, .78, trim)
            ledge(x, 2.76, 2.56, .85)
            front(x, 2.88, 2.32, .37, .43, shade)
            front(x, 3.25, 2.46, .09, .55, sand)

    # Deep modillion course under the attic and a second pressed-metal crown.
    for z, depth in ((13.86, .72), (16.93, .53)):
        front(0, z, 7.30, .18, .24, copper)
        front(0, z+.18, 7.31, .39, .31, iron)
        front(0, z+.57, 7.35, .17, depth, copper)
        front(0, z+.74, 7.35, .11, depth+.05, iron)
        for i in range(15):
            front((i-7)*.486, z+.27, .19, .30, depth-.08, copper, .27)
        if m.detail:
            for i in range(39):
                front((i-19)*.182, z+.09, .09, .14, .36, shade, .19)
            front(0, z+.64, 7.32, .05, depth+.07, "73635b", depth-.05)

    # Restrained yard elevation. Window positions here are conjectural.
    for x in bays:
        for z in (.58, 3.68, 7.56, 11.18, 14.91):
            h = 1.52 if z > 14 or z < 1 else 1.94
            m.box(x, R-.035, z, 1.13, .12, h, room_window("50616b", x, R, z+.8))
            m.box(x, R-.06, z-.14, 1.41, .27, .14, sand)
            if m.detail:
                m.box(x, R-.067, z+h, 1.38, .23, .18, trim)
                m.box(x, R-.097, z+h/2, 1.16, .075, .06, iron)
                for s in (-1, 1):
                    m.box(x+.59*s, R-.045, z, .074, .18, h, shade)

    for s in (-1, 1):
        m.box(3.55*s, 0, 17.32, .22, 16.90, .29, shade, top="d3c6b4")
    m.box(0, -8.34, 17.32, 6.88, .21, .23, shade, top="d3c6b4")
    m.box(0, 8.29, 17.32, 6.88, .32, .46, copper)
    for x, y, w, d in ((-2.63, -.8, 1.26, 2.25), (.73, -3.11, .92, 1.18)):
        m.box(x, y, 17.32, w, d, .32, "847c72", top="b0a997")
        m.box(x, y, 17.64, w-.17, d-.17, .09, glass("58646a"))
        if m.detail:
            m.box(x, y, 17.73, w-.16, .063, .045, copper)
            m.box(x, y, 17.73, .064, d-.16, .045, copper)
