"""Kent Avenue shop house. Local coordinates follow the city grid."""
from art import brick, glass, metal, room_window

PLACE = dict(name="227 Kent Avenue", at=[-73.96526305, 40.71677782],
             angle=0, group="building", replace=[[0, 0, 2, 2]],
             view=[-4.7, 3.45, 5.25, 20.83, 47, 125])

# From the north jamb clockwise along the street when viewed from Kent.
A, B = (-4.739, 7.343), (-8.895, 2.560)
C, D = (6.250, -7.875), (8.849, -4.092)
E = (3.976, -.738)
# 225 Kent command 44 crosses the survey edge A to (5.150, .794).
# Keep A and turn around its front corner before following its side.
R, Q, P = (-4.365, 7.095), (-4.680, 6.705), (4.730, .250)
G = (1.16, -4.370)  # CityGML level break returned to B-C
IRON = metal("313235")
EDGE = metal("575251")
SILL = "b39a83"


def sash(m, wall, s, z, width, h, tint):
    assert width > .25 and h > .25 and (width+.32)/2 < s < wall.length-(width+.32)/2
    wall.box(s, z-.055, width+.12, .11, h+.11, "482e28", .035)
    wall.panel(s, z, width, h, room_window(tint, *wall.pt(s, z)), .12)
    wall.box(s, z-.13, width+.32, .245, .12, SILL, .09)
    if m.detail:
        for side in (-1, 1):
            wall.box(s+side*(width-.06)/2, z, .06, .085, h, IRON, .107)
        for a in (0, h*.52, h-.06):
            wall.box(s, z+a, width-.12, .1, .06, EDGE, .115)
        wall.box(s, z+h+.06, width+.3, .16, .19, "794434", .065)
        for i in range(-3, 4):
            wall.panel(s+i*.166, z+h+.075, .14, .16, "93533d", .167)


def store(m, w):
    # Recess the dark shop glazing behind four projecting jambs.
    paint = "253741"
    w.box(3.177, .03, 6.28, .1, 3.24, paint, .025)
    for x, width, sill in ((.79, 1, .36), (2.39, 1.68, .53),
                           (3.91, 1.09, .13), (5.37, 1.57, .53)):
        assert width > .18 and 2.31 > sill
        w.panel(x, sill, width, 2.31-sill, glass("405662" if x < 1 else "54717b"), .103)
        w.panel(x, 2.41, width, .57, glass("799199"), .103)
        if m.detail:
            for a in (sill-.075, 2.32, 2.99):
                w.box(x, a, width+.05, .115, .07, EDGE, .127)
            if sill < .5:
                w.box(x+.36, .94, .045, .22, .38, metal("c59866"), .17)
            else:
                w.box(x, .115, width-.14, .07, .25, "364750", .082)
    for x, size in ((.15,.22),(1.42,.19),(3.3,.09),(4.52,.09),(6.24,.16)):
        w.box(x, .01, size, .225, 3.1, IRON, .102)
    w.box(3.18, 3.085, 6.31, .325, .39, paint, .15)
    w.box(3.175, 3.48, 6.31, .43, .085, EDGE, .2)
    if m.detail:
        w.box(3.18, 3.06, 6.29, .38, .058, EDGE, .18)
        for x in (.79, 3.91):
            w.box(x, 0, 1.17, .49, .105, "9a9389", .235)


def build(m):
    masonry = brick("a45840")
    m.prism([A, B, C, D, E, P, Q, R], 0, 7.9, masonry, cap=False)
    m.cap([G, C, D, E], 7.9, "777371")
    main = [A, B, G, P, Q, R]
    m.prism(main, 7.9, 10.2, masonry, cap="dedbd0")
    front = m.wall(A, B)
    store(m, front)
    for z in (4.1, 7.24):
        for s, tint in zip((1.12, 3.18, 5.24), ("52636a", "415059", "60727a")):
            sash(m, front, s, z, 1.03, 1.94, tint)

    # Folded metal cornice over a shallow brick corbel course.
    for z, d, h, color in ((9.59,.22,.12,"814735"),(9.71,.32,.37,IRON),
                           (10.08,.51,.15,EDGE),(10.23,.59,.105,IRON)):
        front.box(3.162, z, 6.32, d, h, color, d/2-.045)
    if m.detail:
        for i in range(21):
            front.box(.18+i*.2995, 9.745, .105, .14, .285, EDGE, .315)
    # Continuous 19 cm coping with mitred returns at the two short edges.
    coping = [B, G, P, Q, R, A, (-4.844, 7.185), (-4.644, 7.052),
              (-4.957, 6.665), (4.457, .207), (1.119, -4.124), (-8.799, 2.703)]
    m.prism(coping, 10.2, 10.53, "ae907d")

    rear = m.wall(C, D)
    for x in (1.09, 3.43):
        sash(m, rear, x, 4.24, 1.08, 1.72, "63747c")
    for x in (.94, 2.29, 3.64):
        rear.panel(x, .18, 1.24, 2.55, glass("53676c"), .045)
        if m.detail:
            rear.box(x, 2.75, 1.32, .18, .12, "d3c7b3", .075)
    high = m.wall(G, P)
    for x in (1.2, 3.24, 5.21):
        sash(m, high, x, 8.25, .91, 1.28, "536269")
    # Pale main membrane, raised roof lights and a darker rear addition.
    side = m.wall(B,G)
    for s, inset, length, depth in ((5.1,4.48,2.42,1.24),(9.66,2.42,1.42,1.13)):
        side.box(s, 10.17, length, depth, .22, EDGE, -inset)
        side.box(s, 10.36, length-.18, depth-.18, .13, glass("697679"), -inset)
        if m.detail:
            for t in (-.23,.23):
                side.box(s+length*t, 10.45, .062, depth-.12, .07, IRON, -inset)
    rear.box(2.3, 7.87, 4.56, .18, .21, EDGE, -.11)
    if m.detail:
        for x in (.8, 1.23):
            m.column(*rear.xy(x,-2.3), 7.86, .11, .42, EDGE, 8)
