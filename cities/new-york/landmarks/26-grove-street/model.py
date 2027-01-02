"""26 Grove. Local north is the outward normal of the street elevation."""
from math import sin, cos, pi
from art import brick, glass, metal, room_window, window

PLACE = dict(name="26 Grove Street", at=[-74.00497079, 40.7324193],
             group="building", angle=23.2943, replace=[[0, 0, 1, 1]],
             view=[0, 11.6, 10.5, 20.04, 36, 164])

Y = 11.743
IRON = metal("292831")
STONE = "d6c4a9"
ROOF = "484650"
SASH = "392f30"
BAYS = [-6.88, -5.02, -3.34, -1.12, 1.12, 3.34, 5.02, 6.88]


def envelope(m):
    # The short east indentation is only needed below the adjoining roof.
    plan = [(-5.538, -14.025), (5.599, -14.025), (5.6, 3.859),
            (8.158, 3.859), (8.159, Y), (-8.242, Y), (-8.242, 3.807),
            (-5.741, 3.807), (-5.741, -.814), (-4.925, -.814),
            (-4.925, -2.567), (-5.537, -2.567)]
    base = plan[:3] + [(7.916, 3.859), (7.926, 8.71), (8.158, 8.71)] + plan[4:]
    red = brick("995646")
    m.prism(base, 0, 15.48, red, cap=False)
    m.prism(plan, 15.48, 22, red, cap=ROOF)
    m.quad((7.916, 3.859, 15.48), (7.926, 8.71, 15.48),
           (8.158, 8.71, 15.48), (8.158, 3.859, 15.48), red)
    for a, b in zip(plan, plan[1:] + plan[:1]):
        w = m.wall(a, b)
        w.box(w.length/2, 22, w.length, .18, .49, red, -.09)
        w.box(w.length/2, 22.49, w.length, .2, .1, "aa998b", -.09)
    m.box(-.04, Y+.04, 22.28, 16.36, .32, .13, SASH)
    m.box(-.04, Y+.07, 22.41, 16.37, .39, .08, "877568")

    # Re-register the stepped service core with the footprint's small notch.
    core = [(-4.86, -2.49), (-1.07, -2.43), (-1.07, -1.01),
            (.16, -1), (.16, .1), (2.06, .1), (2.06, .86), (2.8, .87),
            (2.76, 2.52), (.16, 2.48), (.14, .38), (-5.71, .38),
            (-5.73, -.8), (-4.86, -.8)]
    # Keep service wall inside the light well.
    m.prism(core, 22, 24.57, brick("754639"), cap=False)
    m.prism(core, 24.57, 24.7, "837974", cap="393840")
    m.box(-2.65, .39, 22, 1.05, .1, 2.1, metal("696469"))
    for x, y in [(2.24, 7.5), (-3.68, -8.62)]:
        m.box(x, y, 22, .81, 1.32, .55, "89817b")
        m.box(x, y, 22.55, .92, 1.42, .11, "b9b4a9")
        m.column(x, y, 22.66, .25, .44, IRON, 8)
        m.column(x, y, 23.1, .31, .09, "918d83", 8)
    if m.detail:
        for x, y in [(-3.7, 8), (4.3, -10), (3.3, -4), (1, -11), (-2, -3.1)]:
            m.column(x, y, 22, .095, .47, "99928c", 6)


def glazing(m, wall, bays, street=False):
    for level in range(6):
        z = 1.47 + 3.43*level
        for i, s in enumerate(bays):
            if street and not level and i in (3, 4):
                continue
            if street and not level and i == 7:
                wall.box(s, .04, 1.1, .13, 2.48, SASH)
                wall.panel(s, .07, .92, 2.3, IRON, .09)
                for j in range(-3, 4):
                    wall.panel(s+j*.115, .1, .035, 2.22, "74675b", .12)
                continue
            pane = room_window(("627887", "526370", "788891")[(i+level)%3],
                               *wall.pt(s, z))
            if m.detail or street:
                wall.box(s, z-.06, 1.16, .105, 1.93, SASH)
                wall.panel(s, z, 1.01, 1.79, pane, .083)
                wall.panel(s, z+.86, 1.03, .065, SASH, .113)
                wall.box(s, z-.15, 1.29, .24, .1, STONE, .045)
            else:
                wall.panel(s, z, 1.09, 1.84, pane)
            if street and m.detail:
                wall.box(s, z+1.87, 1.28, .12, .22, brick("814333"))
                for d in (-.25, 0, .25):
                    wall.panel(s+d, z+.92, .024, .87, SASH, .117)
                wall.panel(s, z+1.36, 1, .025, SASH, .119)
                if level == 0:
                    wall.panel(s, .19, 1.12, .59, IRON)
                    for j in range(-3, 4):
                        wall.panel(s+j*.135, .19, .034, .59, "796656", .07)
                        wall.panel(s+j*.135, z, .033, 1.8, IRON, .14)
            if street and (i, level) in {(3, 1), (3, 3), (3, 4), (6, 2), (2, 5), (1, 0)}:
                wall.box(s, z, .77, .48, .47, "c1bcb1", .23)
                if m.detail:
                    wall.panel(s, z+.06, .64, .34, "74777a", .49)


