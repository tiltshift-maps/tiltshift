from art import brick, glass, metal, room_window

PLACE = dict(name="158 Franklin Street", group="building",
             at=[-74.00810384, 40.7194442], angle=-7.350755,
             replace=[[0, 0, 3, 5]],
             view=[0, -10.9, 14.4, 20.76, 37, 21], frame=330)

FRONT = -11.52
ROOF = 22.86
red = brick("ab5544")
stone = "c38769"
brown = metal("623f34")
teal = metal("226265")
edge = metal("418281")
iron = metal("322f33")


def build(m):
    close = m.detail
    box = m.box
    m.prism([(-3.697, FRONT), (3.7, FRONT), (3.704, 11.52),
             (-3.699, 11.52)], 0, ROOF, brick("985042"), cap="958982")

    # Depth from the front plane to the exposed face of each casting.
    def face(x, z, w, h, depth, paint, start=-.02):
        box(x, FRONT-(depth+start)/2, z, w, depth-start, h, paint)

    # Tall shop portals and two fluted cast iron columns.
    for x in (-2.16, 0, 2.16):
        face(x, .51, 2.09, 3.67, .084, iron)
        face(x, 3.24, 1.85, .69, .118, glass("485057") if x < 2 else "544849", .068)
        count = 2 if x < 2 else 1
        for j in range(count):
            u = x + (j-(count-1)/2)*.94
            width = .79 if count == 2 else 1.83
            face(u, 1.23, width, 1.81, .122, glass("567077"), .065)
            if close:
                face(u, .71, width, .43, .135, "514443", .066)
                if count == 2:
                    face(u+(.31 if j == 0 else -.31), 1.32, .046, .46, .18,
                         metal("ca9f60"), .10)
    for s in (-1, 1):
        face(s*3.44, .45, .50, 3.74, .285, teal)
        if close:
            for z in (.69, 1.88, 3.07):
                face(s*3.44, z, .37, .94, .32, edge, .26)
                face(s*3.44, z+.07, .28, .80, .35, teal, .30)
        x = s*1.08
        if close:
            m.lathe(x, FRONT-.14, [(.225,.52),(.225,.68),(.16,.78),
                    (.16,1.62),(.137,1.68),(.137,3.65),(.23,3.9),(.23,4.12)], teal, 12)
            for z in (.70, 1.61, 2.5, 3.58, 3.92):
                m.column(x, FRONT-.14, z, .245 if z > 3.8 else .18, .075, edge, 12)
        else:
            m.column(x, FRONT-.14, .51, .17, 3.65, teal, 8)
    face(0, 4.07, 7.37, .48, .34, teal)
    face(0, 4.51, 7.39, .16, .55, edge)
    if close:
        for j in range(17):
            face((j-8)*.43, 4.21, .115, .315, .505, teal, .295)
        face(0, 4.08, 7.35, .075, .385, edge, .29)

    # Loading platform, inset stair and returns.
    face(0, 0, 7.32, .55, 1.02, iron)
    for s in (-1, 1):
        face(s*2.39, 0, 2.54, .55, 1.87, iron, 1.02)
        for d in (1.07, 1.82):
            face(s*1.15, .53, .065, .96, d+.035, iron, d-.035)
        face(s*1.15, 1.43, .07, .07, 1.9, iron, 1.01)
        face(s*2.37, 1.43, 2.47, .07, 1.86, iron, 1.79)
        face(s*3.57, .54, .07, .92, 1.85, iron, 1.78)
    for j in range(3):
        face(0, 0, 2.22, .14*(3-j), 1.32+.30*j, iron, 1.02+.30*j)

    # Five horizontal loft lights per stack. Continuous outboard brick piers.
    for s in (-1, 1):
        x = s*3.31
        face(x, 4.67, .765, 17.96, .213, red)
        for z in (5.18, 6.04, 7.05, 8.14, 11.69, 15.21, 18.64, 22.15):
            face(x, z, .77, .14, .268, stone, .18)
        if close:
            for dx in (-.13, .13):
                face(x+dx, 15.63, .075, 2.8, .24, "78382e", .19)
            for z in (8.32, 18.91):
                face(x, z, .74, .25, .32, stone, .17)
                face(x, z+.25, .77, .10, .40, "dda67e", .19)
    for i, (z, h) in enumerate(((4.89,3.08),(8.76,2.77),(12.26,2.74),
                                (15.74,2.67),(19.22,2.43))):
        face(0, z-.21, 5.86, .21, .29, brown)
        face(0, z+h, 5.86, .18, .26, brown)
        for x in (-.97, .97):
            face(x, z, .255, h, .213, brown)
            if close:
                face(x, z+.16, .105, h-.32, .242, "865840", .18)
                face(x, z+h-.19, .34, .185, .30, stone, .145)
        for j, x in enumerate((-1.96, 0, 1.96)):
            pane = room_window(("496471","66818b","526773")[(i+j*2)%3], x, FRONT+.12, z)
            face(x, z, 1.79, h, .065, iron)
            face(x, z+.074, 1.65, h-.148, .092, pane, .045)
            face(x, z+h*.49, 1.71, .093, .143, iron, .074)
            if close:
                face(x, z+.033, .045, h-.066, .154, iron, .052)
                face(x, z+h+.135, 1.87, .067, .303, stone, .24)
            box(x, 11.54, z+.16, 1.39, .10, h-.34, brown)
            box(x, 11.59, z+.24, 1.21, .09, h-.5,
                room_window("536978", x, 11.52, z))
            if close:
                box(x, 11.63, z+h*.46, 1.33, .11, .085, iron)
                box(x, 11.6, z+.04, 1.57, .26, .14, stone)

    # Narrow iron escape with diagonal runs and hanging lower ladder.
    decks = [4.75, 8.62, 12.12, 15.6, 19.08]
    for i, z in enumerate(decks):
        face(0, z, 2.14, .114, 1.24, iron, .22)
        face(0, z+.97, 2.14, .069, 1.24, iron, 1.17)
        for s in (-1, 1):
            face(s*1.025, z+.97, .067, .069, 1.19, iron, .06)
            face(s*1.025, z+.09, .06, .91, .34, iron, .28)
        intervals = 12 if close else 4
        for j in range(intervals+1):
            face(2.05*(j/intervals-.5), z+.09, .042, .91, 1.226, iron, 1.184)
        if i:
            low = decks[i-1]
            for d in (.51, 1.02):
                m.beam((.92, FRONT-d, low+.08), (-.92, FRONT-d, z+.05), .047, iron, 5)
            if close:
                for j in range(1, 12):
                    face(.92-1.84*j/12, low+(z-low)*j/12, .21, .062, 1.05, iron, .48)
    if close:
        for x in (-.56, .02):
            face(x, 3.89, .042, 1.0, 1.225, iron, 1.18)
        for j in range(3):
            face(-.27, 3.97+.28*j, .57, .043, 1.23, iron, 1.19)

    # Unadorned top fascia with weathered coping, stepped roof finishes.
    face(0, 21.86, 5.86, .85, .155, brick("bb7360"))
    face(0, 22.71, 7.38, .55, .176, "ae9381", -.31)
    face(0, 23.26, 7.39, .10, .23, brown, -.34)
    for s in (-1, 1):
        box(3.58*s, .04, ROOF, .21, 22.48, .32, "aa8673")
    box(0, 11.38, ROOF, 6.94, .26, .32, stone)
    box(0, 6.75, ROOF, 6.87, 8.86, .052, "bdb4a7")
    box(-1.43, 2.05, ROOF, 3.89, 5.41, .124, "c2a479")
    box(-2.23, -7.64, ROOF, 2.29, 3.73, 2.39, brick("82534a"))
    box(-2.23, -7.64, 25.25, 2.42, 3.88, .17, metal("74797a"))
    box(1.76, -9.14, ROOF, 1.67, 1.81, .67, "726359")
    box(1.76, -9.14, 23.53, 1.51, 1.66, .14, glass("799399"))
    for x, y in ((-2.45,-4.56), (2.33,1.69), (2.44,4.1)):
        box(x, y, ROOF, 1.29, 1.47, .81, metal("827e75"))
        if close:
            m.column(x, y, 23.67, .46, .09, iron, 10)
            m.column(x, y, 23.76, .19, .07, "9a978d", 8)
    if close:
        for x, y in ((-2,1),(-1,3.6),(.31,8),(2.69,-6)):
            m.column(x, y, ROOF, .13, .68, brown, 8)
            m.column(x, y, 23.54, .19, .11, "b1a895", 8)
