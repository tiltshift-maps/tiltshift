"""Wythe Avenue, between the twin at 254 and the Metropolitan corner."""
from art import brick, metal, glass, room_window

PLACE = dict(name="256 Wythe Avenue", at=[-73.96320775, 40.71716596],
             angle=50.2243, group="building", replace=[[0, 0, 3, 4]],
             view=[0, -4.5, 8.1, 20.59, 46, -28])

F = -6.773
REAR = 6.773
IRON = metal("302e2b")
EDGE = metal("534a40")
STONE = "ebcf9e"
SASH = "443934"


def build(m):
    # Preserve the slight rake of the party wall on the 254 side.
    plan = [(-4.225, F), (4.2244, F), (4.2289, REAR), (-4.225, REAR)]
    m.prism(plan, 0, 15.24, brick("af5040"), cap="cbc9bf")
    front = m.wall((0, F), (4, F))
    back = m.wall((0, REAR), (-4, REAR))

    def opening(w, x, z, width, height, pane, trim=SASH):
        w.box(x, z, width, .09, height, trim, .02)
        w.panel(x, z+.09, width-.16, height-.18, pane, .083)
        if m.detail:
            w.box(x, z+height*.51, width-.06, .06, .068, trim, .092)

    # Tall paired sash behind the escape, with more widely spaced outer lights.
    for floor, z in enumerate([5.08, 8.38, 11.68]):
        for w, centers in [(front, (-3.08, -1.06, 1.06, 3.08)),
                           (back, (-3.04, -1.29, .88, 2.93))]:
            for i, x in enumerate(centers):
                h = 1.96 if floor == 2 else 2.13
                tint = ("59717a", "425965", "506371")[(floor+i) % 3]
                opening(w, x, z, 1.06, h, room_window(tint, *w.pt(x, z)))
                stone = STONE if w is front else "b79578"
                w.box(x, z+h, 1.25, .18, .23, stone, .045)
                w.box(x, z-.115, 1.23, .24, .115, stone, .07)
                if m.detail and w is front:
                    w.box(x, z+h+.2, 1.32, .21, .066, "f2dab1", .065)
        if floor < 2:
            front.box(0, z+2.19, 8.43, .085, .078, STONE, .02)

    # Housing entry, painted display panels and the narrower brick infill.
    for x in [-4.02, -2.56, .48, 2.42, 4.01]:
        front.box(x, .02, .23, .22, 3.88, EDGE, .086)
        if m.detail:
            front.box(x, .03, .32, .28, .31, IRON, .11)
            front.box(x, 3.54, .34, .29, .29, IRON, .118)
            front.box(x, .4, .08, .06, 3.09, "827260", .205)
    front.box(-3.29, .06, 1.21, .14, 3.63, "744339", .04)
    front.box(-3.29, 0, 1.32, .56, .14, "9c9082", .25)
    front.panel(-3.29, .18, 1.01, 2.66, "594139", .14)
    front.panel(-3.29, 2.96, 1.01, .6, glass("455257"), .14)
    front.box(-1.04, .03, 2.81, .19, .82, "883f34", .052)
    for i, x in enumerate([-1.96, -1.04, -.12]):
        opening(front, x, .85, .92, 2.79, room_window("526368", *front.pt(x, .85)), EDGE)
        if m.detail:
            front.panel(x, .2, .71, .51, "a75643", .17)
    for x, width in [(1.45, .85), (3.22, 1.04)]:
        opening(front, x, .87, width, 2.56, glass("394b52"))
        front.box(x, .76, width+.15, .24, .11, STONE, .08)
        if m.detail:
            for i in range(5):
                front.box(x+(i-2)*.145, .86, .033, .05, 2.57, IRON, .128)
            for z in (1.37, 2.32, 3.39):
                front.box(x, z, width, .12, .04, IRON, .111)
    if m.detail:
        front.box(-2.91, 1.05, .07, .12, .32, metal("c39560"), .18)
        front.box(1.45, 2.6, .81, .39, .51, "dad1ba", .217)
        for i in range(5):
            front.panel(1.45, 2.65+i*.08, .67, .04, EDGE, .43)
    for x in [-3, -.99, .99, 3]:
        opening(back, x, .76, 1.14, 2.59, glass("424d51"))

    # Deep shop fascia and bracketed upper entablature.
    for z, depth, height, color in [
            (3.76, .35, .15, IRON), (3.91, .26, .49, EDGE),
            (4.4, .47, .14, IRON), (4.54, .55, .08, "817364"),
            (14.24, .27, .14, EDGE), (14.38, .23, .51, IRON),
            (14.89, .53, .18, EDGE), (15.07, .68, .19, IRON)]:
        front.box(0, z, 8.44, depth, height, color, depth/2-.04)
    for i in range(13):
        x = (i-6)*.663
        front.box(x, 14.33, .19, .45, .56, EDGE, .19)
        if m.detail:
            front.box(x, 14.74, .27, .57, .14, "716456", .259)
            front.box(x, 14.27, .135, .36, .15, IRON, .154)
            front.box(x, 4.19, .14, .36, .21, IRON, .156)

    # Iron landings and two parallel flights with open treads.
    for z in [4.76, 8.06, 11.36]:
        front.box(0, z, 3.66, 1.08, .12, IRON, .52)
        front.box(0, z+1.04, 3.71, .07, .07, IRON, 1.02)
        count = 22 if m.detail else 8
        for i in range(count+1):
            front.box(-1.8+3.6*i/count, z+.12, .045, .05, .92, IRON, 1.02)
        for x in (-1.8, 1.8):
            front.box(x, z+1.04, .065, 1.02, .07, IRON, .48)
            for d in (.1, .54):
                front.box(x, z+.12, .05, .05, .92, IRON, d)
            m.beam(front.pt(x, z-.61), front.pt(x, z+.03, .97), .046, IRON, 4)
        if z < 11:
            for d in (.23, .84):
                m.beam(front.pt(-1.42, z+.08, d), front.pt(1.42, z+3.39, d), .073, IRON, 4)
            if m.detail:
                for i in range(1, 14):
                    front.box(-1.42+2.84*i/14, z+.06+3.3*i/14, .242, .63, .052, EDGE, .535)
            else:
                m.quad(front.pt(-1.42, z+.1, .23), front.pt(-1.42, z+.1, .84),
                       front.pt(1.42, z+3.4, .84), front.pt(1.42, z+3.4, .23), EDGE)

    # Low seam walls, skylight, hatch and vent pipes on the white membrane.
    for x in (-4.136, 4.136):
        m.box(x, 0, 15.24, .17, 13.54, .2, "a79f94")
    for y in (-6.65, 6.65):
        m.box(0, y, 15.24, 8.1, .19, .19, "b4aba0")
    m.box(0, .52, 15.24, .98, 1.87, .29, EDGE)
    m.box(0, .52, 15.53, .86, 1.74, .09, glass("879599"))
    m.box(.04, -1.8, 15.24, 1.11, 1.11, .17, "a8a59c", top="eeeae0")
    if m.detail:
        for y in (-.02, .52, 1.06):
            m.box(0, y, 15.62, .94, .05, .055, EDGE)
    for x, y in [(2.27, 2.6), (1.53, 4.58), (-3.89, 5.7)]:
        m.column(x, y, 15.24, .115, .72, EDGE, 8)
        if m.detail:
            m.column(x, y, 15.96, .16, .09, IRON, 8)
        else:
            m.box(x, y, 15.96, .27, .27, .09, IRON)
