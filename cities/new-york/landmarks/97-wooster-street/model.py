"""Wooster Street loft. X runs up the street and Y into the block."""
from math import cos, pi, sin
from art import brick, glass, metal, room_window

F = -10.2709
R = 10.2699
plan = [(-3.7152, F), (3.7104, F), (3.7145, R), (-3.7111, R), (-3.7137, -2.6833)]

PLACE = dict(name="97 Wooster Street", group="building",
             at=[-74.00108799, 40.72452166], angle=56.894949,
             view=[0, -8.5, 13, 20.64, 35, -46], frame=340,
             replace=[[0, 0, 2, 2]])

buff = brick("ceb899")
clay = brick("ab6352")
stone = "e6d4b3"
shadow = "957762"
iron = metal("302f31")
bronze = metal("534a42")
cream = "f4e6cb"


def frontage(m):
    wall = m.wall((0, F), (1, F))

    def relief(x, z, width, h, paint, depth):
        wall.box(x, z, width, depth+.02, h, paint, (depth-.02)/2)

    # Rusticated jambs frame two levels of dark iron shopfront.
    relief(0, .04, 5.94, 7.67, iron, .045)
    for side in (-1, 1):
        if m.detail:
            for i in range(12):
                relief(side*3.33, .03+i*.64, .73, .59, stone, .175)
        else:
            relief(side*3.33, .03, .73, 7.67, stone, .175)
    for x, w in [(-2.08, 1.36), (0, 2.42), (2.08, 1.36)]:
        for z, h in [(.19 if x else .59, 3.58 if x else 3.18), (4.68, 2.63)]:
            wall.panel(x, z, w, h, room_window("455763", x, F, z), .08)
            if m.detail:
                wall.panel(x, z+h-.56, w, .085, bronze, .107)
                if x and z < 1:
                    relief(x+.44, 1.04, .055, .74, "c7aa79", .135)
    for x in (-2.86, -1.30, 1.30, 2.86):
        relief(x, .02, .16, 7.62, iron, .15)
        if m.detail:
            for z in (.06, 3.82, 4.43, 7.34):
                relief(x, z, .24, .19, bronze, .21)
    for z, h, d in [(3.99, .43, .18), (4.42, .11, .26), (7.49, .19, .22)]:
        relief(0, z, 5.86, h, iron, d)
    if m.detail:
        for x in (-2.06, 0, 2.06):
            wall.panel(x, 4.08, 1.28 if x else 2.26, .25, bronze, .20)

    # Five paired loft rows. The central row has round heads and a deep archivolt.
    for row, sill in enumerate((8.54, 12.0, 15.42, 19.29, 22.55)):
        for x in (-1.685, 1.685):
            pane = room_window(("677988", "536876", "82929a")[row % 3], x, F, sill)
            h = (2.61, 2.43, 2.76, 2.29, 2.22)[row]
            if row == 2:
                n = 16 if m.detail else 8
                for w, paint, out in [(3.09, stone, .058), (2.82, shadow, .083),
                                      (2.59, pane, .111)]:
                    wall.arch(x, sill, w, h+(w-2.59)/2, paint, out, n)
                if m.detail:
                    for i in range(9):
                        a = (i+.5)*pi/9
                        wall.panel(x+1.48*cos(a), sill+1.43+1.48*sin(a),
                                   .085, .075, cream, .078)
            else:
                wall.panel(x, sill-.06, 2.85, h+.15, shadow, .05)
                wall.panel(x, sill, 2.62, h, pane, .085)
                relief(x, sill+h+.1, 2.85, .21, stone, .115)
            relief(x, sill-.13, 2.93, .13, stone, .205)
            wall.panel(x, sill+h*.515, 2.61, .084, bronze, .136)
            relief(x, sill, .19 if row != 2 else .12, h, cream, .17)
            if m.detail:
                for side in (-1, 1):
                    wall.panel(x+side*1.295, sill, .06, 1.48 if row == 2 else h,
                               stone, .138)
                for z in (sill, sill+h-.14):
                    relief(x, z, .26, .14, stone, .198)
                relief(x, sill-.28, 2.77, .08, shadow, .09)

    for z, h, d, paint in [(7.71, .47, .21, stone), (8.18, .16, .36, shadow),
                           (8.34, .12, .42, cream), (18.59, .36, .24, shadow),
                           (18.95, .15, .34, stone), (25.22, .43, .25, bronze),
                           (25.65, .22, .42, iron), (25.87, .26, .57, bronze)]:
        relief(0, z, 7.41, h, paint, d)
    if m.detail:
        for i in range(36):
            x = (i-17.5)*.20
            relief(x, 7.76, .072, .38, cream, .24)
            relief(x, 18.68, .115, .22, stone, .29)
            relief(x, 25.36, .11, .29, "938374", .39)

    # Three engaged shafts with pendants at the spring course and attic.
    for x in (-3.362, 0, 3.362):
        for z, top in ((15.1, 18.94), (22.13, 25.67)):
            profile = [(.045, z), (.232, z+.23), (.184, z+.38),
                       (.184, top-.37), (.297, top-.15), (.30, top)]
            if m.detail:
                profile[2:2] = [(.257, z+.27), (.257, z+.33)]
                profile.insert(-1, (.246, top-.09))
            m.lathe(x, F-.113, profile, stone, 12 if m.detail else 8)
            m.column(x, F-.16, top, .307, .16, bronze if top>20 else cream, 10)


