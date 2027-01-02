"""The Baltimore & Ohio warehouse. Local north faces West 26th."""
from math import cos, sin, tau
from art import glass, metal, rectangle, room_window

PLACE = dict(name="B&O Building", at=[-74.00645546, 40.75094564], angle=-28.996,
             group="building", view=[25, 3, 17, 18.68, 56, -78], frame=360, detail=52,
             replace=[[0, 0, 6, 6]])

L, D = 107.64, 20.49
stone, belt, edge, shade = "d5bd99", "e6d1aa", "f2dfbd", "a08870"
iron = metal("394349")


def pediment(m, wall, s, width):
    # Low gable with a recessed roundel
    def pt(u, z, d):
        return wall.pt(s + u, z, d)
    w = width / 2
    wall.box(s, 32.2, width, .5, 1.04, stone, -.16)
    for d, sign in ((.09, 1), (-.41, -1)):
        m.tri(pt(-w*sign, 33.24, d), pt(w*sign, 33.24, d), pt(0, 34.52, d), stone)
    for a, b, low, high in ((-w, 0, 33.24, 34.52), (0, w, 34.52, 33.24)):
        m.quad(pt(a, low, .09), pt(b, high, .09), pt(b, high, -.41), pt(a, low, -.41), belt)
        if m.detail:
            m.quad(pt(a, low-.16, .14), pt(b, high-.16, .14),
                   pt(b, high, .14), pt(a, low, .14), edge)
    if m.detail:
        for r, d, tint in ((.81, .13, shade), (.68, .16, belt), (.54, .19, stone)):
            ring = [pt(r*cos(i*tau/16), 33.18+r*sin(i*tau/16), d) for i in range(16)]
            for i in range(16):
                m.tri(pt(0, 33.18, d), ring[i-1], ring[i], tint)


def base(m, wall, side, i, s):
    dock = side == 2
    entry = side == 1 and i < 2
    vent = dock and i in (1, 5, 14, 19)
    # Shouldered steel sash on the mezzanine
    tint = iron if vent else room_window("425861", *wall.pt(s, 4.68))
    if m.detail:
        wall.panel(s, 4.56, 2.85, 1.88, iron)
        wall.panel(s, 4.68, 2.64, 1.72, tint, .08)
        for w, z, c, d in ((1.425, 6.44, iron, .04), (1.32, 6.4, tint, .08)):
            m.quad(wall.pt(s-w, z, d), wall.pt(s+w, z, d),
                   wall.pt(s+w-.43, z+.54, d), wall.pt(s-w+.43, z+.54, d), c)
        for j in range(-2, 3):
            wall.panel(s+j*.44, 4.65, .07, 2.25, iron, .12)
        for j in range(1, 10 if vent else 4):
            wall.panel(s, 4.63+j*(.21 if vent else .57), 2.68, .07,
                       shade if vent else iron, .14)
    else:
        wall.panel(s, 4.6, 2.77, 2.25, tint)
    z = .88 if dock else .14
    w = 3.6 if entry else 3.05
    if side == 1 and i == 3:
        z = 1.88
    shutter = dock and i in (0, 7, 9, 13, 17, 20)
    wall.panel(s, z, w, 3.55-z, iron)
    if not shutter:
        wall.panel(s, z+.08, w-.28, 3.27-z, glass("354b55"), .09)
    if m.detail:
        if shutter:
            for j in range(10):
                wall.panel(s, z+.22*j, w, .06, metal("60605c"), .11)
        else:
            for x in (-1, 0, 1):
                wall.panel(s+x*w/4, z, .09, 3.44-z, iron, .14)
            wall.panel(s, 2.71, w, .1, iron, .14)
        if dock:
            wall.box(s, .64, 3.8, .47, .24, shade, .21)
            for x in (-1.48, 1.48):
                wall.box(s+x, .33, .24, .21, .36, iron, .11)
        if entry or (side == 1 and i == 2):
            wall.box(s, .02, w, .78, .16, shade, .39)
            wall.box(s, .18, w, .43, .14, stone, .215)


