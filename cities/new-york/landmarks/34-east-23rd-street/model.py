"""34 East 23rd. Local +y faces the park, +x points towards Park Avenue."""
from math import cos, sin, pi
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="34 East 23rd Street", at=[-73.98759354, 40.740414],
             angle=-28.9315, group="building", view=[0, 9, 12.5, 20.56, 54, -158], frame=320,
             detail=52, replace=[[0, 0, 2, 2]],
             buildingCut=[[-3.388, 0, .06, 27.236]])

X, F, STEP = 3.418, 13.619, 5.43
stone, high, shade = "ab9d8c", "cfc2ae", "746963"
iron, edge = metal("232932"), metal("48515a")


def build(m):
    # The two decks share the same side walls through level five.
    side = brick("ac9280")
    m.box(0, 0, 0, 2*X, 2*F, 21.2, side, top=False, bottom=False)
    m.cap([(-X, STEP), (X, STEP), (X, F), (-X, F)], 21.2, "797676")
    m.box(0, (STEP-F)/2, 21.2, 2*X, F+STEP, 3.4, side,
          top="646264", bottom=False)
    for sign in (-1, 1):
        for a, b, z in [(-F, STEP, 24.6), (STEP, F, 21.2)]:
            m.box(sign*(X-.09), (a+b)/2, z, .18, b-a, .32, shade, top=stone)
    m.box(0, -F+.09, 24.6, 2*X-.36, .18, .32, shade)
    m.box(0, STEP-.09, 24.6, 2*X-.36, .18, .32, shade)
    for x, y, w, d in [(-1.25, -3.4, 2.8, 3.9), (1.6, 2, 1.4, 1.8)]:
        m.box(x, y, 24.6, w, d, .22, edge, top="989695")
        if m.detail:
            for i in (-1, 0, 1):
                m.box(x+i*w*.28, y, 24.82, .06, d, .07, iron)
    if m.detail:
        for y in (-11, -8.6):
            m.column(2.3, y, 24.6, .24, .32, edge, 8)
        m.box(-2.35, 8, 21.2, 1, 1.6, .53, edge, top="a6a39f")

    for y, floors in [(-F, [1, 5.2, 9.5, 13.65, 18, 21.65]), (STEP, [21.65])]:
        wall = m.wall((-X, y), (X, y)) if y < 0 else m.wall((X, y), (-X, y))
        for z in floors:
            for x in (-2, 0, 2):
                s = X+x
                w = 1.32 if y < 0 else 1.74
                wall.panel(s, z, w+.18, 2.55, iron)
                wall.panel(s, z+.1, w, 2.34, room_window("506471", *wall.pt(s, z)), .075)
                if m.detail:
                    wall.panel(s, z+1.4, w, .09, edge, .12)
                    wall.box(s, z-.1, w+.29, .19, .12, stone, .08)

    front = m.wall((X, F), (-X, F))
    def slab(x, z, w, h, depth, tint):
        front.box(X-x, z, w, depth, h, tint, depth/2)

    front.panel(X, 0, 2*X, 21.52, stone, .025)
    slab(0, .02, 5.56, 4.31, .07, iron)
    for x, width in [(-1.98, 1.15), (-.39, 1.38), (.97, 1.17), (2.14, 1.02)]:
        front.panel(X-x, .19, width, 2.66, room_window("435662", x, F, .19), .12)
        if m.detail:
            front.panel(X-x, 2.27, width, .1, iron, .16)
            if x < .1:
                slab(x-.36, .89, .055, .65, .21, high)
    slab(-1.21, 0, .28, 4.32, .24, shade)
    slab(.78, 2.95, 3.72, 1.05, .32, edge)
    slab(-1.99, 2.85, 1.36, .19, .84, iron)
    if m.detail:
        for x in (-3.02, 3.02):
            slab(x, 0, .77, .42, .29, shade)
            slab(x, 2.46, .39, 1.87, .24, high)
        for i in range(31):
            slab((i-15)*.21, 4.39, .105, .17, .31, high)
    slab(0, 4.56, 6.82, .22, .47, high)
    slab(0, 4.78, 6.8, .12, .35, shade)

    # Faceted iron oriel, with a continuous transom and raised spandrel panels.
    corners = [(2.48, F+.09), (1.19, F+.58), (-1.19, F+.58), (-2.48, F+.09)]
    m.prism(corners, 4.9, 15.66, iron)
    for j, (a, b) in enumerate(zip(corners, corners[1:])):
        wall = m.wall(a, b)
        c = wall.length/2
        for z, h in [(5.04, 3.52), (9.72, 3.03), (14.12, 1.48)]:
            pane = room_window("42596b", *wall.pt(c, z))
            wall.panel(c, z, 2*c-.22, h, pane, .05)
            wall.panel(c, z+h-.92, 2*c-.2, .12, iron, .09)
            if m.detail:
                for s in (.07, 2*c-.07):
                    wall.box(s, z-.05, .09, .12, h+.1, edge, .09)
                wall.panel(c, z+h-.74, 2*c-.22, .05, edge, .1)
        for z in (8.66, 12.87):
            wall.box(c, z, 2*c, .16, .13, edge, .08)
            wall.box(c, z+.82, 2*c, .22, .14, edge, .11)
            if m.detail:
                wall.panel(c, z+.24, 2*c-.27, .5, edge, .05)
                wall.panel(c, z+.31, 2*c-.42, .36, iron, .09)
    for x in (-2.95, 2.95):
        slab(x, 4.9, .92, 12.51, .19, shade)
        if m.detail:
            for i in range(26):
                slab(x, 4.9+.48*i, .91, .446, .29, stone)
    # Segmental arch and fan of tapered stones.
    def arch(t, r, out):
        return (r*cos(t), F+out, 15.62+(r-1.64)*sin(t))

    for i in range(17):
        a, b = pi*i/17, pi*(i+1)/17
        m.tri((0, F+.12, 15.62), arch(a, 2.5, .12), arch(b, 2.5, .12), glass("415261"))
        d = .37 if i == 8 else .26
        m.quad(arch(a, 2.5, d), arch(a, 3.38, d),
               arch(b-.009, 3.38, d), arch(b-.009, 2.5, d), high if i == 8 else stone)
    for x in (-1.19, 1.19):
        slab(x, 15.66, .14, .73, .32, iron)
    for z, w, h, d, color in [(13.59, 2.62, .16, .91, edge),
                               (17.71, 6.76, .16, .66, shade),
                               (17.87, 6.82, .25, .94, high),
                               (18.12, 6.73, .12, .81, stone),
                               (21.28, 6.83, .24, .43, high)]:
        slab(0, z, w, h, d, color)
    m.tri((1.31, F+.88, 13.75), (-1.31, F+.88, 13.75), (0, F+.88, 14.17), iron)
    for x in (-2.92, 0, 2.92):
        slab(x, 16.6, .47, 1.11, .45, stone)
        slab(x, 17.23, .63, .48, .68, high)
        if m.detail:
            for dx in (-.15, 0, .15):
                slab(x+dx, 16.75, .07, .57, .51, shade)
    slab(0, 18.24, 4.96, 2.48, .1, iron)
    for x in (-1.58, 0, 1.58):
        front.panel(X-x, 18.31, 1.45, 2.24, room_window("42596b", x, F, 18.31), .16)
    for z, width, out in [(14.08, 3.3, .79), (18.27, 6.53, .84)]:
        for rise in (0, .7):
            m.box(0, F+out, z+rise, width, .08, .075, iron)
        n = int(width*5) if m.detail else 6
        for i in range(n+1):
            m.box(width*(i/n-.5), F+out, z+.075, .055, .06, .625, iron)
