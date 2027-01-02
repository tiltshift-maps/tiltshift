"""George Clark House. Local x runs back from Ninth, y uptown."""
from art import brick, glass, metal, room_window

X, Y = 9.066, 3.819
STEP = 4.51
PLACE = dict(name="George Clark House", at=[-74.001938, 40.74521062],
             angle=-28.90117, group="building", view=[-2, -1, 7, 20.05, 58, 81],
             detail=52, replace=[[0, 0, 2, 2]],
             buildingCut=[[(-X, 3), (X, 3), (X, Y), (-X, Y)],
                          [(8.78, -Y), (X, -Y), (X, 3), (8.78, 3)]])

red = brick("a84e50")
iron = metal("283838")
sage = metal("39605a")
stone = "926655"
shadow = "352c30"
shop = "302e34"


def sash(m, wall, s, z, h, paired=False, rear=False):
    w = 1.19 if paired else 1.07
    pane = room_window("56717a", *wall.pt(s, z))
    wall.panel(s, z, w+.11, h+.08, shadow)
    wall.panel(s, z+.07, w-.10, h-.10, pane, .064)
    wall.box(s, z+h+.04, w+.24, .15, .21, stone)
    wall.box(s, z-.07, w+.18, .21, .11, stone)
    if not m.detail:
        return
    if paired:
        wall.box(s, z+h+.25, w+.39, .31, .09, "ad8066")
        wall.panel(s, z, .12, h, sage, .091)
    else:
        for dx in (-.16, .16):
            wall.panel(s+dx, z, .026, h, iron, .09)
        for t in (.25, .75):
            wall.panel(s, z+t*h, w, .031, iron, .09)
    wall.panel(s, z+h*.5, w, .068, iron, .096)
    if not rear and not paired and z < 5:
        wall.box(s, z+.49, w+.09, .06, .054, iron, .17)
        for i in range(-5, 6):
            wall.panel(s+i*.1, z, .038, .49, iron, .17)


def storefront(m, front, side):
    # The narrow side return shares the display glazing and rolled valance.
    for wall, length, panes in ((front, 2*Y, ((1.39, 2.23), (6.46, 1.86))),
                                (side, 2.47, ((1.24, 1.95),))):
        c = length/2
        wall.box(c, 0, length, .18, 3.98, shop, .08)
        for s, width in panes:
            wall.panel(s, .74, width, 2.43, glass("42565a"), .196)
            wall.box(s, .66, width+.12, .16, .1, "534748", .21)
            if m.detail:
                n = 4 if width > 2 else 3
                for i in range(1, n):
                    wall.panel(s+width*(i/n-.5), .73, .054, 2.46, shop, .23)
                for z in (1.51, 2.34):
                    wall.panel(s, z, width, .048, shop, .23)
                wall.panel(s, .16, width-.15, .36, "413a3d", .21)
        wall.box(c, 3.24, length, .25, .77, "26262d", .15)
        lip = .9 if wall is front else .67
        m.quad(wall.pt(0, 3.13, lip), wall.pt(length, 3.13, lip),
               wall.pt(length, 3.47, .26), wall.pt(0, 3.47, .26), "33343d")
        wall.box(c, 3.01, length, .07, .15, shop, lip)
        wall.panel(c, 3.14, length, .045, "e8dac1", lip+.04)
        for p in (.14, length-.14):
            wall.box(p, 0, .24, .28, 3.25, shop, .15)
    front.panel(3.99, 0, 2.35, 3.18, "19191f", .19)
    for s in (2.68, 5.32):
        front.box(s, 0, .32, .31, 3.25, shop, .23)
    for s in (3.46, 4.52):
        front.panel(s, .07, .94, 2.54, "40373a", .22)
        front.panel(s, .75, .72, 1.68, glass("5d625d"), .25)
        if m.detail:
            front.panel(s, .17, .72, .44, shop, .26)
            front.panel(s, 1.05, .19, .055, "dbb47a", .28)
    if m.detail:
        for i in range(5):
            front.panel(4, 2.74+.084*i, 2.18, .04, "484047", .24)
        front.box(.08, 0, .105, .13, 3.28, sage, .37)


