"""The Burnett corner at Ninth and West 22nd, in block-aligned metres."""
from art import brick, glass, metal, room_window

PLACE = dict(name="198 Ninth Avenue", at=[-74.00145161, 40.74581078],
             angle=-28.77, group="building", view=[-2, -1, 7, 20.29, 50, 72],
             detail=52, replace=[[0, 0, 3, 3]])

W, E, S, N = -11.379, 11.379, -3.847, 3.847
iron = metal("242629")
wood = "413132"
coping = "b9afa0"
masonry = brick("aa5841")


def sash(m, wall, s, z, h, blind=False):
    wall.panel(s, z-.06, 1.27, h+.12, "4b3029")
    wall.panel(s, z, 1.12, h, brick("914736") if blind else
               room_window("536470", *wall.pt(s, z)), .065)
    wall.box(s, z+h, 1.43, .18, .18, "674239", .06)
    wall.box(s, z-.12, 1.34, .22, .12, "ae8871", .06)
    if m.detail:
        wall.box(s, z+h+.16, 1.51, .26, .06, "996955", .08)
        if not blind:
            for ds in (-.55, .55):
                wall.panel(s+ds, z, .06, h, "392e2a", .09)
            wall.panel(s, z+.49*h, 1.13, .068, wood, .10)
            wall.panel(s, z+h-.15, 1.09, .14, "a89880", .095)


def shop(m, front, side):
    # Deep central door between paneled display cases, short return on 22nd.
    for w, span, cases, lamps in (
        (front, 7.68, [(1.54, 2.6), (6.15, 2.57)], [.5, 2.1, 3.84, 5.58, 7.18]),
        (side, 1.86, [(1.04, 1.34)], [1.03])):
        for s, width in cases:
            w.box(s, .15, width+.24, .16, 2.62, wood, .07)
            w.panel(s, .78, width, 1.85, glass("354448"), .17)
            w.panel(s, 1.96, width, .68, "886342", .195)
            if m.detail:
                for j in range(6):
                    w.panel(s, 2+j*.11, width, .024, "ac8557", .21)
                for sign in (-1, 1):
                    w.panel(s+sign*width/4, .26, width*.46, .36, "644c40", .18)
                    w.panel(s+sign*width/4, .30, width*.42, .28, wood, .21)
        w.box(span/2, 2.77, span, .24, 1.41, wood, .085)
        for s, width in cases + ([(3.845, 1.62)] if w is front else []):
            w.panel(s, 2.94, width, .56, "eee1c9", .225)
        for z in (2.76, 3.63, 4.14):
            w.box(span/2, z, span, .37, .085, "30282a", .11)
        for s in lamps if m.detail else ():
            copper = metal("e36a30")
            m.beam(w.pt(s, 3.93, .19), w.pt(s, 4.13, .48), .035, copper)
            m.beam(w.pt(s, 4.13, .48), w.pt(s, 3.9, .63), .032, copper)
            m.column(*w.pt(s, 3.74, .63), .143, .18, copper, 8, .042)
    front.box(7.55, .04, .26, .34, 3.61, "a17b59")
    front.box(3.847, 0, 1.72, .76, .16, coping, -.29)
    front.panel(3.847, .16, 1.7, 2.61, wood, -.59)
    for s in (3.44, 4.25):
        front.panel(s, .43, .64, 2.18, glass("34383c"), -.55)
        front.box(s, 1.02, .04, .07, .62, coping, -.47)
    side.box(12.32, .02, 1.87, .22, 3.64, "805043", .025)
    side.panel(12.32, .16, 1.42, 3.19, wood, .17)
    side.panel(12.32, 2.77, 1.2, .45, glass("546165"), .2)
    side.box(12.32, 3.56, 2.16, .43, .17, "ba9173", .1)
    for s in (11.98, 12.66):
        side.panel(s, .84, .53, 1.68, glass("34424b"), .21)
    for s in (4.08, 7.55, 15.88):
        sash(m, side, s, .98, 2.12)
    side.panel(20.8, .12, 1.35, 2.59, "56423a")
    side.box(20.8, 2.72, 1.62, .22, .15, coping, .05)


