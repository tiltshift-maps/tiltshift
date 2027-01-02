"""East, pedimented section of the Gillen market building."""
from art import glass, metal, room_window

PLACE = dict(name="Gillen Building · 413–419 West 14th Street",
             at=[-74.00618971, 40.74161703], angle=-29.145, group="building",
             view=[0.6, -13.5, 10, 19.56, 51, -10], frame=366,
             detail=52, replace=[[0, 0, 3, 3]])

cream, chalk, reveal = "e4d5bf", "f6e7ce", "bdac97"
iron, zinc = metal("34393d"), metal("899596")


def build(m):
    box = m.box
    # Recess the window plane behind the piers. The back meets the tower.
    box(0, .11, 0, 25.158, 30, 17.5, reveal)
    for z, h in [(0, .22), (3.94, 1.44), (8.56, 1.28), (13.02, 1.47), (16.93, 1.75)]:
        box(0, -15, z, 25.158, .278, h, cream)
    for i in range(5):
        x = (i-2)*6.04
        w = .998 if i in (0, 4) else 1.16
        box(x, -15.02, 0, w, .32, 18.69, cream)
        if m.detail:
            box(x, -15.17, 0, w-.04, .14, .46, reveal)
            # Upright tablet and pointed drop under the third-story lintel.
            box(x, -15.19, 12.19, .48, .13, .77, chalk)
            for j in range(4):
                box(x, -15.19, 12.11-j*.08, .56-j*.14, .12, .08, chalk)
            for z in (14.33, 17.81):
                box(x, -15.19, z, .84, .1, .5, chalk)
                box(x, -15.24, z+.08, .66, .06, .34, cream)

    for i, x in enumerate((-9.06, -3.02, 3.02, 9.06)):
        for floor, (z, h) in enumerate(((.2, 3.76), (5.36, 3.22), (9.82, 3.22), (14.47, 2.48))):
            tint = ("526771", "405464", "617685", "74899b")[(i+floor*3)%4]
            pane = room_window(tint, x, -14.9 if floor == 0 else -14.8, z)
            box(x, -14.925, z, 4.92, .12, h, pane)
            # Dark steel industrial sashes and high transom
            for dx in (-2.4, -1.2, 0, 1.2, 2.4):
                box(x+dx, -15.01, z, .095, .12, h, iron)
            box(x, -15.025, z+h*.69, 4.88, .13, .1, iron)
            box(x, -15.03, z-.04, 4.96, .34, .1, chalk)
            if m.detail:
                box(x, -15.02, z+h-.09, 4.88, .15, .11, iron)
                box(x, -15.02, z+.06, 4.88, .15, .085, iron)
                box(x, -15.14, z+h+.29, 4.42, .04, .55, reveal)
                box(x, -15.16, z+h+.31, 4.36, .04, .46, cream)
                if floor == 0:
                    for dx in (-.14, .14):
                        box(x+dx, -15.055, .92, .04, .16, .72, zinc)
                    for dx in (-1.8, 1.8):
                        box(x+dx, -15.04, .2, 1.14, .15, .28, iron)
    # Suspended lobby canopy at the west bay
    box(-9.06, -16.1, 4.04, 6.82, 2.12, .29, iron)
    if m.detail:
        box(-9.06, -16.1, 4.33, 6.86, 2.15, .055, zinc)
        for x in (-12.08, -6.04):
            m.beam((x, -17.06, 4.3), (x, -15.13, 8.91), .039, iron)
            box(x, -15.18, 8.8, .18, .15, .23, zinc)

    box(0, -14.98, 18.69, 25.15, .51, .16, chalk)
    for s in (-1, 1):
        # Half gable with pitched coping
        a, b = sorted((0, s*4.76))
        za, zb = (19.38, 20.16) if s < 0 else (20.16, 19.38)
        for y in (-15.14, -14.8):
            m.quad((a,y,18.85), (b,y,18.85), (b,y,zb), (a,y,za), cream)
        m.quad((a,-15.14,za), (b,-15.14,zb), (b,-14.8,zb), (a,-14.8,za), chalk)
        m.quad((s*4.76,-15.14,18.85), (s*4.76,-14.8,18.85),
               (s*4.76,-14.8,19.38), (s*4.76,-15.14,19.38), cream)
        m.beam((a,-15.14,za), (b,-15.14,zb), .115, chalk, 6)
        if m.detail:
            m.beam((a,-15.14,za-.28), (b,-15.14,zb-.28), .052, reveal)
        box(s*12.47, .16, 17.5, .21, 29.8, .48, cream)

    for x, w, d, top in [(-11.22, 2.6, 4.02, 22.5), (10.91, 3.22, 4.36, 22.4)]:
        box(x, -15.1+d/2, 17.5, w, d, top-17.64, "cfc0ab")
        box(x, -15.1+d/2, top-.14, w+.08, d+.08, .14, zinc)
        if m.detail:
            for j in range(4):
                box(x, -15.1+d*(j+1)/5, top-.13, w-.08, .045, .16, iron)

    # Rear rooftop addition and planted courts with hipped rooflights
    box(0, 8.4, 17.5, 20.2, 12.8, 4.82, "abaca5")
    box(0, 8.4, 22.32, 20.45, 13.05, .32, "f4efe1")
    for i in range(10):
        x = (i-4.5)*1.98
        box(x, 2, 17.86, 1.87, .15, 4.16, glass("526474"))
        if m.detail:
            box(x, 1.91, 20.94, 1.9, .09, .09, zinc)
    for x, w in [(-5.65, 9.9), (4.25, 7.1)]:
        box(x, -8, 17.5, w, 9.4, .1, "415848")
    box(0, -.77, 17.5, 16, 3.48, .14, "e7e0cf")
    for x, y in [(-8,-8), (-3.6,-8), (4.65,-8), (-3,-.8), (4,-.8)]:
        box(x, y, 17.58, 2.63, 1.85, .31, zinc)
        corners = [(x+u*1.3,y+v*.91,17.89) for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]]
        ridge = [(x+u*.54,y+v*.09,18.58) for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]]
        for j in range(4):
            m.quad(corners[j-1], corners[j], ridge[j], ridge[j-1], glass("83b0b1"))
            if m.detail:
                m.beam(corners[j], ridge[j], .045, chalk)
        box(x,y,18.54,1.14,.23,.1,chalk)
    for x, y in [(-6.5,-.7), (10.9,-6), (-10.9,-5)]:
        box(x,y,17.5,2.46,2.28,1.18,"babbbc")
        for dx in (-.55,.55):
            m.column(x+dx,y,18.68,.45,.13,iron,10)
            if m.detail:
                m.column(x+dx,y,18.81,.2,.08,zinc,8)
    if m.detail:
        for x, y in [(-8,6),(-6,11),(8,9)]:
            m.column(x,y,22.64,.21,.44,zinc,8)
    else:
        m.column(-8,6,22.64,.21,.44,zinc,8)
