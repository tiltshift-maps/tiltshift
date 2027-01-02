"""Verde Chelsea. Local X runs down West 22nd toward Sixth Avenue."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="Verde Chelsea", at=[-73.99421761, 40.74283342],
             group="building", angle=-29, replace=[[0, 0, 4, 4]],
             view=[.2, -5, 22, 19.32, 27, 23], frame=350)

# Fitted west wall and common east line with 119. No trim on party faces.
W, E = -9.39, 9.98
FRONT, BACK = -10.45, 10.46
STEP, NORTH, ELBOW = -5.71, 7.81, -3.97
CLAY = brick("af5948")
STONE = ashlar("e1dacc")
SILL = "dfcba9"
BRONZE = metal("776957")
ZINC = metal("9ba4a2")
SHADE = "493e39"
DECK = "bca58b"


def build(m):
    def block(l, r, f, b, z, t, color, roof=None):
        assert r > l and b > f and t > z
        m.prism([(l, f), (r, f), (r, b), (l, b)], z, t, color, roof)

    # The lobby sits a step inside the buff stone arcade.
    lobby = [(W, FRONT), (-1.55, FRONT), (-1.55, -9.5), (6.45, -9.5),
             (6.45, FRONT), (E, FRONT), (E, BACK), (W, BACK)]
    m.prism(lobby, 0, 1.05, "424144", False)
    m.prism(lobby, 1.05, 3.56, STONE, False)
    block(W, E, FRONT, BACK, 3.56, 7, STONE, False)
    block(W, E, FRONT, BACK, 7, 29.1, CLAY, DECK)
    block(W, E, FRONT, NORTH, 29.1, 29.3, CLAY, DECK)
    m.prism([(W, FRONT), (ELBOW, FRONT), (ELBOW, STEP), (E, STEP),
             (E, NORTH), (W, NORTH)], 29.3, 38.7, CLAY, DECK)
    block(W, E, STEP, NORTH, 38.7, 41.9, CLAY, DECK)
    block(-8.14, -2.54, -4.18, 4.85, 41.9, 44.8, "b58670", "c5b9aa")
    block(-2.54, 4.16, -3, 4.61, 41.9, 50.1, brick("85645a"), "49494b")

    front = m.wall((0, FRONT), (1, FRONT))
    rear = m.wall((0, BACK), (-1, BACK))
    south = m.wall((0, STEP), (1, STEP))
    north = m.wall((0, NORTH), (-1, NORTH))
    east = m.wall((E, 0), (E, 1))

    def sash(wall, x, z, width, lights, height=2.02, street=False):
        assert width > .3 and height > .6 and lights > 0
        color = ("536672", "475869", "637781")[int(abs(x*5+z*3)) % 3]
        pane = room_window(color, *wall.pt(x, z))
        wall.panel(x, z, width, height, pane, .075)
        if m.detail:
            wall.panel(x, z-.05, width+.15, height+.17, SHADE, .035)
            for j in range(1, lights):
                wall.panel(x+width*(j/lights-.5), z, .068, height, ZINC, .108)
            wall.panel(x, z+height-.48, width, .074, BRONZE, .14)
            if street:
                for s in (-1, 1):
                    wall.box(x+s*(width/2+.025), z, .07, .13, height, BRONZE, .06)
                wall.panel(x, z-.46, min(.99, width-.1), .34, "705d52", .048)
                for h in (.21, .31):
                    wall.panel(x, z-h, min(.95, width-.14), .03, SHADE, .08)
        if street or m.detail:
            wall.box(x, z-.12, width+.26, .26, .12, SILL, .105)

    # Four, three, two lights repeated across the face. The second
    # floor breaks up the fourth group immediately over the canopy.
    bays = [(-7.56, 2.7, 4), (-4.99, 1.69, 3), (-2.62, 1.02, 2),
            (.47, 2.43, 3), (4.8, 2.52, 3), (8.48, 1.16, 2)]
    for x, width, count in bays[:3]+[(-.43, 1, 2), (1.4, 1, 2)]+bays[4:]:
        sash(front, x, 4.23, width, count, 2.58, True)
    for i in range(11):
        z = 7.54 + 3.15*i
        for j, (x, width, count) in enumerate(bays):
            if i < 7 or (i < 10 and j < 2):
                sash(front, x, z, width, count, street=True)
            else:
                sash(south, x, z, width, count, 2.32, True)
        if m.detail and i in (0, 3, 6, 9):
            for x in ([-9.17, -3.79, 2.61, 6.99] if i < 7 else [-9.17]):
                front.box(x, z-.49 if not i else z+.8, .34, .09, .34, SILL, .03)
                front.panel(x, z-.42 if not i else z+.87, .2, .2, STONE, .1)
    for i in range(12):
        for j, x in enumerate((-8, -4.7, -1.85, 1.12, 4.08, 7.54)):
            sash(rear if i < 8 else north, x, 4.29+i*3.15,
                 1.28 if j in (2, 3) else 2.45, 2 if j in (2, 3) else 3)
    for i in range(4):
        for y in (-3.83, .15, 5.82):
            sash(east, y, 29.92+3.15*i, 1.58, 2)
    for x in (-6.85, -4.1):
        sash(m.wall((0, -4.18), (1, -4.18)), x, 42.11, 2.04, 3, 2.34)

    # Jointed ashlar, service door, deep soffit and glazed vestibule.
    for x in (-7.56, -4.99, -2.62):
        sash(front, x, 1.24, 1.08 if x > -3 else 2.02, 2, 2.01)
    front.box(8.4, .04, 1.27, .11, 2.8, BRONZE, .03)
    front.panel(8.4, 2.85, 1.27, .43, SHADE, .065)
    inner = m.wall((0, -9.5), (1, -9.5))
    inner.panel(2.45, .08, 7.96, 3.39, glass("41616b"), .055)
    for x in (-1.48, .48, 1.8, 3.12, 4, 6.37):
        inner.box(x, .04, .105, .17, 3.47, ZINC, .083)
    inner.box(2.45, 2.77, 7.98, .16, .095, ZINC, .13)
    m.box(2.45, -11, 3.47, 9.1, 3.12, .24, metal("a99b83"))
    if m.detail:
        m.box(2.45, -12.54, 3.68, 9.16, .12, .085, SILL)
        for x in (-2, 6.95, 9.57):
            front.box(x, 2.89, .15, .2, .43, SILL, .08)
        for x in (-.85, 5.94):
            m.column(x, -10.09, 0, .28, .55, STONE, 8, upper=.39)
            m.column(x, -10.09, .55, .38, .41, "466047", 8, upper=.22)
        for j in range(8):
            front.panel(8.4, 2.88+j*.05, 1.24, .022, ZINC, .09)
        for j in range(4):
            front.panel(.3, 4.1+j*.8, 19.32, .031, "ab9989", .02)

    # Offset stone brows and roof guards on the two street terraces.
    for wall, l, r, z in ((front, ELBOW, E, 29.3), (front, W, ELBOW, 38.7),
                          (south, W, E, 41.9), (rear, -E, -W, 29.1),
                          (north, -E, -W, 41.9)):
        x = (l+r)/2
        wall.box(x, z-.51, r-l, .32, .5, STONE, .12)
        wall.box(x, z-.03, r-l, .51, .14, SILL, .17)
        if m.detail:
            wall.box(x, z-.58, r-l, .25, .07, SHADE, .09)
        wall.box(x, z, r-l-.04, .21, .75, "b69680", -.17)
        wall.box(x, z+.75, r-l-.04, .31, .1, SILL, -.17)
    for z, f, b, sides in ((29.3, FRONT, STEP, [E]), (38.7, FRONT, STEP, [W]),
                           (29.1, NORTH, BACK, [W, E]), (41.9, STEP, NORTH, [W, E])):
        for x in sides:
            m.box(x+(.15 if x == W else -.15), (f+b+.3)/2, z,
                  .21, b-f-.3, .78, "b09079")

    # Pavers, planter screens, service cabinet and condenser bank.
    for x, y, z, width in ((1, -8.94, 29.3, 5), (8.6, -7.56, 29.3, 1.2),
                           (-7.45, -9.33, 38.7, 2.7), (-4.1, 9.25, 29.1, 5.4),
                           (4.75, 9.27, 29.1, 3), (7.95, -.45, 41.9, 2.2)):
        m.box(x, y, z, width, .72, .49, "856551")
        m.box(x, y, z+.49, width-.08, .64, .43, "617048")
    m.box(4.51, 1, 41.9, .64, 9.8, 1.25, ZINC)
    m.box(6.25, 4.8, 41.9, 2.52, 3.56, 1.18, "ded8c9")
    for i in range(4):
        m.box(4.49, -3.23+i*2.49, 43.15, .86, 1.87, .32, "dcd8ca")
        if m.detail:
            m.column(4.49, -3.23+i*2.49, 43.47, .34, .06, SHADE, 10)
    m.box(.75, 2.71, 50.1, .96, .79, .12, ZINC)
    if m.detail:
        for i in range(6):
            m.box(6.25, 3.14, 42.06+i*.15, 2.24, .33, .071, BRONZE)
        for x in (-1.25, .79, 2.83):
            m.wall((0, -3), (1, -3)).panel(x, 45.6, 1.51, .84, SHADE)
