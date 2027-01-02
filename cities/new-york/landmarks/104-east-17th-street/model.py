"""No. 104. Local north points across 17th Street, east towards Irving Place."""
from math import sin, cos, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="104 East 17th Street", group="building",
             at=[-73.98844983, 40.73613796], angle=-29.05955,
             replace=[[0, 0, 1.5, 1.5]], view=[0, 9.8, 6.95, 20.8, 39, -143], frame=340)

W, E, F, J = -3.803, 4.299, 10.235, -4.084
stone, light, shade = "b5a99a", "e3d6bc", "80766c"
iron, bronze = metal("292930"), metal("ad9160")
brown, sandstone = "87574a", "a4705c"
slate = metal("58575a")


def build(m):
    # The rear addition stops short of the east party wall.
    rear = [(W, -10.505), (-1.966, -11.617), (1.344, -11.617),
            (2.567, -10.384), (2.567, J), (W, J)]
    plan = rear[:5] + [(E, J), (E, F), (W, F)]
    m.prism(plan, 0, 8, brick("a96049"), cap=False)
    m.cap(rear, 8, "817d78")
    main = [(W, J), (E, J), (E, F), (W, F)]
    m.prism(main, 8, 12.83, brick("a96049"), cap="555459")
    # Parapets and a small roof service cluster along the rear of the high deck.
    for x in (W+.105, E-.105):
        m.box(x, (F+J)/2, 12.83, .21, F-J, .48, "92604f", top=stone)
    m.box(.248, J+.11, 12.83, E-W-.42, .22, .44, "855042", top=stone)
    m.box(.248, F-.14, 12.83, E-W-.42, .28, .77, "955646", top=shade)
    m.box(1.52, -2.21, 12.83, 1.12, 2.84, .77, "927365")
    m.box(1.52, -2.21, 13.60, 1.26, 2.96, .13, stone)
    for x, y, z in [(2.97, -1.75, 12.83), (.58, -7.6, 8)]:
        m.box(x, y, z, 1.12, 1.45, .23, slate)
        m.box(x, y, z+.23, .91, 1.24, .15, glass("87989c"))
        if m.detail:
            for dy in (-.32, 0, .32):
                m.box(x, y+dy, z+.38, .93, .045, .04, stone)
    if m.detail:
        for y in (-3, -2.22, -1.43):
            m.column(1.52, y, 13.73, .18, .15, brown, 8, cap=iron)
        for x in (-1.5, -1):
            m.column(x, -2.7, 12.83, .115, .49, slate, 8)
    # Inferred service windows facing the yard, including the two facets.
    for a, b in zip(rear, rear[1:5]):
        wall = m.wall(a, b)
        count = 2 if wall.length > 3 else 1
        for z in (1.55, 5.14):
            for i in range(count):
                s = wall.length*(i+.5)/count
                wall.panel(s, z, 1, 1.77, room_window("536472", *wall.pt(s, z)))
                if m.detail:
                    wall.box(s, z-.1, 1.16, .17, .1, stone)
                    wall.panel(s, z+.84, 1, .07, shade, .06)
    back = m.wall(main[0], main[1])
    for s in (1.45, 4.04, 6.64):
        back.panel(s, 9.64, 1.18, 2, room_window("55616b", *back.pt(s, 9.64)))
        if m.detail:
            back.box(s, 9.52, 1.34, .18, .12, stone)
            back.panel(s, 10.6, 1.18, .08, light, .06)

    def trim(x, z, w, h, d, paint):
        m.box(x, F+d/2, z, w, d, h, paint)

    def pane(x, z, w, h, paint, d):
        assert w > 0 and h > 0
        m.quad((x+w/2, F+d, z), (x-w/2, F+d, z),
               (x-w/2, F+d, z+h), (x+w/2, F+d, z+h), paint)

    def fan(x, z, r, rise, d, paint, n=10):
        points = [(x+r*cos(pi*i/n), F+d, z+rise*sin(pi*i/n)) for i in range(n+1)]
        for a, b in zip(points, points[1:]):
            m.tri((x, F+d, z), a, b, paint)
        return points

    trim(.248, 0, E-W, 1.62, .085, brown)
    trim(.248, 1.62, E-W, .12, .12, sandstone)
    bays = (-2.12, .32, 2.76)
    for x in bays:
        for z, h in ((.12, 1.12), (2.51, 2.46), (6.35, 2.32), (10.01, 1.89)):
            if x == bays[2] and z < 6:
                continue
            base = z < 1
            d = .11 if base else .025
            pane(x, z, 1.31, h, light, d)
            pane(x, z+.08, 1.15, h-.16, room_window("617786", x, F, z+.9), d+.025)
            pane(x, z+h/2, 1.18, .064, light, d+.045)
            if base:
                for i in range(-3, 4, 1 if m.detail else 2):
                    m.box(x+i*.175, F+.19, z, .035, .04, h, iron)
                continue
            trim(x, z-.12, 1.54, .12, .19, stone)
            head = z+h
            trim(x, head, 1.56, .19, .17, shade)
            trim(x, head+.19, 1.74, .115, .26, stone)
            if m.detail:
                for side in (-1, 1):
                    trim(x+side*.698, head-.16, .115, .16, .13, stone)
                trim(x, head+.115, 1.61, .06, .21, light)
            if z < 3:
                pts = fan(x, head+.305, .84, .46, .115, "65564a", 2)
                for a, b in zip(pts, pts[1:]):
                    m.beam(a, b, .092, stone, 6)
                trim(x, 1.78, 1.54, .29, .32, iron)
                if m.detail:
                    fan(x, head+.33, .46, .21, .14, stone, 2)
            if m.detail and z == 6.35:
                for side in (-1, 1):
                    trim(x+side*.55, z, .032, .36, .145, iron)
                for dz in (.14, .3):
                    m.box(x, F+.14, z+dz, 1.12, .035, .026, iron)
    if m.detail:
        trim(.32, 10.02, .73, .39, .39, light)
        pane(.32, 10.07, .62, .29, slate, .41)
        m.column(-3.44, F+.13, 0, .07, 13.38, metal("583732"), 8)

    # Entablature with three recessed fields and four stepped consoles.
    trim(.245, 12.325, 7.64, .17, .25, stone)
    trim(.245, 12.495, 7.64, .85, .14, shade)
    for x in (-3.36, -.90, 1.54, 3.98):
        trim(x, 12.495, .21, .46, .34, stone)
        trim(x, 12.955, .24, .39, .58, stone)
    trim(.245, 13.345, 7.77, .295, .64, shade)
    trim(.245, 13.64, 7.87, .15, .75, light)
    trim(.245, 13.79, 7.9, .11, .79, slate)
    if m.detail:
        for i in range(39):
            m.box(.245+(i-19)*.197, F+.65, 13.37, .103, .09, .22, light)
        for x in bays:
            for i in range(-5, 6):
                trim(x+i*.1, 12.65+.009*i*i, .098, .087, .19, stone)

    # Raised brownstone portal, transom, panelled door and high stoop.
    door = 2.76
    trim(door, 1.6, 1.58, 3.48, .095, iron)
    pane(door, 1.66, .96, 2.53, "3b393a", .12)
    fan(door, 4.32, .61, .37, .14, glass("958364"))
    fan(door, 3.57, .33, .31, .14, glass("6d818a"))
    pane(door, 3.32, .66, .25, glass("6d818a"), .14)
    pane(door, 1.67, .93, .22, bronze, .15)
    for side in (-1, 1):
        x = door+side*.933
        trim(x, 1.60, .34, 3.26, .405, sandstone)
        trim(x, 4.86, .43, .22, .49, brown)
        if m.detail:
            pane(door+side*.217, 2, .33, 1.08, iron, .15)
            pane(door+side*.217, 2.06, .23, .96, "473e39", .17)
    trim(door, 5.08, 2.23, .5, .44, brown)
    trim(door, 5.58, 2.41, .14, .55, sandstone)
    fan(door, 5.72, 1.16, .315, .38, sandstone)
    m.box(door, F+.47, 0, 2.26, .94, 1.6, brown)
    for i in range(7):
        m.box(door, F+1.09+i*.30, 0, 2.26, .30, (7-i)*.2, sandstone)
    for side in (-1, 1):
        x = door+side*.992
        m.box(x, F+2.84, .2, .32, .4, .56, brown)
        m.box(x, F+2.84, .76, .13, .13, .75, iron)
        m.beam((x, F+.35, 2.46), (x, F+.94, 2.46), .051, iron)
        m.beam((x, F+.94, 2.46), (x, F+2.84, 1.48), .053, iron)
        for i in range(0, 6, 1 if m.detail else 2):
            m.box(x, F+1.05+i*.3, (7-i)*.2, .052, .052, 1.06+i*.045, iron)
    for z in (.17, .93):
        m.box(-.99, F+1.93, z, 5.34, .06, .058, iron)
        for x in (-3.63, 1.65):
            m.box(x, F+.965, z, .06, 1.93, .058, iron)
    for i in range(0, 31, 1 if m.detail else 3):
        m.box(-3.63+i*.176, F+1.93, 0, .037, .037, 1.09, iron)
    for x in (-3.63, 1.65):
        for i in range(1, 10, 1 if m.detail else 3):
            m.box(x, F+.193*i, 0, .037, .037, 1.09, iron)
