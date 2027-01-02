"""North Third frame house. Local +Y runs into the back garden."""
from art import glass, metal, room_window

A, B = (-4.3555, -5.9904), (3.844, -6.2263)
C, D = (3.8286, 4.8161), (-4.2774, 4.8074)
# 62 starts slightly behind the facade and converges into our survey by 9 cm.
MAIN = [A, B, C, D, (-4.355, -4.909)]
WING = [(1.1201, 4.8132), C, (3.824, 8.1297), (1.1155, 8.1269)]
PLACE = dict(name="60 North 3rd Street", at=[-73.96342874, 40.71748227],
             angle=143.54, group="building", view=[-.26, -5.95, 6.2, 21.32, 35, -135], frame=416,
             replace=[[0, 0, 2, 2]])

SIDING = "e5e2d8"
TRIM = "fff7e5"
LIP = "b9b4a6"
IRON = metal("41444a")
ROOF = "918e86"


def sash(m, wall, s, base, width, height, shade):
    pane = room_window(shade, *wall.pt(s, base+.3))
    wall.box(s, base-.07, width+.2, .09, height+.14, TRIM, .035)
    wall.panel(s, base, width, height, pane, .098)
    wall.box(s, base+height*.47, width+.02, .07, .063, "dfdcd1", .105)
    if m.detail:
        wall.box(s, base-.115, width+.27, .21, .085, LIP, .08)
        wall.box(s, base+height+.04, width+.25, .17, .075, "c8c2b5", .085)
        wall.box(s, base+height+.115, width+.31, .22, .055, TRIM, .09)
        for side in (-1, 1):
            wall.box(s+side*(width/2+.02), base, .045, .045, height, "aca99e", .094)


def stoop(m, f):
    s = 1.19
    f.box(s, 0, 1.98, 1.08, 1.57, "87796e", .53)
    f.box(s, 1.57, 2.08, 1.16, .1, "c2b6a6", .57)
    for i in range(9):
        f.box(s, 0, 1.83, .154, (i+1)*.167, "a18a77", 2.32-i*.153)
    f.box(s, 1.67, 1.43, .15, 2.76, TRIM, .065)
    f.box(s, 1.68, 1.14, .075, 2.55, "afa89b", .16)
    f.arch(s, 3.5, .9, .62, glass("484748"), .21)
    for dx in (-.245, .245):
        f.panel(s+dx, 1.85, .41, .66, "d7d1c6", .21)
        f.panel(s+dx, 2.6, .41, .79, "dcd7cd", .21)
    # Wrought iron canopy, fluted frieze and paired corner standards.
    for z, w, d, h, color in [(4.49, 2.12, 1.28, .11, LIP),
                               (4.60, 2.06, 1.23, .31, "ded6c4"),
                               (4.91, 2.26, 1.4, .105, IRON)]:
        f.box(s, z, w, d, h, color, d/2-.01)
    if m.detail:
        for i in range(11):
            f.box(s+(i-5)*.185, 4.65, .093, .08, .19, TRIM, 1.236)
    for sign in (-1, 1):
        x = s+sign*.876
        def rod(a, z, b, top, radius=.035):
            m.beam(f.pt(x, z, a), f.pt(x, top, b), radius, IRON, 5)
        rod(1.03, 1.66, 1.03, 4.51, .05)
        rod(.06, 2.54, 1.03, 2.54)
        rod(1.03, 2.54, 2.32, 1.04)
        for i in range(0, 10, 1 if m.detail else 3):
            y = 2.32-.14333*i
            rod(y, .15+.167*i, y, 1.04+i/6, .022 if i%3 else .043)
        if m.detail:
            rod(1.03, 3.9, .51, 4.5)
            for i in range(1, 6):
                rod(i*.16, 1.67, i*.16, 2.54, .019)


def build(m):
    m.prism(MAIN, 0, 1.5, "908c88", cap=False)
    m.prism(MAIN, 1.5, 11.01, SIDING, ROOF)
    m.prism(WING, 0, 4, "c8bfb0", "807f79")
    f = m.wall(A, B)
    back = m.wall(C, D)
    if m.detail:
        for i in range(52):
            f.panel(4.1, 1.54+i*.176, 8.16, .026, "ccc8bf", .048)
    for s in (.1, 8.1):
        f.box(s, 1.5, .14, .105, 8.58, TRIM, .04)
    for index, s in enumerate((1.43, 4.17, 6.91)):
        for level, z in enumerate((2.38, 5.48, 8.53)):
            if index or level:
                sash(m, f, s, z, .83, 1.91, ("536271", "657888", "495c69")[(index+level)%3])
            if index:
                f.box(s, .24, 1.28, .1, .93, "746f68", .04)
                f.panel(s, .32, 1.11, .77, glass("454f56"), .108)
            if index or level:
                sash(m, back, s, z, .92, 1.72, "5f717b")
    sash(m, m.wall(WING[2], WING[3]), 1.35, 1.25, 1.28, 1.56, "4e6270")
    stoop(m, f)
    # Vertically ribbed false front with sheet-metal coping.
    f.box(4.1, 10.69, 8.18, .2, .12, LIP, .065)
    f.box(4.1, 10.81, 8.18, .23, 1.01, "d5d1c4", .042)
    f.box(4.1, 11.82, 8.19, .32, .09, TRIM, .055)
    if m.detail:
        for i in range(55):
            f.box(.105+i*.148, 10.83, .036, .047, .96, "e9e6db", .169)
    for a, b in ((B, C), (C, D), (D, MAIN[-1]), (MAIN[-1], A)):
        edge = m.wall(a, b)
        edge.box(edge.length/2, 11.01, edge.length, .14, .19, "bdb8ad", -.076)
    for x, y in ((-2.66, -1.7), (2.46, .91)):
        m.box(x, y, 11.01, .78, .87, .22, "756f67")
        m.box(x, y, 11.23, .88, .97, .09, metal("aca89c"))
        if m.detail:
            for i in range(5):
                m.box(x, y+(i-2)*.14, 11.32, .64, .066, .033, IRON)
