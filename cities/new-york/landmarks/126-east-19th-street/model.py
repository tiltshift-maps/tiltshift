"""The Livingston, looking south across East 19th Street."""
from art import brick, glass, metal, room_window

PLACE = dict(name="The Livingston · 126 East 19th Street",
             at=[-73.98615889, 40.73668478], angle=-28.495, group="building",
             view=[-.15, 7.5, 10.3, 20.31, 57, -169], detail=85,
             replace=[[0, 0, 2, 2]])

# Survey in street coordinates, with intermediate collinear vertices removed.
PLAN = [(3.620, 11.755), (-3.956, 11.780), (-3.956, 2.472),
        (-2.810, 2.469), (-2.810, 1.456), (-3.270, 1.458),
        (-3.270, -4.531), (-3.956, -5.785), (-3.956, -7.735),
        (-3.256, -8.501), (-3.256, -12.140), (3.620, -12.162)]
IRON = metal("393735")
TRIM = "c3a785"
STONE = "e8d4af"
WOOD = "503535"


def sash(wall, s, z, width, height, level, front=True):
    day = ("394653", "51606a", "35404b")[(level + int(s)) % 3]
    pane = room_window(day, *wall.pt(s, z))
    frame = "ece0c9" if front else "897464"
    wall.panel(s, z-.07, width+.16, height+.14, "453833", .046)
    wall.panel(s, z, width, height, pane, .078)
    if wall.model.detail:
        for side in (-1, 1):
            wall.panel(s+side*(width/2-.023), z, .046, height, frame, .102)
        wall.panel(s, z+height*.49, width, .075, frame, .11)
        if front:
            wall.panel(s, z, .034, height, frame, .11)
            for h in (.245, .755):
                wall.panel(s, z+height*h, width, .034, frame, .11)
            if level == 0:
                for i in range(-3, 4):
                    wall.panel(s+i*.135, z, .033, height, IRON, .164)
                for h in (.32, 1.82):
                    wall.panel(s, z+h, width, .055, IRON, .166)
    if front and level:
        for side in (-1, 1):
            wall.box(s+side*(width/2+.135), z-.10, .135, .15, height+.28, TRIM, .058)
        wall.box(s, z+height+.07, width+.40, .18, .16, TRIM, .066)
    wall.box(s, z-.15, width+.4, .24, .105, STONE if level and front else TRIM, .085)


def street(w):
    mid = w.length/2
    w.panel(mid, 0, w.length, 3.57, "574138", .019)
    w.panel(mid, 3.57, w.length, 13.52, STONE, .019)
    # Channelled basement courses stop at the three openings.
    for i in range(8):
        for a, b in ((0, .69), (2.13, 3.17), (4.41, 5.50), (6.74, 7.55)):
            w.box((a+b)/2, .05+i*.414, b-a, .13, .36, "775849", .055)
    for j, (z, h) in enumerate(((.65, 2.28), (3.89, 2.49), (7.30, 2.16),
                                 (10.46, 2.10), (13.60, 2.47))):
        if j:
            w.box(mid, z-.26, 7.56, .21, .122, TRIM, .068)
        for s in (1.41, 3.79, 6.12):
            if j or s != 1.41:
                sash(w, s, z, 1.04, h, j)
    w.box(mid, 3.36, 7.57, .28, .19, "947059", .097)
    # Recess effect with tall transom, narrow sidelights and paneled door.
    s = 1.41
    w.panel(s, .10, 1.48, 2.99, "241e1c", .051)
    w.panel(s, .19, .90, 2.23, WOOD, .077)
    w.panel(s, 2.55, 1.29, .42, glass("56636a"), .092)
    for side in (-1, 1):
        w.box(s+side*.795, .04, .168, .23, 3.04, "906d55", .105)
        w.panel(s+side*.56, .41, .135, 1.96, glass("384047"), .083)
    w.box(s, 3.03, 1.81, .32, .18, "a38163", .11)
    w.box(s, 0, 1.67, .62, .15, "978678", .28)
    if w.model.detail:
        for side in (-1, 1):
            for z, h in ((.39, .54), (1.07, 1.16)):
                w.panel(s+side*.20, z, .30, h, "382221", .109)
            w.panel(s+side*.24, 2.55, .04, .42, WOOD, .13)
        w.box(s+.31, 1.01, .06, .095, .28, metal("c99953"), .138)
    # The crown steps out in layers, on four pairs of shaped brackets.
    for z, d, h, color in ((16.54,.25,.14,"67594a"), (16.68,.39,.15,"97816a"),
                            (16.83,.22,.51,"625649"), (17.34,.58,.17,"8e7960"),
                            (17.51,.71,.13,"b09b7d")):
        w.box(mid, z, 7.57, d, h, color, d/2-.02)
    for s in (.31, 2.60, 4.99, 7.26):
        for offset in (-.105, .105):
            w.box(s+offset, 16.60, .16, .33, .74, "ae9576", .218)
            w.box(s+offset, 17.04, .17, .22, .30, TRIM, .48)
    if w.model.detail:
        for i in range(32):
            w.box(.17+i*.233, 17.23, .108, .146, .11, TRIM, .277)


def build(m):
    m.prism(PLAN, 0, 17.64, brick("986654"), cap="d9d5c9")
    street(m.wall(*PLAN[:2]))
    garden = m.wall(*PLAN[-2:])
    for j in range(5):
        for s in (1.05, 3.4, 5.81):
            sash(garden, s, .79+3.33*j, .95, 1.91, j, False)
        bay = m.wall(*PLAN[7:9])
        sash(bay, .97, .82+3.33*j, 1.04, 1.83, j, False)
        side = m.wall(*PLAN[5:7])
        sash(side, 2.36, .82+3.33*j, .81, 1.83, j, False)
    # Low inside coping preserves the light well and the faceted rear bay.
    for a, b in zip(PLAN, PLAN[1:]+PLAN[:1]):
        w = m.wall(a, b)
        w.box(w.length/2, 17.64, w.length, .14, .26, "b49b84", -.08, "ede1cc")
    for x, y, h in ((3.21, 8.36, 1.53), (3.21, -1.89, 1.18), (-2.9, -9.94, .95)):
        m.box(x, y, 17.64, .54, .93, h, brick("935a46"))
        m.box(x, y, 17.64+h, .65, 1.04, .12, "d4b899")
    m.box(-1.55, 3.24, 17.64, 2.22, 2.66, 1.38, "a39b8d")
    m.box(-1.55, 3.24, 19.02, 2.39, 2.83, .12, "f2eade")
    m.box(-1.55, 3.24, 19.14, 1.49, 1.90, .09, metal("797774"))
    m.box(.3, .75, 17.64, 6.26, .45, .33, metal("9a9184"))
    for y in (-3.15, -5.01):
        m.box(.91, y, 17.64, .97, 1.54, .45, metal("b5ac9e"))
        m.column(.91, y, 18.09, .37, .07, IRON, 10)
        if m.detail:
            for i in range(-2, 3):
                m.box(.91, y+i*.12, 18.16, .56, .04, .032, metal("aaa298"))
    if m.detail:
        m.column(3.42, 5.44, 17.64, .105, 1.43, IRON, 8)
        m.column(3.42, 5.44, 19.07, .16, .10, IRON, 8)
