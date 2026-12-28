"""Gair factory and its York Street extension. Local +Y runs toward Front."""
from math import cos, sin, tau
from art import rectangle, glass, room_window, metal, ashlar, turf

PLACE = dict(name="70 Washington Street", at=[-73.98996103, 40.70208656],
             angle=-2.467, group="building", replace=[[0, 0, 3, 3]],
             view=[0, 0, 28, 18.32, 56, -51])

W, D = 34.875, 84.28
stone, trim, shadow = "d3c6af", "efe4ce", "a89986"
sash, rail = "353a3a", metal("556061")


def elevation(m, wall, side):
    n = 16 if side % 2 else 6
    pitch = 5.25 if n == 16 else 5.75
    mid = wall.length / 2
    york = side == 0
    # Set out the pilasters separately so the long shafts catch side light.
    for i in range(n+1):
        x = mid + (i-n/2)*pitch
        if 0 < i < n:
            wall.box(x, 9.5, .83, .22, 27.9, stone, .05)
            if m.detail:
                base = 3.71 if side == 3 and i <= 13 else 0
                for z, h in ((base, 9.1-base), (37.9, 7.75)):
                    wall.box(x, z, .94, .26, h, ashlar("d8cbb6"), .06)
        if m.detail:
            for off in (-pitch/4, pitch/4):
                if 0 < x+off < wall.length:
                    wall.box(x+off, 48.55, .46, .64, .64, trim, .26)
    for i in range(n):
        x = mid + (i+.5-n/2)*pitch
        central = york and i in (2, 3)
        corner = i in (0, n-1) or (side == 1 and i == 6)
        # The lower string course steps up at the uphill end of Washington.
        uphill = york or (side == 1 and i < 6) or (side == 3 and i >= 10)
        lobby = side == 1 and i in (6, 10)
        if side != 3 or i in (0, 1, 15):
            z = .12 if lobby or side == 2 else (1.45 if uphill else .53)
            wall.panel(x, z, 4.18, 4.8-z, sash, .05)
            wall.panel(x, z+.13, 3.93, 4.26-z, glass("435356"), .085)
            if m.detail:
                for dx in (-.95, 0, .95):
                    wall.panel(x+dx, z, .095, 4.4-z, sash, .12)
                if lobby:
                    wall.box(x, 3.41, 4.4, 1.86, .24, rail, .88)
                    wall.panel(x, 2.75, 4, .13, trim, .14)
        for floor in range(1, 11):
            z = 5.62 + 4*(floor-1)
            if uphill and floor == 1:
                z += .54
            width = 3.55 if central or corner else 4.0
            height = 2.48 if floor == 1 and uphill else 2.82
            pane = room_window("526472", *wall.pt(x, z))
            if m.detail:
                wall.panel(x, z-.11, width+.22, height+.22, sash, .04)
                for dx in (-width/6, width/6):
                    wall.panel(x+dx, z, .12, height, sash, .115)
                wall.panel(x, z+height*.53, width, .085, sash, .135)
                wall.panel(x, z-.2, width+.4, .115, shadow, .07)
                if corner or central:
                    wall.panel(x, z+height+.1, width+.5, .19, trim, .08)
                    wall.panel(x, z+height+.04, .46, .36, trim, .14)
            wall.panel(x, z, width, height, pane, .08)
        for dx in (-pitch/4, pitch/4):
            s = x+dx
            wall.panel(s, 46.35, 1.65, 1.99, room_window("455464", *wall.pt(s, 46.35)), .06)
        if m.detail:
            for dx in (-.21, 0, .21):
                wall.panel(x+dx, 46.18, .095, 2.26, shadow, .08)
    if m.detail:
        # Handrail and low curb around the private terraces.
        wall.box(mid, 50, wall.length, .24, .24, stone, -.16)
        wall.box(mid, 51, wall.length, .09, .09, rail, -.16)
        for i in range(n*2):
            wall.box((i+.5)*wall.length/(2*n), 50.24, .08, .08, .76, rail, -.16)
        if side in (1, 3):
            x = mid + (-2 if side == 1 else 2)*pitch
            wall.box(x, 0, 1.04, .42, 9.9, stone, .09)
            wall.box(x, 9.9, 1.21, .57, .24, trim, .13)
    if york:
        for dx in (-5, -2.28, 2.28, 5):
            wall.box(mid+dx, .1, .65, .53, 9, trim, .18)
            wall.box(mid+dx, 8.69, 1, .75, .42, stone, .28)


