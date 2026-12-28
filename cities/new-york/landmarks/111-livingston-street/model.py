"""Livingston along local X, Boerum along Y."""
from art import glass, metal, brick, room_window

PLACE = dict(name="111 Livingston Street", group="building",
             at=[-73.98984206, 40.69154224], angle=-19.8,
             view=[0, -3, 42, 18.28, 56, -39],
             replace=[[0, 0, 3, 3]],
             buildingCut=[[(-24, 19.8), (12.75, 19.8),
                           (12.75, 21.145), (-24, 20.835)]])

# Survey corners in street axes. Preserve the taper and east jog.
SW = (-24.6222, -20.8974)
SE = (24.5252, -20.8944)
E = (24.5069, 14.8179)
W = (-24.4566, 1.26)
elbow = (-18.32, 1.26)
tower = [SW, SE, E, (-18.22, 14.795), elbow, W]
lot = [SW, SE, E, (23.6561, 14.8178), (23.6527, 21.2376), (-24.3102, 20.8331)]
stone = 'd6c6ae'
rim = 'eadfc9'
frame = metal('383337')
bronze = metal('72655d')
shadow = '29282a'
grate = metal('252427')


def arcade(m):
    # Recessed shopfronts under the transfer beam. The rear wing ends here.
    m.prism([(-24.61, -19.55), (23.15, -19.55), (23.15, 14.82)] + lot[3:],
            -0.5, 4.5, '807568', cap=False)
    m.prism(lot, 4.5, 5.2, stone, 'a79f90', bottom=True)
    for side, count in enumerate((7, 5)):
        wall = m.walls(tower)[side]
        pitch = (wall.length - 1.12) / count
        for j in range(count+1):
            s = .56 + j*pitch
            if side == 0 or j:
                wall.box(s, -.32, 1.12, 1.52, 4.83, stone, -.76)
            if j == count:
                continue
            c = s + pitch/2
            entry = j == 3 or (not side and j == 4)
            wall.panel(c, .08, pitch-1.06, 4.4, glass('29343a'), -1.26)
            if m.detail:
                wall.panel(c, 2.91, pitch-1, .13, bronze, -1.18)
                for i in (-1, 0, 1):
                    wall.box(c+i*(pitch-1)/4, .06, .09, .13, 4.4, frame, -1.16)
                if entry:
                    for dx in (-.64, .64):
                        wall.panel(c+dx, .12, 1.19, 2.7, glass('695543'), -1.04)
                        wall.box(c+dx*.31, .85, .055, .09, 1.19, rim, -.96)
            if not side and j == 3:
                # Revolving vestibule projecting from the recessed lobby.
                x, y = wall.xy(c, -.93)
                m.column(x, y, .08, 1.25, 2.88, glass('3f4b50'), 12)
                m.column(x, y, 2.96, 1.33, .21, bronze, 12)
                if m.detail:
                    for dx, dy in ((0, 1.25), (-.88, .89), (.88, .89)):
                        wall.box(c+dx, .08, .08, .1, 2.88, bronze, dy-.93)
            if entry:
                wall.box(c, 3.68, pitch, 3.95, .22, bronze, .52, '958f84')
                if m.detail:
                    for i in (-1, 1):
                        wall.box(c+i*2.42, 3.48, .105, 3.9, .21, frame, .49)
        if m.detail:
            wall.panel(wall.length/2, 4.52, wall.length, .11, rim)
    if m.detail:
        for x in (-12, 2, 16):
            m.box(x, 18, 5.2, 4, 1.8, .36, bronze)


def office(m, wall, count, blank=False):
    mid = wall.length/2
    pitch = (wall.length-1.03)/count
    opening = pitch-1.03
    step = 77.15/21
    for i in range(count+1):
        u = .515 + pitch*i
        if m.detail:
            wall.box(u, 5.2, 1.03, .28, 77.46, stone, .095)
            wall.panel(u-.425, 5.2, .125, 77.43, rim, .247)
        else:
            wall.panel(u, 5.2, 1.03, 77.46, stone, .13)
        if i == count:
            break
        c = u+pitch/2
        if blank:
            wall.panel(c, 5.2, opening, 77.39, brick('624f46'))
            continue
        pane = opening/4
        if m.detail:
            for k in range(5):
                wall.box(c+(k-2)*pane, 4.98, .092, .17, 77.52, frame, .125)
        for floor in range(21):
            base = 5.2 + floor*step
            if floor == 11:
                wall.panel(c, base-.31, opening, step+1.06, grate, .069)
                if m.detail:
                    for row in range(14):
                        wall.panel(c, base-.23+row*.34, opening, .075, bronze, .089)
                continue
            sill = base+.84
            for k in range(4):
                b = c+(k-1.5)*pane
                color = ('52616a', '5c6870', '495966')[(i+floor//4+k//2)%3]
                wall.panel(b, sill, pane-.085, 2.34,
                           room_window(color, *wall.pt(b, sill)), .052)
            if m.detail:
                for z in (sill-.08, sill+2.34):
                    wall.panel(c, z, opening, .08, frame, .075)
    wall.panel(mid, 82.35, wall.length, .55, stone, .11)


def plant(m):
    # Elevator house, screened fan bank and round tank.
    m.box(5, -3.1, 82.9, 11.3, 11.32, 6.12, '91887d', top='bcb1a0')
    m.box(-7.8, -2.8, 82.9, 9, 16, 3.6, metal('868581'), top='b7b9b4')
    m.column(7.5, -5.36, 89.02, 2.54, 2.88, '926f56', 16, cap='b69169')
    m.box(1.93, .09, 89.02, 3.1, 2.78, 1.35, bronze)
    if not m.detail:
        return
    for u in (2, 5, 8):
        m.box(u, -8.785, 84.4, 2.27, .16, 2.05, grate)
        for k in range(6):
            m.box(u, -8.9, 84.5+k*.32, 2.22, .12, .09, bronze)
    for x in (1.2, 4.1):
        m.box(x, -5, 89.02, .68, 5.25, .36, metal('adaca6'))
    for z in (89.22, 90.56, 91.69):
        m.column(7.5, -5.36, z, 2.59, .09, frame, 16)
    for x in (-8.94, -6.66):
        for j in range(8):
            y = -9.45+j*1.9
            m.column(x, y, 86.5, .89, .22, bronze, 10, cap=grate)
            m.column(x, y, 86.72, .28, .07, '7c7974', 6)
    for i in range(5):
        m.box(-7.8, -10.52+i*3.86, 86.51, 9.4, .13, .26, rim)
    for x in (-12.34, -3.26):
        for j in range(7):
            m.box(x, -2.8, 83.1+j*.45, .13, 15.9, .17, frame)
    for x,y in ((17,9), (18,-16), (-13,-14)):
        m.box(x, y, 82.9, 2.6, 1.66, .66, bronze, top='cbc6b9')
    for wall in m.walls(tower):
        wall.box(wall.length/2, 82.9, wall.length, .31, .41, rim, -.16)
        wall.panel(wall.length/2, 82.8, wall.length, .1, shadow, .25)


def build(m):
    arcade(m)
    m.prism(tower, 5.2, 82.9, '736862', 'c2b9a8')
    for w, count in zip(m.walls(tower), (7, 5, 6, 2, 1, 3)):
        office(m, w, count, count in (1, 3))
    plant(m)
