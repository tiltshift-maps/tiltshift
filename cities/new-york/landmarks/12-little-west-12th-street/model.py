"""The three shop houses, looking from Little West 12th toward the yard."""
from art import brick, glass, metal, room_window

PLACE = dict(name="8–12 Little West 12th Street", group="building",
             at=[-74.00687317, 40.73969918], angle=-28.978,
             replace=[[0, 0, 2, 2]],
             buildingCut=[[9.22, -5.843, .104, .656]],
             view=[0, 3.1, 5.65, 20.03, 56, -136], frame=420)

IRON = metal("322f31")
STONE = "bb9980"
WIDTH = 18.546
DEPTH = 12.344
DECK = 10.97


def sash(m, wall, s, z, front):
    h = 1.86 if z < 6 else 1.68
    pane = room_window("384854" if front else "485461", *wall.pt(s, z))
    wall.panel(s, z, 1.14, h, "302726", .025)
    wall.panel(s, z+.075, .99, h-.15, pane, .045)
    wall.box(s, z-.105, 1.32, .2, .105, STONE, .055)
    wall.box(s, z+h, 1.32, .15, .16, "b18b73", .035)
    wall.panel(s, z+h*.51, 1.03, .075, IRON, .075)
    if m.detail:
        for dx in (-.17, .17):
            wall.panel(s+dx, z+.075, .033, h-.15, IRON, .065)
        for f in (.28, .75):
            wall.panel(s, z+h*f, 1, .033, IRON, .08)
        for dx in (-.55, .55):
            wall.box(s+dx, z, .07, .095, h, IRON, .045)


def landing(m, wall, z):
    start, step = 4.44, 1.92
    center = start+3*step
    wall.box(center, z-.105, 6*step+.08, .93, .105, IRON, .445)
    for h in (.1, .92):
        wall.box(center, z+h, 6*step+.08, .06, .055, IRON, .875)
        for x in (start, start+6*step):
            wall.box(x, z+h, .05, .86, .055, IRON, .415)
    for i in range(7):
        x = start+i*step
        wall.box(x, z, .07, .07, .94, IRON, .875)
        m.beam(wall.pt(x, z-.65), wall.pt(x, z-.08, .83), .045, IRON, 4)
        if i < 6:
            for a, b in ((.14, .94), (.94, .14)):
                m.beam(wall.pt(x, z+a, .875), wall.pt(x+step, z+b, .875), .026, IRON, 4)
            if m.detail:
                for j in range(1, 8):
                    wall.box(x+step*j/8, z+.15, .022, .024, .78, IRON, .87)
    if m.detail:
        for i in range(3):
            x = start+step*(1+2*i)
            m.beam(wall.pt(x, z+1.31), wall.pt(x, z+.95, .88), .024, IRON, 5)


def shop(m, wall, i, center, width):
    blue = i == 0
    wood = ("76bce1", "365844", "305543")[i]
    trim = "bad9e5" if blue else "75604b"
    head = 3.34 if blue else 3.03
    wall.box(center, .04, width, .11, head-.04, wood, .025)
    wall.box(center, head, width, .22, .26 if blue else .58,
             "dc9f31" if blue else "d8c49e", .08)
    wall.box(center, head-.08, width+.08, .24, .08, IRON, .09)
    # Two pairs and a service leaf. The office entrances flank the last pier.
    pitch = width/5
    for j in range(5):
        x = center+(j-2)*pitch
        service = j == (0 if i == 2 else 4)
        if not service:
            wall.panel(x, 1.12 if blue else .82, pitch-.19, 1.18 if blue else 1.49,
                       room_window("263a40", *wall.pt(x, .82)), .105)
        elif not blue:
            wall.panel(x, .08, pitch-.08, 2.36, "945332", .11)
        wall.panel(x, 2.56, pitch-.085, head-2.68, glass("324149"), .108)
        if m.detail:
            wall.box(x, .18, .76*pitch, .03, .51 if not blue else .77,
                     "619ac2" if blue else "294737" if not service else "774229", .09)
            wall.box(x+.32, .96, .045, .085, .26, metal("c8ab77"), .125)
            for k in (-.25, 0, .25):
                wall.panel(x+k*pitch, 2.56, .025, head-2.68, trim, .125)
            for k in (1, 2):
                wall.panel(x, 2.56+(head-2.68)*k/3, pitch-.08, .022, trim, .135)
        wall.box(x-pitch/2+.026, .04, .052, .09, head-.12, trim, .08)
    wall.box(center, 2.45, width, .085, .09, trim, .115)
    if m.detail and blue:
        for k in range(-2, 3):
            x = center+k*1.18
            m.beam(wall.pt(x, 3.95), wall.pt(x, 3.81, .36), .028, IRON)
            m.column(*wall.xy(x, .36), 3.71, .13, .11, metal("887a69"), 8, .045)