def portal(m):
    m.box(0, Y+.21, 0, 2.59, .58, .17, "aa9987")
    m.box(0, Y, .17, 2.94, .28, 3.28, "e1d4bc")
    m.box(0, Y, 3.45, 2.14, .29, .31, "e1d4bc")
    for sign in (-1, 1):
        for z in (.82, 1.94, 3.06):
            m.box(sign*1.58, Y, z, .28, .24, .35, STONE)
        x = sign*.485
        m.box(x, Y+.16, .17, .96, .13, 2.32, "532e22")
        m.box(x, Y+.23, 1.53, .63, .05, .72, glass("857961"))
        m.box(x, Y+.228, .19, .87, .045, .23, metal("b38a4e"))
        if m.detail:
            m.box(x, Y+.22, .54, .67, .057, .84, "42231e")
            m.box(sign*.13, Y+.27, .94, .055, .11, .38, "d9ab60")
        x = sign*1.23
        m.box(x, Y+.22, 2.41, .11, .23, .11, IRON)
        m.column(x, Y+.31, 2.12, .096, .34, window("f3d49b"), 6, upper=.15)
        m.column(x, Y+.31, 2.46, .18, .15, IRON, 6, upper=.04)
    for j in range(10):
        def arc(k):
            return (.97*cos(k*pi/10), Y+.211, 2.49+.4*sin(k*pi/10))
        m.tri((0, Y+.211, 2.49), arc(j+1), arc(j), window("eac483"))
        m.wire(arc(j), arc(j+1), .053, SASH)
    m.box(0, Y+.21, 2.48, .066, .08, .41, SASH)


def escapes(m, center):
    def rod(a, b, radius=.029):
        m.wire(a, b, radius, IRON)
    left, right = center-1.78, center+1.78
    for floor in range(5):
        z = 4.45+floor*3.43
        m.box(center, Y+.55, z-.11, 3.56, 1.18, .11, IRON)
        for x in (left, right):
            rod((x, Y, z+.94), (x, Y+1.1, z+.94), .043)
            rod((x, Y, z-.78), (x, Y+1.05, z-.06), .046)
            rod((x, Y+.55, z), (x, Y+.55, z+.94))
        rod((left, Y+1.1, z+.94), (right, Y+1.1, z+.94), .046)
        count = 18 if m.detail else 6
        for j in range(count+1):
            x = left+3.56*j/count
            rod((x, Y+1.1, z), (x, Y+1.1, z+.94))
        if floor < 4:
            run = (1 if center > 0 else -1)*1.2
            for dy in (.32, .91):
                rod((center-run, Y+dy, z), (center+run, Y+dy, z+3.43), .074)
            rod((center-run, Y+.91, z+.9), (center+run, Y+.91, z+4.33), .043)
            for j in range(1, 13):
                x = center+run*(j/6-1)
                h = z+3.43*j/12
                rod((x, Y+.32, h), (x, Y+.91, h), .054)
                if j%3 == 0:
                    rod((x, Y+.91, h), (x, Y+.91, h+.9))
    x = center - (1.35 if center > 0 else -1.35)
    for d in (-.26, .26):
        rod((x+d, Y+1.12, 1.91), (x+d, Y+1.12, 4.45), .039)
    for i in range(8):
        rod((x-.26, Y+1.12, 1.96+.32*i), (x+.26, Y+1.12, 1.96+.32*i))


def build(m):
    envelope(m)
    front = m.wall((0, Y), (-8.242, Y))
    glazing(m, front, BAYS, True)
    glazing(m, m.wall((-5.538, -14.025), (5.599, -14.025)),
            [.96, 2.82, 4.42, 6.66, 8.27, 10.15])
    glazing(m, m.wall((5.599, -14.025), (5.6, 3.859)),
            [1.46, 3.23, 5.82, 8.32, 10.13, 13.61, 16.21])
    glazing(m, m.wall((-5.537, -2.567), (-5.538, -14.025)), [1.31, 3.62, 5.4, 8.12, 10])
    glazing(m, m.wall((-5.741, 3.807), (-5.741, -.814)), [1.13, 3.1])
    portal(m)
    for center in (-4.58, 4.58):
        escapes(m, center)
    if m.detail:
        # Clinker headers, staggered between openings and above the lintels.
        for j in range(52):
            for i in range(6):
                x = ((i*47+j*31+17*j*j+7*i*j)%157-78)*.1
                h = .36+j*.414
                if abs(x)<1.89 and h<3.88 or min(abs(x-b) for b in BAYS)<.7:
                    continue
                m.box(x, Y, h, .154, .176, .108, ("553433", "683932", "784438")[(i+j)%3])
