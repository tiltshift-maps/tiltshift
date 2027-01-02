"""The Parkwood. X follows 28th Street toward Park Avenue South."""
from art import ashlar, brick, glass, metal, room_window, window

PLACE = dict(name="The Parkwood", group="building", at=[-73.98482277, 40.74387751],
             angle=-28.9237, replace=[[0, 0, 2, 2]], detail=54,
             view=[0, -11, 19, 19.32, 16, 37])

F = -12.973
W = 13.874
lime = ashlar("e5dac4")
buff = brick("c7ab82")
edge = "f3e7ce"
shade = "a58c6d"
dark = metal("413738")
iron = metal("514e4c")
cap = metal("999692")


def build(m):
    def box(x, y, z, w, d, h, paint, **kw):
        assert min(w, d, h) > 0
        m.box(x, y, z, w, d, h, paint, **kw)

    def front(x, z, w, h, depth, paint):
        box(x, F + .01 - depth/2, z, w, depth+.02, h, paint)

    def pane(x, y, z, w, h, paint):
        assert w > 0 and h > 0
        r = w/2 if y < 0 else -w/2
        m.quad((x-r,y,z), (x+r,y,z), (x+r,y,z+h), (x-r,y,z+h), paint)

    # Street and yard roofs lie below the transverse upper duplex.
    box(0, 0, 0, W, -2*F, 47.2, brick("b4977d"), top="948a81", bottom=False)
    box(0, 11.0675, 47.2, W, 3.811, .2, buff, top="af7960", bottom=False)
    box(0, 4.271, 47.2, W, 9.782, 3.8, brick("a78269"), top="867971", bottom=False)
    front(0, 0, W-.02, 13.35, .055, lime)
    front(0, 13.35, W-.02, 33.85, .055, buff)

    # Two narrow residential vestibules either side of the shop.
    for x in (-5.15, 5.15):
        front(x, .05, 1.87, 4.42, .105, dark)
        pane(x, F-.13, .26, 1.47, 2.42, glass("68534a"))
        pane(x, F-.13, 3.27, 1.64, 1.08, glass("838f90"))
        if m.detail:
            for u in (-.78, .78):
                front(x+u, .1, .07, 2.69, .17, metal("bc9662"))
            front(x, 2.75, 1.61, .08, .18, metal("bc9662"))
            front(x+.48, .87, .055, .62, .21, edge)
            front(x, 3.27, .065, 1.09, .16, dark)
        u = x*1.255
        front(u, 0, .8, 4.55, .22, lime)
        front(u, 2.06, .13, 1, .34, iron)
        box(u, F-.4, 2.42, .22, .25, .45, window("f9db9a"))
        box(u, F-.4, 2.87, .32, .32, .1, iron)
    for x in (-1.8, 1.8):
        front(x, .12, 3.41, 4.34, .09, glass("556971"))
        pane(x, F-.125, 2.78, 3.36, 1.65, glass("91a4a7"))
        front(x, 2.68, 3.45, .1, .17, cap)
        for u in (-.57, .57):
            front(x+u, .11, .065, 4.36, .155, cap)
        if m.detail:
            front(x, 3.58, 3.4, .065, .19, cap)
    for x in (-3.85, 0, 3.85):
        front(x, 0, .48 if x else .2, 4.51, .21, lime)

    # Continuous ribs, neck mouldings and projecting crown blocks.
    for x in (-6.51, -2.17, 2.17, 6.51):
        front(x, 5.18, .48, 7.85, .275, lime)
        front(x, 13.51, .43, 33.59, .225, lime)
        front(x, 46.98, .62, .88, .34, lime)
        front(x, 47.86, .71, .15, .42, edge)
        if m.detail:
            for z in (5.24, 12.63, 38.85, 46.2):
                front(x, z, .62, .26, .37, edge)
                front(x, z+.26, .7, .1, .41, shade)
            for a, b in ((5.56,12.6), (13.62,38.8), (39.7,46.1)):
                front(x, a, .17, b-a, .31, edge)
    for z, h, depth in ((4.51,.72,.32), (13.03,.49,.46), (39.22,.32,.4), (46.59,.38,.55)):
        front(0, z, 13.85, h, depth, lime)
        if m.detail:
            front(0, z+.05, 13.87, .08, depth+.09, shade)
            front(0, z+h-.09, 13.87, .13, depth+.13, edge)

    # Paired sashes. One occupancy decision covers all four lights.
    levels = [5.68, 9.58] + [14.03+3.624*i for i in range(9)]
    for i, z in enumerate(levels):
        h = 2.82 if i < 2 else 2.34
        for x in (-4.34, 0, 4.34):
            tint = room_window("485971", x, F, z)
            front(x, z, 3.64, h, .106, dark)
            pane(x, F-.128, z+.09, 3.43, h-.18, tint)
            front(x, z, .15, h, .174, dark)
            front(x, z-.19, 3.79, .19, .29, lime)
            if m.detail:
                front(x, z+h*.48, 3.55, .09, .19, dark)
                front(x, z-.235, 3.69, .07, .235, shade)
                if i not in (1, 8, 10):
                    a = z+h+.42
                    front(x, a-.13, 3.25, .27, .097, "d4bc98")
                    box(x, F-.135, a-.145, .21, .21, .29, edge, angle=.785)
                for u in (-1.49, 0, 1.49):
                    front(x+u, z-.29, .14, .115, .255, edge)
                if i in (8, 10):
                    for u in (-1.38, -.69, 0, .69, 1.38):
                        front(x+u, (38.9 if i == 8 else 46.27), .19, .32, .33, lime)
        # Separate yard sashes and balcony doors on the east half.
        for x in (-5.4,-3.48,-1.56,1.56,3.48,5.4):
            bottom = z-.53 if x == 1.56 else z
            pane(x, -F+.035, bottom, 1.25, z+h-bottom,
                 room_window("475864", x, -F, z))
            if m.detail:
                box(x, -F+.07, bottom-.12, 1.44, .21, .12, lime)
                box(x, -F+.04, z+1.1, 1.28, .12, .075, iron)

    def rail(x, y, z, width, depth):
        box(x, y, z+.96, width, .08, .08, iron)
        for side in (-1, 1):
            box(x+side*(width/2-.04), y-depth/2, z+.95, .08, depth, .08, iron)
            box(x+side*(width/2-.04), y, z, .08, .09, .96, iron)
        count = 10 if m.detail else 3
        for k in range(1, count):
            box(x+width*(k/count-.5), y, z, .045, .055, .96, iron)

    for z in levels:
        box(3.43, 13.51, z-.71, 5.39, 1.14, .18, cap)
        rail(3.43, 14, z-.53, 5.28, 1.05)

    # Two terrace exposures, parapets and split front service roofs.
    for y in (-.62, 9.162):
        for x in (-4.4, -1.45, 1.45, 4.4):
            pane(x, y+(.04 if y > 0 else -.04), 47.53, 2.35, 2.7,
                 room_window("485863", x, y, 47.53))
    rail(0, 12.82, 47.4, 13.5, 3.69)
    for x in (-6.82, 6.82):
        box(x, -6.81, 47.2, .21, 12.32, .65, lime)
    box(0, -12.83, 47.2, W, .28, .65, lime)
    box(-4.86, -6.82, 47.2, 4.14, 4.24, 4.1, brick("928073"), top=cap)
    box(5.08, -8.77, 47.2, 3.7, 2.58, 3.2, buff, top="89817b")
    m.prism([(1.23,-7.48),(6.93,-7.48),(6.93,-2.4),(4.72,-2.4),
             (4.72,-3.33),(1.23,-3.33)], 47.2, 54.4, brick("917b69"), cap="aaa29a")
    for x in (-3.2, 3.2):
        box(x, 5.45, 51, 6.29, 2.6, .31, metal("414953"))
        if m.detail:
            for i in range(-3,4):
                box(x+i*.89, 5.45, 51.31, .045, 2.55, .045, cap)
    for x, y, z in ((-5.15,-7,51.3), (4.8,-9,50.4), (2.9,1.6,51), (-2.9,1.6,51)):
        box(x, y, z, 2.41, 1.48, .78, cap)
        if m.detail:
            for u in (-.59,.59):
                m.column(x+u, y, z+.78, .47, .09, iron, 10)
                m.column(x+u, y, z+.87, .16, .05, cap, 8)
