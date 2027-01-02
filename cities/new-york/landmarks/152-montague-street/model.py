"""The peach front between the framing shop and the thrift shop."""
from art import glass, metal, window, brick

PLACE = dict(name="152 Montague Street", at=[-73.99322633, 40.69430879],
             angle=-19.97, group="building", replace=[[0, 0, 2, 2]],
             view=[0, 5.7, 8.2, 20.25, 49, -174], detail=53)

# In street axes, north-facing. Keep the slight skew along the lot.
PLAN = [(-3.920, -8.555), (3.928, -8.554), (3.920, 8.555), (-3.928, 8.554)]


def build(m):
    peach, stone, edge = "df987b", "d78a65", "f3b590"
    brown, shade, iron = "804636", "61372e", metal("302e32")
    m.prism(PLAN, 0, 16.07, brick("956353"), "cdc9be")
    box = m.box

    def front(x, z, w, h, out, paint, start=-.02):
        assert w > 0 and h > 0 and out > start
        box(x, 8.555 + (start+out)/2, z, w, out-start, h, paint)

    front(0, 3.58, 7.83, 11.13, .045, peach)
    # Residential sash. The parlor hoods have a shallow triangular crown.
    for row, (z, h) in enumerate(((4.18, 2.7), (8.2, 2.23), (11.78, 1.84))):
        for bay, x in enumerate((-2.45, 0, 2.45)):
            pane = (window if (row, bay) in {(0, 2), (2, 1)} else glass)
            front(x, z-.04, 1.25, h+.1, .09, shade, .035)
            front(x, z, 1.06, h, .115, pane("517388"), .08)
            front(x, z+h*.49, 1.09, .069, .15, iron, .11)
            front(x, z-.15, 1.58, .11, .27, stone)
            front(x, z+h+.06, 1.51, .23, .21, stone)
            front(x, z+h+.29, 1.7, .103, .31, edge)
            if row == 0:
                a, b, c = (x+.85, 8.85, 7.273), (x-.85, 8.85, 7.273), (x, 8.85, 7.51)
                m.tri(a, b, c, stone)
                # Return the raking edges to the masonry.
                back = (x, 8.58, 7.51)
                m.quad(c, b, (x-.85, 8.58, 7.273), back, stone)
                m.quad(a, c, back, (x+.85, 8.58, 7.273), stone)
                for end in (a, b):
                    m.beam(end, c, .056, edge, 6)
                    if m.detail:
                        m.beam((end[0], 8.83, 7.22), (x, 8.87, 7.4), .026, brown, 5)
            if m.detail:
                front(x, z-.074, 1.65, .058, .32, edge, .051)
                front(x, z+h+.225, 1.62, .061, .258, "b86b50", .1)
                for sign in (-1, 1):
                    front(x+sign*.59, z, .084, h, .139, brown, .06)
                    front(x+sign*.685, z-.32, .145, .17, .19, stone)
                    front(x+sign*.685, z+h-.17, .14, .39, .203, stone)
                    front(x+sign*.685, z+h+.012, .18, .12, .26, edge, .16)
                if (row, bay) in {(0, 0), (1, 1), (1, 2)}:
                    front(x, z, .55, .32, .46, metal("aca89c"), .1)
                    for k in range(4):
                        front(x, z+.057+k*.06, .42, .028, .48, iron, .45)

    # Five deep consoles, four recessed panels and a tiered fascia.
    front(0, 14.31, 7.79, 1.23, .14, brown)
    front(0, 14.28, 7.81, .106, .23, shade)
    front(0, 15.54, 7.82, .17, .62, shade)
    front(0, 15.71, 7.83, .31, .68, brown)
    front(0, 16.02, 7.84, .16, .76, metal("573432"))
    for i in range(5):
        x = (i-2)*1.72
        front(x, 14.39, .235, 1.15, .405, shade, .12)
        front(x, 15.14, .306, .4, .558, brown, .13)
        if m.detail:
            front(x, 14.48, .146, .76, .452, brown, .39)
            front(x, 15.42, .36, .117, .599, "a46148", .365)
            if i < 4:
                front(x+.86, 14.57, 1.26, .69, .18, shade, .109)
                front(x+.86, 14.64, 1.13, .55, .212, brown, .164)

    # Black shopfront. From the street the residential entrance is on the left.
    front(0, 0, 7.81, 3.58, .085, iron)
    front(0, 2.83, 7.76, .75, .24, metal("252428"))
    front(0, 3.52, 7.8, .128, .38, brown, .09)
    for x, w, base, panel in ((3, 1.21, .14, glass("384653")),
                             (1.17, 1.68, .35, glass("597580")),
                             (-.72, 1.94, .35, window("66828c")),
                             (-2.72, 1.59, .11, glass("405560"))):
        front(x, base, w, 2.74-base, .117, panel, .075)
        front(x, 2.28, w, .07, .159, iron, .106)
        if m.detail:
            for side in (-1, 1):
                front(x+side*(w/2+.03), .06, .058, 2.72, .162, metal("514748"), .08)
            front(x, base-.068, w, .068, .185, iron, .07)
            if base < .2:
                front(x+.47, .85, .054, .58, .211, metal("c79758"), .108)
    front(2.98, 2.75, 1.75, .105, .76, iron, .07)

    # A simpler masonry garden elevation.
    for i, z in enumerate((.81, 4.34, 8.26, 11.83)):
        for j, x in enumerate((-2.45, 0, 2.45)):
            room = window if (i, j) in {(1, 1), (2, 0)} else glass
            box(x, -8.584, z, 1.13, .1, 1.94, room("476370"))
            box(x, -8.62, z-.142, 1.38, .22, .142, "bf9882")
            if m.detail:
                box(x, -8.64, z+.93, 1.16, .062, .071, iron)
                box(x, -8.586, z+1.94, 1.37, .13, .14, "c1886c")

    for x in (-3.79, 3.79):
        box(x, 0, 16.07, .19, 16.99, .28, "ab8a7c")
    box(0, -8.4, 16.07, 7.39, .192, .24, "b6a393")
    # Pale elongated roof light and a dark transverse cluster behind it.
    box(.23, 5.76, 16.07, 1.29, 4.42, .23, "a6a19a")
    box(.23, 5.76, 16.30, 1.18, 4.28, .14, "edeada")
    box(-.68, -.83, 16.07, 3.06, 2.24, 1.3, "97877e")
    box(-.68, -.83, 17.37, 3.21, 2.36, .14, metal("575458"))
    for x, y in ((1.68, -1.95), (2.77, -1.95), (-2.94, -1.26)):
        box(x, y, 16.07, .88, 1.31, .67, metal("888685"))
        if m.detail:
            m.column(x, y, 16.74, .34, .065, iron, 10)
            for k in range(4):
                box(x, y-.653, 16.2+k*.11, .67, .055, .05, iron)
    if m.detail:
        for y in (4.59, 5.76, 6.93):
            box(.23, y, 16.44, 1.19, .056, .041, metal("aaa7a0"))
        for x in (-2.71, 2.14):
            m.column(x, -6.1, 16.07, .103, .52, iron, 8)
