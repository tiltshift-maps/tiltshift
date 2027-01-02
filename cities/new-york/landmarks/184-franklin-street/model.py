"""Meyers tenement on the north side of Franklin."""
from art import brick, glass, metal, room_window, window

PLACE = dict(name="184 Franklin Street", group="building",
             at=[-74.00950839, 40.71957195], angle=-6.9062,
             view=[0, -8.9, 11, 20.37, 52, 16], detail=55,
             replace=[[0, 0, 2, 2]])

iron = metal("303941")
hood = metal("504942")
edge = metal("83776a")
rail = metal("51606a")
sash = "c1b8a6"
front = -10.61


def escape(m, wall):
    # Continuous flights leaning towards the east, with return landings.
    def rod(x, d, z, X, D, Z, r=.026):
        m.wire(wall.pt(x, z, d), wall.pt(X, Z, D), r, rail)

    for level in range(5):
        z = 4.52 + level * 3.08
        wall.box(0, z, 2.48, 1.04, .11, iron, .51)
        for side in (-1, 1):
            x = side * 1.19
            rod(x, 0, z-.65, x, .97, z, .042)
            rod(x, 0, z+1.02, x, 1, z+1.02, .04)
            for d in (1, .5, .08):
                rod(x, d, z, x, d, z+1.02)
        rod(-1.19, 1, z+1.02, 1.19, 1, z+1.02, .042)
        rod(-1.19, 1, z+.28, 1.19, 1, z+.28)
        count = 14 if m.detail else 6
        for i in range(1, count):
            x = 2.38*i/count - 1.19
            rod(x, 1, z, x, 1, z+1.02, .019)
        if level:
            for d in (.29, .88):
                rod(-.91, d, z-3, .91, d, z+.06, .06)
                rod(-.91, d, z-2.14, .91, d, z+.92, .032)
                for f in (.33, .67):
                    x, h = -.91+1.82*f, z-3+3.06*f
                    rod(x, d, h, x, d, h+.86)
            for i in range(1, 13):
                x, h = -.91+1.82*i/13, z-3+3.06*i/13
                if m.detail:
                    wall.box(x, h, .18, .63, .045, rail, .585)
                else:
                    rod(x, .29, h, x, .88, h, .043)
    for x in (-1.12, -.58):
        rod(x, .95, 3.42, x, .95, 5.54, .038)
    for i in range(4):
        rod(-1.12, .95, 3.5+i*.29, -.58, .95, 3.5+i*.29)


def shop(m, w):
    w.panel(0, 0, 6.44, 4.06, iron, .04)
    for x in (-3.02, -1.54, 2.99):
        w.box(x, 0, .31, .28, 3.86, iron, .14)
        for z, h in ((0, .28), (1.25, .1), (3.55, .24)):
            w.box(x, z, .4, .36, h, hood, .18)
        if m.detail:
            for dx in (-.09, 0, .09):
                w.panel(x+dx, .31, .032, 3.2, "67737a", .30)
    # Left apartment door, two display lights and a shop door.
    for i, (x, width) in enumerate(((-2.28, 1.04), (-.62, 1.33), (.83, 1.34), (2.17, 1.09))):
        door = i in (0, 3)
        sill = .29 if door else .73
        w.panel(x, sill, width, 2.66-sill, room_window("52636a", x, front, sill), .09)
        w.panel(x, 2.8, width, .75, window("ad9978") if i == 0 else glass("829192"), .09)
        if m.detail:
            w.box(x, sill-.1, width+.05, .16, .1, edge, .09)
            if door:
                w.box(x+.33, .91, .05, .12, .46, metal("c7a577"), .15)
            else:
                w.panel(x, .17, width-.14, .35, "465059", .085)
                w.panel(x, 2.8, .055, .75, iron, .13)
    w.box(0, 3.79, 6.44, .38, .32, hood, .18)
    w.box(0, 4.11, 6.44, .52, .105, edge, .25)


def build(m):
    m.box(0, 0, 0, 6.449, 21.22, 21.1, brick("aa624a"), top="a29d91")
    w = m.wall((0, front), (1, front))
    rear = m.wall((0, -front), (-1, -front))
    shop(m, w)
    for floor in range(5):
        z = 5.01 + 3.08*floor
        for wall in (w, rear):
            street = wall is w
            for i, x in enumerate((-1.92, 0, 1.92)):
                paint = room_window(("526474", "657885", "43586a")[(floor+i)%3],
                                    *wall.pt(x, z+1.0))
                wall.panel(x, z, 1.12, 2.07, iron, .04)
                wall.panel(x, z+.08, .96, 1.91, paint, .075)
                if m.detail or street:
                    wall.panel(x, z+1.04, 1, .065, sash, .11)
                if m.detail:
                    for dx in (-.49, .49):
                        wall.panel(x+dx, z+.04, .054, 2, sash, .11)
                wall.box(x, z-.13, 1.27, .23, .13, edge, .105)
                if street:
                    wall.box(x, z+2.07, 1.32, .22, .17, hood, .10)
                    wall.box(x, z+2.24, 1.45, .32, .075, edge, .15)
                    if m.detail:
                        for dx in (-.59, .59):
                            wall.box(x+dx, z+1.91, .105, .18, .16, hood, .08)
                            wall.box(x+dx*.83, z-.25, .13, .18, .12, hood, .08)
    escape(m, w)

    # Recessed frieze panels divided by pairs of consoles.
    w.box(0, 19.87, 6.44, .34, .13, edge, .16)
    w.box(0, 20, 6.44, .25, .86, hood, .12)
    for x in (-2.88, -1, 1, 2.88):
        for dx in (-.14, .14):
            w.box(x+dx, 19.97, .17, .45, .89, iron, .28)
            if m.detail:
                w.box(x+dx, 20.52, .21, .31, .29, edge, .46)
    for x in (-1.94, 0, 1.94):
        w.panel(x, 20.2, 1.17, .44, iron, .27)
        if m.detail:
            w.panel(x, 20.28, .96, .27, edge, .30)
    w.box(0, 20.86, 6.44, .74, .24, iron, .36)
    w.box(0, 21.1, 6.44, .91, .11, edge, .37)

    # Low deck, glazed roof lights, stair enclosure and small vent cluster.
    for x in (-3.13, 3.13):
        m.box(x, 0, 21.1, .18, 21.04, .38, "8a7162")
    m.box(0, 10.5, 21.1, 6.04, .2, .38, "8a7162")
    m.box(0, -7.63, 21.1, 5.48, 4.84, .16, "66574c")
    if m.detail:
        for i in range(16):
            m.box(0, -9.87+i*.3, 21.26, 5.42, .21, .04, "877360")
    m.box(-1.58, 1.32, 21.1, 2.21, 3.78, 1.98, brick("906052"), top="645f5a")
    m.box(-1.58, 1.32, 23.08, 2.37, 3.9, .12, "ada99c")
    for x, y in ((1.97, -3.23), (1.97, 4.72)):
        m.box(x, y, 21.1, 1.25, 2.34, .35, edge)
        m.box(x, y, 21.45, 1.09, 2.16, .13, glass("526671"))
        if m.detail:
            for dy in (-.54, 0, .54):
                m.box(x, y+dy, 21.58, 1.1, .05, .04, hood)
    m.box(0, 7.84, 21.1, 5.28, 3.89, .12, "716961")
    for x in (-1.8, -.48):
        m.box(x, -2.1, 21.1, .98, 1.36, .76, "c5bca8")
        m.column(x, -2.1, 21.86, .37, .08, iron, 10)
