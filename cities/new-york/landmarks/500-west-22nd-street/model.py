from art import brick, glass, leaf, metal, pavers, room_window, warm

PLACE = dict(name="Park House Chelsea", at=[-74.00503241, 40.74702034],
             angle=-29, group="building", replace=[[0, 0, 3, 3]],
             view=[0, 0, 15, 19.55, 54, -95])

# Across the block toward Tenth, then up the avenue. South edge meets #101.
SW, SE, NE, NW = (-11.852, -7.628), (11.952, -7.673), (11.747, 7.683), (-11.891, 7.563)
PLAN = [SW, SE, NE, NW]
CROWN = [SW, SE, NE, (-2.44, 7.611), (-2.44, .7), (-11.873, .7)]
IRON = metal("393438")
BRONZE = metal("635248")
RED = brick("a84e49")
CLAY = brick("c66846")


def openings(m, wall, count, rows):
    pitch = wall.length / count
    for floor in rows:
        z = 4.46 + floor * 3.59
        for i in range(count):
            s = (i + .5) * pitch
            tint = ("638094", "76919f", "526c7e", "82979d")[(i*3 + floor*5 + i*floor) % 4]
            pane = room_window(tint, *wall.pt(s, z))
            wall.panel(s, z, 1.14, 2.43, "39292a", .052)
            wall.panel(s, z+.09, .98, 2.14, pane, .09)
            if m.detail:
                wall.box(s, z+2.4, 1.24, .24, .14, BRONZE, .085)
                wall.box(s, z-.04, 1.19, .22, .095, IRON, .08)
                wall.panel(s-.53, z+.1, .065, 2.26, "79443a", .115)
                wall.panel(s+.53, z+.1, .065, 2.26, "53302c", .115)


def street(m, east, north):
    for wall, left, right, panes in ((east, 5.6, east.length, 5), (north, 0, 11.7, 6)):
        width = (right-left)/panes
        for i in range(panes):
            s = left+(i+.5)*width
            wall.panel(s, .18, width-.085, 3.22, glass("5b7479"), .055)
            if m.detail:
                wall.box(s-width/2, .12, .085, .16, 3.39, IRON, .055)
                wall.panel(s, 3.09, width-.1, .05, BRONZE, .09)
        wall.box((right+left)/2, .04, right-left, .23, .14, IRON)
        wall.box(wall.length/2, 3.77, wall.length, 1.58, .27, IRON, .74)
        if m.detail:
            wall.box(wall.length/2, 3.99, wall.length, .09, .09, BRONZE, 1.54)
            for i in range(int(wall.length)):
                wall.box(i+.5, 4.04, .98, .57, .12+.055*(i%3),
                         leaf(("607346","839050","53643d")[i%3]), 1.14)
    m.box(12.51, 8.45, 3.77, 1.54, 1.54, .27, IRON)
    east.panel(1.47, .03, 1.23, 3.17, "292628")
    east.panel(3.9, 2.12, 1.44, .97, "272629")
    north.panel(13.4, 1.98, 1.98, 1.14, "272629")
    if m.detail:
        for i in range(8):
            east.panel(3.9, 2.16+i*.12, 1.43, .047, BRONZE, .08)
            north.panel(13.4, 2.04+i*.14, 1.94, .054, BRONZE, .08)
    # Lobby portal recessed into the west end of the plinth.
    m.box(-6.93, 4.29, .03, 8.65, .1, 3.36, "d2c4b1")
    m.box(-9, 4.39, .75, 2.9, .14, 2.58, IRON)
    for x in (-9.64, -8.36):
        m.box(x, 4.48, .84, 1.16, .05, 2.34, warm("b49468"))
    m.column(-6.97, 7.36, 0, .2, 3.46, IRON, 10)
    m.box(-9, 5.1, 0, 4, 1.22, .75, "aaa398")
    for i in range(5):
        m.box(-9, 5.89+.365*i, 0, 3.1, .366, .75-.15*i, "c5bdb0")
    m.quad((-7, 4.4, .74), (-3, 4.4, .04), (-3, 7.48, .04), (-7, 7.48, .74), "aba397")
    if m.detail:
        for x in (-10.47, -7.53):
            m.beam((x, 5.57, 1.64), (x, 7.49, .96), .045, IRON)
            m.column(x, 7.49, .15, .04, .81, IRON, 5)
        m.beam((-7, 7.35, 1.64), (-3, 7.35, .94), .045, IRON)
        m.column(-3, 7.35, 0, .045, .94, IRON, 5)


