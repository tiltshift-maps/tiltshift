"""Third Avenue between East 18th and East 19th. Local +X runs uptown."""
from art import brick, glass, metal, room_window

PLACE = dict(name="216 Third Avenue", at=[-73.98535335, 40.73625747],
             group="building", angle=61.4125, replace=[[0, 0, 1, 1]],
             frame=320, view=[-.58, -10.35, 6.25, 21.06, 51, -54])

# Survey corners +/-2.773, +/-8.854. Follow tile 115's two party faces
# until its back wall, then return to the full width of the rear elevation.
PLAN = [(-2.766, -8.854), (2.006, -8.854), (2.038, .725),
        (2.061, 6.431), (1.996, 7.465), (2.773, 7.465),
        (2.773, 8.854), (-2.76, 8.854)]
IRON = metal("343439")
IVORY = "efe7d6"
WINE = "892e3c"


def build(m):
    m.prism(PLAN, 0, 9.61, brick("778591"), cap="989692")

    def box(x, y, z, w, d, h, tint):
        assert min(w, d, h) > .02
        m.box(x, y, z, w, d, h, tint)

    def front(x, z, w, h, tint, out=.05, depth=.08):
        box(x, -8.854-out+depth/2, z, w, depth, h, tint)

    # Double hung sashes, stepped drip caps and sleeve air conditioners.
    for row, sill in enumerate((4.02, 6.80)):
        for bay, x in enumerate((-1.96, -.38, 1.20)):
            pane = room_window(("5b6c74", "495968", "72808a")[bay-row], x, -8.85, sill)
            front(x, sill, .84, 1.55, IVORY)
            front(x, sill+.07, .70, 1.41, pane, .082, .05)
            front(x, sill+1.55, 1.07, .20, IRON, .14, .17)
            front(x, sill-.09, .96, .1, IRON, .15, .18)
            if m.detail:
                front(x, sill+.76, .74, .05, IVORY, .11, .05)
                front(x, sill+1.67, 1.23, .095, metal("49494a"), .205, .22)
                front(x, sill+1.76, 1.28, .053, IRON, .23, .26)
                if (row, bay) in ((0, 1), (0, 2), (1, 0), (1, 2)):
                    front(x, sill+.04, .4, .31, "d7cec0", .32, .31)
                    front(x, sill+.09, .32, .2, metal("726e68"), .345, .05)
                    for i in range(3):
                        front(x, sill+.11+i*.065, .29, .026, "afa99f", .37, .04)
    if m.detail:
        front(-1.20, 4.31, .045, 2.65, "874139", .105, .13)
        for z in (4.32, 6.82):
            front(-1.2, z, .12, .09, IVORY, .14, .17)
    front(-.38, 8.94, 4.73, .48, "47484b", .1, .15)
    front(-.38, 9.33, 4.75, .31, IRON, .31, .40)
    front(-.38, 9.6, 4.77, .08, metal("686669"), .36, .51)

    # Restaurant fascia, valance, glazed outer vestibule and separate
    # narrow door on the uptown side. Leave all three sign faces blank.
    front(-.38, 0, 4.69, 2.69, "393538", .06, .1)
    front(-.38, 2.68, 4.74, 1.22, IVORY, .21, .25)
    front(-.38, 2.745, 4.62, 1.09, "c1423f", .25, .065)
    front(-.38, 2.86, 1.99, .85, "de5944", .36, .15)
    front(-.38, 2.42, 4.58, .15, WINE, .52, .55)
    front(-.38, 2.565, 4.61, .075, "ddc9a9", .55, .57)
    front(.0, .79, 2.12, 1.58, glass("44585b"), .095, .06)
    front(1.45, .10, .8, 2.21, metal("866e59"), .102, .07)
    front(1.45, .27, .68, 1.96, glass("464241"), .143, .06)
    front(0, .02, 2.1, .76, "ad7955", .14, .11)
    front(0, .75, 2.16, .07, IRON, .18, .16)
    front(-1.92, 0, 1.47, 2.49, WINE, 1.18, 1.16)
    front(-1.92, .78, 1.13, 1.42, glass("535658"), 1.21, .06)
    for x in (-2.66, -1.18):
        box(x, -9.48, .8, .05, .81, 1.37, glass("574d50"))
    if m.detail:
        front(1.22, .92, .043, .4, IVORY, .195, .09)
        front(.61, .82, .15, 1.58, IRON, .136, .06)
        front(-.28, .85, 1.54, .49, glass("8a9993"), .117, .04)
        for j in range(6):
            for i in range(7):
                w = .20 if i == 6 else .283
                front(-.88+i*.303, .055+j*.115, w, .089,
                      ("ceaa7c", "885138", "d2915a", "9a6752", "b88660")[(i*3+j*j+j)%5],
                      .167, .045)

    for z in (1.03, 4.13, 6.88):
        for x in (-1.74, 0, 1.74):
            box(x, 8.87, z, .92, .08, 1.44, "d6c7b3")
            box(x, 8.92, z+.07, .78, .056, 1.3,
                room_window("56636b", x, 8.85, z))
            if m.detail:
                box(x, 8.96, z+.69, .82, .045, .05, IVORY)
                box(x, 8.918, z-.08, 1, .19, .09, IRON)

    # Low perimeter flashing, membrane seams and a vented plant box.
    for x in (-2.66, 1.89):
        box(x, -.05, 9.59, .14, 17.46, .21, "b8b5aa")
    box(-.33, 8.77, 9.585, 4.45, .13, .19, "bab7b2")
    box(2.36, 8.17, 9.58, .73, 1.24, .16, "aaa6a1")
    box(-1.64, -4.8, 9.57, 1.39, 1.18, .19, IRON)
    box(-1.64, -4.8, 9.73, 1.2, 1.03, .74, metal("adb9ba"))
    box(-2.15, -6.21, 9.56, .61, .69, .54, "d1c7b9")
    m.column(-2.15, -6.21, 10.06, .21, .24, IRON, 8)
    box(.68, 3.92, 9.58, 1.34, 1.95, .26, "756e66")
    box(.68, 3.92, 9.8, 1.12, 1.72, .14, glass("848d90"))
    for y in (1.7, 6.5):
        m.column(-1.61, y, 9.56, .15, .59, metal("68645f"), 8)
    if m.detail:
        for x in (-.84, -.27, 1.58):
            box(x, 0, 9.58, .045, 17.27, .056, "857f79")
        for j in range(5):
            box(-1.64, -5.32, 9.84+j*.11, .99, .06, .06, IRON)
        for y in (3.5, 4.34):
            box(.68, y, 9.91, 1.17, .05, .07, metal("b9b5ae"))
