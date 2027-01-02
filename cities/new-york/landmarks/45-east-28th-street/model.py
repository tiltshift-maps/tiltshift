"""45 East 28th Street. Local X follows the block towards Park Avenue."""
from art import brick, glass, metal, room_window, warm

PLACE = dict(name="The Churchill Tavern", at=[-73.98438587, 40.74369697],
             angle=-28.927365, group="building", replace=[[0, 0, 2, 2]],
             view=[0, -13.65, 7.7, 21.49, 22, 32], frame=320, detail=52)

W, D = 3.657, 14.793
iron = metal("302e30")
stone = "b4a696"
sash = "473931"
soot = "25272a"
gold = metal("c19350")


def rooms(m, wall, bays, floors, street=False):
    for row in floors:
        z = 5.31 + 2.735 * row
        for i, x in enumerate(bays):
            w = 1.05 if street else .94
            h = 1.78 if row < 3 else 1.64
            tint = ("4b6571", "394854", "50616a")[(row + i) % 3]
            pane = room_window(tint, *wall.pt(x, z))
            wall.panel(x, z-.07, w+.18, h+.14, "281f22", .035)
            wall.panel(x, z, w, h, pane, .072)
            wall.box(x, z-.15, w+.29, .26, .13, stone, .08)
            if street or m.detail:
                wall.box(x, z+h+.055, w+.24, .21, .245, stone, .062)
                wall.panel(x, z+.51*h, w, .075, sash, .12)
            if m.detail:
                for side in (-1, 1):
                    wall.box(x+side*(w/2+.024), z, .064, .14, h, sash, .069)
                wall.box(x, z+h-.04, w, .17, .084, sash, .065)
                if street and (row, i) in ((1, 2), (2, 0)):
                    wall.box(x, z, .72, .47, .37, "b5aba0", .21)
                    for j in range(4):
                        wall.panel(x, z+.055+j*.076, .57, .038, iron, .48)


def tavern(m, f):
    # Black joinery, small panes below a deep fascia, high clerestory.
    f.box(W, 0, 7.24, .21, 4.79, soot, .08)
    for x in (.23, 3.35, 5.75, 7.06):
        f.box(x, 0, .235, .32, 4.66, iron, .135)
        if m.detail:
            f.box(x, .04, .29, .41, .37, "393636", .17)
            f.box(x, 2.88, .3, .4, .11, "49413c", .16)
    for i, (x, w) in enumerate(((1.79, 2.76), (4.55, 2.05), (6.39, .94))):
        f.panel(x, .37, w, 1.89, warm("875938") if i == 1 else glass("534c43"), .23)
        f.panel(x, 3.31, w, 1.17, glass("6f7977"), .23)
        n = (4, 2, 1)[i]
        for j in range(1, n):
            f.box(x-w/2+j*w/n, .33, .09, .15, 2, iron, .245)
        for j in range(1, 2*n):
            f.panel(x-w/2+j*w/(2*n), 3.31, .045, 1.17, soot, .275)
        for z in (.97, 1.64, 3.87):
            f.panel(x, z, w, .064, iron, .305)
        if m.detail:
            f.box(x, .24, w+.05, .19, .105, sash, .235)
            f.panel(x, 2.35, w, .43, "483932", .24)
            if i:
                f.box(x+.13, .91, .045, .26, .39, gold, .31)
    f.box(1.79, 2.4, 2.44, .14, .29, gold, .25)
    f.box(W, 3.06, 7.27, .52, .17, iron, .245)
    f.box(W, 4.55, 7.29, .62, .21, iron, .29)
    f.box(W, 4.76, 7.3, .52, .095, stone, .23)
    for x in (.24, 5.75):
        f.box(x, 2.48, .18, .32, .31, warm("e8bd75"), .417)
        f.box(x, 2.79, .24, .37, .07, iron, .43)
    # Two unlettered signboards with iron bracket and droppers.
    f.box(6.95, 4.91, .53, .32, 4.91, iron, .14)
    f.panel(6.95, 5, .4, 4.72, "604439", .34)
    f.box(5.43, 4.27, .095, 2.06, .09, iron, 1.025)
    for out in (.72, 1.74):
        f.box(5.43, 3.89, .05, .052, .38, iron, out)
    f.box(5.43, 3.21, .13, 1.51, .68, iron, 1.23)
    f.box(5.43, 3.42, .17, 1.36, .19, gold, 1.23)
    if m.detail:
        for j in range(28):
            x = .33 + j*.246
            f.box(x, 3.2, .232, .27, .11+.045*(j%3), "41513a", .4)
            f.box(x, 3.24, .1, .13, .09, ("ad5652", "d6b799", "7c4241")[j%3], .55)


def build(m):
    front = m.wall((-W, -D), (W, -D))
    m.box(0, 0, 0, 2*W, 2*D, 16.31, brick("9e5040"), top="716b65")
    tavern(m, front)
    rooms(m, front, [W-2, W, W+2], range(4), True)
    rooms(m, m.wall((W, D), (-W, D)), [W-2, W, W+2], range(4))
    rooms(m, m.wall((W, -D), (W, D)), [15.2, 18, 21.6, 24.4, 27.2], range(4))

    for side in (-1, 1):
        m.box(side*(W-.09), 0, 16.31, .18, D*2, .39, "795044", top=stone)
        m.box(0, side*(D-.1), 16.31, 2*W-.36, .2, .39, brick("994d3f"), top=stone)
    front.box(W, 15.78, 7.3, .26, .14, "703e34", .09)
    front.box(W, 16.25, 7.3, .44, .17, "613d34", .197)
    front.box(W, 16.56, 7.3, .53, .14, stone, .25)
    if m.detail:
        for i in range(22):
            front.box(.28+i*.322, 16.025, .16, .32, .225, "874334", .133)

    # Raised east roof plane, with a short setback behind the street coping.
    m.box(2, -6.89, 16.31, 3.13, 13.62, 3.53, brick("805449"), top="877f75")
    m.box(2, -6.89, 19.84, 3.22, 13.71, .16, metal("afa99f"))
    for y in (-12, -8, -4):
        m.box(.41, y, 17.48, .15, 1.25, 1, iron)
        if m.detail:
            for i in range(7):
                m.box(.322, y, 17.56+i*.13, .065, 1.12, .052, metal("777674"))
    m.box(1.85, 7, 16.31, 2.28, 7.4, .35, "534e47")
    m.box(1.85, 7, 16.66, 2.36, 7.48, .17, metal("c4c2b8"))
    if m.detail:
        for y in (4, 5.5, 7, 8.5, 10):
            m.box(1.85, y, 16.83, 2.31, .07, .05, "918f86")
    for x, y in ((-1.85, -10), (-1.42, -6.4), (-2, 10.5)):
        m.box(x, y, 16.31, 1.24, 1.42, .6, "a59989")
        m.column(x, y, 16.91, .48, .14, iron, 10)
        if m.detail:
            m.column(x, y, 17.05, .13, .065, "90887c", 8)
