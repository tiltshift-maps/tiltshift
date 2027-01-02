"""Seamen's House, later Bayview. Local x follows West 20th toward the High Line."""
from art import brick, metal, glass, room_window

PLACE = dict(name="Former Bayview Correctional Facility", group="building",
             at=[-74.00751343, 40.74642173], angle=-28.7,
             view=[-5, 4, 15, 18.55, 57, 147], replace=[[0, 0, 3, 3]],
             buildingCut=[[(25.71, -14.77), (25.839, -14.77),
                           (25.955, 3.778), (25.992, 13.82), (25.71, 13.82)]])

# Survey vertices clockwise from the northeast corner.
NE, K, SE, L, M, SW, W, C, N = (
    (25.994, 13.828), (25.957, 3.778), (25.841, -14.780),
    (16.021, -14.719), (-17.638, -14.512), (-20.555, -14.494),
    (-30.153, 8.520), (-28.049, 11.100), (-26.619, 13.790))
buff = brick("ad8670")
rust = brick("926957")
shade = brick("865e4f")
stone = "caba9f"
cream = "eed7ad"
slate = "494950"
iron = metal("353c45")
tile = "50838a"


def north(x):
    return x, N[1]+(x-N[0])*.038/52.613


def opening(m, w, s, z, width, height, split=False):
    assert width > .38 and height > .5
    tint = room_window("374956" if split else "40505b", *w.pt(s, z))
    if m.detail:
        w.panel(s, z-.08, width+.18, height+.17, "322d2e", .086)
        w.panel(s, z-.14, width+.27, .11, stone, .136)
        w.panel(s, z+height*.62, width, .067, iron, .156)
        if split:
            w.panel(s, z, .075, height, iron, .168)
    w.panel(s, z, width, height, tint, .12)


def dormitory(m, w, bays, tower=False):
    # Recessed brick strips, narrow individual rooms, and tall common rooms below.
    pitch = (w.length-.95)/bays
    top = 32.4 if tower else 29
    w.panel(w.length/2, 0, w.length, .96, stone)
    w.panel(w.length/2, 9.02, w.length, .24, stone, .17)
    w.panel(w.length/2, top-.28, w.length, .28, cream, .16)
    for i in range(bays):
        s = .475+(i+.5)*pitch
        w.panel(s, 9.31, 1.43, top-9.7, shade, .044)
        if m.detail:
            for sign in [-1, 1]:
                w.box(s+sign*.775, 9.38, .115, .18, top-9.75, buff, .056)
        for j in range(6):
            opening(m, w, s, 9.96+3.04*j, .94, 1.82)
        for z, h in [(12.02, .63), (24.22, .63), (27.32, 1.12)]:
            w.panel(s, z, 1.19, h, stone, .097)
            if m.detail:
                w.panel(s, z+.11, .76, h-.22, tile, .15)
                w.panel(s, z+.16, .31, h-.32, "d59b62", .19)
        if tower:
            w.arch(s, 29.1, 1.1, 2.3, glass("37444b"), .12, 6)
        if i % 2 == 0:
            opening(m, w, s, 1.38, 1.19, 2.42, True)
            if m.detail:
                for d in (-.42, -.21, .21, .42):
                    w.panel(s+d, 1.38, .055, 2.42, iron, .19)
        if i % 2 or bays == 3:
            w.arch(s, 4.94, 1.68, 3.47, stone, .058, 6)
            w.arch(s, 5.08, 1.38, 3.13, room_window("364753", *w.pt(s, 5)), .108, 6)
            if m.detail:
                w.panel(s, 5.08, .082, 3.1, iron, .16)
                w.panel(s, 7.47, 1.38, .082, iron, .18)
    if m.detail:
        w.box(w.length/2, 8.76, w.length-.05, .21, .14, cream, .08)


def entrance(m):
    # The two short facets carry a continuous ribbed stone portal.
    for w, sign in [(m.wall(N, C), -1), (m.wall(C, W), 1)]:
        origin = w.length if sign < 0 else 0
        def offset(d):
            return origin+sign*d
        w.panel(w.length/2, 0, w.length, 8.93, stone)
        w.panel(offset(.95), .14, 1.9, 4.04, "263341", .074)
        w.panel(offset(.88), .25, 1.74, 3.74, "254f83", .11)
        w.panel(offset(.56), 1.39, .69, 1.06, glass("273743"), .155)
        w.panel(offset(.94), 3.86, 1.87, .55, "5b91ac", .17)
        w.box(offset(1.19), 4.49, 2.38, .84, .22, stone, .34)
        w.arch(offset(.68), 4.76, 1.23, 2.98, glass("354654"), .09, 6)
        for d in (.08, .8, 1.55, 2.3):
            w.box(offset(d), 4.71, .075, .075, 1, iron, .708)
        w.box(offset(1.19), 5.71, 2.38, .11, .09, iron, .708)
        for j in range(3):
            w.box(offset(2.07+.33*j), .17, .19, .23, 8.67, cream, .09)
        w.panel(w.length/2, 9, 1.54, 19.65, shade)
        for j in range(6):
            opening(m, w, w.length/2, 9.96+3.04*j, .9, 1.82)
        w.panel(w.length/2, 28.72, w.length, .28, cream, .14)


