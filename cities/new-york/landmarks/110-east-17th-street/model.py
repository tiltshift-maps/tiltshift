"""Young house. Local +Y looks out over East 17th, +X toward the Fanwood."""
from art import brick, glass, lit, metal, room_window

PLACE = dict(name="110 East 17th Street", group="building",
             at=[-73.98821226, 40.73602875], angle=-29.0568,
             replace=[[0, 0, 2, 2]], view=[0, 9.8, 8.1, 20.47, 44, -145])

F = 11.089
IRON = metal("27282c")
STONE = "b4795b"
SHADE = "68443b"
LIP = "c38d6c"
WOOD = "533538"
BAYS = (-2.32, 0, 2.32)


def build(m):
    box = m.box
    box(0, 0, 0, 7.476, 2*F, 16.82, brick("865649"), top="676263")
    front = m.wall((3.738, F), (-3.738, F))
    back = m.wall((-3.738, -F), (3.738, -F))
    front.panel(3.738, 0, 7.476, 2.52, SHADE, .012)
    front.panel(3.738, 2.52, 7.476, 14.24, "956451", .012)

    # The shallow arch flattens toward the middle. Layer each stepped reveal
    # from the stone face inward in color, with separate planes for the sash.
    def segment(x, z, w, h, rise, color, depth):
        front.panel(3.738-x, z, w, h-rise, color, depth)
        n = 6 if m.detail else 2
        foot = (x, F+depth, z+h-rise)
        def point(i):
            t = 1-2*i/n
            return x+t*w/2, F+depth, z+h-rise*t*t
        for j in range(n):
            m.tri(foot, point(j), point(j+1), color)

    rows = ((.34, 1.46), (2.7, 3.18), (7.08, 2.59),
            (10.72, 2.16), (13.81, 1.54))
    for level, (z, h) in enumerate(rows):
        for i, x in enumerate(BAYS):
            back.panel(3.738+x, z, 1.32, h, WOOD)
            back.panel(3.738+x, z+.09, 1.1, h-.18,
                       room_window("53626a", x, -F, z+.5*h), .065)
            if m.detail:
                back.panel(3.738+x, z+h*.53, 1.15, .07, IRON, .09)
                box(x, -F, z-.1, 1.48, .36, .12, SHADE)
            if i == 0 and level < 2:
                continue
            w = 1.25 if level == 1 else 1.14
            s = 3.738-x
            if level:
                segment(x, z-.06, w+.53, h+.34, .22, STONE, .052)
            segment(x, z, w+.14, h+.08, .14, IRON, .084)
            segment(x, z+.09, w, h-.1, .12,
                    room_window("53707a", x, F, z+.4*h), .112)
            front.panel(s, z+.52*h, w+.04, .073, IRON, .14)
            if level >= 2:
                box(x, F+.12, z-.13, w+.6, .36, .14, LIP)
                for dx in (-.68, .68):
                    box(x+dx, F+.09, z-.35, .22, .3, .22, STONE)
            if m.detail:
                if level == 0:
                    for j in range(-3, 4):
                        box(x+.15*j, F+.17, z, .03, .04, h-.06, IRON)
                if level == 1:
                    front.panel(s, z+h-.55, w, .08, IRON, .15)
                if (level, i) in ((2, 2), (3, 1), (1, 2)):
                    box(x-.11, F+.26, z+.04, .58, .47, .39, "b4afa1")
                    for j in range(4):
                        front.panel(s+.11, z+.11+j*.074, .46, .04, IRON, .51)

    # A deep, dark vestibule with a fanlight and a heavy scroll hood.
    door = -2.32
    segment(door, 2.52, 2.16, 3.72, .26, LIP, .057)
    segment(door, 2.52, 1.78, 3.47, .21, "281e20", .09)
    front.panel(6.058, 2.53, 1.24, 2.64, "17282c", .12)
    segment(door, 4.34, .78, .43, .38, glass("98704b"), .16)
    front.panel(6.058, 5.22, 1.17, .32, glass("ac8554"), .14)
    for sign in (-1, 1):
        box(door+sign*.82, F+.15, 4.92, .16, .27, .29, lit("ffc878"))
        if m.detail:
            front.panel(6.058+sign*.25, 2.78, .39, 1.4, "243639", .15)
            box(door+sign*.96, F+.09, 2.52, .19, .28, 3.39, STONE)
        for j in range(4):
            box(door+sign*(.16+.28*j), F+.16, 6.04-.045*j*j,
                .28, .48, .31, SHADE)
            if m.detail:
                m.beam((door+sign*(.22+.29*j), F+.4, 6.21-.04*j*j),
                       (door+sign*(.22+.29*j), F+.52, 6.21-.04*j*j),
                       .16-.026*j, STONE, 8)
    box(door, F+.21, 5.95, .32, .59, .58, LIP)

    # Landing, straight flight, two iron rails and turned terminal posts.
    box(door, F+.33, 0, 2.2, .66, 2.52, "886452")
    for j in range(11):
        box(door, F+.75+.18*j, 0, 2.2, .18, (11-j)*.21, "aa8672")
    for x in (door-.99, door+.99):
        m.beam((x, F+.12, 3.34), (x, F+.66, 3.34), .053, IRON)
        m.beam((x, F+.66, 3.34), (x, F+2.56, 1.12), .053, IRON)
        for j in range(0, 11, 1 if m.detail else 3):
            box(x, F+.67+.18*j, 2.26-.21*j, .065, .065, 1.08, IRON)
        box(x, F+.18, 2.52, .09, .09, .86, IRON)
        m.column(x, F+2.56, .21, .14, .97, IRON, 8)
        if m.detail:
            for z, r in ((.22, .20), (.36, .17), (1.08, .18), (1.18, .09)):
                m.column(x, F+2.56, z, r, .1, IRON, 8)

    # Twin parlor windows share an iron gallery above the fenced areaway.
    box(1.16, F+.59, 2.33, 4.44, 1.18, .24, STONE)
    for x in (-.75, 1.16, 3.07):
        box(x, F+.45, 1.98, .28, .92, .35, SHADE)
    for y, z, height in ((1.1, 2.57, .85), (1.54, 0, 1.03)):
        box(1.16, F+y, z+height, 4.36, .11, .087, IRON)
        n = (20 if y < 1.4 else 28) if m.detail else 10
        for j in range(n+1):
            x = -.96+4.24*j/n
            r = .055 if y < 1.4 else .029
            if j in (0, n//2, n):
                r = .079
            box(x, F+y, z, 2*r, 2*r, height, IRON)
            if y < 1.4 and m.detail:
                m.column(x, F+y, z+.07, .09, .5, IRON, 6, upper=.048)
                m.column(x, F+y, z+.62, .047, .22, IRON, 6, upper=.1)
        if y < 1.4:
            for x in (-.96, 3.28):
                box(x, F+.53, z+height, .08, 1.06, .087, IRON)
                box(x, F+.12, z, .1, .1, height, IRON)
    if m.detail:
        for x in (.38, 1.26, 2.71):
            box(x, F+1.08, 2.58, .57, .36, .26, "47512f")
            m.beam((x, F+1.23, 2.76), (x+.14, F+1.34, 1.94), .11, "708338", 6, .035)

    # Continuous cornice alignment with the paired house to the west.
    for z, depth, h, c in ((15.86, .32, .16, SHADE), (16.02, .21, .44, WOOD),
                            (16.46, .52, .19, SHADE), (16.65, .69, .17, WOOD)):
        box(0, F+depth/2, z, 7.47, depth, h, c)
    for x in (-3.53, -1.19, 1.15, 3.49):
        box(x, F+.24, 15.77, .26, .53, .69, SHADE)
        if m.detail:
            box(x, F+.31, 16.28, .4, .58, .18, STONE)
            m.column(x, F+.37, 15.64, .09, .13, WOOD, 8, upper=.14)

    for sign in (-1, 1):
        box(sign*3.63, 0, 16.82, .21, 2*F, .27, SHADE)
    box(0, -10.98, 16.82, 7.04, .21, .25, SHADE)
    for x, y, w, d in ((2, 6.4, 1.32, 2.65), (-1.4, 2, 1.55, 1.8),
                       (1.31, -2.1, 1.42, 2.18), (-1.3, -6.83, 1.45, 1.85)):
        box(x, y, 16.82, w, d, .19, "998d83")
        box(x, y, 17.01, w-.18, d-.18, .13, glass("394752"))
        if m.detail:
            for j in (-1, 0, 1):
                box(x, y+d*j/4, 17.14, w-.17, .046, .04, "908a87")
    for x, y in ((-2.93, 7.2), (3.03, -5.41)):
        box(x, y, 16.82, .69, 1.12, 1.02, brick("895447"))
        box(x, y, 17.84, .82, 1.25, .13, "ba9781")
    for x in (-1.17, .19, 1.55):
        box(x, 9.35, 16.82, 1.04, 1.27, .62, "c4bfb0")
        if m.detail:
            m.column(x, 9.35, 17.44, .38, .06, IRON, 12)
