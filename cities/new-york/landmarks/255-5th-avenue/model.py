"""Eisendrath & Horowitz lofts. Local X runs back from Fifth Avenue."""
from art import brick, glass, metal, room_window

PLACE = dict(name="255 Fifth Avenue", at=[-73.98676216, 40.74478859],
             angle=-29.44282, group="building", detail=58,
             frame=340, view=[-17, -.73, 11.7, 20.35, 62, 115], replace=[[0, 0, 3, 3]])

IVORY = "f3e8d5"
CLAY = "d9cbb9"
RELIEF = "b19d88"
IRON = metal("393736")
EDGE = metal("969998")
ROOF = "878580"


def avenue(m):
    # Work from the north doorway toward 253. The face of the piers
    # stands 55 cm forward of the registered roof edge.
    w = m.wall((-18.62, 6.505), (-18.62, -7.975))
    panel, box = w.panel, w.box
    mid = 7.24
    box(mid, 0, 14.48, .4, 21.32, CLAY, .2)
    panel(mid, 0, 14.46, 3.92, "c8bba7", .415)
    # Service and lobby doors flank three display windows and paired doors.
    for i, (s, width) in enumerate(((1.04, 1.24), (3.02, 2.27), (5.82, 2.27),
                                    (8.22, 1.87), (10.92, 2.34), (13.4, 1.52))):
        sill = .43 if i in (1, 2, 4) else .05
        box(s, .01, width+.14, .1, 2.91, IRON, .455)
        panel(s, sill, width, 2.84-sill, room_window("34444a", *w.pt(s, sill)), .52)
        if i in (0, 3, 5):
            panel(s, 2.22, width, .1, EDGE, .55)
            if i == 3:
                panel(s, 0, .095, 2.25, EDGE, .55)
            if m.detail:
                for dx in (-.14, .14):
                    box(s+dx, .84, .04, .09, .59, EDGE, .59)
        if i:
            box(s, 3.02, width+.12, .34, .14, IRON, .62)
            if i == 5:
                m.quad(w.pt(s-.8, 2.74, 1.28), w.pt(s+.8, 2.74, 1.28),
                       w.pt(s+.8, 3.14, .66), w.pt(s-.8, 3.14, .66), "963e41")
    box(8.02, 3.29, 11.98, .12, .49, "5d5854", .48)
    # Continuous second-story show windows with a darker center pair.
    panel(mid, 3.96, 13.84, 2.66, IRON, .43)
    for i in range(10):
        s = mid + (i-4.5)*1.37
        panel(s, 4.03, 1.31, 2.5, room_window("43535a" if i in (4, 5) else "69828b",
                                             *w.pt(s, 4.03)), .46)
        panel(s, 5.35 if i in (4, 5) else 5.82, 1.36, .06, EDGE, .49)
        if m.detail:
            panel(s-.68, 4, .046, 2.58, EDGE, .5)

    # Recessed relief tiles with four sloping facets and a raised boss.
    def tile(s, z, a, b):
        corners = [w.pt(s+u*a, z+v*b, .445) for u, v in
                   ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        for i in range(4):
            m.tri(corners[i-1], corners[i], w.pt(s, z, .525), CLAY if i%2 else "c6b49e")
        panel(s, z-.045, .09, .09, IVORY, .535)

    for s, width in ((.54, 1.08), (mid, .94), (13.94, 1.08)):
        box(s, 7.31, width, .15, 13.03, IVORY, .475)
        if m.detail:
            panel(s, 7.56, width-.37, 12.59, "e3d7c5", .57)
            for sign in (-1, 1):
                box(s+sign*(width/2-.065), 7.36, .07, .09, 12.87, CLAY, .58)
    for j, s in enumerate((3.925, 10.555)):
        for floor in range(4):
            z = 7.55+3.24*floor
            box(s, z-.075, 5.66, .09, 2.36, IRON, .446)
            for k in range(4):
                t = s+(k-1.5)*1.39
                shade = ("516773", "687f87", "49606a", "788887")[(floor+j+k)%4]
                panel(t, z, 1.32, 2.14, room_window(shade, *w.pt(t, z)), .51)
                if k in (0, 3):
                    panel(t, z+.97, 1.35, .09, IRON, .54)
            box(s, z-.19, 5.68, .22, .115, IVORY, .515)
            if floor < 3:
                box(s, z+2.31, 5.61, .04, .68, "e8dac5", .42)
                if m.detail:
                    for k in range(13):
                        for h in (.18, .5):
                            tile(s+(k-6)*.427, z+2.31+h, .185, .14)

    for z, height, count in ((6.64, .66, 20), (20.05, .91, 24)):
        box(mid, z, 14.48, .28, .11, IVORY, .53)
        box(mid, z+height-.13, 14.48, .42, .13, IVORY, .61)
        box(mid, z+height, 14.48, .62, .095, CLAY, .71)
        if m.detail:
            for i in range(count):
                s = mid + (i-(count-1)/2)*13.44/count
                tile(s, z+height/2, 6.1/count, height*.26)
            for i in range(3 if z < 10 else 15):
                s = .33+i*13.82/(2 if z < 10 else 14)
                box(s, z+.04, .22, .27, height-.14, CLAY, .57)
                box(s, z+height-.25, .29, .4, .13, IVORY, .64)
    box(mid, 21.055, 14.48, .48, .27, IVORY, .56)
    box(mid, 21.325, 14.48, .81, .13, CLAY, .68)


def build(m):
    # Registered corners of the four packed roof planes.
    main = [(-18.59,-7.96), (11.92,-7.97), (11.92,6.53), (-18.64,6.50)]
    m.prism(main, 0, 21, brick("9c7963"), ROOF)
    rear = [(11.92,-7.97), (19.75,-7.99), (19.74,3.98), (19.75,6.5), (11.92,6.53)]
    m.prism(rear, 0, 27.3, brick("826557"), "696864")
    m.prism([(11.94,-5.73), (19.70,-5.73), (19.74,3.98), (19.75,6.50),
             (11.92,6.53)], 27.3, 31, brick("927363"), "757472")
    avenue(m)
    for y in (-7.83, 6.37):
        m.box(-3.35, y, 21, 30.5, .25, .41, "ada08c", top="d2c6b4")
    # Roof access and tank staging along the south side.
    m.prism([(4.03,-7.97), (7.47,-7.97), (7.51,2.25), (3.99,2.27)],
            21, 25.3, brick("a28870"), "777674")
    m.box(5.75, .8, 25.3, 2.1, 1.84, .52, EDGE)
    m.box(5.75, .8, 25.82, 1.86, 1.6, .09, glass("59717d"))
    for x in (4.68, 6.82):
        for y in (-4.8, -2.66):
            m.box(x, y, 25.3, .18, .18, 1.04, IRON)
    m.column(5.75, -3.73, 26.3, 1.64, 3.73, "997256", 16)
    m.column(5.75, -3.73, 30.03, 1.79, .95, "b09275", 16, .09)
    for z in (26.49, 27.24, 28.29, 29.86):
        m.column(5.75, -3.73, z, 1.68, .078, IRON, 16, cap=False)
    for i in range(3):
        m.box(-14+i*1.38, 5.18, 21, 1.12, 1.38, .78, EDGE, top="b6b4ad")
        m.column(-14+i*1.38, 5.18, 21.78, .42, .08, IRON, 10)
    if m.detail:
        for i in range(13):
            m.box(-17+i*1.6, -.73, 21, .036, 13.9, .035, "797773")
        for i in range(4):
            m.box(3.62, -7.38+i*.43, 21, .34, .28, 4.62, EDGE)
        for y in (-4.8, -2.66):
            for a, b in ((4.68, 6.82), (6.82, 4.68)):
                m.beam((a,y,25.32), (b,y,26.33), .045, IRON)
        for i in range(3):
            m.box(11.89, 2+i*1.25, 27.96, .13, .92, 1.45, IRON)
            for j in range(6):
                m.box(11.81, 2+i*1.25, 28.07+j*.22, .08, .9, .07, EDGE)
