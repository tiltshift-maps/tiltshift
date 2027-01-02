"""The joined Fitzroy houses. Local north faces West 23rd."""
from math import cos, sin, pi
from art import glass, metal, brick, room_window

PLACE = dict(name="430–432 West 23rd Street", at=[-74.00269016, 40.74680406],
             angle=-29.06, group="building", view=[0, 7.6, 11.4, 20.53, 48, -161], frame=320,
             replace=[[0, 0, 2, 2]])

F = 10.817
stone, relief, edge = "ede3d3", "cbbca6", "f7eddd"
iron, sash = metal("393435"), "332826"
bays = (4.24, 2.59, .95, -.85, -2.55, -4.23)


def opening(m, wall, i, floor, sill, spring, rise):
    x = bays[i]
    s = 5.11-x
    base = floor == 0
    door = base and i in (0, 4)
    w = 1.28 if base else 1.03
    h = spring-sill
    pane = room_window(("59717a", "506578", "69797e")[(i+floor)%3], x, F+.09, sill)
    wall.panel(s, sill, w, h, sash, .064)
    wall.panel(s, sill+.09, w-.16, h-.09, "784833" if door else pane, .09)
    if door:
        for dx in (-.24, .24):
            wall.panel(s+dx, sill+.78, .39, h-1, glass("41505b"), .12)
            wall.panel(s+dx, sill+.15, .39, .48, "593525", .12)
        wall.box(s, spring-.12, 1.34, .2, .12, "94613f", .13)
    elif m.detail:
        wall.panel(s, sill, .045, h, sash, .122)
        for fraction in ((.32, .66) if floor == 1 else (.53,)):
            wall.panel(s, sill+h*fraction, w, .065, sash, .123)
    # Elliptic fanlights below, low segmental hoods on the three upper tiers.
    n = (12 if base else 8) if m.detail else 4
    def arc(j, grow, out):
        a = pi*j/n
        return wall.pt(s+(w/2+grow)*cos(a), spring+(rise+grow)*sin(a), out)
    for j in range(n):
        m.tri(wall.pt(s, spring, .09), arc(j, 0, .09), arc(j+1, 0, .09),
              glass("514e45") if door else pane)
        for inner, outer, depth, tint in [(-.06, .015, .112, sash),
                                          (.015, .145, .16, relief)]:
            m.quad(arc(j, inner, depth), arc(j, outer, depth),
                   arc(j+1, outer, depth), arc(j+1, inner, depth), tint)
        if m.detail:
            m.quad(arc(j, .145, .16), arc(j, .145, .032),
                   arc(j+1, .145, .032), arc(j+1, .145, .16), edge)
            if not base:
                m.quad(arc(j, .11, .2), arc(j, .17, .2),
                       arc(j+1, .17, .2), arc(j+1, .11, .2), edge)
    if base:
        wall.box(s, spring+rise+.02, .21, .22, .31, edge, .12)
        if m.detail:
            for side in (-1, 1):
                wall.box(s+side*.705, sill, .13, .14, h, relief, .09)
            wall.panel(s, spring-.03, w, .065, sash, .14)
    else:
        wall.box(s, sill-.11, 1.3, .25, .11, relief, .09)
        if m.detail:
            for side in (-1, 1):
                wall.box(s+side*.59, spring-.27, .12, .19, .29, relief, .1)
                wall.box(s+side*.59, spring-.12, .16, .25, .11, edge, .12)
            if floor == 1:
                for j in range(10):
                    wall.panel(s-.495+.11*j, sill, .032, .55, iron, .23)
                for z in (.07, .48, .56):
                    wall.box(s, sill+z, 1.13, .055, .04, iron, .23)


