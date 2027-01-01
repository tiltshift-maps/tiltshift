"""The middle of the Fitzroy row. Positive y faces West 23rd."""
from art import brick, glass, metal, room_window

PLACE = dict(name="444 West 23rd Street", group="building",
             at=[-74.0031601, 40.74702826], angle=-29.06397,
             view=[0, 4, 12, 20.12, 36, -141],
             replace=[[0, 0, 2, 3]],
             buildingCut=[[-3.545, 0, .625, 16.67]])

F = 8.338
W = 7.718
iron = metal("343139")
trim = "f0daba"
shadow = "a38469"
bronze = metal("55433b")


def build(m):
    b = m.box
    fine = m.detail
    # Correct the registered roof breaks, preserving the surveyed plane heights.
    b(0, 0, 0, W, 2*F, 19.5, brick("987362"), top="938780", bottom=False)
    b(0, (F+3.40)/2, 19.5, W, F-3.40, .3, "beac96", top="b3aaa0")
    b(0, .28, 19.5, W, 6.24, 3.3, "ccc4b6", top="e2dfd4")
    b(0, F-.019, 0, W, .07, 18.45, "e2c39e")
    b(0, F+.015, 0, W, .05, 3.1, "d2b598")
    b(0, F+.06, 3.1, W, .18, .13, trim)

    def rail(x, y, z, width, height, n):
        for h in (.06, height):
            b(x, y, z+h, width+.04, .06, .055, iron)
        count = n if fine else 4
        for i in range(count+1):
            t = x + width*(i/count-.5)
            b(t, y, z, .042, .048, height, iron)
            if fine and n == 8 and i % 2:
                b(t, y, z+.36, .1, .065, .1, bronze, .785)

    def arch(x, y, z, half, rise, depth, height, paint):
        # Segmental hoods with a solid soffit and sloping weather surface.
        n = 6 if fine else 2
        def section(u):
            a, h = x+half*u, z+rise*(1-u*u)
            return [(a,y,h), (a,y+depth,h), (a,y+depth,h+height), (a,y,h+height)]
        left = section(-1)
        m.quad(*left[::-1], paint)
        for j in range(1, n+1):
            right = section(2*j/n-1)
            for k in (0, 1, 2):
                m.quad(left[k], right[k], right[k+1], left[k+1], paint)
            left = right
        m.quad(*left, paint)

    bays = (2.47, 0, -2.47)
    for level, (z, h) in enumerate(((.52, 1.96), (3.26, 3.39), (8.32, 2.47),
                                    (12.35, 2.05), (15.88, 1.62))):
        for x in bays:
            if level == 0 and x > 0:
                continue
            pane = room_window("56636a", x, F, z)
            b(x, F+.066, z, 1.29, .10, h, "42312a")
            b(x, F+.126, z+.075, 1.11, .038, h-.08, pane)
            arch(x, F+.09, z+h-.04, .65, .10, .06, .12, iron)
            arch(x, F+.028, z+h+.08, .87, .14, .22, .16, trim)
            if fine:
                arch(x, F+.04, z+h+.24, .91, .14, .25, .065, "f8e5c9")
                b(x, F+.16, z+.07, .044, .046, h-.065, iron)
                for dx in (-.79, .79):
                    b(x+dx, F+.085, z+h-.12, .13, .17, .24, trim)
            b(x, F+.16, z+h*.49, 1.16, .05, .08, iron)
            if level == 1:
                b(x, F+.16, z+h*.79, 1.16, .05, .075, iron)
                rail(x, F+.38, z, 1.37, .79, 8)
                for dx in (-.685, .685):
                    b(x+dx, F+.22, z+.79, .05, .34, .055, iron)
            if level:
                b(x, F+.10, z-.13, 1.57, .35, .13, trim)
                if fine and level > 1:
                    for dx in (-.61, .61):
                        b(x+dx, F+.07, z-.29, .17, .21, .16, "c3a482")
            elif fine:
                for i in range(-3, 4):
                    b(x+i*.17, F+.21, z, .032, .04, h, iron)

    # Dark double entry, projecting lintel and planted iron enclosure.
    b(2.47, F+.10, 0, 1.6, .19, 2.88, "322925")
    for sign in (-1, 1):
        b(2.47+sign*.86, F+.10, 0, .18, .26, 2.92, trim)
        x = 2.47+sign*.36
        b(x, F+.21, .55, .56, .06, 2.11, glass("35464b"))
        if fine:
            b(x, F+.25, .98, .56, .05, .055, iron)
            b(x-sign*.23, F+.28, .78, .07, .08, .39, metal("c69b52"))
            b(2.47+sign*1.07, F+.16, 2.24, .14, .22, .32, iron)
            b(2.47+sign*1.07, F+.23, 2.30, .11, .15, .18, "f2d69c")
    b(2.47, F+.14, 2.86, 2.04, .4, .23, trim)
    b(2.47, F+.38, 0, 1.9, .75, .11, "aea294")
    rail(-1.17, F+3.55, .06, 5.2, 1.06, 33)
    b(-1.17, F+3.04, .05, 5.08, .8, .69, "485e38")
    if fine:
        for i in range(8):
            m.column(-3.36+i*.63, F+3, .55, .45, .37+(i%3)*.09, "627943", 7, upper=.29)
        for x in (1.43, 3.55):
            b(x, F+1.99, 1.12, .06, 3.17, .06, iron)
            for i in range(19):
                b(x, F+.46+i*.17, .06, .04, .04, 1.06, iron)
    m.column(1.4, F+3.53, 0, .082, 2.07, iron, 8)
    m.column(1.4, F+3.53, 2.07, .14, .4, "f5e7c6", 8, upper=.23)
    m.column(1.4, F+3.53, 2.47, .25, .19, iron, 8, upper=.04)

    # Paired fascia mouldings, four deep consoles and intervening modillions.
    for z, d, h, tint in [(18.32,.19,.16,bronze), (18.48,.22,.82,"60493e"),
                          (19.30,.63,.20,iron), (19.50,.70,.13,bronze),
                          (19.63,.78,.17,"483835")]:
        b(0, F+d/2-.04, z, W, d, h, tint)
    for i in range(4):
        x = (i-1.5)*2.42
        b(x, F+.18, 18.19, .31, .44, 1.11, bronze)
        b(x, F+.34, 18.89, .36, .54, .41, iron)
        if fine:
            b(x, F+.27, 18.35, .35, .39, .1, shadow)
            if i < 3:
                for j in range(1, 5):
                    b(x+j*.484, F+.34, 19.03, .16, .36, .27, bronze)

    # Garden face and stacked terraces.
    for i, z in enumerate((.24, 3.36, 8.08, 12.02, 15.57)):
        deck = i in (2, 3)
        for x in (-2.15, 0, 2.15):
            h = (2.4, 3.32, 2.86, 2.63, 2.34)[i]
            width = 2.14 if deck else 1.45
            b(x, -F-.04, z, width, .12, h, iron)
            b(x, -F-.105, z+.09, width-.15, .045, h-.19,
              room_window("50616a", x, -F, z))
            if fine:
                b(x, -F-.14, z+h*.76, width, .045, .072, iron)
                b(x, -F-.08, z+h, width+.12, .2, .11, "ccb59d")
        if deck:
            b(0, -F-.91, z-.17, 7.2, 1.86, .17, bronze, top="ab8064")
            rail(0, -F-1.81, z, 7.12, 1, 35)
            for x in (-3.56, 3.56):
                b(x, -F-.91, z+1, .05, 1.8, .05, iron)
            if fine:
                b(-1, -F-1.46, z, 2.1, .47, .43, "ad6546")
                b(-1, -F-1.46, z+.43, 2, .44, .45, "738245")

    for s, y, z in [(1, 3.40, 19.8), (-1, -2.84, 19.5)]:
        for x in (-2.18, 0, 2.18):
            b(x, y+s*.04, z+.14, 1.88, .12, 2.44, bronze)
            b(x, y+s*.11, z+.22, 1.67, .05, 2.22, room_window("566771", x, y, z))
        for x in (-3.71, 3.71):
            b(x, y+s*1.13, z, .23, 2.26, .49, "ac9582")
    b(-1.28, -.32, 22.8, 2.39, 1.79, .16, metal("756d62"))
    b(-1.28, -.32, 22.96, 2.24, 1.64, .13, glass("657980"))
    if fine:
        for i in range(5):
            b(-2.36+i*.54, -.32, 23.09, .055, 1.67, .05, "ddd8cb")
        for i in range(4):
            b(.75, .71+i*.56, 22.8, 5.95, .055, .055, "bbb8af")
    for x,y,z in [(-3.25, 1.7, 22.8), (3.26, -4.6, 19.5), (-2.14,-5.66,19.5)]:
        b(x, y, z, .86, 1.07, .55, "c0bcb0")
        m.column(x, y, z+.55, .31, .10, iron, 8)
    m.column(3.38, .92, 22.8, .14, 1.07, bronze, 8)
    m.column(3.38, .92, 23.87, .2, .12, iron, 8)
