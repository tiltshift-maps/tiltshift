"""46 West 22nd Street. Local +Y points toward 22nd Street."""
from math import hypot, atan2
from art import ashlar, brick, glass, metal, window

PLACE = dict(name="46 West 22nd Street", group="building",
             at=[-73.99250458, 40.74165172], angle=-28.85,
             replace=[[0, 0, 2, 2]], view=[0, 10.0, 8.45, 21.02, 33, -148], frame=320)

stone = ashlar("b88979")
sill = "c69b86"
iron = metal("37383e")
black = "24232a"
slate = "66717f"
wall = brick("965f50")
W = 7.16
F = 13.98
U = 12.15
R = -4.93


def build(m):
    def block(x, back, front, z, width, height, paint):
        assert width > 0 and front > back and height > 0
        m.box(x, (front+back)/2, z, width, front-back, height, paint)

    # The commercial extension reaches the street and the rear yard.
    block(0, -F, F, 0, W, 7.5, wall)
    block(0, R, U, 7.5, W, 7.45, wall)
    block(0, F, F+.06, 0, 7.14, 7.46, stone)
    block(0, U, U+.06, 7.5, 7.12, 6.78, stone)

    def cornice(y, z, n):
        block(0, y, y+.29, z, 7.13, .49, black)
        block(0, y, y+.56, z+.49, 7.15, .18, iron)
        if m.detail:
            block(0, y+.29, y+.36, z+.035, 7.11, .065, iron)
            block(0, y+.56, y+.6, z+.59, 7.14, .05, "696770")
            for i in range(n):
                x = 6.6*(i/(n-1)-.5)
                block(x, y+.29, y+.44, z+.14, .16, .35, iron)
                block(x, y+.44, y+.51, z+.32, .19, .17, "545159")

    cornice(F, 6.83, 14)
    cornice(U, 14.28, 10)

    # Dark shopfront, left-hand residential entrance and winter vestibule.
    block(0, 14.04, 14.13, .03, 5.72, 3.48, black)
    for x in (-3.21, 3.21):
        block(x, 14.04, 14.2, .02, .69, .45, "956c60")
        block(x, 14.04, 14.21, 6.61, .71, .22, sill)
    block(2.19, 14.13, 14.17, .29, .93, 1.98, glass("39474c"))
    block(2.19, 14.13, 14.17, 2.48, 1.1, .57, window("8e8674"))
    block(-1.07, 14.13, 15.48, .03, 3.29, 2.91, "1d2025")
    for x in (-2.08, -1.07, -.06):
        block(x, 15.48, 15.52, .79, .86, 1.72, glass("445561"))
    for sign in (-1, 1):
        m.box(-1.07+sign*1.66, 14.82, .76, .05, 1.03, 1.76, glass("51616a"))
    block(0, 14.04, 14.78, 3.13, 5.78, .29, "232535")
    block(0, 14.78, 14.83, 3.36, 5.8, .06, "dfd2b7")
    if m.detail:
        block(1.1, 14.13, 14.22, 1.35, .52, .67, iron)
        block(1.1, 14.22, 14.24, 1.41, .42, .55, "ded3be")
        block(1.7, 14.13, 14.28, 1, .045, .34, metal("c09861"))

    block(0, 12.21, F, 7.5, 7.14, .045, "867e78")

    # Five transoms over a large central light flanked by narrower casements.
    block(0, 14.04, 14.16, 3.58, 5.72, 3.25, black)
    for i in range(5):
        x = (i-2)*1.11
        pane = window("82959c") if i == 1 else glass("82959c" if abs(x)<2 else "526570")
        block(x, 14.16, 14.2, 3.72, 1.05 if abs(x)<2 else .95, 2.11, pane)
        block(x, 14.16, 14.2, 5.99, .97, .68, pane)
    block(0, 14.04, 14.25, 3.49, 5.8, .09, sill)

    for z in (7.96, 11.22):
        for x in (-2.25, 0, 2.25):
            block(x, 12.21, 12.29, z, 1.14, 1.97, black)
            block(x, 12.29, 12.32, z+.07, 1.01, 1.83,
                  window("536472") if (x, z) == (-2.25, 11.22) else glass("536472"))
            block(x, 12.21, 12.47, z-.13, 1.32, .13, sill)
            block(x, 12.21, 12.4, z+1.97, 1.26, .18, "94685b")
            block(x, 12.21, 12.53, z+2.15, 1.48, .12, sill)
            if m.detail:
                block(x, 12.32, 12.36, z+.07, .04, 1.83, iron)
                block(x, 12.36, 12.39, z+.95, 1.12, .065, black)
                block(x, 12.4, 12.46, z+2.04, 1.37, .075, stone)

    # Mansard with a sloped apron and a flat membrane behind the ridge.
    block(0, R, 11.28, 14.95, W, 2.95, wall)
    m.quad((-3.58, 12.35, 14.95), (-3.58, 11.28, 17.9),
           (3.58, 11.28, 17.9), (3.58, 12.35, 14.95), slate)
    for x in (-3.58, 3.58):
        m.tri((x, 11.28, 14.95), (x, 12.35, 14.95), (x, 11.28, 17.9), wall)
    block(0, R, 11.28, 17.9, W, .04, "a6a39f")
    block(0, 11.2, 11.46, 17.83, 7.12, .14, iron)
    if m.detail:
        for direction in (-1, 1):
            for i in range(-14, 15):
                x = i*.62
                lo, hi = sorted(((-3.54-x)*direction, (3.54-x)*direction))
                a, b = max(0, lo), min(2.9, hi)
                if b-a > .08:
                    def point(t):
                        return (x+direction*t, 12.36-1.07*t/2.95, 14.95+t)
                    m.wire(point(a), point(b), .014, "353943")

    for x in (-1.79, 1.79):
        block(x, 11.35, 12.44, 14.95, 1.77, 2.23, iron)
        tint = window("4d6270") if x > 0 else glass("4d6270")
        block(x, 12.44, 12.48, 15.02, 1.02, 1.52, tint)
        for side in (-1, 1):
            j = x+side*.73
            block(j, 12.44, 12.6, 14.97, .24, 2.17, "494953")
            block(j, 12.6, 12.69, 16.36, .38, .12, iron)
        block(x, 11.52, 12.65, 17.18, 1.98, .11, black)
        # Segmental pediment and curved window head.
        for w, z, rise, y, paint in ((.51,16.54,.14,12.48,tint), (.99,17.29,.28,12.61,iron)):
            n = 10 if m.detail else 4
            for i in range(n):
                a, b = 2*i/n-1, 2*(i+1)/n-1
                p = (x+w*a,y,z+rise*(1-a*a))
                q = (x+w*b,y,z+rise*(1-b*b))
                m.tri((x,y,z), q, p, paint)
                m.beam(p, q, .052, "555560", 5 if m.detail else 4)
        if m.detail:
            block(x, 12.48, 12.52, 15.02, .04, 1.65, black)
            block(x, 12.52, 12.55, 15.77, 1.09, .07, black)
            block(x, 12.44, 12.57, 16.78, .19, .31, "69636a")

    # Rear extension, exposed back windows and jogged kitchen exhaust.
    block(0, -F, R, 7.5, W, .05, "d0cbc0")
    for z, y in ((.94,-F), (4.35,-F), (8.24,R), (11.45,R), (14.91,R)):
        for x in (-2.14, 0, 2.14):
            block(x, y-.06, y, z, 1.14, 1.84, "63463e")
            block(x, y-.09, y-.06, z+.08, 1, 1.64,
                  window("52626a") if (x,z) in ((0,4.35),(2.14,8.24),(-2.14,14.91)) else glass("52626a"))
            if m.detail:
                block(x, y-.14, y-.09, z+.86, 1.04, .07, iron)
                block(x, y-.21, y, z-.1, 1.27, .1, sill)
    for x in (-3.44, 3.44):
        block(x, -F, R, 7.55, .22, .4, "96877a")
        block(x, R, 11.16, 17.94, .22, .19, "867565")
    duct = metal("968e88")
    block(-3, -5.55, R, 7.55, .56, 10.72, duct)
    path = [(-3,-5.2), (-3,-8.1), (-1.3,-9.8), (-1.3,-12.2)]
    for (x,y),(u,v) in zip(path,path[1:]):
        m.box((x+u)/2,(y+v)/2,7.55,hypot(u-x,v-y)+.11,.47,.44,duct,atan2(v-y,u-x))
    for x,y,z in ((-1.3,-12.23,7.55), (2.29,1.6,17.94), (-1.8,6.3,17.94)):
        block(x,y-.89,y+.89,z,1.27,.44,"827e77")
        block(x,y-.94,y+.94,z+.44,1.34,.09 if m.detail else .13,"cac8bf")
        if m.detail:
            for i in range(6):
                block(x,y-.72+i*.27,y-.62+i*.27,z+.53,1,.04,slate)
