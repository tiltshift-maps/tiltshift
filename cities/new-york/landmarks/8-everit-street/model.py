"""8 Everit Street. Local +Y runs back from the stoop toward Furman."""
from art import brick, glass, metal, window

PLACE = dict(name="8 Everit Street", at=[-73.9945529, 40.70254342],
             angle=65, group="building", replace=[[0, 0, 2, 2]],
             view=[0, -3, 4.25, 20.35, 56, -88], detail=52)

IRON = metal("333337")
STONE = "c4b39c"
SASH = "443637"
RED = brick("975442")


def build(m):
    # Rotated city footprint in metres. Keep the shared long walls plain below
    # the abutting roofs. Only the last stretch of the right wall faces the yard.
    w, d = 3.73, 7.89
    ring = [(-w, -d), (w, -d), (w, d), (-w, d)]
    m.prism(ring, 0, 8.98, RED, "ddd8cb")
    front, flank, rear, blind = m.walls(ring)

    def sash(wall, x, z, width, height, occupied=False):
        pane = window("62727b") if occupied else glass("455664")
        wall.panel(x, z, width, height, SASH, .03)
        wall.panel(x, z+.09, width-.18, height-.18, pane, .065)
        wall.panel(x, z+height*.49, width-.14, .075, IRON, .10)
        wall.box(x, z-.115, width+.21, .23, .115, STONE, .075)
        if m.detail:
            for sign in (-1, 1):
                wall.box(x+sign*(width/2-.04), z, .08, .15, height, SASH, .05)
            wall.panel(x, z+.1, .036, height-.2, IRON, .125)
            wall.box(x, z+height, width+.12, .115, .15, brick("814334"), .025)

    for i, x in enumerate((1.22, 3.64, 6.16)):
        sash(front, x, 5.48, 1.15, 1.82, i == 1)
    sash(front, 1.22, 1.36, 1.37, 2.71)
    for x in (2.05, 4.04, 7.65, 10.32, 13.62):
        sash(flank, x, 5.92, 1.02, 1.54, x == 10.32)
    for x in (1.48, 3.73, 5.98):
        sash(rear, x, 5.83, 1.05, 1.65)

    # Continuous stone head ends before the separate right-hand entrance.
    front.box(2.46, 4.08, 4.92, .16, .31, STONE, .04)
    front.box(6.13, 4.08, 1.74, .13, .21, brick("713d34"), .03)
    for x, width, leaves in ((3.63, 1.96, 2), (6.13, 1.49, 1)):
        front.panel(x, 1.05, width, 3.03, "30252a", .045)
        step = (width-.16)/leaves
        for j in range(leaves):
            cx = x+(j-(leaves-1)/2)*step
            front.panel(cx, 1.12, step-.055, 2.17, "523a35", .085)
            front.panel(cx, 3.41, step-.07, .55, glass("52616b"), .09)
            if m.detail:
                for z, h in ((1.29, .59), (2.04, 1.09)):
                    front.panel(cx, z, step-.25, h, "392d2a", .12)
                front.box(cx, 1.92, .32, .11, .065, metal("c69b62"), .104)
                front.panel(cx, 3.42, .04, .53, IRON, .13)
        front.box(x, 3.3, width+.03, .19, .095, SASH, .055)
    front.box(1.14, .14, 2.28, .15, .22, STONE, .05)
    front.panel(1.2, .44, 1.38, .57, IRON, .04)
    if m.detail:
        for j in range(10):
            front.panel(.58+j*.138, .44, .04, .57, "79716a", .08)

    # Six separate risers, deeper landing and three rail runs.
    for i in range(6):
        front.box(4.77, 0, 4.95, .29, .18*(i+1), "b2a798", 2.115-.29*i)
    front.box(4.77, 0, 4.95, .52, 1.08, "b2a798", .26)
    for x in (2.43, 5.04, 7.10):
        for i in (0, 3, 5):
            front.box(x, .18*(i+1), .064, .064, .94, IRON, 2.115-.29*i)
        m.beam(front.pt(x, 1.12, 2.115), front.pt(x, 2.02, .665), .05, IRON)
        m.beam(front.pt(x, 2.02, .665), front.pt(x, 2.02), .05, IRON)

    # Thin coping around a light membrane and modest roof fixtures.
    for wall in (front, flank, rear, blind):
        span = wall.length if wall in (front, rear) else wall.length-.42
        wall.box(wall.length/2, 8.98, span, .21, .33, RED, -.105)
        wall.box(wall.length/2, 9.31, span, .21, .08, "75665c", -.105)
    front.box(3.73, 9.39, 1.44, .22, .25, RED, -.11)
    front.box(3.73, 9.64, 1.55, .29, .085, "86776a", -.11)
    m.box(.36, -3.9, 8.98, 2.52, 2.19, .15, metal("928e84"), top="e8e4db")
    m.box(-2.85, 5.79, 8.98, .74, .88, 1.02, RED)
    m.box(-2.85, 5.79, 10, .85, .99, .12, STONE)
    if m.detail:
        for x in (-.73, .36, 1.45):
            m.box(x, -3.9, 9.13, .055, 2.15, .045, "afa99d")
        for y in (-6.4, 2.3, 5.2):
            m.column(2.95, y, 8.98, .13, .39, IRON, 8)
            m.column(2.95, y, 9.37, .18, .075, "96928c", 8)
        front.box(2.3, .45, .087, .14, 8.51, metal("77554a"), .165)
        for z in (1.15, 4.56, 8.72):
            front.box(2.3, z, .14, .28, .08, IRON, .125)