def facade(m, wall, side):
    long = side % 2 == 0
    count = 21 if long else 4
    pitch = wall.length/count
    for i in range(count):
        s = (i+.5)*pitch
        rust = i in ((0, 5, 7, 13, 15, 20) if long else (0, 3))
        if side:
            base(m, wall, side, i, s)
        if rust:
            wall.panel(s, 8.4, pitch-.02, 19.7, "dfc9a7", .044)
            if m.detail:
                for j in range(15):
                    wall.panel(s, 8.9+j*1.04, pitch-.04, .05, "baa283", .082)
                wall.box(s, 24.3, pitch, .31, .23, belt, .145)
                for sign in (-1, 1):
                    wall.box(s+sign*1.91, 24.53, .72, .17, 3.5, belt, .08)
        for j in range(7):
            z = 9.06+j*3.22 if j < 6 else 28.96
            tint = room_window("526473" if j < 6 else "71838a", *wall.pt(s, z))
            if m.detail:
                if rust or j == 6:
                    wall.panel(s, z-.26, 1.79, 2.19, stone if rust else belt, .113)
                wall.panel(s, z-.08, 1.19, 1.73, "504b43", .15)
                wall.panel(s, z-.14, 1.29, .11, belt, .2)
                wall.panel(s, z, .067, 1.52, iron, .24)
                wall.panel(s, z+.77, 1.03, .068, iron, .24)
                if j == 6 or (rust and j == 5):
                    wall.panel(s, z+1.65, .47, .77, belt, .18)
            wall.panel(s, z, 1.01, 1.51, tint, .19 if m.detail else .09)
    if long:
        for center, width in ((3.35, 4.45), (10.5, 5.05), (17.65, 4.45)):
            pediment(m, wall, center*pitch, width*pitch)
    else:
        pediment(m, wall, 2*pitch, 2.13*pitch)
    if side == 1:
        wall.box(1.5*pitch, 3.49, 3.94, 1.34, .22, iron, .65)
    if side == 2:
        for loc, width in ((4.5, 10.2), (16, 15.4)):
            s = loc*pitch
            wall.box(s, .67, width, 1.69, .24, iron, .87)
            if loc == 16:
                wall.box(s, 3.64, width, 2.05, .24, iron, 1)
            if m.detail:
                wall.box(s, 1.86, width, .09, .09, iron, 1.65)
                for k in range(11):
                    wall.box(s+width*(k/10-.5), .91, .075, .075, .95, iron, 1.65)
                for k in range(5):
                    wall.box(s-width/2-.15-.28*k, 0, .28, 1.55, .76-.15*k, shade, .82)


def build(m):
    m.box(0, 0, 0, L, D, 32.2, stone, top="bbb6a9", bottom=False)
    for z, h, lip, tint in [(3.89, .16, .12, belt), (7.64, .19, .18, shade),
                            (7.83, .57, .3, belt), (27.87, .34, .34, shade),
                            (28.21, .46, .58, edge), (31.65, .32, .29, belt)]:
        m.box(0, 0, z, L+lip*2, D+lip*2, h, tint)
    for side, wall in enumerate(m.walls(rectangle(0, 0, L, D))):
        facade(m, wall, side)
        if side == 0:
            for start, end in ((0, 45.9), (56.74, L)):
                wall.box((start+end)/2, 32.2, end-start, .29, .37, belt, -.2)
        elif side == 2:
            for start, end in ((5.85, 30.96), (40.78, 66.61), (76.24, 101.47)):
                wall.box((start+end)/2, 32.2, end-start, .29, .37, belt, -.2)
        else:
            wall.box(7.32 if side == 1 else 13.19, 32.2, 14.6, .29, .37, belt, -.2)
    # West to east, four freight houses flush to the north wall
    for x, w, d, top in [(-50.74, 6.16, 5.8, 37.1), (-17.6, 9.6, 5.35, 37.4),
                          (17.95, 9.8, 5.37, 37.6), (50.9, 5.84, 5.28, 37.4)]:
        y = (D-d)/2
        m.box(x, y, 32.2, w, d, top-32.63, stone, top=False)
        m.box(x, y, top-.43, w+.5, d+.5, .43, belt, top="aba699")
        if m.detail:
            m.box(x, y, top-.85, w+.23, d+.23, .16, shade)
        for side, wall in enumerate(m.walls(rectangle(x, y, w, d))):
            for u in ([.25, .75] if wall.length > 8 else [.5]):
                wall.panel(wall.length*u, 33.39, 1.13, 1.72, glass("515f66"), .06)
    m.box(-2.5, -5.22, 32.2, 10.8, 10.05, 4.6, stone, top="ae9f8c")
    m.box(-2.5, -2.41, 36.8, 6.9, 4.2, 2.23, stone)
    m.box(-2.5, -2.41, 39.03, 7.25, 4.57, .37, belt, top="aaa797")
    m.column(-2.5, -7.42, 36.8, 2.37, 1.86, "83644b", 16)
    m.column(-2.5, -7.42, 38.66, 2.54, .74, metal("565254"), 16, .12)
    if m.detail:
        for x in (-43, -35, -32, -29, -10, -7, 3, 6, 9, 27, 32):
            m.box(x, 7.72, 32.2, 2.25, 2.13, 1.04, metal("918e85"), top="dad6c8")
            for dx in (-.49, .49):
                m.column(x+dx, 7.72, 33.24, .4, .08, iron, 8)
