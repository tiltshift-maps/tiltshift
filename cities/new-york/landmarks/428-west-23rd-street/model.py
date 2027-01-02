"""Eastern house of the Smith row. Local negative Y looks out to 23rd."""
from math import pi, sin, cos
from art import brass, brick, glass, metal, room_window

PLACE = dict(name="428 West 23rd Street", group="building",
             at=[-74.00261079, 40.7467705], angle=150.92,
             view=[0, -8.8, 9.9, 20.75, 46, -147], frame=320, detail=62,
             replace=[[0, 0, 2, 2]])

IRON = metal("29282a")
TRIM = "363035"
STONE = "e5d4bd"
SHADOW = "a38b72"
F = -10.82
W = 2.56


def build(m):
    box = m.box
    # Rear projection, full-height house and notched upper duplex.
    box(0, -1.03, 0, 5.12, 19.58, 18, brick("986856"), top="ae8468")
    box(0, 9.79, 0, 5.12, 2.06, 10.6, brick("996454"), top="827777")
    box(0, 6.385, 18, 5.12, 4.75, .1, "b78768")
    ring = [(-W, -6.05), (W, -6.05), (W, 4.01), (-1.05, 4.01),
            (-1.05, 1.32), (-.26, 1.32), (-.26, .16), (-W, .16)]
    m.prism(ring, 18, 20.9, "867972", cap="999794")
    for y, sign, x in [(-6.05, -1, 0), (4.01, 1, .74)]:
        for i in (-1, 0, 1):
            u = x+i*.95
            box(u, y+sign*.04, 18.13, .93, .09, 2.24, TRIM)
            box(u, y+sign*.11, 18.25, .82, .07, 2, room_window("62717a", u, y, 18.25))
    for y, z, width, x in [(-10.55, 18, 5.08, 0), (8.63, 18.1, 5.08, 0),
                           (10.7, 10.6, 5.08, 0), (.33, 18, 2.25, -1.42)]:
        for h in (.12, 1):
            box(x, y, z+h, width, .07, .06, IRON)
        n = 24 if m.detail else 5
        for i in range(n+1):
            box(x+width*(i/n-.5), y, z, .04, .04, 1, IRON)
    for side in (-1, 1):
        for y, z, depth in [(-8.435, 18, 4.77), (6.385, 18.1, 4.75), (9.79, 10.6, 2.06)]:
            box(side*2.48, y, z, .16, depth, .4, "736660")
    # Shallow skylight curb above the survey plane.
    box(-1.33, -3.34, 20.9, 1.26, 1.73, .06, "ddd7cf")
    box(-1.33, -3.34, 20.96, 1.04, 1.51, .04, glass("556672"))
    for y in (1.34, 2.58):
        box(-1.81, y, 18, 1, .94, .78, metal("b9b4a8"))
        m.column(-1.81, y, 18.78, .32, .05, IRON, 8)
    if m.detail:
        for y in (-9.8, 7.85):
            for x in (-1.88, 1.88):
                box(x, y, 18.1, .63, .65, .45, "745043")
                box(x, y, 18.55, .57, .6, .38, "556442")
        for i in range(14):
            for y, z in [(-10.56, 18), (4.22, 18.1)]:
                box(0, y+i*.32, z, 4.73, .024, .025, "886449")

    for y, floors in [(10.82, (1.6, 6.2)), (8.76, (11.12, 14.68))]:
        for z in floors:
            for x in (-1.19, 1.19):
                box(x, y+.04, z, 1.47, .1, 2.37, TRIM)
                box(x, y+.12, z+.1, 1.27, .08, 2.17, room_window("53636c", x, y, z))
                box(x, y+.1, z-.1, 1.65, .29, .14, STONE)
                if m.detail:
                    box(x, y+.18, z+1.2, 1.33, .06, .08, TRIM)
                    box(x, y+.18, z, .06, .06, 2.32, TRIM)

    def front(x, z, w, h, out, color, depth=.075):
        box(x, F-out+depth/2, z, w, depth, h, color)

    front(0, 0, 5.12, 5.42, .09, "b6a698", .1)
    front(0, 5.42, 5.12, 12.58, .08, "e2d3bd", .09)
    for i in range(10):
        front(0, i*.53, 5.12, .5, .135, "c9bbaa")
    front(0, 5.27, 5.12, .15, .23, STONE, .18)
    front(0, .06, 5.12, .37, .2, "aa9886", .16)

    def arch(x, z, r, rise, base, out, color, band=0):
        # Elliptic strips with a real return at the top of each hood.
        n = 14 if m.detail else 8
        def section(i):
            a = pi*i/n
            u, v = x+r*cos(a), z+rise*sin(a)
            return ((u, F-out, v), (u, F-out, v-band if band else base),
                    (u, F-out+.1, v))
        a, b, c = section(0)
        for i in range(1, n+1):
            d, e, f = section(i)
            m.quad(e, b, a, d, color)
            if band:
                m.quad(a, c, f, d, color)
            a, b, c = d, e, f

    for x in (-1.26, 1.26):
        for level, (sill, spring, rise) in enumerate([
                (1.6, 4, .76), (5.82, 8.96, .22), (10.68, 13.11, .2), (14.54, 16.56, .18)]):
            door = level == 0 and x < 0
            z = .9 if door else sill
            pane = glass("615246") if door else room_window("52616a", x, F-.18, z)
            arch(x, spring, .796, rise+.12, z, .21, TRIM)
            arch(x, spring, .68, rise, spring-.69 if door else z+.1, .25, pane)
            front(x, spring-.73 if door else (spring+z)/2, 1.42, .09, .3, IRON)
            if not door:
                front(x, z-.13, 1.68, .16, .36, STONE, .29)
                front(x, z+.08, .065, spring+rise-z-.08, .31, IRON)
            if level in (0, 1, 2):
                arch(x, spring+.35, .98, rise, 0, .36, "ccb798", .18)
                arch(x, spring+.41, 1.01, rise, 0, .43, STONE, .07)
                if level:
                    for dx in (-.83, .83):
                        front(x+dx, spring-.08, .14, .33, .29, SHADOW, .21)
                        front(x+dx, spring+.08, .21, .1, .36, STONE, .26)
                else:
                    front(x, 4.86, .24, .4, .48, STONE, .19)
                    for dx in (-.86, .86):
                        front(x+dx, z, .14, spring-z+.25, .24, "d7c6b2", .13)
            else:
                arch(x, spring+.23, .86, rise, 0, .29, SHADOW, .09)
            if m.detail and level:
                front(x, spring-.56, 1.4, .055, .32, TRIM)
                for dx in (-.59, .59):
                    front(x+dx, z-.29, .13, .17, .29, SHADOW, .21)
            if level == 1:
                for h in (.06, .76):
                    front(x, z+h, 1.54, .05, .51, IRON)
                if m.detail:
                    for i in range(11):
                        front(x-.72+i*.144, z+.07, .034, .7, .5, IRON, .04)

    for x in (-1.6, -.92):
        front(x, .96, .64, 2.3, .29, "30262a")
        front(x, 1.83, .46, 1.24, .34, glass("51565a"))
        front(x, 1.12, .47, .51, .34, "493a36")
        front(x+(.22 if x < -1 else -.22), 1.78, .05, .29, .4, brass("d9ad64"))
    for i in range(5):
        box(-1.26, F-.53-i*.31, 0, 1.83, .32, .9-i*.18, "baa795")
    for x in (-2.15, -.37):
        m.beam((x, F-.43, 1.77), (x, F-1.94, .93), .045, IRON)
        for i in range(5):
            box(x, F-.53-i*.31, .88-i*.18, .054, .054, .88, IRON)
    for z in (.19, 1.03):
        box(1.1, F-2.04, z, 2.8, .06, .06, IRON)
    for i in range(19 if m.detail else 3):
        box(-.28+i*(2.76/(18 if m.detail else 2)), F-2.04, 0, .05, .05, 1.16, IRON)
    for z, h, out, tint in [(17.23,.12,.23,TRIM), (17.35,.37,.33,IRON),
                            (17.72,.13,.49,TRIM), (17.85,.15,.62,IRON)]:
        front(0, z, 5.12, h, out, tint, out-.06)
    if m.detail:
        for i in range(16):
            front(-2.4+i*.32, 17.54, .125, .2, .54, "534945", .24)
