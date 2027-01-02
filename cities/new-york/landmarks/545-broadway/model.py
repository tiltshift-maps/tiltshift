"""Warner's through store. Positive local Y runs to Mercer."""
from art import brick, metal, room_window

PLACE = dict(name="545 Broadway / 116 Mercer Street",
             at=[-73.99881795, 40.72373099], angle=56.6812, group="building",
             view=[0, -30, 14.4, 20.43, 41, -54], frame=365,
             replace=[[0, 0, 3, 4]])

IRON = metal("94a8b9")
EDGE = metal("bccbd2")
SHADE = "566775"
SASH = metal("35434b")
WOOD = "b57848"


def frontage(m, side):
    # Each street seen from outside, left to right.
    def block(x, z, width, height, out, color, back=-.04):
        m.box(side*x, -side*(30.80+(out+back)/2), z,
              width, out-back, height, color)

    def pane(x, z, w, h, color, out):
        block(x, z, w, h, out, color, out-.045)

    # Deep shop transom over display, double doors and narrow side light.
    finish = WOOD if side == 1 else SHADE
    block(0, 0, 6.45, 5.12, .07, finish)
    for i, x in enumerate((-2.08, 0, 2.08)):
        light = room_window("456373", side*x, -side*31, .45)
        pane(x, 3.63, 1.92, 1.31, light, .10)
        if i == 1:
            for leaf in (-.49, .49):
                pane(leaf, .58, .82, 2.61, light, .10)
                if m.detail:
                    block(leaf*.34, 1, .056, .7, .22, EDGE, .09)
                    block(leaf, .12, .84, .34, .12, "81563d", .06)
        else:
            pane(x, .45, 1.91, 2.84, light, .10)
            block(x, 0, 1.94, .22, .14, SHADE)
        block(x, 3.38, 2.04, .17, .145, finish)
    for x in (-1.04, 1.04):
        block(x, 0, .15, 5.1, .245, IRON)
        if m.detail:
            block(x, 0, .245, .55, .28, EDGE)
            block(x, 3.09, .218, .115, .28, EDGE)

    for x in (-3.49, 3.49):
        block(x, 0, .56, 27.1, .24, IRON)
        block(x, 0, .57, 1.78, .29, SHADE)
    block(0, 5.04, 7.54, .61, .32, IRON)
    block(0, 5.65, 7.54, .19, .43, EDGE)
    block(0, 4.94, 7.49, .10, .36, SHADE)

    # Diminishing orders with rectangular recessed spandrel panels.
    for level, (base, head) in enumerate(zip((5.84, 11.09, 15.68, 20, 24),
                                             (10.19, 14.78, 19.10, 23.10, 26.78))):
        h = head-base
        for j, x in enumerate((-2.1, 0, 2.1)):
            tint = ("526975", "405561", "657985")[(level+2*j+side) % 3]
            light = room_window(tint, side*x, -side*30.9, base)
            if not m.detail:
                block(x, base+.09, 1.91, h-.19, .07, light)
                continue
            block(x, base, 2.08, h, .035, SASH)
            pane(x, base+.11, 1.87, h-.24, light, .07)
            block(x, base+h*.51, 1.92, .092, .119, SASH, .055)
            if m.detail:
                for sx in (x-.956, x+.956):
                    block(sx, base+.055, .064, h-.11, .112, SHADE, .02)
                block(x, head-.23, 1.9, .107, .133, SHADE, .05)
                if side < 0:
                    for dx in (-.81, .81):
                        block(x+dx, base+.12, .19, h-.28, .155, "49575c", .065)
                elif (level, j) in ((3,1), (4,1), (1,0)):
                    block(x, base+.04, .74, .45, .45, EDGE)
                    block(x, base+.12, .58, .26, .47, SASH, .42)
        for x in (-1.05, 1.05):
            block(x, base, .36, .57, .30, IRON)
            if m.detail:
                m.lathe(side*x, -side*30.958,
                        [(.19, base+.57), (.19, base+.66), (.14, base+.74),
                         (.115, head-.36), (.17, head-.30), (.13, head-.24),
                         (.211, head-.105)], EDGE, 10)
                block(x, head-.105, .46, .105, .39, IRON)
            else:
                block(x, base+.57, .26, h-.57, .33, EDGE)
        if m.detail:
            for x in (-3.49, 3.49):
                block(x, base+.22, .35, h-.54, .29, EDGE, .21)
                block(x, base+.33, .24, h-.76, .313, IRON, .28)
                block(x, head-.28, .567, .185, .39, EDGE, .19)
        if level == 4:
            break
        if not m.detail:
            block(0, head, 7.54, .73, .305, IRON)
        else:
            block(0, head, 7.54, .14, .405, EDGE)
            block(0, head+.14, 7.54, .59, .256, IRON)
        block(0, head+.73, 7.54, .17, .49, EDGE)
        if m.detail:
            for x in (-2.1, 0, 2.1):
                block(x, head+.23, 1.82, .38, .28, SHADE, .24)
                block(x, head+.275, 1.69, .29, .30, IRON, .27)
            for x in (-3.48, 3.48, -1.05, 1.05):
                block(x, head+.14, .51, .59, .365, EDGE, .245)
                block(x, head+.25, .34, .34, .397, SHADE, .35)
                m.box(side*x, -side*31.201, head+.30, .21, .11, .23, IRON, .785)

    block(0, 26.78, 7.54, .14, .39, EDGE)
    block(0, 26.92, 7.54, .5, .32, SHADE)
    if m.detail:
        for i in range(-17, 18):
            block(i*.21, 27.09, .118, .33, .52, IRON, .30)
    block(0, 27.42, 7.55, .16, .68, IRON)
    block(0, 27.58, 7.55, .12, .76, EDGE)


def build(m):
    m.box(0, 0, 0, 7.55, 61.6, 27.32, brick("887066"), top="646265")
    for s in (1, -1):
        frontage(m, s)
        m.box(s*3.66, 0, 27.32, .23, 61.6, .32, "aaa399")
    # Low housings along the shaded membrane, galvanized caps and louvers.
    for x, y, w, d, h in ((1.44, -21, 3.4, 5, 2.65), (-1.55, 22, 3.22, 4, 2.32)):
        m.box(x, y, 27.32, w, d, h, brick("94776a"))
        m.box(x, y, 27.32+h, w+.22, d+.22, .16, "b5b4aa")
        if m.detail:
            m.box(x, y-d/2, 27.35, 1.14, .12, 2, SHADE)
            for i in range(5):
                m.box(x, y-d/2-.06, 28.62+i*.115, .84, .08, .054, IRON)
    for x, y in ((-1.7,-15), (1.5,12), (1.5,15)):
        m.box(x, y, 27.32, 1.68, 2.22, .65, "aaa8a2")
        if m.detail:
            m.column(x, y, 27.97, .62, .11, SHADE, 12)
            m.column(x, y, 28.08, .19, .08, EDGE, 8)
