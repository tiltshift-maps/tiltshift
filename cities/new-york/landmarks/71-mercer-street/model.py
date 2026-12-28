"""Mercer is at negative Y. Positive X runs up the block toward Spring."""
from art import brick, glass, metal, room_window

PLACE = dict(name="71 Mercer Street", at=[-74.00054431, 40.72269886],
             angle=57.2633, group="building", view=[0, -14.5, 13.5, 20.82, 33, -60],
             replace=[[0, 0, 1, 1]],
             buildingCut=[[(3.07, -14.433), (3.8, -14.433),
                           (3.8, 11.86), (3.07, 11.86)]])

red = brick("aa5142")
stone = "d9bd9b"
trim = "ac8969"
iron = metal("302c31")
sash = metal("4b4140")
F = -14.438
W = 7.602


def build(m):
    b = m.box

    def front(x, z, w, h, color, depth=.09, out=0):
        if not m.detail and depth < .22:
            a, c, y = x-w/2, x+w/2, F-out
            m.quad((a,y,z), (c,y,z), (c,y,z+h), (a,y,z+h), color)
            return
        b(x, F-out+depth/2, z, w, depth, h, color)

    # The last 22 cm of the front wall are built around the window openings.
    b(0, .11, 0, W, 28.656, 22.79, brick("935044"), top="d6cfc0", bottom=False)
    front(0, 0, W, 4, iron, .22)
    for side in (-1, 1):
        x = side*3.39
        front(x, 0, .82, 4, red, .24, .02)
        front(x, 0, .83, .36, trim, .29, .07)
        for i in range(4):
            front(x, .86+i*.63, .82, .12, stone, .13, .06)
        front(x, 3.53, .82, .23, stone, .18, .08)
        x = side*2.13
        front(x, .08, 1.44, 3.7, sash, .08, .06)
        for z, h in ((.83, 1.69), (2.69, .93)):
            front(x, z, 1.28, h, glass("526064"), .05, .09)
        front(x-.34, .1, .085, 2.51, iron, .08, .13)
        if m.detail:
            front(x+.1, .18, .86, .55, iron, .05, .11)
            front(x-.18, 1.05, .04, .36, stone, .05, .16)
    front(0, .58, 2.32, 2.57, glass("78939c"), .09, .07)
    front(0, .49, 2.41, .09, stone, .16, .15)
    for x in (-1.25, 1.25):
        front(x, 0, .21, 4, iron, .2, .16)
        for z in (.08, .41, 3.74):
            front(x, z, .25, .14, sash, .19, .2)
        if m.detail:
            for i in range(16):
                front(x, .69+i*.18, .09, .095, sash, .06, .19)
    if m.detail:
        for i in range(7):
            front(0, 3.21+i*.086, 2.26, .045, sash, .1, .12)
    front(0, 4, W, .79, stone, .29, .07)
    front(0, 4.79, W, .09, trim, .38, .16)

    floors = [(4.88, 2.77), (8.92, 2.46), (12.41, 2.36),
              (15.81, 2.29), (19.15, 2.18)]
    for i, (z, h) in enumerate(floors):
        end = floors[i+1][0] if i < 4 else 22.79
        front(0, z+h, W, end-z-h, red, .22)
        for x, w in ((-3.39, .822), (0, .94), (3.39, .822)):
            front(x, z, w, h, red, .22)
            if i in (0, 4):
                for j in range(4):
                    front(x, z+(j+.65)*h/4, w, .13, stone, .11, .052)
        for x in (-1.725, 1.725):
            front(x, z, 2.51, h, sash, .08, -.14)
            for u in (x-.611, x+.611):
                pane = room_window("657e88", u, F, z)
                front(u, z+.07, 1.08, h-.14, pane, .045, -.106)
                front(u, z+h*.49, 1.12, .07, sash, .09, -.06)
            front(x, z, .13, h, sash, .16, -.024)
            front(x, z-.07, 2.6, .085, stone, .26, .1)
            if i in (1, 2, 4):
                front(x, z+h, 2.57, .19, stone, .24, .09)
                if m.detail:
                    for dx in (-1.16, 0, 1.16):
                        front(x+dx, z+h-.02, .23, .31, trim, .21, .13)
        # Yard elevation, regular punched openings inferred.
        for x in (-2.29, 0, 2.29):
            if not m.detail:
                a, c = x-.66, x+.66
                m.quad((c,14.5,z), (a,14.5,z), (a,14.5,z+h*.9), (c,14.5,z+h*.9),
                       room_window("586d76", x, 14.44, z))
                continue
            b(x, 14.47, z, 1.47, .09, h*.9, sash)
            b(x, 14.52, z+.09, 1.28, .05, h*.9-.18,
              room_window("586d76", x, 14.44, z))
            if m.detail:
                b(x, 14.56, z+h*.44, 1.33, .06, .07, sash)
                b(x, 14.52, z-.08, 1.58, .24, .1, trim)

    for z in (7.65, 8.68, 18.96, 21.39, 22.55):
        front(0, z, W, .16, trim, .33, .16)
        front(0, z+.16, W, .075, stone, .42, .23)
    front(0, 22.02, W, .53, brick("c8ad94"), .31, .09)
    escape(m, floors)
    roof(m)