def escape(m, w):
    for i, z in enumerate((4.55, 8.02, 11.42)):
        w.box(4.93, z, 4.18, 1.08, .13, iron, .56)
        w.box(4.93, z+1.11, 4.23, .07, .07, iron, 1.08)
        for j in range(23 if m.detail else 7):
            w.box(2.86+4.14*j/(22 if m.detail else 6), z+.13, .039, .05, 1, iron, 1.08)
        for s in (2.87, 6.99):
            w.box(s, z+1.11, .06, 1.03, .07, iron, .55)
            m.beam(w.pt(s, z-.58), w.pt(s, z, 1), .05, iron)
        if i < 2:
            rise = (3.47, 3.4)[i]
            for d in (.37, .94):
                m.beam(w.pt(3.23, z+.11, d), w.pt(5.57, z+rise, d), .079, iron, 4)
            if m.detail:
                for j in range(1, 13):
                    w.box(3.23+.18*j, z+rise*j/13, .21, .61, .054, iron, .66)
    for s in (6.1, 6.54):
        w.box(s, 2.95, .052, .06, 2.76, iron, 1.15)
    for j in range(9):
        w.box(6.32, 3+j*.31, .45, .05, .04, iron, 1.15)


def build(m):
    front, side = m.wall((W, N), (W, S)), m.wall((W, S), (E, S))
    base = [(W, S), (E, S), (E, N), (W, N), (W, .85),
            (W+.63, .85), (W+.63, -.85), (W, -.85)]
    main = [(W, S), (7.54, S), (7.54, -.81), (4, -.81), (4, N), (W, N)]
    lower = [(7.54, S), (E, S), (E, N), (4, N), (4, -.81), (7.54, -.81)]
    m.prism(base, 0, 2.77, brick("934734"), cap=False)
    m.prism([(W,S), (E,S), (E,N), (W,N)], 2.77, 6.8, masonry, cap=False)
    m.cap(lower, 6.8, "948e83")
    m.prism(main, 6.8, 14.74, masonry, "c4bfb3")
    shop(m, front, side)
    rear = m.wall((4, -.81), (4, N))
    for z, h in ((4.94, 2.26), (8.39, 2.14), (11.76, 1.86)):
        for s in (1.36, 3.84, 6.32):
            sash(m, front, s, z, h)
        for i, s in enumerate((2.74, 6.15, 9.56, 12.32, 16.69)):
            sash(m, side, s, z, h, i in (0, 2))
        if z > 7:
            for s in (1.12, 3.48):
                sash(m, rear, s, z, h)
    for s, z in ((1.36, 4.96), (1.36, 8.41), (6.32, 11.78)):
        front.box(s, z, .8, .44, .36, "a49a89", .2)
        front.panel(s, z+.04, .66, .26, iron, .44)
    escape(m, front)
    for w, length, count in ((front, 7.69, 10), (side, 18.92, 23)):
        for z, d, h, tint in ((14, .2, .14, "704635"), (14.14, .13, .41, "845541"),
                              (14.55, .46, .16, "533931"), (14.71, .54, .14, "946952")):
            w.box(length/2, z, length, d, h, tint, d*.47)
        for j in range(count) if m.detail else ():
            w.box((j+.5)*length/count, 14.13, .24, .38, .42, "644235", .2)
    for ring, height in ((main, 14.74), (lower, 6.8)):
        for w in m.walls(ring):
            w.box(w.length/2, height, w.length, .17, .24, "917366", -.09, coping)
    # Small roof access, flashing, flues and condensers on the inside elbow.
    m.box(-3.1, -2.35, 14.74, 3.22, 2.04, 1.74, "a19a86")
    m.box(-3.1, -2.35, 16.48, 3.39, 2.18, .12, "d8d5c8")
    m.box(-3.1, -2.35, 16.6, 1.39, .69, .09, glass("59676a"))
    for x in (-7.5, 1.95):
        m.box(x, 3.39, 14.74, 1.08, .64, .88, masonry)
        m.box(x, 3.39, 15.62, 1.18, .75, .12, coping)
        for dx in (-.27, .27):
            m.column(x+dx, 3.39, 15.74, .15, .38, iron, 7)
    for x in (5.1, 6.5, 7.9):
        m.box(x, 2.57, 6.8, 1.16, 1.39, 1, "b5aea0")
        m.column(x, 2.57, 7.8, .42, .09, iron, 10)
    m.box(9.5, .54, 6.8, .82, 4.98, .55, metal("a69f90"))
    m.box(8.82, 2.6, 6.8, .55, .77, .55, metal("ada998"))