def roof(m):
    for wall in m.walls(CROWN):
        wall.box(wall.length/2, 29.34, wall.length, .25, 1.05, RED, -.13)
        wall.box(wall.length/2, 30.39, wall.length, .28, .09, BRONZE, -.13)
    for x, y, w, d in ((-7.21, 7.4, 9.32, .24), (-11.69, 4, .24, 6.8)):
        m.box(x, y, 25.75, w, d, .68, RED)
        m.box(x, y, 26.43, w, d, .09, BRONZE)
        m.box(x, y, 26.82, w, d, .07, IRON)
    # Back-of-house screens, access core, skylight and condenser bank.
    for x, y, w, d, h in ((2.4,-1.2,7.1,3.65,3.2), (-8.48,-2.81,4.35,4.35,2.45)):
        m.box(x, y, 29.34, w, d, h, IRON, top="cccac0")
        if m.detail:
            for j in range(9):
                m.box(x, y, 29.55+j*.23, w+.09, d+.09, .075, metal("656668"))
        m.box(x, y, 29.34+h, w-.38, d-.38, .1, "e0dcd0")
    m.box(-8.48,-5.91,29.34,3.8,1.6,.48,IRON,top=glass("619999"))
    m.box(.15,-5.37,29.34,9.6,2.85,1.27,IRON,top="625f5c")
    for i in range(6):
        x = -3.56+1.5*i
        m.box(x,-5.4,30.61,1.22,1.46,.39,"b4b4aa")
        if m.detail:
            m.column(x,-5.4,31,.46,.07,IRON,10)
    for x,y,w,d in ((9.97,4.95,1.16,2.6),(9.97,-4.6,1.16,2.7),
                    (4,6.53,6,.65),(-8,2.1,4,.75)):
        z = 25.75 if x < -3 else 29.34
        m.box(x,y,z,w,d,.55,BRONZE,top=leaf("547149"))
        if m.detail:
            for i in range(5):
                m.column(x+w*(i-2)*.18,y+d*(i-2)*.18,z+.55,.35,.45+i%3*.19,
                         leaf(("658046","799055")[i%2]),6,upper=.21)


def build(m):
    base = [SW, SE, NE, (-2.65,7.61), (-2.65,4.23), (-11.26,4.23), (-11.26,7.57), NW]
    m.prism(base, 0, 3.4, metal("494342"), cap=False)
    m.prism(PLAN, 3.4, 4.04, IRON, bottom=True, cap=False)
    m.prism(PLAN, 4.04, 16.06, CLAY, cap=False)
    m.prism(PLAN, 16.06, 25.75, RED, cap=pavers("bcae99"))
    m.prism(CROWN, 25.75, 29.34, RED, cap=pavers("b4a798"))
    south, east, north, west = m.walls(PLAN)
    street(m, east, north)
    for wall in (east, north):
        wall.panel(wall.length/2, 16.2, wall.length, .13, "dd865d", .02)
        wall.panel(wall.length/2, 15.82, wall.length, .11, "94433e", .02)
    openings(m, east, 6, range(7))
    openings(m, north, 10, range(6))
    openings(m, west, 6, range(3,6))
    upper = m.walls(CROWN)
    for i, count in ((2,6), (3,3), (4,4), (5,3)):
        openings(m, upper[i], count, [6])
    roof(m)
