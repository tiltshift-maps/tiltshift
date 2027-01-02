"""Former Fleischmann factory. Local X runs back from Washington Street."""
from art import brick, glass, metal, room_window, standing_seam

PLACE = dict(name="695 Washington Street", at=[-74.00817849, 40.73455023],
             angle=-3.16, group="building", replace=[[0, 0, 3, 3]],
             view=[-5, .5, 9, 20.15, 61, 112])

# Counterclockwise, collinear survey vertices combined.
PLAN = [(-13.354, -6.075), (12.597, -6.075), (12.597, -6.905),
        (15.044, -6.905), (15.044, -1.133), (12.301, -1.133),
        (12.301, 7.029), (5.604, 7.029), (5.604, 4.766),
        (-2.201, 4.766), (-2.201, 7.107), (-13.354, 7.107)]
STONE, EDGE, SHADE = "d4c7ab", "ede0c3", "aa987e"
IRON, SASH = metal("303738"), metal("485554")


def opening(w, s, z, width, h, count, detail, front=False):
    tint = room_window("506675" if front else "50616a", *w.pt(s, z))
    w.panel(s, z, width, h, IRON, .078)
    w.panel(s, z+.12, width-.24, h-.24, tint, .104)
    for i in range(1, count):
        x = s+width*(i/count-.5)
        if front and detail:
            w.box(x, z, .154, .13, h, SASH, .163)
            w.box(x, z+h-.16, .23, .18, .16, IRON, .175)
        else:
            w.panel(x, z, .108, h, SASH, .14)
    if detail:
        for dz in ([.46, .74] if front and z < 10 else [.52]):
            w.panel(s, z+h*dz, width-.18, .082, IRON, .125)
        w.box(s, z-.1, width+.17, .26, .11, EDGE, .092)


def frontage(m, w):
    mid = w.length/2
    w.panel(mid, 0, w.length, 18.46, STONE, .027)
    for x in (.64, w.length-.64):
        w.box(x, 0, 1.28, .19, 18.46, STONE, .03)
    for i, z in enumerate((5.83, 9.96, 14.01)):
        for s in (4.05, 9.13):
            opening(w, s, z, 4.55, 2.88 if not i else 2.54, 3, m.detail, True)
            if i:
                for x in (s-1.5, s, s+1.5):
                    w.panel(x, z-.98, 1.34, .71, SHADE, .055)
                    w.panel(x, z-.91, 1.23, .62, STONE, .081)
    # Two cornices of different spans, with modillions above and dentils below.
    for z, span, n in [(5.03, 13.18, 39), (17.82, 10.57, 14)]:
        w.box(mid, z-.19, span, .34, .33, SHADE, .18)
        w.box(mid, z+.14, span+.1, .65, .18, EDGE, .31)
        w.box(mid, z+.32, span+.16, .76, .12, STONE, .36)
        if m.detail:
            w.box(mid, z-.26, span, .38, .07, EDGE, .18)
            for i in range(n):
                w.box(mid+span*((i+.5)/n-.5), z-.06, span/n*.41, .28, .2, EDGE, .47)

    opening(w, 4.79, 1.86, 3.7, 2.63, 3, m.detail, True)
    opening(w, 8.54, 1.86, 2.8, 2.63, 2, m.detail, True)
    w.panel(4.79, .87, 3.62, .7, SHADE, .06)
    w.panel(4.79, .95, 3.45, .55, EDGE, .085)
    w.panel(2.18, .78, 1.49, 3.71, IRON, .08)
    w.panel(2.18, 3.56, 1.24, .78, glass("374a4b"), .11)
    w.panel(2.18, .86, 1.2, 2.5, "372f2c", .12)
    w.panel(11.48, 0, 2.66, 2.29, IRON, .155)
    w.panel(11.66, 3.42, 1.04, .98, glass("536569"), .16)
    if m.detail:
        for i in range(9):
            w.panel(11.48, .19+.236*i, 2.55, .046, "565553", .18)
        w.box(2.61, 1.79, .06, .12, .37, "bc9664", .18)
        for s, z in [(5.54, 14.01), (7.64, 5.83)]:
            w.box(s, z, .79, .45, .42, "aaa99d", .29)
            w.panel(s, z+.06, .67, .29, SASH, .53)
    for i in range(5):
        w.box(2.18, 0, 1.58, .32, .17*(5-i), IRON, .26+.32*i)
    for x in (1.37, 2.99):
        for d, z in ((.26, 1.78), (1.54, 1.1)):
            m.wire(w.pt(x, 0, d), w.pt(x, z, d), .045, IRON)
        m.wire(w.pt(x, 1.78, .26), w.pt(x, 1.1, 1.54), .05, IRON)
    for z in (.17, 1.04):
        w.box(6.42, z, 6.8, .09, .08, IRON, 1.53)
    n = 40 if m.detail else 10
    for i in range(n+1):
        x = 3.02+i*6.8/n
        m.wire(w.pt(x, 0, 1.53), w.pt(x, 1.08, 1.53), .029, IRON)


