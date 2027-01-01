"""The Players, facing the park along local +Y."""
from art import ashlar, brick, glass, metal, room_window, warm

PLACE = dict(name="The Players", group="building", at=[-73.9866860074, 40.7375726518],
             angle=-29.29637, replace=[[0, 0, 3, 3]], view=[0, 12, 10, 20.04, 48, -122])

rose = ashlar("bf9381")
trim, shade, edge = "d2ab96", "855f54", "a17566"
iron, bronze = metal("342f32"), metal("af8756")
sash = "493936"
masonry, felt = brick("946354"), "898282"
W, Y, F = 5.066, 19.628, 17.62


def build(m):
    box = m.box
    # Rectify the four CityGML faces to the photogrammetric party lines.
    for back, z, top in [(-Y, 0, 9.3), (-7.28, 9.3, 12.9), (3.3, 12.9, 18.7)]:
        m.prism([(-W, back), (W, back), (W, F), (-W, F)], z, top, masonry,
                cap="c6c0b5" if top == 18.7 else felt)
    head = [(-W, 3.3), (1.49, 3.3), (1.49, 8.9), (-.87, 8.9),
            (-.87, 10.58), (-3.25, 10.58), (-3.25, 8.9), (-W, 8.9)]
    m.prism(head, 18.7, 22.1, brick("a47a67"), cap="dbd5c9")
    for x in (-W+.1, W-.1):
        for y, d, z in [(-13.45, 12.34, 9.3), (-1.99, 10.58, 12.9), (13.26, 8.72, 18.7)]:
            box(x, y, z, .2, d, .25, edge)
    # Roof service details are deliberately low and subordinate to the headhouse.
    for x, y, z, w, d in [(3.1, 6.2, 18.7, 1.5, 3.2), (-2.2, -2, 12.9, 2.1, 2.6),
                          (1.5, -13, 9.3, 2.4, 3.6)]:
        box(x, y, z, w, d, .42, metal("726e68"))
        box(x, y, z+.42, w-.2, d-.2, .08, glass("78949a"))
        if m.detail:
            for k in (-1, 0, 1):
                box(x, y+k*d/4, z+.5, w, .07, .055, "d3c9ba")
    for x in (-4.4, 4.42):
        box(x, 13, 18.7, .68, 1.65, 1.18, masonry)
        box(x, 13, 19.88, .8, 1.8, .16, "796059")
    for y, levels in [(-Y, (1, 5.1)), (-7.28, (10,)), (3.3, (14.2,)), (3.3, (19.5,))]:
        wall = m.wall((-W, y), (W, y))
        for z in levels:
            for x in ((-3.45, -1.25) if z > 19 else (-3.45, -1.25, 1.25, 3.45)):
                wall.panel(W+x, z, 1.1, 1.8, room_window("586268", x, y, z))
                if m.detail:
                    wall.box(W+x, z-.12, 1.34, .21, .12, trim)
                    wall.panel(W+x, z+1, 1.1, .075, sash, .08)

    front = m.wall((0, F), (-W, F))
    box(0, F+.028, 0, W*2, .056, 18.48, rose)
    def pane(x, z, w, h, triple=False, hood=False):
        light = room_window("627279", x, F+.115, z)
        front.panel(-x, z-.095, w+.19, h+.19, sash, .08)
        front.panel(-x, z, w, h, light, .115)
        front.box(-x, z-.16, w+.38, .27, .13, shade, .105)
        if hood:
            front.box(-x, z+h+.12, w+.53, .28, .16, edge, .11)
        if not m.detail:
            return
        front.panel(-x, z+h*.51, w, .072, sash, .153)
        for t in ((-.28, .28) if triple else ()):
            front.panel(-x+t*w, z, .105, h, trim, .16)
        for t in (-.095, .095):
            front.panel(-x+t*w, z, .034, h, sash, .155)
        if h > 2:
            for f in (.26, .76):
                front.panel(-x, z+h*f, w, .033, sash, .16)
        if hood:
            front.box(-x, z+h+.28, w+.66, .36, .08, trim, .125)
            for s in (-1, 1):
                front.box(-x+s*(w/2+.18), z+h-.31, .17, .24, .45, edge, .12)
                front.box(-x+s*(w/2+.26), z+h-.35, .34, .3, .1, trim, .12)

    for x, w in [(2.94, 2.46), (-.61, 1.35), (-3.58, 1.35)]:
        for z, h in [(4.04, 3.02), (8.75, 2.78), (12.74, 2.38), (16.36, 1.24)]:
            pane(x, z, w, h, x > 0, z < 16)
    for z, d, h, color in [(17.95, .26, .12, shade), (18.07, .35, .44, edge),
                            (18.51, .65, .11, shade), (18.62, .77, .08, trim)]:
        box(0, F+d/2, z, 10.13, d, h, color)
    if m.detail:
        for i in range(24):
            box(-4.83+i*.42, F+.41, 18.32, .14, .21, .19, trim)

    # Recessed entry, east service opening and barred west windows.
    front.panel(-1.4, .04, 2.29, 2.95, shade, .11)
    for x in (.91, 1.89):
        front.panel(-x, .06, .95, 2.73, "533025", .15)
        front.panel(-x, 1.01, .72, 1.55, glass("564938"), .19)
        if m.detail:
            front.panel(-x, .22, .7, .62, "6b4430", .19)
            front.panel(-x+(.34 if x>1 else -.34), .92, .065, .38, bronze, .23)
    front.panel(-3.83, 0, 1.38, 1.18, sash, .09)
    for x in (3.83, -1.51, -3.59):
        pane(x, 1.55 if x>0 else .85, 1.08, .94 if x>0 else 1.46)
        if m.detail:
            for j in range(-3, 4):
                front.panel(-x+j*.15, 1.49 if x>0 else .8, .04, 1.07 if x>0 else 1.58, iron, .2)

    # Open loggia. End piers frame three round shafts above square supports.
    line = Y-.29
    for z, h, color in [(3.26, .36, edge), (3.62, .16, trim),
                         (7.59, .26, edge), (7.85, .37, rose), (8.22, .17, trim)]:
        box(0, (F+Y)/2, z, 2*W, Y-F, h, color)
    for x in (-4.75, -3.22, -.08, 2.81, 4.75):
        end = abs(x)>4
        width = .6 if end else .43
        box(x, line, 0, width, .55, 3.26, rose)
        if end:
            box(x, line, 3.78, width, .55, 3.81, rose)
        else:
            m.column(x, line, 3.78, .218, 3.81, rose, 12 if m.detail else 8, upper=.167)
        for z in (0, 3.06, 3.78, 7.4):
            box(x, line, z, width+.13, .63, .19, trim)
        if m.detail:
            for z in (3.17, 3.93, 7.34, 7.5):
                box(x, line, z, width+.17, .69, .074, edge)
    for z in (3.78, 8.39):
        for dz in (.1, .94):
            box(0, line, z+dz, 9.92, .095, .075, iron)
        for j in range(-25, 26, 1 if m.detail else 5):
            x = j*.196
            box(x, line, z, .044, .055, .96, iron)
            if m.detail:
                box(x, line, z+.47, .085, .082, .104, bronze if j%3==0 else iron)
        for x in (-4.91, 4.91):
            box(x, 18.54, z+.94, .09, 1.66, .075, iron)
            for j in range(8):
                box(x, 17.8+j*.2, z, .045, .05, .95, iron)
    # Hanging lanterns on paired projecting brackets.
    for x in (-.08, 2.81):
        m.beam((x, Y, 3.65), (x, Y+1.22, 3.14), .06, iron)
        m.beam((x, Y, 2.65), (x, Y+1.22, 3.14), .052, iron)
        for z, r, h, color, upper in [(3.12,.075,.25,iron,.2), (3.37,.17,.53,warm("ffbb69"),.23),
                                       (3.9,.29,.21,iron,.05)]:
            m.column(x, Y+1.22, z, r, h, color, 6, upper=upper)
        if m.detail:
            for s in (-1,1):
                m.beam((x+s*.16,Y+1.22,3.37),(x+s*.23,Y+1.22,3.9),.027,iron)
    # Plain fabric only.
    m.beam((0, line, 9.25), (0, Y+3.15, 12.46), .051, metal("bfbab2"))
    flag = [(0,Y+1,10.43), (0,Y+3,12.29), (.23,Y+3,9.61), (.13,Y+1,7.75)]
    m.quad(*flag, "733552")
    m.quad(*reversed(flag), "733552")
