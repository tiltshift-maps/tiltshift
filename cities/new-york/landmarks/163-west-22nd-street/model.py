"""West 22nd loft house. Local negative Y faces the street."""
from art import brick, metal, glass, room_window

F, STEP, BACK = -12.87, 5.85, 12.87
W = 7.089
PLACE = dict(name="163 West 22nd Street", at=[-73.99549875, 40.74339807],
             angle=-28.984, group="building", view=[0, -10.7, 7.2, 21.34, 40, 36], frame=320,
             replace=[[0, 0, 2, 2]])


def build(m):
    b = m.box
    clay = brick("b67560")
    common = brick("926553")
    inset = brick("a5614e")
    iron = metal("293039")
    edge = metal("545960")
    zinc = metal("a19f95")
    # Both tiers run to the surveyed party walls.
    for start, end, h, color in [(F, STEP, 13.1, "a29c94"), (STEP, BACK, 3.4, "635751")]:
        ring = [(-W/2, start), (W/2, start), (W/2, end), (-W/2, end)]
        m.prism(ring, 0, h, common, cap=color)
    # A warm pressed-brick street skin and the three piers above the coping.
    b(0, F, 0, 7.08, .14, 13.43, clay)
    for x in (-3.2, 0, 3.2):
        b(x, F, 13.43, .68, .35, .53, clay)
        b(x, F, 13.96, .69, .39, .09, zinc)
    for x in (-1.6, 1.6):
        for z in (13.53, 13.75, 13.95):
            b(x, F, z, 2.54, .065, .055, iron)
        b(x, F, 13.43, .055, .065, .55, iron)

    def face(x, z, w, h, paint, depth=.14, out=.12):
        assert min(w, h, depth) > 0
        b(x, F-out, z, w, depth, h, paint)

    # The lowest loft has two lights vertically. The upper two have three.
    for level, z in enumerate((4.03, 7.06, 10.18)):
        h = 2.06 if level == 0 else 2.12
        face(0, z-.08, 6.02, h+.16, iron)
        face(0, z-.14, 6.14, .09, edge, .29, .16)
        face(0, z+h+.09, 6.06, .16, clay, .13, .09)
        for i in range(5):
            x = (i-2)*1.18
            pane = room_window(("597585", "79909a", "586c7c")[(i+level)%3], x, F, z)
            face(x, z, 1.055, h, pane, .065, .205)
            if m.detail:
                for s in (-1, 1):
                    face(x+s*.536, z-.01, .04, h+.02, iron, .085, .233)
        for line in ([.5] if not level else [1/3, 2/3]):
            face(0, z+h*line-.035, 5.92, .07, iron, .105, .263)
        if m.detail:
            for i in range(31):
                face((i-15)*.193, z+h+.11, .029, .12, inset, .05, .16)

    for z in (6.57, 9.68, 12.87):
        face(0, z-.21, 2.94, .42, inset, .09, .1)
        face(0, z-.17, 2.84, .34, clay, .08, .135)
        if m.detail:
            face(0, z-.04, .47, .08, inset, .08, .176)
            face(0, z-.11, .18, .22, inset, .08, .19)

    # Through-wall sleeves alternate from the east to the west jamb.
    for x, z in ((2.54, 3.38), (-2.38, 6.33), (-2.38, 9.47)):
        face(x, z, .79, .46, zinc, .49, .285)
        face(x, z+.05, .67, .35, edge, .07, .53)
        if m.detail:
            for i in range(4):
                face(x, z+.1+i*.073, .63, .027, zinc, .055, .57)

    # Shop window, twin entry leaves and independent apartment vestibule.
    face(0, .02, 6.56, 3.14, iron)
    face(-1.72, .14, 2.93, .49, "837a6d", .19, .158)
    face(-1.72, .7, 2.93, 1.87, glass("65818a"), .065, .205)
    for x in (.3, 1.22):
        face(x, .2, .84, 2.37, glass("445766"), .065, .205)
        if m.detail:
            face(x, .85, .84, .105, iron, .09, .24)
            face(x, 1.16, .045, .34, zinc, .1, .28)
    face(2.51, .11, 1.23, 2.47, metal("21202a"), .105, .21)
    for x, w in ((-1.72, 2.93), (.76, 1.77), (2.51, 1.23)):
        face(x, 2.66, w, .41, glass("3b4b55"), .065, .205)
    if m.detail:
        for x in (2.23, 2.79):
            for z in (.26, 1.43):
                face(x, z, .47, 1, edge, .07, .26)
                face(x, z+.05, .38, .89, iron, .07, .3)
        face(3.35, 1.25, .15, .4, zinc)
        face(2.52, 3.08, .45, .085, "e3cd97", .38, .3)
    face(-.78, 3.22, 5.43, .15, metal("263c50"), .98, .52)
    face(-.78, 3.36, 5.46, .055, edge, 1.02, .52)

    # Rear light to each loft above the one-storey extension.
    for z in (4.25, 7.29, 10.42):
        for x in (-2.23, 0, 2.23):
            b(x, STEP, z, 1.55, .19, 1.98, iron)
            b(x, STEP+.1, z+.08, 1.38, .08, 1.8, room_window("506573", x, STEP, z))
            if m.detail:
                b(x, STEP+.14, z+.94, 1.46, .08, .08, edge)
                b(x, STEP+.09, z-.09, 1.69, .34, .1, zinc)
    for s in (-1, 1):
        b(s*3.44, -3.51, 13.1, .2, 18.72, .29, common)
        b(s*3.44, -3.51, 13.39, .207, 18.72, .06, zinc)
        b(s*3.44, 9.36, 3.4, .2, 7.02, .29, common)
    b(0, 5.74, 13.1, 6.68, .22, .27, common)
    b(0, 12.75, 3.4, 6.68, .24, .31, common)
    for x, y in ((2.74, 2.95), (2.74, 4.51), (-2.84, -8.4)):
        b(x, y, 13.1, .82, .85, .29, edge)
        b(x, y, 13.39, .69, .72, .22, zinc)
        if m.detail:
            b(x, y, 13.61, .49, .51, .04, iron)
    if m.detail:
        for i in range(16):
            b(0, -12+i*1.12, 13.1, 6.66, .04, .035, "827970")
        for i in range(9):
            b(0, 6.46+i*.72, 3.4, 6.63, .065, .04, "796860")
