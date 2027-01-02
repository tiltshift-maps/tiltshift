"""Jay Street shop with a shallow false gable and bow braces."""
from math import pi, cos, sin
from art import brick, glass, metal, room_window

PLACE = dict(name="385 Jay Street", at=[-73.98707447, 40.69204174],
             angle=-2.625, group="building", replace=[[0, 0, 3, 2]],
             view=[-7, 0, 6.7, 20.95, 59, 74], detail=55)


def build(m):
    # North edge fitted to the existing corner building. South is the
    # common footprint line with 387, including the street-end reveal.
    nw, sw = (-7.908, 3.067), (-7.908, -3.123)
    se, ne = (7.909, -3.123), (7.909, 3.147)
    f = m.wall(nw, sw)
    mid = f.length / 2
    cream = brick("e6dbb9")
    timber, edge = "783e47", "512f39"
    iron, frame = metal("35343b"), "464047"
    m.prism([sw, se, ne, nw], 0, 12.49, brick("a68771"), "d3d0c6")
    f.panel(mid, 0, f.length, 12.49, cream, .012)

    # Separate stair entrance at left, shop door to right of display.
    f.box(mid, 0, 6.15, .16, 4.07, iron, .07)
    for i, (s, width) in enumerate(((.68, .99), (2.08, 1.48),
                                     (3.65, 1.48), (5.25, 1.4))):
        tint = room_window("5d767c", *f.pt(s, .18))
        f.panel(s, .18, width, 2.16, tint, .17)
        f.panel(s, 2.41, width, .36, glass("779397"), .17)
        if m.detail:
            f.box(s, .06, width, .08, .12, "918785", .16)
            f.panel(s, 2.34, width, .07, "b2aba1", .186)
            if i in (0, 3):
                f.box(s-.30, .88, .046, .13, .57, metal("ded3ba"), .222)
                for j in (-1, 1):
                    f.panel(s+j*(width/2-.035), .18, .07, 2.16, "aca095", .19)
    f.box(.68, 2.85, 1.15, .43, 1.12, "f1e6cf", .31)
    f.box(3.68, 2.84, 4.76, .49, 1.15, iron, .36)
    if m.detail:
        f.box(3.68, 2.82, 4.8, .54, .065, frame, .37)
        f.box(1.31, 3.16, .14, 1.32, .72, iron, .78)
        f.box(1.31, 3.92, .09, 1.33, .08, frame, .78)

    # Wide glazed screens with a mullion between each pair of sashes.
    for z, h in ((4.14, 2.46), (8.0, 2.72)):
        f.box(mid, z-.07, 5.03, .14, h+.14, frame, .06)
        for i in range(4):
            s = mid+(i-1.5)*1.21
            tint = room_window(("51626a", "697881", "55656c", "65727b")[i],
                               *f.pt(s, z))
            f.panel(s, z, 1.09, h, tint, .15)
            f.panel(s, z+h*.5, 1.09, .08, iron, .17)
            if m.detail:
                f.box(s-.605, z, .095, .12, h, iron, .135)
                f.panel(s, z+h-.11, 1.08, .1, "908982", .18)
        if m.detail:
            f.box(mid+2.42, z, .095, .12, h, iron, .135)
            f.box(mid, z-.115, 5.14, .3, .09, edge, .125)
    f.box(mid, 6.62, 5.93, 1.14, 1.24, "e9d7b8", .56)
    f.box(mid, 7.74, 5.96, 1.2, .17, timber, .58)
    if m.detail:
        for i in range(5):
            f.box(mid+(i-2)*1.34, 6.54, .081, 1.1, .081, iron, .55)
        for s in (.24, 5.95):
            m.beam(f.pt(s, 6.05), f.pt(s, 6.64, .98), .036, iron)

    # Plaster tympanum, projecting rake boards, curved timber spandrels.
    f.panel(mid, 10.8, 4.96, 1.68, "eedebb", .04)
    f.box(mid, 10.76, 5.1, .28, .19, edge, .13)
    f.box(mid, 10.94, .17, .16, 2.86, timber, .115)
    for side in (-1, 1):
        def pt(u, z, d):
            return f.pt(mid+side*u, z, d)

        # Gable returns into the roof behind the parapet.
        for d in (.085, -.65):
            m.tri(pt(0, 12.46, d), pt(1.86, 12.46, d), pt(0, 13.91, d), "eadcbc")
        m.quad(pt(0, 13.91, -.65), pt(1.86, 12.46, -.65),
               pt(1.86, 12.46, .085), pt(0, 13.91, .085), edge)
        m.quad(pt(0, 14.05, .56), pt(3.04, 11.68, .56),
               pt(3.04, 11.39, .56), pt(0, 13.76, .56), timber)
        for z in (14.05, 13.76):
            m.quad(pt(0, z, .56), pt(3.04, z-2.37, .56),
                   pt(3.04, z-2.37, -.1), pt(0, z, -.1), edge)
        m.quad(pt(3.04, 11.68, -.1), pt(3.04, 11.68, .56),
               pt(3.04, 11.39, .56), pt(3.04, 11.39, -.1), timber)
        for u, h in ((1.37, 1.99), (2.44, 1.15)):
            f.box(mid+side*u, 10.93, .11, .14, h, timber, .106)
        n = 10 if m.detail else 4
        def bow(i, r):
            a = pi*i/(2*n)
            return pt(1.39-r*cos(a), 10.93+1.34*r*sin(a), .153)
        for i in range(n):
            m.quad(bow(i, 1.23), bow(i, 1.38),
                   bow(i+1, 1.38), bow(i+1, 1.23), timber)
        if m.detail:
            m.beam(pt(0, 13.73, .39), pt(2.59, 11.71, .39), .058, frame)

    # Pale membrane, parapet copings and a rear service enclosure.
    for a, b in ((sw, se), (se, ne), (ne, nw)):
        w = m.wall(a, b)
        w.box(w.length/2, 12.48, w.length, .15, .22, "afa69a", -.08)
    m.box(5.45, 1.35, 12.47, 3.57, 2.82, 1.19, brick("988377"))
    m.box(5.45, 1.35, 13.66, 3.72, 2.97, .13, "bfb9ad")
    for x, y, size in ((-1.46, 1.82, .91), (2.88, -.83, 1.19), (5.42, -1.5, .98)):
        m.box(x, y, 12.48, size+.19, size+.19, .15, iron)
        m.box(x, y, 12.63, size, size, .55, metal("989998"))
        if m.detail:
            m.column(x, y, 13.18, .36*size, .06, iron, 12)
            m.column(x, y, 13.24, .12, .04, "b8b8ac", 8)
            for i in range(4):
                m.box(x, y-size/2, 12.72+.106*i, size*.81, .045, .05, frame)
    if m.detail:
        for x in (-6, -3, 0, 3):
            m.box(x, -.08, 12.487, .04, 5.81, .018, "bdbbb4")
        for y in (-2.58, 2.51):
            m.column(1.27, y, 12.48, .113, .64, iron)
