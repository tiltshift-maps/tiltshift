"""The narrow counting house between the glazed corner and 66 Water."""
from art import brick, metal, room_window, glass, lit

PLACE = dict(name="62 Water Street", group="building",
             at=[-73.99160044, 40.70310492], angle=-2.5548,
             replace=[[0, 0, 2, 2]], frame=365, view=[0, 12.35, 8.8, 21.08, 50, -170])

X, Y = 3.8424, 12.3905
clay = brick("aa5e4e")
iron = metal("393b39")
edge = metal("565652")
sash = "292d2e"


def lofts(m, front):
    wall = m.wall((X, Y), (-X, Y)) if front else m.wall((-X, -Y), (X, -Y))
    for row, (z, h) in enumerate(((5.3, 2.48), (8.72, 2.38), (12.16, 2.27))):
        for bay in range(4):
            s = X + (bay-1.5)*1.8
            pane = room_window(("79909b", "627987", "81949c")[(bay+row*2)%3],
                               *wall.pt(s, z))
            wall.panel(s, z-.06, 1.25, h+.12, sash, .025)
            wall.panel(s, z, 1.09, h, pane, .055)
            wall.box(s, z-.13, 1.39, .21, .13, "87756a", .055)
            wall.box(s, z+h+.05, 1.39, .115, .25, "a39687", .025)
            wall.panel(s, z+h/2-.045, 1.12, .09, sash, .09)
            if m.detail:
                for side in (-1, 1):
                    wall.box(s+side*.58, z, .085, .115, h, iron, .045)
                    wall.panel(s, z+h*(.5+.25*side), 1.1, .035, iron, .085)
                    if front:
                        for dz in (.19, h-.2):
                            wall.box(s+side*.717, z+dz, .105, .14, .06, iron, .045)
                wall.panel(s, z, .036, h, iron, .082)
                wall.box(s, z+h-.01, 1.23, .12, .065, sash, .045)
                wall.box(s, z-.16, 1.29, .1, .04, "6e4437", .03)


def shop(m):
    # Two iron piers separate the folding shop doors and the apartment entry.
    m.box(-X+.21, Y-.135, 0, .42, .27, 3.82, clay)
    m.box(.21, Y-.05, 3.82, 2*X-.42, .38, .4, iron)
    for x in (.01, 3.625):
        m.box(x, Y-.08, 0, .34, .5, 3.82, iron)
        for z, w, h in ((0, .42, .31), (.31, .39, .07), (3.48, .39, .08),
                        (3.56, .425, .26)):
            m.box(x, Y+.12, z, w, .145, h, edge)
        if m.detail:
            m.box(x, Y+.18, .55, .045, .04, 2.72, edge)
            m.box(x, Y+.19, 1.6, .16, .05, .16, iron)
    m.box(.02, Y-.20, 0, 6.96, .14, 3.82, iron)
    doors = m.wall((X, Y-.13), (-X, Y-.13))
    for i, x in enumerate((3.04, 2.22, 1.4, .58, -.55, -1.64, -2.77)):
        s = X-x
        w = .68 if i < 4 else .87
        if i != 5:
            doors.panel(s, .68, w, 1.92, glass("51636b" if i < 5 else "8d8780"))
        if i >= 4 and i != 5:
            doors.panel(s, 2.9, w, .74, glass("857867"))
        if m.detail:
            for side in (-1, 1):
                doors.panel(s+side*(w/2+.025), .08, .043, 2.66, edge, .05)
            doors.panel(s, .11, w, .43, "303332", .045)
            doors.panel(s, .54, w, .04, edge, .06)
            if i in (1, 2, 4, 6):
                doors.box(s+(.28 if i in (1, 4) else -.28), .77, .05, .12, .26,
                          metal("c6a063"), .09)
    for x in (.99, 2.63):
        doors.panel(X-x, 2.9, 1.49, .74, glass("667479"))
    doors.box(X, 2.71, 6.95, .08, .1, edge, .04)
    for x in (-3.6, -.06):
        m.box(x, Y+.23, 2.46, .09, .48, .095, iron)
        m.lathe(x, Y+.43, [(.09, 2.54), (.14, 2.66), (.115, 2.75), (0, 2.86)],
                lit("f5dfb3"), n=8)


def crown(m):
    for side in (-1, 1):
        m.box(side*(X-.095), 0, 15.4, .19, 2*Y-.4, .45, clay, top="c5b29f")
        m.box(0, side*(Y-.1), 15.4, 2*X, .2, .45, clay, top="c5b29f")
    m.box(0, Y+.05, 15.56, 2*X, .14, .18, brick("944937"))
    m.box(0, Y+.09, 15.74, 2*X, .24, .11, "998574")
    for i in range(5):
        x = (i-2)*1.79
        m.box(x, Y+.04, 15.08, .21, .14, .48, clay)
        m.box(x, Y+.08, 15.34, .35, .15, .22, clay)
    if m.detail:
        for i in range(34):
            m.box((i-16.5)*.22, Y+.06, 15.45, .115, .15, .135, clay)
        for side in (-1, 1):
            for z in (4.56, 8.27, 11.65):
                m.box(side*3.59, Y+.055, z, .36, .07, .075, iron)
                m.box(side*3.59, Y+.075, z-.15, .075, .08, .37, iron)


def roof(m):
    # Low service runs and hatches along the western edge, open central roof.
    for y, w in ((9.86, .88), (2.25, 1.36), (-.72, 1.28)):
        m.box(-2.46, y, 15.4, w+.21, 1.65, .18, "b2a896")
        m.box(-2.46, y, 15.58, w, 1.46, .085, metal("665e55"))
    m.box(.1, -9.3, 15.4, 1.9, 1.38, .48, "afa396", top="d5ccba")
    m.box(-.82, -6.08, 15.4, .8, 1.46, .39, "978577")
    for x, y in ((.39, 8.15), (.31, 6.68), (1.3, -4.27), (-1.2, -4.08)):
        m.column(x, y, 15.4, .19, .48, edge, 8)
        m.column(x, y, 15.88, .25, .09, metal("c3b7a1"), 8)
    if m.detail:
        for i in range(11):
            m.box(0, i*2.14-10.7, 15.405, 7.26, .042, .018, "b7ae9d")
        m.box(.47, 5.4, 15.43, .11, 6.7, .095, "958c7b")
        for i in range(5):
            m.box(.12, -9.3, 15.9, 1.32, .082, .04, edge)


def build(m):
    m.box(0, -.135, -.35, 2*X, 2*Y-.27, 4.57, clay, top=False)
    m.box(0, 0, 4.22, 2*X, 2*Y, 11.18, clay, top="cec4b0")
    shop(m)
    for front in (True, False):
        lofts(m, front)
    crown(m)
    roof(m)
