"""Yeshe Nyingpo Temple. Front is local south, with the stoop to the east."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="Yeshe Nyingpo Temple", group="building",
             at=[-73.9940711, 40.73815481], angle=-29.0918,
             replace=[[0, 0, 2, 2]], view=[0, -10.5, 8.2, 20.84, 44, 34])

iron = metal("303339")
stone = ashlar("a07963")
edge = "c09b80"
wood = "552e25"
roof = "d8d6cc"
F = -10.59


def build(m):
    # Main block and lower yard extension, split at the corrected roof break.
    m.box(0, -2.685, 0, 7.64, 15.81, 16.34, brick("ae513a"), top=roof)
    m.box(0, 7.905, 0, 7.64, 5.37, 10.7, brick("96614b"), top="96968c")
    front = m.wall((0, F), (1, F))
    upper = m.wall((0, 5.22), (-1, 5.22))
    back = m.wall((0, 10.59), (-1, 10.59))
    front.box(0, 0, 7.62, .15, 2.18, stone, .04)
    front.box(0, 2.18, 7.62, .24, .14, edge, .08)

    def opening(wall, x, z, w, h, style):
        assert w > .3 and h > .6
        out = .14 if style == "garden" else .035
        wall.panel(x, z, w, h, iron, out)
        pane = room_window("50616a", *wall.pt(x, z))
        foot = .68 if style == "parlor" else .09
        wall.panel(x, z+foot, w-.16, h-foot-.09, pane, out+.035)
        wall.box(x, z+h, w+.24, .24, .2, iron, out+.04)
        if style in ("second", "parlor"):
            wall.box(x, z+h+.2, w+.39, .33, .1, iron, .1)
        if style != "parlor":
            wall.box(x, z-.14, w+.27, .32, .14, iron, out+.055)
        if not m.detail:
            return
        rows = 5 if style == "parlor" else 4
        cols = 2 if style == "parlor" else 3
        for i in range(1, rows):
            wall.panel(x, z+foot+(h-foot-.09)*i/rows-.023, w-.14,
                       .075 if i == 2 else .04, iron, out+.065)
        for i in range(1, cols):
            wall.panel(x+w*(i/cols-.5), z+foot, .05, h-foot-.08, iron, out+.09)
        if style == "garden":
            for i in range(-4, 5):
                wall.box(x+i*.135, z, .032, .055, h, iron, .27)
        if style == "parlor":
            for dx in (-.34, .34):
                wall.panel(x+dx, z+.12, .54, .44, "45433c", .09)

    for x in (-2.48, -.08, 2.32):
        if x < 0:
            opening(front, x, .34, 1.39, 1.36, "garden")
            opening(front, x, 2.32, 1.42, 3.94, "parlor")
        opening(front, x, 7.84, 1.31, 2.76, "second")
        opening(front, x, 12.18, 1.2, 2.12, "third")
        opening(upper, x, 12, 1.18, 2.12, "yard")
        for z in (.65, 3.55, 7.34):
            opening(back, x, z, 1.15, 1.92, "yard")

    # Raised portal with battered jambs, projecting ears and a glazed transom.
    d = 2.31
    front.panel(d, 2.32, 2.24, 3.86, "392a25")
    front.panel(d, 2.32, 1.3, 3.03, wood, .08)
    front.panel(d, 3.24, .93, 1.78, glass("403d37"), .12)
    front.panel(d, 5.62, 1.96, .43, glass("526063"), .09)
    for s in (-1, 1):
        front.panel(d+s*.88, 2.49, .25, 2.81, glass("766754"), .11)
        front.box(d+s*.69, 2.32, .145, .24, 3.06, wood, .1)
        front.box(d+s*.69, 5.23, .21, .31, .16, edge, .13)
        front.box(d+s*1.15, 2.32, .34, .51, 3.81, stone, .22)
        m.quad(front.pt(d+s*.96, 2.6, .49), front.pt(d+s*1.34, 2.6, .49),
               front.pt(d+s*1.32, 5.94, .49), front.pt(d+s*1.06, 5.94, .49), edge)
        front.box(d+s*1.17, 2.32, .44, .6, .28, edge, .26)
        front.box(d+s*1.19, 5.93, .49, .62, .26, stone, .26)
        if m.detail:
            front.panel(d+s*.33, 2.59, .48, .5, "74402c", .13)
            front.panel(d+s*.33, 5.62, .045, .43, wood, .14)
            for i in range(4):
                m.wire(front.pt(d-.46*s, 3.24+i*.445, .16),
                       front.pt(d+.46*s, 3.685+i*.445, .16), .022, iron)
    front.box(d, 5.39, 2.02, .26, .21, wood, .11)
    front.box(d, 6.19, 2.83, .61, .36, stone, .25)
    front.box(d, 6.55, 2.98, .78, .13, edge, .32)
    front.panel(d, 2.33, 1.28, .22, metal("a07e45"), .15)
    front.panel(d, 3.05, .54, .1, metal("ccaa63"), .15)

    # Ten risers, landing and ironwork. Rails follow the nosings.
    front.box(d, 0, 2.36, 1.07, 2.32, stone, .535)
    for i in range(10):
        out = 1.23+i*.32
        front.box(d, 0, 2.36, .32, 2.32-i*.232-(.06 if m.detail else 0), stone, out)
        if m.detail:
            front.box(d, 2.26-i*.232, 2.38, .35, .06, edge, out+.025)
    for s in (-1, 1):
        x = d+s*1.1
        for i in range(-2, 11):
            o = 1.15+i*.306
            z = 2.32-max(i, 0)*.22
            front.box(x, max(0, z-.25), .06, .06, min(1.15, z+.9), iron, o)
        for h in (.9, .2):
            a = front.pt(x, 2.32+h, 1.15)
            m.beam(front.pt(x, 2.32+h, .538), a, .046, iron)
            m.beam(a, front.pt(x, .12+h, 4.21), .046, iron)
    for z in (.18, .98):
        front.box(-1.39, z, 4.74, .06, .065, iron, 4.18)
    n = 30 if m.detail else 12
    for i in range(n+1):
        front.box(-3.73+4.68*i/n, 0, .045, .045, 1.15, iron, 4.18)

    # Shadow courses, modillions and coping.
    front.box(0, 15.43, 7.63, .22, .58, iron, .09)
    front.box(0, 16.01, 7.64, .65, .21, iron, .3)
    front.box(0, 16.22, 7.64, .74, .18, metal("4d5050"), .34)
    for i in range(14):
        front.box(-3.51+.54*i, 15.68, .18, .36, .33, iron, .37)
    if m.detail:
        front.box(0, 15.4, 7.62, .3, .09, metal("494744"), .13)
        for x, z in ((-2.48, 12.19), (-.08, 12.19), (-2.48, 7.85)):
            front.box(x, z, .74, .53, .52, "aaa394", .22)
            for i in range(5):
                front.panel(x, z+.085+i*.08, .57, .04, iron, .51)
        front.box(3.745, 2.32, .1, .13, 13.1, iron, .06)

    for s in (-1, 1):
        m.box(s*3.72, -2.65, 16.34, .2, 15.74, .26, "b7afa2")
        m.box(s*3.72, 7.9, 10.7, .2, 5.36, .23, "80786d")
        y = -4.8 if s < 0 else 1.9
        m.box(s*3.27, y, 16.34, .66, 1.18, 1.42, brick("8b5140"))
        m.box(s*3.27, y, 17.76, .84, 1.34, .15, "ad9986")
        for dy in (-.3, .3):
            m.column(s*3.27, y+dy, 17.91, .18, .29, "65574e", 8)
    for x, y, w, length in ((1.95, -1, 1.38, 1.23), (-1.48, .5, 1.2, .84)):
        m.box(x, y, 16.34, w, length, .29, iron, top=glass("59646a"))
        if m.detail:
            for dx in (-.28, 0, .28):
                m.box(x+dx, y, 16.63, .05, length, .055, "aba595")
    m.box(-.12, -7.48, 16.34, 1.38, 2.73, .21, "bebbb1", top="e6e3d8")
    m.box(.48, 8.47, 10.7, 1.25, .87, .34, "676663", top="bbb7aa")
