from art import brick, glass, metal, room_window

PLACE = dict(name="252–254 Kent Avenue", at=[-73.96613417, 40.71654218],
             angle=-37.4, group="building", view=[-3, -4, 4, 19.45, 56, 74],
             replace=[[0, 0, 9, 9]])

# Local x crosses the block from River to Kent.
A, B = (-13.058, -27.338), (13.052, -19.652)
C, D = (14.575, 23.121), (-13.059, 23.130)


def kent(y):
    return (B[0] + (C[0]-B[0])*(y-B[1])/(C[1]-B[1]), y)


E, F = kent(-9.84), (-13.059, -9.84)
G, H, I = kent(7.91), (2.35, 7.91), (2.35, 23.125)
iron, zinc = metal("473e39"), metal("afb3af")
clay, red = brick("a35e43"), brick("934938")


def factory(w, n, width, z, height, detail):
    for i in range(n):
        s = w.length*(i+.5)/n
        w.panel(s, z, width, height, iron)
        pane = room_window("635957", *w.pt(s, z))
        w.panel(s, z+.09, width-.18, height-.18, pane, .065)
        w.box(s, z-.09, width+.14, .23, .105, "baa48d", .04)
        for k in range(1, 3):
            w.panel(s+width*(k/3-.5), z, .075, height, iron, .105)
        if detail:
            for k in (1, 2, 4, 5, 7, 8):
                w.panel(s+width*(k/9-.5), z, .033, height, iron, .093)
            for k in range(1, 4):
                w.panel(s, z+k*height/4, width, .04, iron, .125)


def shutter(w, s, width, height, detail):
    w.panel(s, 0, width+.23, height+.12, iron)
    w.panel(s, 0, width, height, metal("777b7b"), .07)
    w.box(s, height, width+.28, .41, .32, zinc, .12)
    if detail:
        for j in range(1, int(height*3)):
            w.panel(s, j*.33, width, .045, "686768", .14)
        for side in (-1, 1):
            w.box(s+side*(width/2+.06), .01, .11, .18, height-.03, iron, .06)