def roof(m):
    for sign in (-1, 1):
        m.box(0, sign*6.072, DECK, WIDTH, .2, .39, brick("985d46"), top="d4c5b3")
        m.box(sign*9.173, 0, DECK, .2, DEPTH-.4, .39, brick("985d46"), top="d4c5b3")
    m.box(-.65, -.85, DECK, 4.95, 5.55, 2.67, "8b8075")
    m.box(-.65, -.85, 13.64, 5.12, 5.71, .15, "e0d9c7")
    m.box(-.65, -3.65, 11, 1.06, .12, 2.14, "515054")
    for i in range(3):
        x = -7.94+i*1.66
        m.box(x, -4.22, DECK, 1.49, 2.42, .24, IRON)
        m.box(x, -4.22, 11.21, 1.36, 2.24, 1.05, metal("aea999"))
        if m.detail:
            for y in (-4.71, -3.73):
                m.column(x, y, 12.26, .45, .08, IRON, 12)
                m.column(x, y, 12.34, .135, .03, "938e85", 8)
            for k in range(5):
                m.box(x, -3.095, 11.36+k*.16, 1.16, .05, .07, "565659")
    m.box(6.56, .28, DECK, 1.32, 3.79, .48, metal("57565a"))
    for y in (-.81, 1.34):
        m.box(5.28, y, DECK, 1.24, .8, .44, metal("706c68"))
    if m.detail:
        for x in (4.3, 4.9):
            m.column(x, .2, DECK, .12, .84, IRON, 8)
            m.column(x, .2, 11.81, .17, .09, "b7b5a9", 8)
        m.column(-1.63, -.74, 13.79, .12, .15, IRON, 8)
    else:
        m.box(-1.63, -.74, 13.79, .22, .22, .15, IRON)


def build(m):
    m.box(0, 0, 0, WIDTH, DEPTH, DECK, brick("a45940"), top="797577", bottom=False)
    front = m.wall((9.273, 6.172), (-9.273, 6.172))
    back = m.wall((-9.273, -6.172), (9.273, -6.172))
    for z in (4.41, 7.58):
        for x in (1.09, 3.04, 5.01, 7.04, 9.05, 11.07, 13.33, 15.47, 17.55):
            sash(m, front, x, z, True)
        for x in (1.31, 3.42, 5.47, 7.7, 10.89, 13.61, 15.54, 17.44):
            sash(m, back, x, z, False)
        landing(m, front, z-.17)
    for i, (center, span) in enumerate(((3.04, 5.18), (8.95, 5.36), (15.2, 5.83))):
        shop(m, front, i, center, span)
        x = WIDTH-center
        back.box(x, .08, span-.55, .11, 3.22, IRON, .02)
        for j in range(4):
            s = x+(j-1.5)*(span-.66)/4
            back.panel(s, .44, (span-.66)/4-.08, 2.65,
                       room_window("455054", *back.pt(s, .44)), .095)
    roof(m)
