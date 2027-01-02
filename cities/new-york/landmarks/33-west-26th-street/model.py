"""Rosenblum loft, east half of the pair on West 26th."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="33 West 26th Street", group="building",
             at=[-73.99014379, 40.74450823], angle=-28.98327,
             replace=[[0, 0, 2, 2]], frame=320, view=[0, -10.4, 8.6, 20.51, 26, 26])


def build(m):
    buff = brick("c7ab86")
    limestone = ashlar("dfc49d")
    course = "ebd5b2"
    shadow = "947655"
    iron = metal("504943")
    bronze = metal("705e50")
    coping = metal("99928a")
    back = brick("986a54")
    roof = "b8b4a7"
    fine = m.detail
    m.box(0, 0, 0, 7.962, 27.42, 18.50, back, top=roof, bottom=False)
    front = m.wall((0, -13.71), (3.981, -13.71))
    rear = m.wall((0, 13.71), (-3.981, 13.71))

    def relief(x, z, width, height, depth, tint):
        assert min(width, height, depth) > 0
        front.box(x, z, width, depth, height, tint, depth/2)

    # Banded jambs, with a slightly raised tab at each end of the parapet.
    for sign in (-1, 1):
        x = 3.61*sign
        relief(x, 0, .74, 19.37, .24, buff if fine else limestone)
        relief(x, 19.37, .74, .11, .29, course)
        if fine:
            for i in range(33):
                relief(x, 4.08+i*.435, .72, .38, .285, limestone)
            relief(x, 0, .72, .48, .31, shadow)

    # A single wide opening at each floor, split by heavy bronze stiles.
    bays = [(-2.66, 1.00), (-1.39, 1.27), (0, 1.27),
            (1.39, 1.27), (2.66, 1.00)]
    for level, sill in enumerate((4.35, 8.16, 11.73, 15.30)):
        height = 2.64 if level == 0 else 2.35
        relief(0, sill, 6.48, height, .075, iron)
        for j, (x, width) in enumerate(bays):
            tint = room_window(("526570", "485b64", "61747a")[(level+j)%3],
                               x, -13.71, sill)
            front.panel(x, sill+.07, width, height-.14, tint, .103)
            if fine:
                rail = 1.06 if j in (0, 4) else height-.51
                relief(x, sill+rail, width, .063, .13, bronze)
        for x in (-2.10, -.695, .695, 2.10):
            relief(x, sill, .095, height, .154, bronze)
        relief(0, sill-.105, 6.48, .105, .32, course)
        if fine and level in (2, 3):
            for x in (-2.66, 2.66):
                relief(x, sill+.15, .76, .45, .50, metal("c4bfb1"))
                front.panel(x, sill+.22, .61, .30, metal("736f69"), .525)
                for k in range(3):
                    front.panel(x, sill+.26+k*.10, .59, .032, "a39f94", .55)

    # Projecting diamond bosses on shallow framed panels.
    for i, z in enumerate((6.99, 10.51, 14.08, 17.65)):
        h = (8.055, 11.625, 15.195, 19.19)[i]-z
        relief(0, z, 6.48, h, .16, limestone)
        relief(0, z+.08, 6.48, .09, .225, course)
        for x, w in ((-2.49, 1.36), (0, 3.46), (2.49, 1.36)):
            mid = z+h*.55
            if fine:
                front.panel(x, mid-.305, w, .61, shadow, .185)
                front.panel(x, mid-.26, w-.09, .52, "d3b691", .207)
            for dx in ((-.99, .99) if x == 0 else (0,)):
                a = x+dx
                rim = [front.pt(a+u, mid+v, .21 if fine else .16)
                       for u, v in ((0,-.19), (.21,0), (0,.19), (-.21,0))]
                for k in range(4):
                    m.tri(rim[k-1], rim[k], front.pt(a, mid, .31), course)
    relief(0, 19.19, 6.48, .10, .31, course)
    m.box(0, -13.59, 18.5, 7.96, .24, .69, buff, top=coping)

    # Glazed shop and separate narrow lobby under a dark folding canopy.
    relief(0, 0, 6.48, 3.45, .085, iron)
    for j, (x, w) in enumerate(((-2.59, 1.10), (-1.16, 1.54),
                                (.39, 1.36), (1.64, .94), (2.75, .81))):
        door = j in (0, 3, 4)
        base = .16 if door else .52
        front.panel(x, base, w, 2.65-base, room_window("39515a", x, -13.71, base), .12)
        front.panel(x, 2.76, w, .57, glass("56686a"), .12)
        if fine and door:
            relief(x+w*.32, .97, .046, .52, .18, "b99761")
    relief(0, 3.45, 6.48, .795, .20, bronze)
    relief(0, 3.48, 6.28, .44, .72, metal("302e30"))
    if fine:
        for i in range(43):
            relief((i-21)*.146, 3.97, .049, .25, .228, "98816a")

    for i in range(5):
        z = 1.05+i*3.62
        for x in (-2.37, 0, 2.37):
            rear.panel(x, z, 1.47, 2.25, iron, .035)
            rear.panel(x, z+.1, 1.29, 2.05, room_window("465b61", x, 13.71, z), .067)
            if fine:
                rear.box(x, z-.13, 1.66, .25, .13, limestone, .09)
                rear.panel(x, z+1.16, 1.29, .078, iron, .11)
                rear.panel(x, z+.1, .06, 2.05, iron, .096)

    # Survey roof house against the west party wall, low perimeter curbs.
    m.box(-2.21, 8.41, 18.5, 3.54, 7.54, 3.5, back, top="d5ceba")
    for sign in (-1, 1):
        for start, end in ([(-13.47, 4.64), (12.18, 13.55)]
                           if sign < 0 else [(-13.47, 13.55)]):
            m.box(sign*3.90, (start+end)/2, 18.5, .16, end-start, .48, buff, top=coping)
    m.box(0, 13.63, 18.5, 7.96, .16, .48, back, top=coping)
    m.box(-1.57, 4.60, 18.5, 1.18, .085, 2.34, iron)
    for y in (8.65, 11.34):
        m.box(1.64, y, 18.5, 1.84, 1.86, .29, iron)
        m.box(1.64, y, 18.79, 1.66, 1.68, 1.06, metal("938f85"))
        m.column(1.64, y, 19.85, .62, .09, iron, 12)
        if fine:
            for j in range(5):
                m.box(1.64, y-.36+j*.18, 19.94, .91, .045, .05, coping)
    m.box(2.25, -9, 18.5, 1.79, 2.34, .48, bronze, top=glass("73797a"))
    if fine:
        for i in range(14):
            m.box(0, -12.85+i*1.23, 18.5, 7.62, .047, .032, coping)
    for x in (-3.08, -2.21, -1.34):
        m.box(x, 8.41, 22, .065, 7.49, .045, coping)
