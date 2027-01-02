from art import brick, glass, metal, room_window

PLACE = dict(name="514 West 25th Street", at=[-74.00412296, 40.74911875],
             group="building", angle=-29.01488, replace=[[0, 0, 3, 5]],
             view=[0, 12.4, 8.9, 21.67, 30, -139], frame=320)

F = 13.768
cream = metal("eee9de")
iron = metal("c9c7bc")
graphite = metal("38383a")


def build(m):
    # Keep the fifth (almost collinear) NYC vertex on the west party wall.
    plan = [(-3.157, -13.767), (3.154, -13.767), (3.157, F),
            (-3.153, F), (-3.155, 1.319)]
    m.prism(plan, 0, 14.8, brick("c4b5a1"), cap="99948b")
    box = m.box

    def face(x, z, width, height, paint, out, depth):
        box(x, F+out-depth/2, z, width, depth, height, paint)

    # West stair door and the much broader black-framed shop to its east.
    face(0, .02, 5.16, 3.42, graphite, .07, .08)
    face(-1.96, .06, 1.12, 3.31, iron, .11, .05)
    face(-1.96, .22, .94, 2.26, glass("38474a"), .14, .04)
    face(-1.96, 2.59, .94, .69, glass("566564"), .14, .04)
    for x, w in [(-.68, 1.12), (.59, 1.26), (1.91, 1.2)]:
        face(x, .17, w, 2.49, glass("35474d"), .12, .06)
        face(x, 2.77, w, .48, glass("69797b"), .12, .06)
    face(.65, 3.39, 3.94, .23, metal("99958e"), .26, .27)
    if m.detail:
        for x in (-1.61, -.24, .11):
            face(x, .89, .044, .61, cream, .22, .11)
        for j in range(4):
            face(.65, 3.41+j*.054, 3.88, .018, iron, .28, .03)
        face(-2.75, 1.18, .17, .31, graphite, .06, .07)

    # Four lights across, with transoms on the ends and taller centre panes.
    levels = (3.94, 7.34, 10.74, 14.14)
    for k, base in enumerate(levels[:3]):
        z = base+.16
        face(0, z-.1, 5.08, 2.92, cream, .085, .1)
        for x in (-1.85, -.62, .62, 1.85):
            pane = room_window(("698184", "506769", "60777c")[k], x, F, z)
            face(x, z, 1.14, 2.71, pane, .125, .055)
            if abs(x) > 1:
                face(x, z+1.83, 1.16, .088, cream, .16, .05)
                if m.detail:
                    face(x, z+.71, 1.16, .058, iron, .16, .05)
            if m.detail:
                face(x, z+2.65, 1.14, .06, iron, .17, .06)
        face(0, z-.14, 5.21, .09, iron, .19, .2)

    # White steel escape. Open slots for the alternating flights.
    for k, base in enumerate(levels):
        end = F+1.17
        box(0, F+.28, base-.12, 5.84, .56, .12, cream)
        box(0, end-.045, base-.12, 5.84, .09, .12, cream)
        for s in (-1, 1):
            box(s*2.32, F+.82, base-.12, 1.2, .52, .12, cream)
            box(s*2.88, F+.57, base+1, .06, 1.14, .06, cream)
            for i in range(5 if m.detail else 2):
                box(s*2.88, F+.04+i*(.85 if not m.detail else .22), base, .045, .045, 1, iron)
        box(0, end-.04, base+1, 5.84, .07, .06, cream)
        n = 38 if m.detail else 10
        for i in range(n+1):
            box(-2.88+5.76*i/n, end-.04, base, .042, .042, 1, cream)
        if m.detail:
            box(0, end-.04, base+.12, 5.8, .052, .046, iron)
            for x in (-2.68, -1.84, 1.84, 2.68):
                m.beam((x, F, base-.54), (x, end-.12, base-.1), .044, iron, 4)
        if k == 3:
            continue
        sign = 1 if k % 2 else -1
        for y in (F+.59, F+1.03):
            m.beam((-1.76*sign, y, base-.06), (1.76*sign, y, base+3.34), .07, iron, 4)
        for j in range(1, 17 if m.detail else 9):
            t = j/(17 if m.detail else 9)
            box(sign*(t-.5)*3.52, F+.81, base+3.4*t-.08,
                .23 if m.detail else .41, .49, .06, cream)

    face(0, 14.63, 6.29, .17, iron, .15, .16)
    # Rear loft windows are inferred. Leave the side walls blind.
    for z in (3.98, 7.38, 10.78):
        for x in (-1.91, 0, 1.91):
            box(x, -13.8, z, 1.48, .09, 2.43, graphite)
            box(x, -13.86, z+.1, 1.31, .05, 2.23, room_window("516873", x, -F, z))
            if m.detail:
                box(x, -13.9, z+1.33, 1.35, .05, .068, iron)
                box(x, -13.84, z-.08, 1.61, .24, .1, iron)

    # Offset-corrected CityGML upstand with a glazed strip and metal coping.
    box(-1.74, 5.16, 14.8, 2.82, 7.66, 3.08, "b1aaa0")
    box(-1.74, 5.16, 17.88, 2.83, 7.68, .12, iron)
    box(-1.74, 3.87, 18, 2.21, 4.39, .075, glass("657c81"))
    for i in range(5):
        box(-1.74, 1.7+i*1.08, 18.075, 2.24, .055, .05, iron)
    box(-.31, 2.35, 14.8, .06, 1, 2.16, metal("615f5d"))
    for s in (-1, 1):
        for y, d in ((-6.25, 15), (11.4, 4.7)) if s < 0 else ((0, 27.5),):
            box(3.04*s, y, 14.8, .21, d, .34, "d4cdc0")
    box(0, -13.64, 14.8, 5.87, .21, .34, "d4cdc0")
    for x, y in ((1.87, 10), (1.87, 7.97), (1.87, 5.94), (-1.86, -9.8), (-.16, -9.8)):
        box(x, y, 14.8, 1.35, 1.51, .16, graphite)
        box(x, y, 14.96, 1.19, 1.34, .78, iron)
        m.column(x, y, 15.74, .47, .06, graphite, 12 if m.detail else 6)
        if m.detail:
            m.column(x, y, 15.8, .13, .04, iron, 8)
            for j in range(5):
                box(x, y+.68, 15.08+.11*j, .96, .04, .05, graphite)
    box(2.21, -2, 14.8, .51, 13.9, .36, metal("bcbab0"))
    if m.detail:
        for i in range(9):
            box(2.21, -8.6+1.6*i, 14.8, .55, .09, .39, iron)
        for y in (-6, -4.4, -.2):
            m.column(-2.2, y, 14.8, .16, .81, graphite, 8)
            m.column(-2.2, y, 15.61, .23, .09, iron, 8)