def escape(m, floors):
    b = m.box
    for i, (z, _) in enumerate(floors):
        y = F-1.12
        if m.detail:
            for k in range(10):
                b(1.8, F-.055-k*.116, z, 3.47, .064, .068, iron)
            for x in (.09, .8, 1.76, 2.77, 3.5):
                b(x, F-.56, z-.06, .065, 1.13, .06, iron)
        else:
            b(1.8, F-.56, z, 3.47, 1.13, .078, iron)
        for h in (.12, 1.04):
            b(1.8, y, z+h, 3.47, .05, .05, iron)
        count = 16 if m.detail else 4
        for j in range(count+1):
            b(.09+3.42*j/count, y, z+.06, .041, .051, 1, iron)
        for x in (.09, 3.51):
            b(x, F-.56, z+1.04, .05, 1.12, .05, iron)
            if m.detail:
                for j in range(5):
                    b(x, F-.09-j*.21, z+.07, .036, .036, 1, iron)
        if m.detail:
            for x in (.1, .8, 1.76, 2.77, 3.5):
                m.beam((x, F, z-.63), (x, y, z), .034, iron, 4)
        if i:
            low = floors[i-1][0]
            for v in ((F-.33, F-.86) if m.detail else (F-.6,)):
                m.beam((.84, v, low), (2.94, v, z), .078, iron, 4)
                m.beam((.84, v, low+.8), (2.94, v, z+.8), .032, iron, 4)
            if m.detail:
                for j in range(1, 15):
                    b(.84+2.1*j/15, F-.595, low+(z-low)*j/15, .16, .54, .047, iron)
    if not m.detail:
        return
    for x in (2.16, 2.64):
        b(x, F-1.2, 3.46, .046, .05, 3, iron)
    for j in range(10):
        b(2.4, F-1.2, 3.53+j*.31, .49, .05, .035, iron)


def roof(m):
    b = m.box
    for x in (-3.725, 3.725):
        b(x, 0, 22.79, .15, 28.87, .24, trim)
    b(0, 14.35, 22.79, 7.27, .16, .24, trim)
    b(-2.25, -8.72, 22.79, 3.1, 4.52, 2.87, brick("855045"))
    b(-2.22, -8.72, 25.66, 3.16, 4.64, .14, "817c74")
    b(-.68, -8, 22.79, .08, 1.02, 2.17, sash)
    for x, y, w, d in ((1.47, .7, 2.21, 3.27), (1.23, 8.34, 1.8, 2.29)):
        b(x, y, 22.79, w, d, .33, "978b7c")
        b(x, y, 23.12, w-.18, d-.18, .09, glass("747d7e"))
        if m.detail:
            for k in (-1, 0, 1):
                b(x+w*k/4, y, 23.21, .052, d, .05, stone)
    for y in (4.2, 10.6, 11.8):
        m.column(-2.81, y, 22.79, .17, .63, sash, 8)
        m.column(-2.81, y, 23.42, .23, .1, trim, 8)
