"""Gramercy Mews. Local north faces the trees on East 19th."""
from art import ashlar, brick, glass, metal, room_window, leaf

PLACE = dict(name="Gramercy Mews", group="building",
             at=[-73.98573237, 40.73653693], angle=-28.57,
             replace=[[0, 0, 5, 6]], view=[0, 6.6, 7.1, 20.55, 47, -138])

IRON = metal("373337")
SASH = "332928"
STONE = ashlar("bb8976")
SILL = "d09d85"
ROOF = "68666a"
BAYS = (1.23, 3.35, 5.48, 8.32, 10.47, 12.64)


def window(m, wall, s, z, w, h, front=False):
    assert w > .32 and h > .38
    pane = room_window("58727c" if s < 6 else "496474", *wall.pt(s, z))
    wall.panel(s, z, w, h, SASH)
    wall.panel(s, z+.085, w-.16, h-.17, pane, .065)
    wall.panel(s, z+h*.5, w-.12, .066, SASH, .1)
    if front and z > 6:
        wall.box(s, z-.105, w+.22, .24, .125, SILL, .075)
    if m.detail:
        for k in (-1, 1):
            wall.panel(s+k*w/6, z+.06, .032, h-.12, SASH, .13)
        for k in (.25, .75):
            wall.panel(s, z+h*k, w-.13, .034, SASH, .095)
        if front:
            for k in (-1, 1):
                wall.box(s+k*(w/2-.026), z, .054, .14, h, "493b36", .055)


def gallery(m, wall):
    wall.box(6.92, 2.81, 13.75, 1.04, .29, IRON, .47)
    wall.box(6.92, 3.07, 13.78, 1.11, .095, metal("564745"), .49)
    for i in range(7):
        s = .39 + i*2.17
        wall.box(s, 2.44, .13, .32, .39, IRON, .13)
        if m.detail:
            m.beam(wall.pt(s, 2.46, .17), wall.pt(s, 2.85, .83), .065, IRON)
    for z in (3.28, 3.86):
        wall.box(6.92, z, 13.57, .066, .056, IRON, .96)
    for i in range(25):
        s = .17 + i*.5625
        wall.box(s, 3.15, .047, .05, .84 if i%4 == 0 else .74, IRON, .96)
        if m.detail and i < 24:
            for j in range(1, 4):
                wall.box(s+j*.140625, 3.16, .024, .03, .72, IRON, .96)
            for sign in (-1, 1):
                m.beam(wall.pt(s+.28, 3.36, .99),
                       wall.pt(s+.28+sign*.23, 3.63, .99), .018, IRON, 4)
    for s in (.17, 13.67):
        wall.box(s, 3.86, .05, .98, .056, IRON, .455)
    for s in (1.45, 4.65, 8.85, 12.22):
        wall.box(s, 3.15, 2.51, .35, .24, "49403a", .72)
        wall.box(s, 3.37, 2.53, .39, .21, leaf("536b41"), .71)
        if m.detail:
            for j in range(7):
                wall.box(s-1.08+j*.36, 3.53, .32, .31,
                         .09+.055*((j*5)%3), leaf("70854c"), .72)


def street(m, wall):
    for i, s in enumerate(BAYS):
        if i in (2, 5):
            wall.box(s, .02, 1.42, .2, 2.59, "51362d", .04)
            wall.panel(s, .12, 1.18, 2.35, "6c4131", .18)
            wall.panel(s, 1.94, 1.09, .41, glass("465454"), .22)
            if m.detail:
                for dx in (-.27, .27):
                    for z in (.25, 1.05):
                        wall.panel(s+dx, z, .43, .67, "482d26", .215)
                wall.box(s+.39, .89, .055, .09, .37, metal("c39c61"), .25)
        else:
            window(m, wall, s, .44, 1.22, 2.11, True)
            if m.detail:
                for j in range(-3, 4):
                    wall.box(s+j*.14, .42, .032, .045, 2.14, IRON, .18)
        window(m, wall, s, 3.24, 1.12, 3.16, True)
        window(m, wall, s, 7.62, 1.1, 2.26, True)
        window(m, wall, s, 11.05, 1.08, 1.91, True)
    gallery(m, wall)
    # Projecting iron crown with a recessed frieze and paired modillions.
    for z, depth, h, tint in ((13.47, .24, .115, "514441"),
                              (13.585, .16, .35, "353438"),
                              (13.935, .52, .155, "493c39"),
                              (14.09, .62, .11, "302f32")):
        wall.box(6.92, z, 13.8, depth, h, tint, depth/2-.035)
    if m.detail:
        for i in range(25):
            wall.box(.32+i*.55, 13.66, .105, .32, .28, IRON, .24)
        for i in range(21):
            wall.panel(.22+i*.66, 13.595, .54, .053, "70605a", .157)


def build(m):
    # Western party face follows the quantized wall of no. 134.
    footprint = [(-6.92,-7.83), (6.92,-7.83), (6.92,7.83),
                 (-6.945,7.83), (-6.89,-3.99)]
    m.prism(footprint, 0, 14.2, brick("976a58"), cap="a48d78")
    front = m.wall(footprint[2], footprint[3])
    front.panel(6.925, 0, 13.85, 13.52, STONE, .016)
    street(m, front)
    m.box(0, -1.19, 14.2, 13.8, 13.28, 2.2, brick("957263"),
          top=ROOF, bottom=False)
    attic = m.wall((6.9,5.45), (-6.9,5.45))
    back = m.wall(footprint[0], footprint[1])
    for s in BAYS:
        window(m, attic, s, 14.45, 1.49, 1.65)
        for z in (.61, 3.83, 7.57, 11.02, 14.56):
            window(m, back, s, z, 1.28, 1.55 if z > 14 else 2.16)
    # Shallow deck edging, roof lights and mechanical cluster.
    for x in (-6.74, 6.74):
        m.box(x, 0, 14.19, .18, 15.56, .58, "866354")
        m.box(x, -1.19, 16.39, .21, 13.22, .24, "998174")
    for x in (-3.22, 3.16):
        m.box(x, -4.97, 16.39, 5.53, 4.34, .1, "9c887a")
        if m.detail:
            for j in range(13):
                m.box(x, -6.98+j*.33, 16.48, 5.48, .032, .023, "776353")
    for x, w in ((-3.23, 4.28), (3.8, 2.86)):
        m.box(x, .82, 16.39, w, 2.2, .27, metal("958f86"))
        m.box(x, .82, 16.65, w-.18, 2, .09, glass("58717a"))
        if m.detail:
            for j in range(1, 6):
                m.box(x+w*(j/6-.5), .82, 16.73, .054, 2.04, .05, IRON)
    for x, y in ((.13, 3.64), (1.42, 3.64), (.13, 2.28), (-5.48, 3.64)):
        m.box(x, y, 16.38, 1.06, 1.1, .77, metal("beb9aa"))
        m.column(x, y, 17.14, .39, .07, IRON, 10)
        if m.detail:
            for j in range(6):
                m.box(x, y-.55, 16.55+j*.08, .85, .041, .039, "575555")
