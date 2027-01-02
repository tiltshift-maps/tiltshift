"""76 Washington Place. Positive local Y faces the street."""
from art import brick, ashlar, metal, glass, room_window, warm, leaf

PLACE = dict(name="76 Washington Place", group="building",
             at=[-73.99985485, 40.7318161], angle=-32.8199,
             view=[0, 6.6, 6.05, 20.68, 46, -166], frame=350, replace=[[0, 0, 2, 2]])

F = 7.797
B = -4.18
iron = metal("31353d")
cream = "fff3d9"
stone = "e3c9ac"
roof = "686669"
back = brick("b07a62")


def build(m):
    box = m.box
    # Keep the two street corners. Close the gap to tile 383 behind its front.
    edge = [(3.971, 7.064), (3.375, 7.064), (3.375, F), (-3.538, F)]
    house = [(-3.537, B), (3.980, B)] + edge
    base = [(-3.536, -7.212), (1.058, -7.212), (1.059, -8.842),
            (3.984, -8.842)] + edge
    m.prism(base, 0, 8.1, back, cap="ae9784")
    m.prism(house, 8.1, 13.73, back, cap=roof)
    m.prism([(-3.537, B), (3.98, B), (3.974, 3.3), (-3.537, 3.3)],
            13.73, 16.4, brick("b28774"), cap="827e79")
    box(-.081, F-.04, 0, 6.91, .12, 2.1, ashlar("ad867b"))
    box(-.081, F-.04, 2.1, 6.91, .12, 11.60, brick("bacfd2"))
    box(-.081, F+.05, 2.06, 6.90, .13, .09, "c5a593")

    def sash(x, y, z, w, h, rows=4, street=False):
        assert w > .3 and h > .5 and rows >= 2
        sign = 1 if street else -1
        pane = room_window("456073", x, y, z)
        box(x, y+sign*.052, z, w, .09, h, cream)
        box(x, y+sign*.106, z+.065, w-.13, .04, h-.13, pane)
        box(x, y+sign*.139, z+h/2-.026, w-.09, .044, .052, cream)
        if m.detail:
            for i in (-1, 1):
                box(x+i*(w-.13)/6, y+sign*.133, z+.05, .025, .027, h-.1, cream)
            for i in range(1, rows):
                if i*2 != rows:
                    box(x, y+sign*.142, z+h*i/rows, w-.11, .025, .026, cream)
        cap = stone if street else "b35e40"
        box(x, y+sign*.094, z-.098, w+.14, .24, .105, cap)
        box(x, y+sign*.084, z+h, w+.18, .215, .145, cap)
        if street and m.detail:
            box(x, y+.19, z+h, w+.19, .065, .046, cream)
            for dx in (-w/2, w/2):
                box(x+dx, y+.19, z+h+.045, .105, .06, .15, stone)

    for x in (-2.32, -.08, 2.16):
        sash(x, F, 9.63, 1.13, 1.83, street=True)
        sash(x, F, 6.28, 1.13, 2.08, street=True)
        if x > 1:
            sash(x, F, 3.52, 1.13, 1.39, 3, True)
            continue
        sash(x, F, 2.58, 1.13, 2.33, 6, True)
        sash(x, F, .20, 1.12, 1.42, street=True)
        box(x, F+.22, 2.32, 1.35, .4, .2, cream)
        box(x, F+.22, 2.52, 1.30, .36, .15, leaf("627b35"))
        if m.detail:
            for i in range(-4, 5):
                m.column(x+i*.14, F+.24, 2.60, .115, .13+.025*(i%3),
                         leaf("7d933e" if i%2 else "486334"), 6, .075)
            for i in range(-3, 4):
                box(x+i*.15, F+.185, .12, .025, .03, 1.54, iron)
            for z in (.43, 1.37):
                box(x, F+.18, z, 1.16, .05, .035, iron)

    # Low entry with paired fluted jambs, sidelights and raised center tablet.
    x = 2.16
    box(x, F+.085, 0, 1.74, .15, 2.91, cream)
    box(x, F+.17, .07, 1.02, .07, 2.22, "eadbbe")
    box(x, F+.17, 2.38, 1.53, .06, .42, glass("494648"))
    for side in (-1, 1):
        box(x+.72*side, F+.165, .59, .18, .063, 1.71, glass("485356"))
        m.column(x+.55*side, F+.21, .05, .084, 2.86, cream, 8)
        for z in (.04, 2.78):
            box(x+.55*side, F+.21, z, .21, .22, .125, stone)
        if m.detail:
            for z, h in ((.23,.73), (1.1,.73), (1.92,.22)):
                box(x+.23*side, F+.213, z, .365, .04, h, cream)
    box(x, F+.15, 2.91, 1.94, .37, .26, stone)
    box(x, F+.17, 3.17, 1.22, .39, .25, cream)
    box(x, F+.175, 3.4, 1.31, .42, .06, stone)
    box(1.74, F+.25, .99, .065, .08, .26, metal("986938"))
    box(1.04, F+.19, 2.24, .26, .26, .34, warm("ffc77b"))
    box(1.04, F+.145, 2.58, .35, .34, .08, iron)
    box(1.04, F+.17, 2.19, .28, .30, .055, iron)
    m.column(-3.38, F+.075, .06, .065, 12.88, "d7dcce", 7)
    for z, depth, h, tint in [(12.72,.18,.13,stone),(12.85,.25,.4,cream),
                              (13.25,.51,.15,stone),(13.4,.58,.19,cream),
                              (13.59,.62,.14,"ccc3b2")]:
        box(-.08, F+depth/2-.03, z, 6.89, depth, h, tint)
    for i in range(13):
        box(-3.2+i*.52, F+.29, 12.94, .155, .295, .31, cream)

    def fence(a, b, y, z):
        span = b-a
        assert span > .3
        n = int(span/(.18 if m.detail else .64))+1
        for i in range(n+1):
            box(a+i*span/n, y, z, .039, .045, .94, iron)
        for h in (.1, .92):
            box((a+b)/2, y, z+h, span+.05, .055, .044, iron)

    fence(-3.29, 1.23, F+1.53, 0)
    for x in (1.23, 3.18):
        box(x, F+.77, .91, .052, 1.56, .05, iron)
        for i in range(1, 6):
            box(x, F+.305*i, 0, .04, .04, .93, iron)

    # Garden elevation, including the narrower top storey windows.
    for x in (-2.17, .16, 2.49):
        for z, h in ((8.24,2.03), (11.16,1.76), (14.06,1.52)):
            sash(x, B, z, 1.05, h)
    box(.2, B-.09, 16.16, 7.43, .23, .24, "874f3f")
    for z in (.23, 4.47):
        for x in (-2.38, -1.11, .16):
            sash(x, -7.212, z, 1.22, 2.68)
        sash(2.42, -8.842, z, 1.42, 2.68)
    fence(-3.41, 1.02, -7.15, 8.1)
    box(2.45, -8.76, 8.1, 2.78, .15, .86, "d6cbb9")
    box(.04, -8.18, 4.16, 6.85, 2.21, .19, iron)
    fence(-3.34, 1.7, -9.24, 4.35)
    for x in (-3.29, 1.7, 3.35):
        box(x, -9.17, 0, .092, .092, 4.16, iron)
    for i in range(20):
        box(2.54, -9.4-i*.217, 4.1325-i*.2175, 1.54, .23, .105, iron)
    for x in (1.80, 3.27):
        for h in (-.12, .91):
            m.beam((x,-9.22,4.35+h), (x,-13.64,.13+h), .065, iron, 5)
        for i in range(6):
            box(x, -9.25-i*.87, 4.15-i*.83, .05, .05, 1.12, iron)

    # Pair of ventilated cabinets and a divided roof light.
    for x in (.55, 2.33):
        box(x, -2.52, 16.4, 1.32, 1.14, .16, iron)
        box(x, -2.52, 16.56, 1.22, 1.06, .9, "c5bfb2")
        box(x, -3.06, 16.66, 1.05, .04, .63, metal("706e68"))
        if m.detail:
            for i in range(6):
                box(x, -3.09, 16.69+.105*i, 1.09, .035, .034, "ded4bf")
        m.column(x, -2.52, 17.46, .39, .045, iron, 10)
    box(-1.36, .63, 16.4, 1.68, 2.14, .2, iron)
    box(-1.36, .63, 16.6, 1.50, 2, .07, glass("7296aa"))
    for y in (.29, .97):
        box(-1.36, y, 16.67, 1.51, .06, .035, iron)
