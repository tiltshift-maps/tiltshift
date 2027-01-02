from art import brick, glass, metal, room_window

PLACE = dict(name="20 Charles Street", at=[-74.00121246, 40.73503699],
             angle=-169.023, group="building", replace=[[0, 0, 2, 3]],
             clear=[[.85, -10.75, .4, .4]], frame=320,
             view=[0, -7.7, 7.3, 21.13, 29, 138])

# Local right follows the frontage toward No. 22.
W, F, BACK, STEP = 6.275, -7.913, 7.913, 4.613
stone, edge = "997366", "c59d85"
iron, sash = metal("282b2c"), "4b504b"
red, membrane = brick("b75e46"), "87847b"


def build(m):
    box = m.box
    box(0, 0, 0, W, BACK-F, 2.38, stone, top=False)
    box(0, 0, 2.38, W, BACK-F, 5.02, red, top=membrane, bottom=False)
    box(0, (F+STEP)/2, 7.4, W, STEP-F, 5.61, red, top=membrane, bottom=False)
    front = m.wall((0, F), (1, F))
    garden = m.wall((0, BACK), (-1, BACK))
    upper = m.wall((0, STEP), (-1, STEP))

    def lights(wall, x, z, w, h, rows, street=False):
        paint = room_window("445963", *wall.pt(x, z))
        wall.box(x, z, w, .092, h, sash, .042)
        wall.panel(x, z+.075, w-.14, h-.15, paint, .102)
        wall.box(x, z-.115, w+.17, .24, .115, edge, .109)
        if street:
            wall.box(x, z+h, w+.14, .146, .21, edge, .065)
        wall.panel(x, z+h/2-.04, w-.1, .08, sash, .13)
        if m.detail:
            for u in (-1, 1):
                wall.panel(x+u*w/6, z+.07, .033, h-.14, "838275", .149)
                wall.box(x+u*(w/2-.03), z, .055, .053, h, "757264", .107)
            for j in range(1, rows):
                if j*2 != rows:
                    wall.panel(x, z+h*j/rows-.018, w-.12, .036, sash, .127)

    for i, x in enumerate((-2.04, -.13, 1.86)):
        if i < 2:
            lights(front, x, .42, 1.06, 1.49, 4)
            lights(front, x, 2.72, 1.1, 2.81, 8, True)
            if m.detail:
                for j in range(-3, 4):
                    front.box(x+j*.14, .31, .029, .04, 1.64, iron, .17)
                for z in (.57, 1.71):
                    front.box(x, z, 1.12, .19, .05, iron, .095)
        lights(front, x, 6.6, 1.08, 2.17, 6, True)
        lights(front, x, 10.2, 1.05, 1.82, 4, True)
        for wall, z, h in ((garden, .44, 1.78), (garden, 2.77, 2.68),
                           (upper, 7.58, 1.91), (upper, 10.37, 1.74)):
            lights(wall, -x, z, 1.48, h, 4)

    # Lapped crown, recessed dark fascia and small dentils.
    front.box(0, 2.28, W, .14, .12, edge, .073)
    for z, d, h, c in ((12.38, .16, .12, sash), (12.5, .23, .31, "424239"),
                       (12.81, .39, .11, sash), (12.92, .48, .13, "716a57")):
        front.box(0, z, W-.02, d, h, c, d/2)
    if m.detail:
        for j in range(-13, 14):
            front.box(j*.225, 12.62, .107, .13, .19, "847663", .276)

    # Deep portal surround with paneled leaf, transom and molded capitals.
    door = 1.86
    front.box(door, 2.07, 1.85, .11, 3.64, "393533", .048)
    front.panel(door, 2.08, 1.22, 2.99, "202d43", .125)
    front.panel(door, 5.23, 1.26, .33, glass("394039"), .13)
    for s in (-1, 1):
        front.box(door+s*.928, 2.07, .306, .38, 3.69, stone, .19)
        front.box(door+s*.686, 2.07, .144, .18, 3.01, sash, .16)
        if m.detail:
            for z, h in ((2.21, .52), (2.88, 1.54), (4.57, .39)):
                front.box(door+s*.29, z, .455, .05, h, "31405a", .147)
                front.panel(door+s*.29, z+.05, .365, h-.1, "26324a", .19)
            for z in (2.07, 4.91):
                front.box(door+s*.686, z, .22, .25, .17, "746c5b", .19)
    front.box(door, 5.76, 2.162, .38, .33, stone, .19)
    front.box(door, 5.08, 1.53, .22, .15, "736959", .18)
    if m.detail:
        front.box(door-.48, 3.1, .076, .115, .24, metal("c19551"), .217)
        for j in range(-6, 7):
            front.box(door+j*.105, 5.045, .045, .11, .05, edge, .253)

    # A flight rises between paired iron balustrades to a level landing.
    box(door, F-.654, 0, 2.15, 1.308, 2.08, stone, top=edge)
    for i in range(10):
        y, z = F-1.308-(i+.5)*.282, (10-i)*.189
        box(door, y, 0, 2.15, .282, z, stone, top=edge)
        if m.detail:
            box(door, y-.145, z-.065, 2.19, .085, .06, edge)
    for x in (door-.958, door+.958):
        a, b = F-1.308, F-4.128
        box(x, F-.654, 2.96, .075, 1.308, .075, iron)
        m.beam((x, a, 3), (x, b, 1.11), .052, iron, 6)
        for i in range(11):
            if m.detail or i % 2 == 0:
                y, z = a-i*.282, 2.08-i*.189
                box(x, y, z-.06, .049, .049, 1.02, iron)
                if m.detail:
                    box(x, y, z+.38, .08, .08, .17, iron)
                    box(x, y+.064, z+.1, .045, .159, .05, iron)
        for j in range(1, 6):
            box(x, a+j*.21, 2.08, .045, .045, .91, iron)
    for z in (.18, 1.02):
        box(-1.19, F-4, z, 3.86, .061, .057, iron)
    for j in range(25 if m.detail else 9):
        box(-3.1+j*(.16 if m.detail else .48), F-4, 0, .047, .048, 1.17, iron)

    # Recessed terrace, small roof services and paired party parapets.
    for x in (-3.036, 3.036):
        box(x, (STEP+F)/2, 13.01, .2, STEP-F, .59, stone, top="c3bdb1")
        box(x, (STEP+BACK)/2, 7.4, .2, BACK-STEP, .32, red, top=edge)
    box(0, F+.106, 13.01, 5.872, .212, .46, stone, top=edge)
    box(0, STEP-.11, 13.01, 5.872, .22, .38, red, top=edge)
    box(-.45, -.97, 13.01, 4.51, 8.79, .105, "524c48")
    if m.detail:
        for i in range(27):
            box(-.45, -5.22+i*.325, 13.115, 4.49, .024, .02, "756962", bottom=False, top=False)
    box(2.31, -1.12, 13.01, 1.04, 3.6, .46, "afa89d", top="d4cfc3")
    box(.25, -5.98, 13.01, 1.45, 1.08, .28, iron, top=glass("75888a"))
    for x in (-1.85, -.65):
        box(x, 6.79, 7.4, .96, .87, .77, "aaa99f", top="d3cfc2")
        if m.detail:
            m.column(x, 6.79, 8.17, .315, .044, iron, 12)
    for y, z, length in ((7.8, 7.4, 5.72), (3.27, 13.115, 4.36)):
        cx = 0 if y > 5 else -.45
        box(cx, y, z+.86, length, .062, .06, iron)
        for i in range(13):
            box(cx+length*(i/12-.5), y, z, .043, .043, .89, iron)
    for x in (-2.63, 1.73):
        box(x, -.94, 13.975, .062, 8.42, .06, iron)
        for i in range(12):
            box(x, -5.15+i*.7, 13.115, .044, .044, .89, iron)
    box(-.45, -5.15, 13.975, 4.36, .06, .06, iron)
    for i in range(1, 8):
        box(-2.63+i*.545, -5.15, 13.115, .043, .043, .89, iron)
