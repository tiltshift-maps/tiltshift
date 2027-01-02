from art import ashlar, brick, glass, metal, room_window, window

PLACE = dict(name="340 West 23rd Street", at=[-74.00018352, 40.74573658],
             group="building", angle=-28.32, replace=[[0, 0, 2, 2]],
             view=[0, 9, 8.7, 20.45, 60, -138])


def build(m):
    stone, ivory, shadow = ashlar("dcc6ad"), "f4e7cc", "a38e7c"
    iron, bronze = metal("343536"), metal("a87643")
    rear, plaster = brick("aa775f"), brick("f1e9dd")
    front = 12.325
    box = m.box

    # The front returns to full width beyond the tall western party wall.
    common = [(-3.29, -4.205), (3.838, -4.205), (3.835, front),
              (-3.837, front), (-3.837, 10.38), (-3.26, 10.38),
              (-3.288, 6.74), (-3.279, 5.538)]
    tail = [(-3.29, -4.205), (-3.30, -6.54), (-3.28, -8.82),
            (-2.415, -9.347), (-2.414, -13.96), (2.397, -13.959),
            (2.396, -9.345), (3.839, -8.511), (3.838, -4.205)]
    m.prism(common, 0, 15.7, plaster, cap="a39886")
    m.prism(tail, 0, 8.7, rear, cap="958574")

    def panel(x, z, w, h, paint, out=.05, depth=.09, y=front, sign=1):
        assert min(w, h, depth) > 0
        box(x, y+sign*(out-depth/2), z, w, depth, h, paint)

    def sash(x, y, z, w, h, sign=1, cols=3, rows=2):
        assert w > .32 and h > .35
        def face(dx, dz, width, height, tint, out):
            panel(x+dx, z+dz, width, height, tint, out, .065, y, sign)
        face(0, 0, w, h, "61584f", .045)
        occupied = (x, z) in {(-2.37, 8.19), (0, 11.79)}
        pane = window("668695") if occupied else room_window("668695", x, y, z)
        face(0, .095, w-.18, h-.19, pane, .085)
        if m.detail:
            for s in (-1, 1):
                face(s*(w/2-.065), .03, .085, h-.06, ivory, .105)
            for i in range(1, cols):
                face((i/cols-.5)*(w-.18), .08, .04, h-.16, ivory, .134)
            for i in range(1, rows):
                face(0, .07+i*(h-.19)/rows, w-.15,
                     .09 if i*2 == rows else .04, ivory, .151)

    # Limestone lower front and the double-height former office opening.
    panel(0, 0, 7.65, 7.52, stone, .075, .1)
    for s in (-1, 1):
        panel(s*2.56, 0, 2.47, .36, shadow, .12)
        sash(s*2.47, front+.075, 4.68, 1.36, 1.57)
    panel(0, .13, 3.04, 6.19, "645d57", .155, .105)
    sash(0, front+.15, .32, 2.72, 5.79, cols=6, rows=8)
    for s in (-1, 1):
        panel(1.46*s, .16, .16, 5.92, shadow, .246, .13)
        if m.detail:
            m.beam((1.46*s, front+.18, 6.06), (1.24*s, front+.18, 6.31),
                   .104, shadow, 8)
    panel(0, 6.23, 2.54, .15, shadow, .25, .13)
    panel(0, .3, .1, 5.85, ivory, .313, .095)
    panel(0, 3.13, 2.77, .15, ivory, .337, .115)
    # Numbered west door, companion opening and lanterns.
    for x in (-2.51, 2.51):
        panel(x, 0, 1.65, 3.98, "544640", .145, .1)
        panel(x, .12, 1.36, 3.59, "ba9977", .185)
        panel(x, .18, 1.14, 3.33, "885433", .233)
        panel(x, 0, 1.42, .15, ivory, .45, .34)
        m.ellipsoid(x, front+.235, 2.61, .259, .068, .417, bronze, 12, 5)
        m.ellipsoid(x, front+.274, 2.61, .197, .06, .34, glass("435658"), 12, 5)
        if m.detail:
            panel(x, .42, .87, 1.37, "a77148", .255)
            panel(x+.43, 1, .058, .51, bronze, .315)
            for side in (-1, 1):
                panel(x+.63*side, .17, .07, 3.5, ivory, .242)
            lamp = x*.69
            panel(lamp, 3.18, .16, 1.06, iron, .205, .16)
            panel(lamp, 3.26, .085, .89, ivory, .23)
    # Low iron enclosure between the two entry paths.
    box(0, 13.1, 0, 3.15, .58, .25, shadow)
    for i in range(7):
        m.ellipsoid((i-3)*.42, 13.1, .42, .29, .29, .31+.05*(i%3),
                    "52653c", 7 if m.detail else 5, 4 if m.detail else 3)
    steps = 18 if m.detail else 6
    for i in range(steps+1):
        width = .072 if i%3 == 0 else .04
        box((i/steps-.5)*3.24, 13.43, 0, width, width, 1.11, iron)
    for z in (.16, .94):
        box(0, 13.43, z, 3.32, .086, .055, iron)

    for z, h, out, tint in [(7.15,.14,.14,shadow), (7.49,.18,.245,ivory),
                             (14.63,.14,.16,shadow), (14.77,.67,.105,stone),
                             (15.41,.16,.32,ivory), (15.57,.13,.45,shadow),
                             (15.7,.105,.49,ivory)]:
        panel(0, z, 7.66, h, tint, out, out+.05)
    for i in range(6):
        x = (i-2.5)*1.42
        panel(x, 14.52, .24, .93, ivory, .26, .28)
        if m.detail:
            panel(x, 15.19, .35, .21, stone, .39, .21)
            panel(x, 14.57, .31, .14, shadow, .305, .21)
            m.ellipsoid(x, front+.26, 14.84, .104, .067, .155, stone)
    for z, h in [(8.19, 2.27), (11.79, 2.09)]:
        for x in (-2.37, 0, 2.37):
            sash(x, front, z, 1.26, h, rows=4)
            panel(x, z-.11, 1.48, .14, stone, .21, .24)
            panel(x, z+h, 1.44, .23, stone, .15, .18)
            if m.detail:
                panel(x, z+h+.22, 1.61, .09, ivory, .23, .25)
                panel(x, z+h-.07, 1.37, .07, shadow, .11, .14)

    for y, levels, spacing in [(-4.205, (9.03, 12.45), 2.14),
                               (-13.96, (.59, 4.91), 1.44)]:
        for z in levels:
            for x in (-spacing, 0, spacing):
                sash(x, y, z, 1.18, 2.34, -1, 2)
                if m.detail:
                    panel(x, z-.1, 1.29, .11, ivory, .16, .19, y, -1)
    for a, b in zip(tail[2:8], tail[3:9]):
        m.beam((*a, 8.73), (*b, 8.73), .085, ivory, 6)

    # Set-back glazed winter garden between the two roof terraces.
    box(.26, 4, 15.7, 7.02, 5.7, 2.94, stone)
    for sign in (-1, 1):
        y = 4+sign*2.85
        for x in (-.67, 1.64):
            sash(x, y, 15.76, 2.29, 2.83, sign, 2, 1)
    box(.26, 4, 18.64, 7.04, 5.74, .14, iron)
    box(.57, 4, 18.78, 5.91, 5.47, .065, glass("568087"))
    for i in range(1, 5):
        box(.57+(i-2.5)*1.18, 4, 18.83, .075, 5.56, .065, iron)
        if m.detail:
            box(.57, 4+(i-2.5)*1.09, 18.81, 6, .078, .07, iron)
    for y, depth in [(-1.53, 5.35), (9.58, 5.44)]:
        box(.24, y, 15.7, 6.62, depth-.25, .052, "778650")
        box(.3, y, 15.752, 4.54, depth-.55, .048, "c5b6a5")
        for x in (-3.13, 3.69):
            box(x, y, 15.7, .21, depth, .95, stone)
            if m.detail:
                box(x, y, 16.65, .245, depth, .06, ivory)
        for i in range(4):
            x = -2.37+i*1.72
            cy = y+(1.92 if y > 4 else -1.92)
            m.column(x, cy, 15.75, .225, .37, iron, 8, upper=.315)
            m.ellipsoid(x, cy, 16.29, .33, .33, .35+.13*(i%2),
                        ("617947","84954b")[i%2], 8 if m.detail else 5, 4 if m.detail else 3)
    for y in (-4.1, 12.2):
        box(.28, y, 15.7, 6.61, .2, .95, stone)
        if m.detail:
            box(.28, y, 16.65, 6.61, .24, .06, ivory)