def vines(m, w, end, direction, depth):
    # Evergreen margins break up the two outer pilasters.
    for i, width in enumerate((.48, .71, 1.08, .85, 1.27, 1.08, .87, 1.21, 1.06)):
        z = 2.35+1.78*i
        w.panel(end+direction*width/2, z, width, 1.78, "405337", depth)
        if m.detail:
            for j in range(4):
                x = end+direction*(width-.1+(i*j%5)*.058)
                w.box(x, z+.43*j, .34, .17, .4,
                      ("526438", "374831", "607141")[(i+j)%3], depth+.042)


def roof(m, walls):
    for w in walls:
        w.box(w.length/2, 18.08, w.length, .18, .38, "b8b09f", -.09)
    # Long pale roof shelter at the east end. Open below the eaves.
    for x in (6.26, 11.73):
        for y in (-5.42, .28, 6.33):
            m.box(x, y, 18.08, .15, .15, 2.23, IRON)
        m.box(x, .45, 20.31, .19, 12.2, .18, SASH)
    m.box(9, .45, 20.49, 6.04, 12.54, .16, standing_seam("c7cfcc"))
    m.box(-6.15, 5.08, 18.08, 5.12, 3.02, 1.01, "bcb8ad")
    m.box(-6.15, 5.08, 19.09, 5.34, 3.21, .14, "dedbd0")
    m.box(-6.29, 5.07, 19.23, 2.18, 2.51, .17, glass("677780"))
    for x in (-1.84, 3.82):
        m.box(x, -3.93, 18.08, 2.24, 2.32, .42, "837f79")
        def curb(a, b):
            return [(x+a*u, -3.93+b*v) for u,v in ((-1,-1),(1,-1),(1,1),(-1,1))]
        m.prism(curb(1.12, 1.16), 18.5, 19.15, glass("879699"), roof=curb(.24, .52))
    for x, y in [(-11, -3.8), (-10.9, 2.85), (-1, 3.91), (2, -2)]:
        m.box(x, y, 18.08, 1.31, 1.16, .68, "aba99e")
        if m.detail:
            m.column(x, y, 18.76, .44, .075, IRON, 10)
            for i in range(4):
                m.box(x, y-.59, 18.18+i*.12, 1.1, .045, .05, SASH)


def build(m):
    m.prism(PLAN, 0, 18.08, brick("b8ab96"), cap="777572")
    walls = list(m.walls(PLAN))
    frontage(m, walls[-1])
    for i, centers in [(0, (3, 7.3, 12, 16.4)), (5, (2.1, 5.98)),
                       (6, (1.85, 4.86)), (8, (1.96, 5.84)), (10, (2, 5.55, 9.1))]:
        for z in (1.76, 5.92, 10.02, 14.07):
            if i in (0, 5) and z < 5:
                continue
            for s in centers:
                opening(walls[i], s, z, 2.12, 2.31, 2, m.detail)
    vines(m, walls[-1], 0, 1, .21)
    vines(m, walls[-1], walls[-1].length, -1, .23)
    vines(m, walls[10], walls[10].length, -1, .09)
    vines(m, walls[0], 0, 1, .09)
    roof(m, walls)
