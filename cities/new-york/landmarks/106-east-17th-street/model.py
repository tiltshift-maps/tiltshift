"""Former No. 59. Local +Y faces East 17th Street."""
from art import brick, glass, metal, room_window

X, Y = 3.930, 9.563
PLACE = dict(name="106 East 17th Street", group="building",
             at=[-73.9883608, 40.73610726], angle=-29.060208,
             view=[0, 7.0, 9.0, 20.08, 33, -165],
             replace=[[0, 0, 1.6, 1.6]],
             buildingCut=[[-3.63, 1.66, .598, 14.42],
                          [3.9, 0, .058, 19.12]])

red = brick("a05b48")
stone, light, deep = "825c4c", "aa8068", "593f38"
iron, trim = metal("343334"), metal("63544a")
roof = "bbb9ae"


def sash(m, wall, s, z, w, h, molded=False):
    assert w > .24 and h > .32
    pane = room_window("547080", *wall.pt(s, z))
    wall.panel(s, z, w, h, iron, .04)
    wall.panel(s, z+.085, w-.16, h-.17, pane, .073)
    wall.box(s, z-.12, w+.22, .25, .12, light, .085)
    wall.box(s, z+h, w+.25, .18, .23, stone, .055)
    if molded:
        wall.box(s, z+h+.23, w+.46, .35, .115, deep, .14)
        wall.box(s, z+h+.345, w+.56, .43, .07, light, .17)
    if m.detail:
        wall.panel(s, z+h*.5, w-.08, .075, iron, .112)
        for i in (-1, 1):
            wall.panel(s+i*(w-.16)/6, z+.08, .033, h-.16, iron, .103)
            wall.panel(s, z+h*(.5+i*.235), w-.16, .033, iron, .101)
            wall.box(s+i*(w/2+.045), z, .09, .13, h, deep, .04)
        wall.box(s, z-.045, w+.3, .31, .05, stone, .12)


def entrance(m, f):
    # Tall raised lintel under the shortened parlor sash.
    d = 6.27
    f.panel(d, 0, 2.31, 2.95, deep, .05)
    for sign in (-1, 1):
        f.box(d+sign*1.14, 0, .27, .34, 2.82, stone, .16)
        f.box(d+sign*.96, 0, .105, .23, 2.55, light, .12)
        leaf = d+sign*.44
        f.panel(leaf, .03, .855, 2.39, "513932", .09)
        f.panel(leaf, .42, .65, 1.83, glass("364453"), .128)
        if m.detail:
            for j in range(1, 6):
                f.panel(leaf, .42+j*.303, .65, .04, trim, .163)
            f.panel(leaf, .42, .04, 1.83, trim, .166)
            f.box(d+sign*.105, .82, .045, .105, .43, "be9455", .14)
            f.box(d+sign*1.14, 0, .34, .41, .39, deep, .19)
    for z, w, depth, h, paint in [(2.45, 2.02, .29, .14, light),
                                  (2.82, 2.71, .38, .16, deep),
                                  (2.98, 2.94, .54, .11, stone),
                                  (3.09, 3.02, .6, .06, light)]:
        f.box(d, z, w, depth, h, paint, depth/2-.02)
    for s in (1.4, 3.85):
        # Shallow segment heads above the two barred basement lights.
        pane = room_window("405563", *f.pt(s, .37))
        f.panel(s, .24, 1.36, 1.68, iron, .045)
        f.panel(s, .32, 1.18, 1.56, pane, .08)
        for j in range(-3, 3):
            def head(k):
                return f.pt(s+k*.225, 2.08-.16*(k/3)**2, .047)
            m.quad(f.pt(s+j*.225, 1.91, .047), f.pt(s+(j+1)*.225, 1.91, .047),
                   head(j+1), head(j), iron)
        if m.detail:
            for j in range(-4, 5):
                f.panel(s+j*.14, .29, .037, 1.62, iron, .12)
            for z in (.57, 1.49):
                f.panel(s, z, 1.28, .045, iron, .126)
        f.box(s, 2.41, 1.46, .43, .24, deep, .18)
        f.box(s, 2.65, 1.53, .49, .07, trim, .21)


def build(m):
    m.box(0, 0, 0, 2*X, 2*Y, 2.45, stone, top=False, bottom=False)
    m.box(0, 0, 2.45, 2*X, 2*Y, 14.35, red, top=roof, bottom=False)
    f = m.wall((X, Y), (-X, Y))
    entrance(m, f)
    for row, (z, h) in enumerate([(2.9, 2.5), (6.83, 2.3), (10.51, 2.14), (14.12, 1.61)]):
        for j, s in enumerate((1.4, 3.85, 6.27)):
            rise = .51 if not row and j == 2 else 0
            sash(m, f, s, z+rise, 1.19, h-rise, row in (0, 3))

    # Stepped cornice with individual brick corbels.
    f.box(X, 16.42, 7.84, .32, .16, deep, .1)
    f.box(X, 16.58, 7.84, .36, .46, stone, .04)
    for j in range(16):
        s = .255+j*.49
        f.box(s, 16.62, .2, .28, .42, deep, .32)
        if m.detail:
            f.box(s, 16.85, .245, .38, .19, light, .36)
    f.box(X, 17.04, 7.86, .84, .21, deep, .24)
    f.box(X, 17.25, 7.86, .94, .15, trim, .26)
    if m.detail:
        f.box(.135, .15, .082, .14, 16.26, metal("998b79"), .06)
        f.box(X, 17.15, 7.85, .14, .06, light, .685)

    # Rear garden elevation and split penthouse roof.
    garden = m.wall((-X, -Y), (X, -Y))
    for z, h in [(.48, 1.52), (3, 2.34), (6.83, 2.3), (10.51, 2.14), (14.12, 1.61)]:
        for s in (1.48, 3.93, 6.38):
            sash(m, garden, s, z, 1.1, h)
    attic = [(-X, -1.07), (1.64, -1.07), (1.64, .66), (X, .66),
             (X, 7.57), (-X, 7.57)]
    m.prism(attic, 16.8, 19.5, "c5ae95", cap="e2ded1")
    for w, centers in [(m.wall(attic[4], attic[5]), (2.02, 5.84)),
                       (m.wall(attic[0], attic[1]), (1.31, 4.26))]:
        for s in centers:
            sash(m, w, s, 17.34, 1.13, 1.51)
    for sign in (-1, 1):
        m.box(sign*3.84, 3.25 if sign < 0 else 4.115, 19.5, .18, 8.64 if sign < 0 else 6.9, .16, light)
        m.box(sign*3.82, -5.32, 16.8, .22, 8.48, .29, stone)
    m.box(0, -9.45, 16.8, 7.4, .22, .29, stone)
    for x, y in [(-2.94, .41), (-2.95, 1.57), (2.9, 1.51)]:
        m.box(x, y, 19.5, .74, .78, .32, trim)
        m.box(x, y, 19.82, .84, .88, .09, "d4cfbd")
        m.column(x, y, 19.91, .245, .055, iron, 12 if m.detail else 6)
    for x in (-1.67, .3):
        m.box(x, -3.2, 16.8, 1.38, 2.02, .28, trim)
        m.box(x, -3.2, 17.08, 1.18, 1.82, .08, glass("607987"))