def build(m):
    # Single shell with two raised sections above the low tar roof.
    m.prism([A, B, E, G, C, I, D, F], 0, 6.1, clay, cap=False)
    m.cap([F, E, G, H, I, D], 6.1, "544f50")
    m.prism([A, B, E, F], 6.1, 8.2, clay, "d9dad4")
    m.prism([H, G, C, I], 6.1, 12.6, red, "c2c3bd")

    grand, river, end = m.wall(A, B), m.wall(F, A), m.wall(B, E)
    for w, n, width in [(grand, 6, 3.91), (river, 4, 3.65), (end, 2, 4.05)]:
        w.box(w.length/2, 8.02, w.length, .34, .21, zinc, .08)
        w.panel(w.length/2, 0, w.length, .76, "988776", .018)
        factory(w, n, width, 5.81, 2.13, m.detail)
    for s, width, h in [(2, 2.57, 4.48), (5.34, 3.57, 4.91),
                        (9.75, 3.56, 4.44), (19.92, 4.04, 4.56)]:
        shutter(grand, s, width, h, m.detail)
    for s in (12.64, 24.77):
        grand.panel(s, 0, 1.24, 2.64, iron, .08)
        grand.panel(s, .08, 1.04, 2.41, "525958", .12)
    low = m.wall(D, F)
    for w, spots in [(river, (7, 11.3)), (low, (9, 13.5, 21, 26))]:
        for s in spots:
            w.panel(s, 3.32, 2.09, 1.36, brick("b46c54"))
            w.box(s, 3.23, 2.23, .21, .1, "ac937a", .04)
        if m.detail:
            w.box(w.length/2, 4.99, w.length, .09, .06, iron, .04)
    low.panel(low.length/2, 0, low.length, .74, "988776")
    low.panel(5, .02, 1.26, 2.54, iron, .075)
    low.box(low.length/2, 6.01, low.length, .29, .22, iron)
    if m.detail:
        for s in (1.1, 7.73, 11.86, 17.43, 22.36):
            grand.box(s, .05, .13, .19, 5.19, "713f30", .08)
            grand.box(s, .03, .23, .34, .84, iron, .12)
        for s in (3.1, 15.8):
            river.box(s, 0, .13, .16, 5.3, iron, .055)

    loading = m.wall(E, G)
    loading.box(loading.length/2, 5.86, loading.length, .36, .32, red)
    for s in (3.3, 9.03):
        shutter(loading, s, 4.83, 4.3, m.detail)
    loading.panel(14.63, .31, 4.23, 4.02, iron)
    for i in range(3):
        s = 13.28+i*1.35
        loading.panel(s, .4, 1.24, 3.71, glass("526268"), .08)
    loading.box(14.63, 4.35, 4.51, .5, .52, "753930", .16)

    # Apartments over the shop on Kent.
    front = m.wall(G, C)
    rear = m.wall(I, H)
    flank = m.wall(H, G)
    for w, n in [(front, 6), (rear, 5), (flank, 3)]:
        w.box(w.length/2, 12.29, w.length, .38, .32, "d1c4af", .08)
        for z in (5.54, 9.13):
            for j in range(n):
                s = w.length*(j+.5)/n
                w.panel(s, z, 1.56, 2.39, iron)
                w.panel(s, z+.1, 1.35, 2.17, room_window("556572", *w.pt(s, z)), .07)
                w.box(s, z-.13, 1.79, .26, .15, "d3c1a8", .06)
                if m.detail:
                    w.panel(s, z+1.04, 1.43, .09, iron, .12)
                    w.panel(s, z+.07, .065, 2.24, iron, .1)
                    w.box(s, z+2.39, 1.72, .2, .22, "bb8969", .03)
    front.box(7.6, 4.35, 15.15, .44, .31, iron, .14)
    for s, width, count in [(1.53, 1.52, 1), (5.7, 5.13, 4), (11.96, 5.28, 4)]:
        front.panel(s, 0, width+.28, 4.28, iron)
        for k in range(count):
            x = s+width*((k+.5)/count-.5)
            front.panel(x, .08 if k == 0 else .48, width/count-.09,
                        2.94 if k == 0 else 2.54, room_window("48616a", *front.pt(x, .48)), .083)
            front.panel(x, 3.14, width/count-.09, .93, glass("78858a"), .083)
        if m.detail:
            front.box(s, 4.67, width+.26, .23, .41, "c1b299", .05)

    # Solar tables on the two north roofs, with a clear maintenance aisle.
    for x, y, z, width, depth in [(-5.43, 13.34, 6.1, 13.35, 9.32),
                                   (8.34, 10.85, 12.6, 9.31, 4.33),
                                   (8.57, 20.12, 12.6, 9.57, 4.37)]:
        m.box(x, y, z-.06, width, depth, .24, metal("273340"))
        if m.detail:
            for axis in (0, 1):
                n = int((depth if axis else width)/1.65)
                for k in range(1, n):
                    t = k/n-.5
                    m.box(x if axis else x+t*width, y+t*depth if axis else y,
                          z+(.15 if axis else .13), width if axis else .037, .037 if axis else depth,
                          .047 if axis else .075, metal("59636b"))
    for x in (6.78, 8.57):
        for y in (14.96, 16.49):
            m.box(x, y, 12.54, 1.55, 1.25, .34, zinc, top=glass("677378"))
    m.box(-6.5, 20.32, 6.05, 11.8, 3.54, .52, "c7cac6")
    for x, y, w, d in [(-7, 5.74, 5.4, 1.52), (-.23, 4, 5.7, 1.69),
                        (1, -2.56, 4.54, 2.12), (10.85, 4.83, 4.3, 4)]:
        m.box(x, y, 6.05, w, d, .26, "a49c8f")
        if m.detail:
            m.box(x, y, 6.28, 1.56, 1.06, .52, zinc)
            m.column(x, y, 6.73, .38, .16, iron, 10)
    for x in (-6.9, 3.48, 9.53):
        m.column(x, -13.35, 8.1, .39, .78, zinc, 10)
        m.column(x, -13.35, 8.81, .52, .15, "ece8de", 10)