def tower(m):
    m.box(.34, -39.8, 49.9, 10, 4.68, 6.4, stone)
    wall = m.wall((-4.66, -42.14), (5.34, -42.14))
    for x in (1.6, 8.4):
        for z in (50.6, 53.37):
            wall.panel(x, z, 1.52, 1.97, room_window("455464", *wall.pt(x, z)), .08)
    wall.box(5, 55.89, 10.46, 1, .41, trim, .07)
    for i in range(-5, 5):
        def crown(j, offset):
            return wall.pt(5+j*.53, 56.3+.56*(1-(j/5)**2)+offset, .6)
        m.quad(crown(i, -.32), crown(i+1, -.32), crown(i+1, 0), crown(i, 0), trim)
        m.quad(crown(i, 0), crown(i+1, 0),
               wall.pt(5+(i+1)*.53, 56.3, -.48), wall.pt(5+i*.53, 56.3, -.48), stone)
    for radius, depth, tint in ((2.24, .15, shadow), (2.02, .21, sash), (1.8, .27, trim)):
        def point(i):
            a = i*tau/24
            return wall.pt(5+radius*cos(a), 53.53+radius*sin(a), depth)
        for i in range(24):
            m.tri(wall.pt(5, 53.53, depth), point(i), point(i+1), tint)
    if m.detail:
        for i in range(12):
            a = i*tau/12
            wall.panel(5+1.52*cos(a), 53.41+1.52*sin(a), .12, .24, sash, .31)
        wall.panel(5, 53.48, .11, 1.29, sash, .34)
        wall.panel(5.43, 53.48, .95, .11, sash, .34)


def roof(m):
    # Upper residence, surrounding divided terraces and central plant.
    m.box(-.93, .24, 49.88, 26.84, 83.78, 3.72, "998c79", top="85786b")
    for wall in m.walls(rectangle(-.93, .24, 26.84, 83.78)):
        n = 16 if wall.length > 40 else 5
        for i in range(n):
            x = wall.length*(i+.5)/n
            wall.panel(x, 50.28, 4.32, 2.87, room_window("4e6167", *wall.pt(x, 50.28)), .08)
    for x in (-15.76, 14.85):
        for j in range(15):
            m.box(x, -36.75+5.25*j, 50, 2.8 if x < 0 else 4.54, .14, 1.62, rail)
    m.box(.04, .28, 53.6, 14.76, 73.7, 4, "aaaca5", top="eae7dc")
    m.box(9.96, -7.3, 53.6, 5.08, 24.78, 4, "b8b6ac", top="e3dfd4")
    m.box(4.85, -5.48, 57.6, 5.22, 9.43, 4.5, "b9b9af", top="ede9dc")
    m.box(9.87, -16.51, 57.6, 4.65, 5.78, .46, rail)
    m.box(9.96, -31, 53.6, 3.46, 8.7, .12, turf("758359"))
    m.box(-1.12, .45, 57.6, .84, 66, .56, rail)
    if m.detail:
        for j in range(4):
            m.box(8.18+j*1.12, -16.51, 58.06, .09, 5.78, .09, stone)
        m.box(9.87, -16.51, 58.06, 4.65, .12, .11, stone)
        for x in (-14.18, 12.32):
            m.box(x, .24, 53.6, .16, 83.6, .59, rail)
        for j in range(15):
            x = -13.1+(j%3)*.19
            y = -35+j*4.91
            m.box(x, y, 53.6, 1.56, .74, .66, "90745d")
            m.box(x, y, 54.26, 1.4, .67, .57, "596347")
        for j in range(7):
            m.box(10, 6.8+j*4, 53.6, 1.13, 2.2, .34, "d7c8ab")
    for i in range(9):
        y = -30+7.5*i
        x = (.33, -.72, .84, .18)[i%4]
        m.box(x, y, 57.6, 2.56, 2.32, 1.25+.34*(i%3), "b1afa1", top="e6dfcf")
        if m.detail:
            m.box(-1.18, y, 58.16, 3.15, .39, .53, "9a9d98")
            m.box(x, y, 58.85+.34*(i%3), 1.26, 1.33, .15, rail)
            if i in (0, 2, 5, 6):
                m.box(-3.18, y+1, 57.6, 1.15, 4.8, .93, "bbbcb6")
            if i in (1, 4, 7):
                m.box(.97, y+2.4, 57.6, .28, 5, .98, rail)
            for x in (-10.85, 10):
                if x < 0 or y > 5:
                    m.box(x, y, 53.6, 6.84 if x < 0 else 4.58, .14, 1.65, rail)
                    m.box(x, y+1.36, 53.6, 2.3, .8, .76, "beb19b")
    tower(m)


def build(m):
    plan = rectangle(0, 0, W, D)
    m.prism(plan, 0, 49.1, stone, cap=False)
    for side, wall in enumerate(m.walls(plan)):
        elevation(m, wall, side)
    for z, projection, h, tint in ((9.1, .39, .4, trim), (37.4, .34, .46, trim),
                                  (45.59, .22, .34, trim), (49.1, .76, .9, trim)):
        m.box(0, 0, z, W+2*projection, D+2*projection, h, tint,
              top="928777" if z == 49.1 else tint)
        if m.detail:
            m.box(0, 0, z-.14, W+.57, D+.57, .14, shadow)
    roof(m)