def laundry(m, w):
    pitch = w.length/8
    w.panel(w.length/2, 0, w.length, 1, stone)
    for i in range(8):
        s = (i+.5)*pitch
        if i in (1, 4, 7):
            continue
        w.panel(s, 5.1, 1.26, 19.52, shade)
        for j in range(5):
            opening(m, w, s, 5.61+j*3.85, .89, 2.53, True)
            if j and m.detail:
                w.panel(s, 4.87+j*3.85, .83, .28, "c69570", .109)
    for i in (1, 2, 4, 5, 7):
        w.box(i*pitch, 4.88, .23, .19, 19.94, rust, .06)
    w.panel(w.length/2, 24.82, w.length, .28, stone)
    s = w.length*.56
    w.panel(s, .04, 5.8, 4.72, iron, .071)
    w.panel(s, .11, 5.2, 4.19, "656365", .112)
    if m.detail:
        for i in range(13):
            w.panel(s, .28+i*.31, 5.15, .052, iron, .155)
    opening(m, w, 1.38, 1.23, 1.11, 2.46)


def cage(m, w, z, depth, bays):
    # Two lines of uprights and transverse braces over the recreation roof.
    for i in range(bays+1):
        s = .6+(w.length-1.2)*i/bays
        for d in (-.55, -depth):
            w.box(s, z, .118, .118, 3.02, iron, d)
            if m.detail and i:
                a = s-(w.length-1.2)/bays
                m.wire(w.pt(a, z+.1, d), w.pt(s, z+2.9, d), .044, iron)
        if m.detail or i in (0, bays):
            w.box(s, z+2.89, .105, depth-.55, .1, iron, -(depth+.55)/2)
    for d in (-.55, -depth):
        w.box(w.length/2, z+3.02, w.length-1, .13, .15, iron, d)
        if m.detail:
            for j in range(1, 5):
                m.wire(w.pt(.6, z+j*.57, d), w.pt(w.length-.6, z+j*.57, d), .021, iron)


def build(m):
    # Low pool/gym roof inside the tall L and the east service range.
    m.prism([SW, M, L, SE, K, NE, N, C, W], 0, 8.9, buff, "676063")
    a, b, c = north(-19.7), north(-8.8), north(14.6)
    d, e, f = (-19.7, 4.68), (-8.8, 4.68), (14.6, 4.68)
    g = (-11.82, -14.548)
    m.prism([SW, M, g, d, a, N, C, W], 8.9, 29.4, buff, slate)
    m.prism([d, e, b, a], 8.9, 32.4, buff, "88756a")
    m.prism([e, f, c, b], 8.9, 28.9, buff, "987e70")
    m.prism([(14.6, -11.46), (25.862, -11.46), K, NE, c], 8.9, 25.1, rust, slate)
    m.prism([(9, -14.676), (14.6, -14.710), f, (10, 4.68),
             (10, -6.4), (11, -6.4), (11, -11), (9, -11)], 8.9, 28.9, rust, slate)
    m.prism([SW, M, g, (-14.5, -7.86), (-21.96, -10.96)], 29.4, 32.3, rust, slate)
    m.box(-13.91, 7.46, 32.4, 5.89, 5.42, 6.16, buff, top=False, bottom=False)
    m.box(-13.91, 7.46, 38.8-.24, 6.15, 5.68, .14, cream, top=stone)
    m.box(-13.91, 7.46, 38.7, 1.8, 1.65, .1, rust, bottom=False)
    for wall in m.walls([(-16.855, 4.75), (-10.965, 4.75),
                         (-10.965, 10.17), (-16.855, 10.17)]):
        for i in (-1, 0, 1):
            s = wall.length/2+i*1.43
            wall.panel(s, 34.32, 1.09, 2.36, shade)
            wall.panel(s, 34.51, .84, 1.98, iron, .086)
            if m.detail:
                for j in range(6):
                    wall.panel(s, 34.64+j*.31, .84, .095, "827977", .13)
        if m.detail:
            wall.panel(wall.length/2, 37.62, wall.length, .22, stone)
    for i in range(3):
        m.box(16.35+i*3.4, -2+i*1.52, 25.1, 1.49, 1.46, .73, "827d78", top=iron, bottom=False)
    dormitory(m, m.wall(W, SW), 11)
    dormitory(m, m.wall(a, N), 3)
    dormitory(m, m.wall(b, a), 5, True)
    dormitory(m, m.wall(c, b), 11)
    laundry(m, m.wall(NE, c))
    entrance(m)
    for u, v, n, rows in [(d, e, 5, 6), (e, (10, 4.68), 9, 6),
                          (g, d, 8, 6), ((10, 4.68), (10, -6.4), 4, 5)]:
        wall = m.wall(u, v)
        for j in range(rows):
            for i in range(n):
                opening(m, wall, wall.length*(i+.5)/n, 9.96+3.04*j, .9, 1.82)
    cage(m, m.wall(W, (-21.96, -10.96)), 29.4, 5.1, 10)
    cage(m, m.wall(c, b), 28.9, 7.4, 11)