def build(m):
    m.box(0, 0, 0, 2*X, 2*Y, 4.5, brick("9f4141"), top="887f77")
    m.box((STEP-X)/2, 0, 4.5, STEP+X, 2*Y, 9.76, red, top="d0ccc1")
    front = m.wall((-X, Y), (-X, -Y))
    side = m.wall((-X, -Y), (X, -Y))
    back = m.wall((STEP, -Y), (STEP, Y))
    storefront(m, front, side)
    for floor, (z, h) in enumerate(((4.46, 2.21), (8.05, 1.96), (11.6, 1.46))):
        for i, s in enumerate((1.32, 3.89, 6.39)):
            sash(m, front, s, z, h)
            sash(m, back, s, z+.08, h-.17, rear=True)
            if m.detail and (floor == 2 and i or floor == 1 and i != 0):
                front.box(s, z-.63, .72, .18, .54, "967a69", .06)
                for j in range(4):
                    front.panel(s, z-.54+.105*j, .64, .046, shadow, .18)
        sash(m, side, 6.92, z+.29, h-.27, paired=True)
    # Residential access and the smaller opening on West 21st.
    sash(m, side, 9.57, .86, 1.94, paired=True)
    side.box(12.26, 0, 1.63, .18, 3.11, shadow)
    side.panel(12.26, .08, 1.24, 2.9, iron, .12)
    side.panel(12.26, .89, .94, 1.35, glass("536369"), .16)
    side.panel(12.26, 2.48, 1.09, .42, glass("666f65"), .16)
    side.box(12.26, 3.11, 1.87, .34, .21, stone)
    for s in (14.84, 16.94):
        sash(m, side, s, .78, 2.04, rear=True)
    side.box(15.86, 3.22, 4.21, .36, .14, iron, .1)
    if m.detail:
        for j in range(24):
            side.panel(13.9+j*.17, 3.33, .04, .84, iron, .24)
        side.box(15.86, 4.17, 4.21, .06, .06, iron, .24)
        side.box(13.5, 0, .09, .1, 14.16, iron, .07)
    # Bracketed avenue crown and stepped gable parapet.
    for z, depth, h, color in ((13.66, .22, .11, sage), (13.77, .28, .39, iron),
                               (14.16, .65, .16, sage), (14.32, .76, .09, iron)):
        front.box(Y, z, 2*Y, depth, h, color)
    if m.detail:
        for i in range(12):
            front.box(.26+i*.645, 13.83, .17, .33, .33, sage, .22)
    for sign in (-1, 1):
        y = sign*(Y-.105)
        m.box(-2.28, y, 14.26, 13.57, .21, .19, red)
        m.box(-2, y, 14.45, 8.3, .21, .49, red, top=stone)
        for x, h in ((-6.4, .96), (1.72, 1.51)):
            m.box(x, sign*(Y-.255), 14.26, 1.28, .51, h, brick("85463e"))
            m.box(x, sign*(Y-.27), 14.26+h, 1.35, .54, .09, "b59b84")
    for x in (-X+.1, STEP-.1):
        m.box(x, 0, 14.26, .19, 2*Y, .16, stone)
    for x in (-6.77, 2.46):
        m.box(x, 1.46, 14.26, 1.39, 1.92, .2, "817c75")
        m.box(x, 1.46, 14.46, 1.18, 1.71, .12, glass("95a4a1"))
        if m.detail:
            m.box(x, 1.46, 14.58, .065, 1.72, .04, iron)
    m.box(-1.95, -.8, 14.26, .68, .68, .21, "a79b8a")
    m.column(-1.95, -.8, 14.47, .21, .5, metal("bcb9ad"), 8)
    m.box(6.25, 1.65, 4.5, 1.41, 1.13, .76, metal("666460"))
    if m.detail:
        for w in (m.wall((-8.68, 3.46), (-8.68, -3.46)),
                  m.wall((-8.68, -3.46), (4.17, -3.46)),
                  m.wall((4.17, -3.46), (4.17, 3.46)),
                  m.wall((4.17, 3.46), (-8.68, 3.46))):
            w.box(w.length/2, 15.31, w.length, .05, .05, iron)
            n = round(w.length/.24)
            for j in range(n):
                w.panel(w.length*j/n, 14.26, .032, 1.06, iron)
