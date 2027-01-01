"""Livingston Street row, with the shop facing local north."""
from art import brick, glass, metal, room_window

L, R = -2.9453, 2.9455
A, B = (L, -9.3903), (R, -9.394)
C, D = (R, 9.3904), (L, 9.394)
STEP = -3.18
PLACE = dict(name="228 Livingston Street", at=[-73.98508659, 40.68916276],
             angle=-26.71363, group="building", view=[0, 8.7, 8.1, 20.95, 57, -146],
             replace=[[0, 0, 1.6, 2]], buildingCut=[[(L, -9.39), (-2.35, -9.39),
                                                    (-2.35, 8.65), (L, 8.65)]])

iron = metal("282930")
bronze = metal("716961")
pine = metal("206248")
leaf = metal("419469")
clay = "b46952"
rust = "8f4839"


def street(m, w):
    # From the east pier past the stair door to the shop window.
    w.panel(2.945, .02, 5.86, 7.82, iron, .04)
    w.panel(.83, .1, 1.04, 2.66, "494746", .08)
    w.panel(.83, .29, .86, 2.32, glass("706455"), .11)
    for i, (s, width) in enumerate(((2.15, 1.26), (3.44, 1.22), (4.99, 1.77))):
        w.panel(s, .22, width-.09, 2.54, room_window("435457", *w.pt(s, .22)), .09)
        if m.detail:
            w.panel(s, 2.35, width-.08, .065, iron, .13)
            w.panel(s, .31, width-.08, .09, bronze, .13)
            if i < 2:
                w.box(s+.47, .83, .035, .08, .48, bronze, .18)
    # Deep grey sign cabinet, slim rails and individual hooded lamps.
    w.box(2.945, 3.03, 5.87, .74, 1.11, metal("55565d"), .37)
    w.box(2.945, 4.12, 5.88, .8, .065, metal("a49e93"), .4)
    w.box(2.945, 2.96, 5.86, .66, .08, iron, .33)
    if m.detail:
        for s in (.26, .41, 1.41, 2.795, 4.08, 5.74):
            w.box(s, .03, .067, .11, 2.9, iron, .125)
        w.box(.194, 1.31, .135, .085, .32, bronze, .135)
        w.box(.83, .95, .88, .062, .055, iron, .17)
        for s in (.35, 2.94, 5.5):
            w.box(s, 4.19, .048, .47, .05, iron, .74)
            w.box(s, 4.16, .24, .16, .09, iron, .96)
            w.panel(s, 4.17, .19, .046, "e9d6a7", 1.05)
    # Upper commercial display beneath the brownstone.
    for i, s in enumerate((1.15, 2.945, 4.74)):
        w.panel(s, 4.37, 1.61, 2.88, room_window("635861", *w.pt(s, 4.37)), .09)
        w.box(s, 4.32, 1.65, .19, .095, bronze, .11)
        if m.detail:
            w.panel(s, 6.68, 1.62, .07, iron, .14)
            for t in (-.84, .84):
                w.box(s+t, 4.25, .08, .17, 3.14, iron, .14)
    w.box(2.945, 7.4, 5.87, .31, .37, metal("433b3c"), .16)
    w.box(2.945, 7.78, 5.88, .39, .11, bronze, .2)

    for z, h in ((8.05, 2.65), (11.68, 2.36)):
        for s in (1.02, 2.945, 4.87):
            w.panel(s, z-.07, 1.18, h+.14, rust, .04)
            w.panel(s, z, 1.01, h, iron, .08)
            w.panel(s, z+.1, .86, h-.2, room_window("627581", *w.pt(s, z)), .11)
            w.panel(s, z+h*.54, .94, .079, iron, .15)
            w.box(s, z+h, 1.47, .22, .25, clay, .12)
            w.box(s, z-.16, 1.42, .34, .15, clay, .17)
            if m.detail:
                for sign in (-1, 1):
                    w.box(s+sign*.59, z, .15, .14, h, clay, .09)
                    w.box(s+sign*.55, z-.29, .14, .23, .13, rust, .12)
                w.box(s, z+h+.25, 1.51, .26, .063, "c67c63", .14)
                w.box(s, z+h-.04, .19, .27, .29, "ad5c46", .15)
    for s in (1.98, 3.91):
        for z in (11.36, 14.62):
            w.box(s, z, .125, .085, .125, rust, .065)

    for z, depth, height, paint in ((14.93, .27, .11, pine), (15.04, .18, .76, pine),
                                     (15.8, .46, .16, leaf), (15.96, .62, .14, pine),
                                     (16.1, .67, .10, leaf)):
        w.box(2.945, z, 5.89, depth, height, paint, depth/2)
    for i in range(14):
        s = .17+i*.427
        w.box(s, 15.18, .14, .19, .62, leaf, .27)
        if m.detail:
            w.box(s, 15.55, .176, .22, .25, pine, .39)
            w.box(s, 15.68, .21, .22, .12, leaf, .43)
            w.box(s, 15.11, .105, .13, .07, leaf, .245)


def build(m):
    e, f = (L, STEP), (R, STEP)
    masonry = brick("a75743")
    # Continuous lower shell and a separate high tier without internal side faces.
    m.prism([A, B, C, D], 0, 10.8, masonry, cap=False)
    m.cap([A, B, f, e], 10.8, "827b73")
    m.prism([e, f, C, D], 10.8, 15.88, masonry, cap="766d68")
    street(m, m.wall(C, D))
    for wall, levels in ((m.wall(A, B), (1.2, 4.78, 8.24)), (m.wall(e, f), (11.84,))):
        for z in levels:
            for s in (1.16, 2.94, 4.72):
                wall.panel(s, z, .97, 1.96, iron)
                wall.panel(s, z+.08, .83, 1.78, room_window("58656b", *wall.pt(s, z)), .076)
                if m.detail:
                    wall.panel(s, z+.98, .89, .058, iron, .116)
                    wall.box(s, z-.115, 1.14, .21, .11, "c08b70", .09)
    for x in (-2.855, 2.855):
        m.box(x, 3.1, 15.88, .17, 12.55, .29, rust, top="b19680")
        m.box(x, -6.29, 10.8, .17, 6.18, .18, rust, top="b19680")
    m.box(0, STEP+.09, 15.88, 5.53, .18, .23, rust)
    # Pale seams, low service covers and a small vent on the lower return.
    for i in range(8):
        m.box(0, -2.62+i*1.52, 15.88, 5.49, .085, .04, "afa499")
    for x, y in ((-1.51, -1.75), (1.44, 6.61)):
        m.box(x, y, 15.885, .79, 1.02, .17, bronze, top="bab2a4")
    m.box(-1.88, -5.21, 10.8, .68, .69, .58, bronze)
    m.column(-1.88, -5.21, 11.38, .21, .33, metal("928e87"), 8)
