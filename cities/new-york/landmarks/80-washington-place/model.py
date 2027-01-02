"""80 Washington Place. Local right is toward Sixth Avenue."""
from art import brick, glass, metal, room_window

PLACE = dict(name="80 Washington Place", at=[-73.99999724, 40.7318743],
             angle=147.18065, group="building", replace=[[0, 0, 3, 4]],
             view=[0, -7.5, 8.1, 20.92, 36, -151], frame=320, detail=50)

F = -8.884
iron = metal("302d30")
stone = "986c57"
edge = "ba9072"
shade = "694e45"
slate = metal("414046")
wood = "996c50"


def build(m):
    box = m.box
    box(0, 0, 0, 6.907, 17.768, 1.94, shade, top=False)
    box(0, 0, 1.94, 6.907, 17.768, 14.14, brick("b65e43"),
        bottom=False, top="998d81")

    def front(x, z, w, h, paint, depth=.1, out=.04):
        box(x, F-out, z, w, depth, h, paint)

    def sash(x, z, w, h, rows, rear=False, header=True):
        sign = 1 if rear else -1
        y = -F*sign
        assert w > .22 and h > .24 and rows >= 2
        pane = room_window("395161" if rear else "304657", x, y, z)
        box(x, y+sign*.04, z, w, .12, h, iron)
        box(x, y+sign*.11, z+.09, w-.16, .06, h-.18, pane)
        box(x, y+sign*.09, z-.12, w+.04, .26, .12, stone)
        if header:
            box(x, y+sign*.07, z+h, w+.18, .19, .18, stone)
            if m.detail:
                box(x, y+sign*.105, z+h+.18, w+.34, .27, .065, edge)
                box(x, y+sign*.12, z+h+.11, w+.26, .26, .07, shade)
        if m.detail:
            for i in range(1, rows):
                box(x, y+sign*.15, z+h*i/rows-.023, w-.12, .052,
                    .075 if i == rows//2 else .042, iron)
            for i in (-1, 1):
                box(x+i*w*.145, y+sign*.142, z+.06, .032, .03, h-.12, iron)

    for x in (.02, 2.1):
        sash(x, .27, 1.12, 1.12, 2, header=False)
        sash(x, 2.15, 1.14, 3.45, 6)
        if m.detail:
            for i in range(-3, 4):
                front(x+i*.142, .23, .04, 1.19, iron, .12, .19)
            front(x, .85, 1.16, .06, iron, .09, .17)
    sash(-2.08, 4.34, 1.12, 1.26, 2)
    for x in (-2.08, .02, 2.1):
        sash(x, 7.08, 1.11, 2.19, 4)
        sash(x, 10.47, 1.06, 1.83, 4)
    # Joined clerestory with a single cap spanning beyond the opening.
    front(0, 13.35, 2.87, 1.78, iron)
    for x in (-.9, 0, .9):
        sash(x, 13.4, .84, 1.68, 4, header=False)
    front(0, 15.13, 5.54, .13, stone, .21, .085)
    front(0, 15.67, 6.86, .28, iron, .44, .185)
    front(0, 15.95, 6.89, .18, slate, .77, .36)
    if m.detail:
        for i in range(-9, 10):
            front(i*.35, 15.54, .105, .4, slate, .64, .31)
        front(0, 16.13, 6.89, .065, iron, .81, .38)
        front(1.06, 3.04, .58, .38, metal("785a3e"))

    # Low entry, deep stone jambs and a triangular pediment.
    door = -2.08
    front(door, 0, 1.72, 3.12, "221f22", .17)
    front(door, 0, 2.12, .17, "ad9785", .83, .4)
    for side in (-1, 1):
        x = door+side*.89
        front(x, .17, .29, 2.9, stone, .41, .18)
        front(x, 2.92, .39, .15, edge, .46, .21)
        if m.detail:
            front(door+side*.32, .36, .52, 2.35, "34292a", .06, .14)
            front(x+side*.26, 2.25, .14, .44, iron, .23, .105)
            front(x+side*.26, 2.31, .11, .29, "ecd7b5", .09, .24)
    front(door, 3.07, 2.13, .32, stone, .46, .2)
    front(door, 3.39, 2.29, .12, edge, .57, .26)
    peak = (door, F-.39, 3.98)
    a, b = [(door+s*1.12, F-.39, 3.51) for s in (-1, 1)]
    m.tri(a, b, peak, shade)
    for foot in (a, b):
        m.quad(foot, peak, (door, F, 3.98), (foot[0], F, 3.51), stone)
        m.beam(foot, peak, .072, edge, 6)
    if m.detail:
        front(door, 1.92, .25, .14, metal("c89755"), .08, .18)

    # Areaway ironwork, closer spacing and forged collars in the near mesh.
    for z in (.21, .91, 1.31):
        front(0, z, 6.72, .055, iron, .066, 1.65)
    for i in range(-20, 21, 1 if m.detail else 4):
        x = i*.167
        major = i in (-20, -18, -7, 0, 10, 20)
        front(x, 0 if major else .19, .08 if major else .031,
              1.51 if major else 1.24, iron, .09, 1.65)
        if m.detail:
            m.column(x, F-1.65, 1.39, .052, .15, iron, 5, .009)
            front(x, .85, .085, .13, iron, .109, 1.65)
    for s in (-1, 1):
        box(s*3.34, F-.82, 1.31, .07, 1.66, .055, iron)
        if m.detail:
            for i in range(1, 10):
                box(s*3.34, F-i*.165, 0, .038, .04, 1.32, iron)

    # Garden glazing and a recessed roof pavilion beside the paved terrace.
    for z, h in ((.36, 2.33), (3.26, 2.92), (6.85, 2.56),
                 (10.05, 2.28), (13.11, 2.19)):
        for x in (-1.97, 0, 1.97):
            sash(x, z, 1.83, h, 3, rear=True, header=False)
    for s in (-1, 1):
        box(s*3.34, 0, 16.08, .22, 17.75, .53, shade, top=slate)
        box(0, s*8.77, 16.08, 6.45, .22, .22, stone)
        box(0, s*8.65, 16.3, 6.43, .13, .88, wood)
    box(-2.03, .9, 16.08, 2.29, 6.8, 2.78, wood)
    box(-2.03, .9, 18.86, 2.36, 6.92, .24, slate)
    for y in (-1.46, .12, 1.7, 3.28):
        box(-2.03, y, 19.085, 1.84, 1.47, .072, glass("557583"))
    box(-.88, -1.35, 16.1, .12, 1.35, 2.26, glass("374b56"))
    box(2.66, .53, 16.08, 1.05, 5.34, .95, wood, top="cfbba5")
    box(2.65, .55, 17.03, .84, 1.36, .47, metal("898684"))
    for x in (-1.62, 1.62):
        box(x, -7.93, 16.08, 3.14, .71, .56, wood, top="626044")
    if m.detail:
        for i in range(-10, 11):
            box(.56, i*.77, 16.07, 2.78, .027, .029, "716861")
        for s in (-1, 1):
            for j in range(4):
                box(0, s*8.65, 16.39+j*.21, 6.4, .16, .03, "604339")
