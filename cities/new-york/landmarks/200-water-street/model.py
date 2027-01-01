"""200 Water Street, Brooklyn. Local north faces Water Street."""
from art import brick, glass, metal, room_window, leaf

PLACE = dict(name="200 Water Street", at=[-73.98576825, 40.70288663],
             group="building", angle=-2.7, view=[0, 5, 14, 19.76, 35, 172],
             detail=52, replace=[[0, 0, 3, 3]],
             buildingCut=[[-15.98, .65, .24, 27.5]])


def build(m):
    red = brick("a05946")
    base = brick("93443b")
    sash = metal("e4dfce")
    iron = metal("393e43")
    zinc = metal("9b9d99")
    tile = "b7b2a8"
    # Original survey envelope, now open behind the shallower conversion.
    m.box(0, -10.645, 0, 32.2, 9.21, .16, "808574")
    m.box(0, 4.605, 0, 32.2, 21.29, 4.55, base, top=False)
    m.box(0, 4.605, 4.55, 32.2, 21.29, 13.62, red, bottom=False)
    front = m.wall((16.1, 15.25), (-16.1, 15.25))
    rear = m.wall((-16.1, -6.04), (16.1, -6.04))

    def factory(wall, s, z, width, height, cols, rows):
        tint = room_window("50626a", *wall.pt(s, z))
        wall.panel(s, z, width, height, tint, .055)
        if m.detail:
            wall.box(s, z-.09, width+.16, .22, .1, sash, .065)
            for side in (-1, 1):
                wall.box(s+side*(width/2+.077), z, .09, .13, height, brick("804131"), .03)
            wall.box(s, z+height+.06, width+.2, .14, .11, brick("8e503e"), .04)
        else:
            wall.panel(s, z-.09, width+.16, .1, sash, .08)
        for k in range(0, cols+1, 1 if m.detail else 3):
            wall.panel(s-width/2+k*width/cols, z, .079 if k%3==0 else .043,
                       height, sash, .102)
        for k in range(rows+1):
            if m.detail or k in (0, rows, rows//2):
                wall.panel(s, z+k*height/rows-.03, width+.06, .06, sash, .12)

    # East to west. Split fourth opening around the tall stair light.
    bays = [(4, 5.6), (10.65, 5.6), (17.3, 5.6), (23.95, 5.6), (29.1, 2.8)]
    for z, h, rows in [(5.78, 3.05, 6), (10.34, 2.32, 5), (13.98, 3.27, 7)]:
        for s, width in bays:
            if z == 5.78 and s == 23.95:
                factory(front, 22.47, z, 2.7, h, 6, rows)
                front.panel(25.5, 4.88, 2.74, 3.98, glass("344b54"))
                for edge in (24.09, 26.91):
                    front.box(edge, 4.8, .1, .22, 4.14, sash)
                front.box(25.5, 4.77, 2.9, .23, .12, sash)
            else:
                factory(front, s, z, width, h, 12 if width>3 else 6, rows)
    for s in (4, 10.65):
        factory(front, s, 2.68, 5.6, 1.29, 12, 3)
    factory(front, 12.25, 1.65, 2.4, .88, 6, 2)
    for s in (25.5, 29.1):
        factory(front, s, .96, 2.8, 2.03, 6, 4)
    front.panel(15.86, 2.37, 2.7, 1.6, glass("47494b"))
    front.panel(20.35, .04, 6.1, 3.94, iron)
    for k in range(4):
        front.panel(18.13+1.48*k, .13, 1.36, 3.55, glass("617078"), .09)
    front.box(20.35, 3.89, 6.43, .54, .13, iron, .19)
    if m.detail:
        for j in range(16):
            front.panel(21.9, .22+j*.22, 2.9, .055, iron, .145)
        for s in (18.77, 18.98):
            front.box(s, .86, .055, .15, .86, sash, .17)
    rear.panel(16.1, .22, 32.17, 17.91, brick("797879"), .018)
    for z in (.6, 5.1, 9.56, 14.01):
        for i in range(5):
            factory(rear, 3.54+i*6.28, z, 4.96, 3.42, 9, 6)
    rear.box(16.1, 4.03, 4, 1.2, .14, iron, .55)
    for x in (-10, 10):
        m.box(x, -8.35, .16, 11.8, 4.6, .1, tile)
        m.box(x, -10.56, .26, 11.8, .16, 1.35, iron)
    m.box(0, -10.64, .16, 2, 9.2, .1, tile)

    # Glazed upper apartments step back twice to make the street terraces.
    for j, (end, half) in enumerate(((11.0, 16.1), (9.9, 15.85))):
        z = 18.17+j*3.6
        m.box(0, 4.605 if not j else 2.48, z, 32.2, 21.29 if not j else 17.04, .16, tile)
        m.box(0, (end-6.04)/2, z+.16, 2*half-.52, end+6.04, 3.44, zinc)
        for wall in (m.wall((half, end), (-half, end)),
                     m.wall((-half, -6.04), (half, -6.04))):
            span = half/4
            for i in range(8):
                s = (i+.5)*span
                wall.panel(s, z+.21, span-.09, 3.27,
                           room_window("65808d", *wall.pt(s, z)), .06)
                if m.detail:
                    for d in (-1, 1):
                        wall.panel(s+d*span/6, z+.21, .05, 3.27, sash, .1)
            wall.box(half, z+3.47, half*2, .16, .13, sash)
        for side in (-1, 1):
            m.box(side*(half-.13), (end-6.04)/2, z+.16, .26, end+6.04, 3.51, red)
    for x in (-15.97, 15.97):
        m.box(x, 13.1, 18.17, .26, 4.3, .99, red)
    m.box(0, 15.14, 18.17, 32.2, .22, .28, sash)
    for i in range(0, 17, 1 if m.detail else 4):
        m.box(-15.8+i*1.975, 14.97, 18.36, .06, .06, 1, zinc)
    for i in range(0, 4, 1 if m.detail else 3):
        m.box(0, 14.97, 18.54+.27*i, 31.7, .065, .05, sash)
    for x in (-12, -8, -4, 4, 8, 12):
        m.box(x, 14.35, 18.33, 3.5, .64, .53, "ab7959")
        m.box(x, 14.35, 18.86, 3.35, .57, .46, leaf("71874d"))

    # Roof deck, two access structures, spiral stair and condenser bank.
    m.box(0, 1.93, 25.37, 31.7, 15.94, .2, "898683")
    for y in (-5.9, 9.76):
        m.box(0, y, 25.57, 31.7, .24, .57, red)
    for x in (-15.73, 15.73):
        m.box(x, 1.93, 25.57, .24, 15.46, .57, red)
    for x, y, w, d, h in [(-2, .46, 10.1, 3.6, 2.85), (0, 6.94, 2.95, 5, 2.18)]:
        m.box(x, y, 25.57, w, d, h, metal("aaa9a3"))
        m.box(x, y, 25.57+h, w+.23, d+.23, .16, "dedbd1")
        m.box(x+w/2-.97, y+d/2, 25.57, 1.12, .11, 2.04, zinc)
    m.column(-5.25, 6.39, 25.57, 1.19, 1.14, metal("996d48"), 16)
    if m.detail:
        for i in range(11):
            m.box(-5.25, 6.39, 26.72, 2.3, .081, .055, sash, i*.286)
    for i in range(9):
        x = -6.45+1.31*i
        m.box(x, -3.59, 25.57, 1.12, 1.89, 1.11, "cdcfc7")
        if m.detail:
            for y in (-4, -3.18):
                m.column(x, y, 26.68, .36, .07, iron, 8)
    for x in (-12, 10):
        m.box(x, 1.8, 25.57, 6, 10, .09, "b09b85")
        for y in (-2, 5.6):
            m.box(x, y, 25.66, 4.5, .65, .5, leaf("6a8053"))
        m.column(x, 2, 25.66, .68, .71, tile, 10)

        if m.detail:
            for side in (-1, 1):
                m.box(x+side*1.12, 2, 25.66, .48, .58, .4, "816753")
                m.box(x+side*1.34, 2, 26.06, .05, .58, .42, "ceb89d")
    if m.detail:
        for i in range(3):
            x = -5.7+1.75*i
            m.box(x, -1.37, 26.32, 1.43, .13, 1.59, iron)
            for k in range(7):
                m.box(x, -1.46, 26.41+.21*k, 1.36, .1, .08, zinc)
