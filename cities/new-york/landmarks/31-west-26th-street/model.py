"""Former Hilgert apartments. Local y runs from West 26th toward the yard."""
from art import brick, glass, metal, room_window

PLACE = dict(name="31 West 26th Street", at=[-73.99006791, 40.74446749],
             angle=-28.98755, group="building", replace=[[0, 0, 2, 2]],
             frame=350, view=[0, -12.85, 9, 20.5, 35, 28])

F, STEP, BACK = -12.858, 6.70, 12.858
W = 7.634
red = brick("a14d45")
cream, buff = "f2e2c8", "d4c2aa"
iron = metal("302d32")
rim = metal("635354")


def build(m):
    box = m.box
    # The rear addition shares a continuous lower wall with the tall block.
    box(0, 0, 0, W, BACK-F, 6.9, brick("987066"), top="928983")
    box(0, (STEP+F)/2, 6.9, W, STEP-F, 15.16, brick("a77666"), top="c2bfaf")

    def front(x, z, w, h, depth, paint):
        assert min(w, h, depth) > 0
        box(x, F-depth/2, z, w, depth, h, paint)

    # Dark iron shopfront. Separate lobby and central restaurant entrance.
    front(0, 0, 7.6, 7.67, .075, iron)
    for x, w, door in [(-2.49, 1.68, True), (-.65, 1.63, False),
                       (1.01, 1.32, True), (2.66, 1.58, False)]:
        z = .1 if door else .5
        front(x, z, w, 3.26-z, .11, room_window("40515a", x, F, z))
        if m.detail:
            front(x, 2.54, w, .09, .155, iron)
            if door:
                front(x, .1, .075, 2.44, .16, iron)
                front(x-.15, .92, .045, .46, .21, buff)
            else:
                front(x, .36, w+.09, .14, .18, rim)
    for x, w, panes in [(-2.42, 1.97, 3), (0, 2.54, 5), (2.42, 1.97, 3)]:
        pane = room_window("546674", x, F, 4.66)
        front(x, 4.66, w, 1.69, .12, pane)
        front(x, 6.5, w, .51, .12, pane)
        if m.detail:
            for i in range(1, panes):
                front(x-w/2+w*i/panes, 6.5, .066, .51, .16, iron)
    for z, d in [(3.43, .22), (4.41, .29), (7.1, .18), (7.55, .34)]:
        front(0, z, 7.63, .12, d, iron)
    front(0, 3.55, 7.19, .86, .14, metal("433b39"))
    if m.detail:
        for i in range(9):
            front(0, 3.62+i*.09, 7.1, .032, .175, iron)
        for x in (-3.6, 3.6):
            front(x, .03, .24, 3.4, .19, iron)
            front(x, 4.53, .24, 2.57, .19, iron)
        front(-3.56, 3.74, .1, .89, .85, rim)

    # Two shallow recessed brick fields framed by alternating corner stones.
    front(0, 7.67, W, 10.71, .06, red)
    front(0, 7.67, .87, 10.71, .18, red)
    for s in (-1, 1):
        front(s*3.025, 7.67, 1.58, 10.71, .18, red)
        front(s*3.43, 8.14, .75, 10.24, .21, cream)
        for k in range(13):
            front(s*2.93, 8.14+k*.79, .25, .39, .21, cream)
    front(0, 18.38, W, 3.84, .19, cream)
    front(0, 18.36, W, .15, .33, buff)
    for x in (-2.91, 0, 2.91):
        front(x, 18.8, .57 if x == 0 else .87, .82, .22, red)

    for x in (-1.33, 1.33):
        for i, z in enumerate((8.41, 11.91, 15.41, 18.83)):
            attic = i == 3
            h = 1.88 if attic else 2.02
            d = .24 if attic else .095
            front(x, z, 1.48, h, d, iron)
            front(x, z+.085, 1.31, h-.17, d+.03,
                  room_window("526579", x, F, z))
            front(x, z+h*.48, 1.31, .075, d+.085, iron)
            if m.detail:
                for j in (-1, 0, 1):
                    front(x+j*.33, z+.085, .029, h-.17, d+.055, iron)
                for j in (1, 2, 3, 5, 6, 7):
                    front(x, z+h*j/8, 1.31, .03, d+.065, iron)
            front(x, z-.15, 1.85 if i else 1.58, .15, .42, cream)
            if i:
                for s in (-1, 1):
                    front(x+s*.61, z-.39, .21, .24, .34, buff)
            if attic:
                for s in (-1, 1):
                    front(x+s*.82, z, .16, h, .29, buff)
                front(x, z+h, 1.83, .17, .3, buff)
            else:
                def lintel(a, b):
                    return [(x-a,F-.31), (x+a,F-.31), (x+a,F-b), (x-a,F-b)]
                m.prism(lintel(.74,.055), z+h, z+h+.34, cream,
                        roof=lintel(.94,.055), bottom=True)
            front(x, z+h, .29, .55, .37, cream)
        if m.detail:
            front(x, 17.99, 1.79, .105, .17, brick("803f37"))

    # Paired outer modillions and one central support under the dark red cap.
    for x in (-3.47, -2.62, 0, 2.62, 3.47):
        front(x, 20.28, .32, 1.45, .34, buff)
        front(x, 21.21, .38, .52, .61, cream)
        if m.detail:
            front(x, 20.33, .4, .12, .41, cream)
            front(x, 21.44, .42, .22, .73, buff)
    front(0, 21.73, W, .22, .82, rim)
    front(0, 21.95, W, .27, .89, metal("894942"))
    front(0, 22.22, W, .105, .94, rim)

    # Yard elevation is inferred. Keep both party walls blind.
    for y, levels in [(BACK, (1, 4.32)), (STEP, (8.41, 11.91, 15.41, 18.83))]:
        for z in levels:
            for x in (-2.19, 0, 2.19):
                box(x, y+.03, z, 1.19, .06, 1.96, iron)
                box(x, y+.058, z+.08, 1.03, .06, 1.8,
                    room_window("53646a", x, y, z))
                if m.detail:
                    box(x, y+.07, z+.95, 1.1, .1, .07, iron)
                    box(x, y+.07, z-.11, 1.34, .14, .11, buff)

    for y, end, z, h in [(F, STEP, 22.06, .94), (STEP, BACK, 6.9, .29)]:
        for x in (-3.707, 3.707):
            box(x, (y+end)/2, z, .22, end-y, h, red, top=buff)
        box(0, end-.11, z, W-.44, .22, h, red, top=buff)
    box(0, F+.11, 22.06, W-.44, .22, .5, rim)
    box(-2.02, -.54, 22.06, 1.8, 2.7, .45, rim)
    box(-2.02, -.54, 22.51, 1.61, 2.5, .12, glass("829697"))
    if m.detail:
        for j in range(-2, 3):
            box(-2.02, -.54+j*.48, 22.61, 1.62, .045, .06, buff)
    for x, y in [(-2.6, -3.37), (2.88, 4.97)]:
        box(x, y, 22.06, .87, 1.14, .54, metal("928f82"))
        m.column(x, y, 22.6, .32, .1, rim, 8)
    box(.12, 9.84, 6.9, 2.45, 1.97, .25, rim)
    box(.12, 9.84, 7.15, 2.2, 1.72, .1, glass("788787"))
