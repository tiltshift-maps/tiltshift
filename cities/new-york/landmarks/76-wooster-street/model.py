"""Former stable on the east side of Wooster. Local +Y runs into the block."""
from art import brick, glass, metal, room_window

PLACE = dict(name="76 Wooster Street", group="building",
             at=[-74.00131786, 40.72356933], angle=-122.74624,
             replace=[[0, 0, 2, 2]], frame=330, view=[0, -14.9, 4.8, 21.28, 26, 119])

PLAN = [(-4.00045, -15.03088), (3.99374, -15.03088), (3.99742, 2.05082),
        (4.00014, 14.30588), (4.00036, 15.03041), (-3.99397, 15.03046),
        (-3.99458, 11.96835), (-3.99730, -.64833), (-4.00037, -14.76943)]
FRONT = -15.03088


def build(m):
    ivory, wood, iron = 'eeeae0', 'dcd7c9', metal('434146')
    red, brown = brick('a45d48'), brick('8c5142')
    m.prism(PLAN, 0, 3.65, brick('e5e3db'), cap=False)
    m.prism(PLAN, 3.65, 10.54, red, cap='666667')

    def block(x, y, z, w, d, h, color):
        assert min(w, d, h) > 0
        m.box(x, y, z, w, d, h, color)

    def face(x, z, w, h, color, depth=.1, start=0):
        block(x, FRONT-start-depth/2, z, w, depth, h, color)

    # Shallow corbelled brick belt and a folded dark metal gutter.
    face(0, 3.43, 7.92, .22, ivory, .18)
    face(0, 6.89, 7.1, .17, brown, .09)
    face(0, 7.06, 6.98, .105, red, .155)
    face(0, 10.35, 7.96, .14, iron, .24)
    if m.detail:
        face(0, 10.49, 7.98, .055, metal('817471'), .28)
        face(0, 6.81, 7.22, .08, '794638', .045)
        face(3.87, .04, .085, 10.31, metal('945e50'), .24)
        for z in (3.82, 5.85, 8.2, 10.1):
            face(3.87, z, .135, .05, iron, .035, .24)

    # Five six-over-six sashes and the paired tall former loading opening.
    for upper in (False, True):
        for bay, x in enumerate((-2.33, 0, 2.32)):
            tall = not upper and bay == 2
            z = 7.76 if upper else (4.02 if tall else 4.53)
            w, h = (1.42, 2.43) if tall else (1.07, 1.78 if upper else 1.9)
            face(x, z, w+.15, h+.07, '513a34', .047)
            face(x, z, w, h, wood, .035, .047)
            pane = room_window('455462' if bay != 1 else '394954', x, FRONT, z)
            face(x, z+.075, w-.14, h-.15, pane, .028, .082)
            face(x, z-.105, w+.29, .105, 'b2a392', .21)
            face(x, z+h+.07, w+.32, .195, '864734' if tall else '84685a', .125)
            if tall:
                face(x, z+.04, .09, h-.08, ivory, .05, .11)
            else:
                face(x, z+h/2-.035, w-.11, .07, ivory, .05, .11)
            if m.detail:
                for t in ((-.25, .25) if tall else (-1/6, 1/6)):
                    face(x+t*(w-.14), z+.07, .032, h-.14, wood, .03, .11)
                for t in ((.25, .5, .75) if tall else (.25, .75)):
                    face(x, z+.06+t*(h-.12), w-.14, .034, wood, .032, .11)
                face(x, z+h+.015, w+.1, .055, '412f2b', .09)

    # White-painted pier fronts stand proud of the four door openings.
    for a, b in [(-3.96,-2.91), (-1.65,-1.04), (.72,.96), (1.98,2.42), (3.57,3.96)]:
        face((a+b)/2, .51, b-a, 2.92, brick('f6f3e9'), .2)
    for i, (x, w) in enumerate([(-2.28, 1.26), (-.16, 1.76), (1.47, 1.02), (2.995, 1.15)]):
        face(x, .51, w, 2.15, 'aba8a1', .05)
        face(x, .54, w-.08, 2.07, ivory, .045, .05)
        if i < 3:
            face(x, .77, w-.32, 1.69, glass('94a3a2' if i == 2 else '304451'), .03, .095)
        if i == 1:
            face(x, .65, .11, 1.88, ivory, .04, .125)
        if m.detail:
            for t in ([-.09,.09] if i == 1 else [w/2-.1 if i == 0 else -w/2+.1]):
                face(x+t, 1.39, .043, .265, iron, .105, .095)
    # Recessed step flight, basement enclosure and open pipe guards.
    face(.5, 0, 6.92, .51, iron, 1.04)
    face(-.94, 0, 4.04, .51, iron, .84, 1.04)
    face(3.75, 0, .42, .51, iron, .84, 1.04)
    for j in range(2):
        face(2.31, 0, 2.46, .34-.17*j, iron, .42, 1.04+.42*j)
    face(-3.46, 0, 1, 1.48, 'd4d6d2', 1.88)
    if m.detail:
        face(-3.46, .2, .85, 1.18, 'babeba', .05, 1.88)
        face(-3.46, .72, .93, .06, ivory, .09, 1.88)
        face(-3.53, 3, .22, .29, iron, .03, .2)
    for x in (-2.89, -.94, 1.01, 3.82):
        face(x, .51, .065, .94, ivory, .065, 1.785)
    for x in (1.01, 3.82):
        face(x, .51, .065, .94, ivory, .065, .37)
    for z in ([.68,.87,1.06,1.25,1.42] if m.detail else [.92,1.42]):
        face(-.94, z, 3.96, .045, ivory, .055, 1.79)
        for x in (1.01,3.82):
            face(x, z, .055, .045, ivory, 1.45, .38)

    # Rear service elevation facing the gap to Greene Street.
    for z in (1.05, 4.54, 7.75):
        for x in (-2.31, 0, 2.31):
            block(x, 15.081, z, 1.19, .11, 1.88, '72645c')
            block(x, 15.15, z+.1, .99, .04, 1.67, room_window('45505b', x, 15, z))
            if m.detail:
                block(x, 15.2, z+.9, 1.03, .06, .065, wood)
                block(x, 15.13, z-.11, 1.39, .21, .11, 'a69b88')

    # Low perimeter upstands and a large dark central roof light.
    for x in (-3.89, 3.89):
        block(x, 0, 10.54, .18, 30.04, .31, brown)
        block(x, 0, 10.85, .2, 30.05, .07, 'ada296')
    block(0, 14.91, 10.54, 7.6, .2, .29, brown)
    block(0, .35, 10.54, 5.66, 5.92, .23, iron)
    block(0, .35, 10.77, 5.36, 5.64, .08, glass('34404c'))
    for x in (-1.34, 0, 1.34):
        block(x, .35, 10.85, .07, 5.64, .055, metal('757776'))
    if m.detail:
        for y in (-1.06,.35,1.76):
            block(0, y, 10.85, 5.36, .065, .05, iron)
        for y in (-12,-9,-6,-3,4,7,10,13):
            block(0, y, 10.54, 7.56, .04, .024, '59595b')
    for x,y in ((-2.92,10.9), (2.94,-8.4)):
        block(x,y,10.54,.55,.56,.16,iron)
        m.column(x,y,10.7,.15,.39,metal('8e8780'),8)
        m.column(x,y,11.09,.24,.09,iron,8)
