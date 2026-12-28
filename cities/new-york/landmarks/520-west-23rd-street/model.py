from art import brick, glass, metal, room_window

PLACE = dict(name="The Marais", at=[-74.00516775, 40.74785243],
             angle=-28.961695, group="building", view=[1, 3, 22, 19.02, 40, -111],
             replace=[[0, 0, 3, 3]],
             buildingCut=[[(-18.659, -10.322), (-18.02, -10.322),
                           (-18.02, 9.61), (-18.659, 9.61)]])

red = brick("b35c4b")
buff = brick("d9b799")
trim = metal("e1d4bd")
frame = metal("524c48")
roof = "b5a79b"
west, east = -18.66, 16.60
back, street = -7.03, 10.322


def build(m):
    def block(l, r, b, f, z, h, paint, cap=roof):
        m.box((l+r)/2, (b+f)/2, z, r-l, f-b, h-z, paint, top=cap, bottom=False)

    # Ground floor spans the full parcel frontage. The thinner side faces the park.
    block(west, 18.66, -10.323, street, 0, 4, buff)
    block(west, east, back, street, 4, 6.8, buff, False)
    block(west, east, back, street, 6.8, 29.2, red)
    block(west, east, back, 7.54, 29.2, 44, red)
    block(west, -3.65, -10.323, back, 4, 10.6, buff)
    block(-3.65, 5.07, -10.323, back, 4, 29.2, red)
    # Warm returns and pale cap along the west party line.
    block(west, -16.14, street, street+.06, 6.8, 29.2, buff)
    block(west, -17.06, 7.54, 7.60, 29.2, 44, buff)

    def fen(w, s, z, width, tall=False, index=0):
        sill = z + (.23 if tall else .74)
        h = 2.24 if tall else 1.73
        color = ("688492", "536c7a", "728996", "607483")[(index+int(z)) % 4]
        pane = room_window(color, *w.pt(s, sill))
        w.panel(s, sill, width, h, pane, .09)
        if m.detail:
            w.panel(s, sill-.08, width+.16, h+.16, frame, .05)
            for dx in ((-.27, .27) if width > 2.55 else (0,)):
                w.panel(s+dx*width, sill, .075, h, frame, .13)
            if tall:
                w.panel(s, sill+.54, width, .09, trim, .14)
                w.panel(s, sill, width*.49, .49, "aeb2a9", .13)
            else:
                w.panel(s, z+.18, 1.17, .34, "835e50" if z>6 else "aa9079", .095)
                w.panel(s, sill-.075, width+.15, .075, trim, .15)

    def guard(w, x, z, width):
        w.panel(x, z+.91, width, .085, trim, .04)
        for i in range(5):
            w.panel(x+width*(i-2)/4, z, .06, .96, trim, .04)
        if m.detail:
            for i in range(12):
                w.panel(x+width*((i+.5)/12-.5), z, .035, .91, trim, .04)

    # Paired narrow bays flank two nearly full-height stacks.
    bays = [(2.05, 2.83), (5.37, 1.92), (8.16, 1.92), (11.53, 2.82),
            (15.47, 2.95), (19.51, 2.83), (22.95, 1.94), (25.86, 1.94),
            (29.95, 3.04), (33.66, 1.86)]
    for f in range(1, 15):
        upper = f >= 10
        z = 29.2+(f-10)*2.93 if upper else 4+(f-1)*2.8
        y = 7.54 if upper else street
        front = m.wall((east, y), (west, y))
        side = m.wall((east, back), (east, y))
        for j, (s, width) in enumerate(bays):
            fen(front, s, z, width, f>1 and j in (3, 5, 9), j)
        for j in range(4):
            fen(side, (j+.5)*side.length/4, z, (2.54, 1.72, 1.72, 2.54)[j], j==1, j)
        if f>1:
            front.panel(17.63, z-.06, 35.25, .135, trim, .17)
            side.panel(side.length/2, z-.06, side.length, .135, trim, .16)
        if m.detail and f>1:
            for s in (2.05, 15.47, 29.95):
                front.box(s, z+2.49, 3.96, .27, .12, trim, .09)
        # Rear service wing and stacked south balconies.
        rear = m.wall((west, back), (east, back))
        for j in range(9):
            x = west+(j+.5)*35.26/9
            wing = (-3.65<x<5.07 and f<10) or (x<-3.65 and f<3)
            wall = m.wall((west, -10.323), (east, -10.323)) if wing else rear
            balcony = not wing and j in (1, 3, 6, 8)
            fen(wall, x-west, z, 2.65, balcony, j)
            if balcony:
                m.box(x, back-.74, z, 3.28, 1.5, .16, "d5c4af")
                rail = m.wall((x-1.59, back-1.44), (x+1.59, back-1.44))
                guard(rail, 1.59, z+.16, 3.18)
                if m.detail:
                    for dx in (-1.59, 1.59):
                        m.box(x+dx, back-.72, z+1.07, .07, 1.42, .07, trim)
    # Slightly proud brick end pier and recessed-looking shadow seams.
    for s in (4.11, 13.47, 21.46, 32.10):
        block(east-s-.11, east-s+.11, street, street+.28, 6.8, 29.52, red)
    for l, r in ((-15.45, -6), (-5.96, 12.41), (12.48, east)):
        block(l, r, street-.23, street, 29.2, 29.63, red, trim)
        guard(m.wall((r, street), (l, street)), (r-l)/2, 29.6, r-l)
    for s in (5.37, 8.16, 22.95, 25.86, 33.66):
        guard(m.wall((east, street+.08), (west, street+.08)), s, 6.8, 2.45)

    base = m.wall((18.66, street), (west, street))
    base.box(18.66, 3.88, 37.32, .34, .19, trim)
    base.box(19.69, 6.64, 35.26, .23, .16, trim)
    for i, s in enumerate((2.7, 7.95, 13.2, 18.45, 23.7, 28.95, 34.2)):
        base.panel(s, .1, 4.54, 3.44, glass("425967"), .05)
        base.panel(s, 2.76, 4.54, .78, "adb4ac", .09)
        for d in (-1.15, 0, 1.15):
            base.panel(s+d, .1, .084, 3.44, trim, .14)
        for h in ((.91, 1.83, 2.72) if i in (0, 1, 3, 4) else (2.72,)):
            base.panel(s, h, 4.54, .08, trim, .13)
    base.box(18.45, 3.02, 3.91, 4.65, .79, "942438", 2.29)
    for x in (-1.52, 1.92):
        m.column(x, street+4.24, 0, .068, 3.05, frame, 6)
        m.box(x, street+.48, 0, .64, .66, .71, frame)
        m.dome(x, street+.48, .71, .34, .65, "476446", 6, 3)
    for i in range(4):
        m.wall((18.66, -10.323), (18.66, street)).panel(3+4.85*i, .44, 3.55, 2.9, glass("52636a"))

    # The deck wraps around the stair and tank. Leave the west field for vents.
    block(west, east, 7.31, 7.54, 44, 44.33, red, trim)
    block(west, east, back, back+.22, 44, 44.33, red, trim)
    for x in (west, east-.22):
        block(x, x+.22, back+.22, 7.31, 44, 44.33, buff, trim)
    block(-1.9, 16, 1.18, 7.16, 44, 44.12, "ded1b8", "ded1b8")
    block(-1.86, 3.51, -4.40, 1.11, 44, 48.45, buff)
    block(-1.86, 3.51, -.22, 1.11, 48.45, 50, buff, trim)
    m.column(.82, -2.34, 48.45, 1.78, 2.75, "916a51", 16)
    m.column(.82, -2.34, 51.2, 1.89, .88, "745348", 16, upper=0)
    if m.detail:
        for z in (48.79, 49.57, 50.36, 51.09):
            m.column(.82, -2.34, z, 1.81, .06, frame, 16, cap=False)
        for x in range(4, 16, 2):
            block(x, x+.045, 1.2, 7.15, 44.12, 44.15, "aa9d89")
        for x in (-13, -10, -5, 7, 14):
            m.column(x, -3+(x%3)*2, 44, .24, .87, metal("85847e"), 8)
    guard(m.wall((16, 7.26), (-1.9, 7.26)), 8.95, 44.12, 17.9)
    if m.detail:
        for x in (-12, -6.9, 3, 10.8):
            m.box(x, 9.27, 29.2, 1.83, .58, .46, "96715a")
            m.box(x, 9.27, 29.66, 1.73, .47, .36, "688056")
        for x in (5, 10, 14):
            m.box(x, 5.9, 44.12, 1.6, .6, .58, "979490")
            m.box(x, 5.9, 44.7, 1.5, .49, .28, "627847")
    for x, y, z in ((-10, -8.55, 10.6), (.42, -8.52, 29.2), (9, -3, 44)):
        m.box(x, y, z, 4.2, 1.48, .85, metal("918e86"), top="ddd8cb")
        for dx in (-1.29, 0, 1.29):
            m.column(x+dx, y, z+.85, .51, .085, frame, 8)