def court(m):
    for z in (4.38, 8.21, 11.67, 15.09, 18.96, 22.22):
        for y in (-1.22, .81, 3.85, 6.08, 8.36):
            wall = m.wall((-3.714, y), (-3.714, y-1))
            wall.panel(0, z+.44, 1.19, 2.22, room_window("53606a", -3.71, y, z))
            if m.detail:
                wall.panel(0, z+1.54, 1.2, .09, iron, .062)
                wall.box(0, z+.31, 1.41, .21, .13, shadow)
        rear = m.wall((0, R), (-1, R))
        for x in (-2.31, 0, 2.31):
            rear.panel(x, z+.39, 1.54, 2.24, room_window("536575", -x, R, z))
            rear.box(x, z+.26, 1.73, .24, .13, "c39e85")
            if m.detail:
                rear.panel(x, z+1.51, 1.55, .11, iron, .084)
                rear.panel(x, z+.4, .08, 2.22, iron, .085)

        # Side court escape, behind the shallow low building.
        m.box(-4.26, .04, z-.125, 1.16, 4.16, .125, iron)
        m.box(-4.78, .04, z+.95, .075, 4.1, .08, iron)
        posts = 16 if m.detail else 4
        for i in range(posts+1):
            m.box(-4.78, -1.98+4.04*i/posts, z, .046, .046, .96, iron)
        for y in (-1.98, 2.06):
            m.box(-4.23, y, z+.95, 1.07, .072, .08, iron)
            m.box(-3.78, y, z, .06, .06, .96, iron)
    for y in (1.02, 1.61):
        m.box(-4.84, y, 4.26, .07, .065, 22.8, iron)
    for i in range(65 if m.detail else 32):
        m.box(-4.84, 1.315, 4.4+i*(.35 if m.detail else .7), .05, .59, .048, iron)


def build(m):
    for i, (a, b) in enumerate(zip(plan, plan[1:]+plan[:1])):
        m.quad((*a, 0), (*b, 0), (*b, 26.6), (*a, 26.6), buff if not i else clay)
    m.cap(plan, 26.6, "b0a598")
    frontage(m)
    court(m)
    # Translate the CityGML jogs onto the footprint side of the roof.
    tower = [(-3.714, -6.41), (.14, -6.41), (.14, -3.66),
             (-1.03, -3.66), (-1.03, .51), (-3.712, .51)]
    m.prism(tower, 26.6, 30.82, brick("965d4c"), cap=False)
    m.prism(tower, 30.82, 31, "81766b", cap="bcb3a8")
    for y in (F+.106, R-.106):
        m.box(0, y, 26.6, 7.02, .2, .29, shadow)
    for x in (-3.607, 3.607):
        m.box(x, 0, 26.6, .19, 20.53, .31, "997f70")
    for x, y in ((1.41, 6.47), (-1.35, 3.9)):
        m.box(x, y, 26.6, 1.46, 2.15, .34, bronze)
        m.box(x, y, 26.94, 1.26, 1.94, .09, glass("798891"))
        if m.detail:
            for dy in (-.5, 0, .5):
                m.box(x, y+dy, 27.03, 1.31, .044, .043, stone)
    for x, y in ((-2.6, 8.6), (2.37, -4.25), (2.37, -2.63)):
        m.box(x, y, 26.6, 1.17, 1.27, .75, "8e8980")
        m.box(x, y, 27.35, 1.22, 1.31, .1, "d5cabb")
        if m.detail:
            m.column(x, y, 27.45, .42, .08, iron, 12)
            m.column(x, y, 27.53, .125, .05, "aaa696", 8)