def build(m):
    box = m.box
    wall = m.wall((5.11, F), (-5.11, F))
    # Four CityGML bands, with a single continuous base.
    box(0, 0, 0, 10.22, 2*F, 14, brick("a57f6b"), top="93857c", bottom=False)
    box(0, 1.0085, 14, 10.22, 19.617, 4.1, "b6a490", top="b89d83", bottom=False)
    box(0, 2.71, 18.1, 10.22, 6.16, 3.85, "dfd7c9", top="eeeae0", bottom=False)
    box(0, 8.3035, 18.1, 10.22, 5.027, .1, "d3c9ba", bottom=False)
    wall.panel(5.11, 0, 10.22, 5.61, "958979", .014)
    wall.panel(5.11, 5.61, 10.22, 12.08, stone, .014)
    if m.detail:
        for j in range(12):
            wall.panel(5.11, j*.46, 10.22, .429, "d8cbb9", .035)
    for z, depth, height, tint in [(1.7, .21, .13, relief), (5.52, .24, .16, edge),
                                   (17.3, .32, .17, iron), (17.47, .47, .51, "4b403a"),
                                   (17.98, .85, .22, iron)]:
        wall.box(5.11, z, 10.22, depth, height, tint, depth*.4)
    if m.detail:
        for j in range(32):
            wall.box(.15+.32*j, 17.62, .135, .27, .36, iron, .41)
    for i, x in enumerate(bays):
        for floor, row in enumerate(((1.84, 4.43, .65), (5.97, 9.2, .18),
                                     (10.52, 13.06, .17), (14.36, 16.56, .14))):
            opening(m, wall, i, floor, *row)
        if i in (0, 4):
            box(x, F+.52, 0, 1.53, 1.04, 1.84, "a18170")
            for j in range(9):
                box(x, F+1.17+j*.26, 0, 1.53, .26, 1.656-.184*j, "b79986")
            for side in (-.72, .72):
                m.beam((x+side,F+.95,2.74),(x+side,F+3.38,.93),.045,iron)
                for j in range(10 if m.detail else 2):
                    u = j/(9 if m.detail else 1)
                    box(x+side, F+.95+2.43*u, 1.79-1.81*u, .055,.055,1,iron)
        else:
            wall.panel(5.11-x,.24,.86,1.05,glass("394149"))
    rear = m.wall((-5.11,-F),(5.11,-F))
    for i,x in enumerate(bays):
        for z in (1.1, 5.4, 9.8):
            rear.panel(5.11+x,z,1.1,2.25,room_window("59707a",x,-F,z))
            if m.detail:
                rear.box(5.11+x,z-.1,1.26,.19,.1,relief)
                rear.panel(5.11+x,z+1,.99,.06,sash,.07)
        for y,z in ((-8.8,14.72),(-.37,18.53)):
            back = m.wall((-5.11,y),(5.11,y))
            base = 18.15 if y > -1 and i in (2,3) else z
            back.panel(5.11+x,base,1.39,z+2.64-base,sash)
            back.panel(5.11+x,base+.06,1.24,z+2.50-base,room_window("4b6270",x,y,z),.065)
            if m.detail:
                back.panel(5.11+x,z+1.98,1.29,.07,sash,.09)
                back.panel(5.11+x,base,.05,z+2.6-base,sash,.09)
    # High glazing on the setback and two capped vents behind the cornice.
    upper = m.wall((5.11,5.79),(-5.11,5.79))
    for x in (-3.14, 0, 3.14):
        upper.panel(5.11-x,20.24,2.43,.93,"857f77")
        upper.panel(5.11-x,20.32,2.28,.77,glass("607580"),.07)
        if m.detail:
            for dx in (-.38,.38):
                upper.panel(5.11-x+dx,20.32,.055,.77,edge,.1)
    box(0,5.79,21.78,10.22,.24,.17,"c2b8aa")
    for x in (-3.93, 1.74):
        m.column(x,7.44,18.2,.13,.87,metal("867d76"),8)
        m.column(x,7.44,19.07,.19,.12,iron,8)
    # Planted rear terrace and low roof lights.
    for x in (-3.25, .1, 3.36):
        box(x,2.75,21.95,1.18,1.68,.15,"aca697",top=glass("657278"))
    for x in (-4.94,4.94):
        box(x,-4.58,18.1,.16,8.43,.46,"aea399")
        box(x,2.71,21.95,.16,6.16,.15,"d5cabe")
        for y in (-7.5,-5.5,-2.6):
            box(x*.9,y,18.1,.62,1.54,.47,"825d48")
            box(x*.9,y,18.57,.67,1.41,.54,"647248")
    for z in (18.34,19.14):
        box(0,-8.69,z,10.14,.06,.06,iron)
    for j in range(17):
        box(-5+.625*j,-8.69,18.1,.046,.05,1.06,iron)
