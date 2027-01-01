"""491–493 Broadway and its narrow return at 446 Broome Street."""
from math import cos, sin, pi
from art import ashlar, brick, metal, room_window

# Long axis points out towards Broadway. The survey anchor lies in the notch.
PLACE = dict(name="491 Broadway", at=[-74.00004374, 40.72210654],
             angle=-33.494096, group="building", view=[4, -1, 25, 18.85, 63, -29],
             detail=75, replace=[[0, 0, .65, .65]],
             buildingCut=[[(-16.84, 4.68), (20.047, 4.68),
                           (20.047, 5.38), (-16.288, 5.389)]])

plan = [(20.047, -4.196), (20.047, 5.396), (-16.288, 5.396),
        (-18.507, 2.69), (-18.507, -9.666), (-10.771, -9.668),
        (-10.771, .705), (-.592, .703), (-.592, -4.191), (9.205, -4.193)]
sand = ashlar("cba88c")
cream = "e5c6a6"
buff = "d5b393"
shade = "956e56"
iron = metal("333539")
copper = metal("527572")
reveal = "463936"
levels = [0, 5.5, 10.5, 14.7, 18.8, 22.9, 27, 31.1, 35.2, 39.3, 43.4, 47]


def opening(w, s, z, width, h, arch=False, split=False, small=False):
    pane = room_window("546579" if small else "486075", *w.pt(s, z))
    draw = w.arch if arch else w.panel
    draw(s, z, width, h, reveal, .055)
    draw(s, z+.12, width-.24, h-.24, pane, .083)
    if split:
        w.panel(s, z, .13, h, iron, .11)
    if w.model.detail:
        w.panel(s, z+h*.55, width-.15, .074, iron, .135)
        if small:
            w.panel(s, z-.09, width+.16, .12, "b99980", .12)
        else:
            w.box(s, z-.13, width+.22, .28, .15, cream, .13)
            for side in [-1, 1]:
                w.box(s+side*(width/2+.066), z, .13, .16, h, buff, .1)


def pediment(w, s, z, width, dark=False):
    color = iron if dark else cream
    w.box(s, z, width, .45, .16, color, .21)
    def peak(d, out, paint):
        w.model.tri(w.pt(s-width/2+d, z+.15, out), w.pt(s+width/2-d, z+.15, out),
                    w.pt(s, z+.65-d*.45, out), paint)
    peak(0, .42, color)
    if w.model.detail:
        peak(.32, .45, copper if dark else shade)
        for side in (-1, 1):
            w.model.beam(w.pt(s+side*width/2, z+.16, .42),
                         w.pt(s, z+.68, .42), .085, color, 4)


def street(w, broad):
    m = w.model
    L = w.length
    c = L/2
    # Stone cladding, rusticated double base and metal-lined shop.
    w.panel(c, 0, L, 47, sand, .024)
    w.panel(c, 47, L, 4.9, copper, .025)
    w.panel(c, .1, L-.74, 5.22, iron, .04)
    if broad:
        opening(w, 1.31, .12, 1.52, 3.34)
        opening(w, 1.31, 3.57, 1.55, 1.64, True)
        for x in (.38, 2.24):
            w.box(x, 0, .44, .34, 5.4, buff, .16)
        for i in range(4):
            opening(w, 3.41+i*1.65, .24, 1.61, 4.65)
        w.box(5.87, 3.59, 6.76, .45, .42, iron, .2)
    else:
        for x in (1.54, c, L-1.54):
            opening(w, x, .16, 2.11, 4.9)
            w.panel(x, 3.22, 2.13, .35, iron, .17)
    if m.detail:
        for i in range(15):
            w.panel(c, 5.49+i*.61, L, .048, shade, .045)
        for x in (.19, L-.19):
            w.box(x, .1, .38, .23, 10.4, buff, .1)
    for i, z in enumerate(levels[1:], 1):
        if i == 11:
            for x in (1.57, c, L-1.57):
                w.box(x, z, 2.18, .48, 3.45, iron, .18)
                w.panel(x, z+.27, 1.55, 2.77, room_window("526776", *w.pt(x, z)), .45)
                pediment(w, x, z+3.43, 2.42, True)
            continue
        if not broad:
            if i == 1:
                for x in (1.56, c, L-1.56):
                    opening(w, x, z+.45, 2, 3.95, True)
            else:
                for j in range(4):
                    opening(w, c+(j-1.5)*1.585, z+.53, 1.54, 2.72)
            continue
        if i == 10:
            for x in (1.58, c-1, c+1, L-1.58):
                opening(w, x, z+.49, 1.54, 2.45)
            continue
        h = 3.58 if i == 1 else 2.7
        for x in (1.54, L-1.54):
            opening(w, x, z+.64, 1.55, h)
            if i == 8:
                pediment(w, x, z+3.41, 2.13)
            elif m.detail:
                w.box(x, z+3.39 if i>1 else z+4.28, .37, .32, .39, cream, .14)
        opening(w, c, z+.61, 3.28, h, i == 9, i != 9)
        if i == 9:
            for j in range(1, 6):
                a = j*pi/6
                m.beam(w.pt(c, z+1.67, .14),
                       w.pt(c+1.54*cos(a), z+1.67+1.54*sin(a), .14), .047, iron, 4)
        if m.detail:
            w.box(c, z-.24, 3.49, .23, .69, buff, .11)
            for j in range(-3, 4):
                w.panel(c+.445*j, z-.08, .27, .32, shade, .249)
            for x in (2.79, L-2.79):
                w.box(x, z+.04, .46, .25, 4.04, buff, .1)
                w.box(x, z+3.71, .63, .37, .24, cream, .18)

    for z in (5.27, 10.24, 14.52, 34.98, 43.04, 46.76):
        d = .77 if z == 43.04 else .41
        w.box(c, z, L, d, .27, cream, d/2)
        if m.detail:
            w.box(c, z-.12, L, d*.83, .12, shade, d*.41)
    if m.detail:
        for j in range(23):
            w.box((j+.5)*L/23, 42.65, .19, .47, .23, buff, .22)
        for x in (.43, c-1.96, c+1.96, L-.43):
            w.box(x, 41.87, .43, .44, 1.03, cream, .23)
            w.box(x, 42.46, .61, .72, .41, buff, .34)
    if not broad:
        # Broome escape. Measure each flight from deck to deck, including
        # the taller first rise and the short rise to the dormers.
        decks = [z+.32 for z in levels[1:]]
        for deck in decks:
            rail = deck + 1
            w.box(c, deck-.14, 5.85, 1.16, .14, iron, .57)
            w.box(c, rail-.045, 5.85, .09, .09, iron, 1.12)
            for side in (-1, 1):
                end = c + side*2.88
                w.box(end, rail-.04, .08, 1.12, .08, iron, .56)
                foot = c + side*2.24
                m.beam(w.pt(foot, deck-.94), w.pt(foot, deck-.08, 1.06),
                       .073, iron, 4)
            # Retain the corner posts and both stair connections in overview.
            for j in (range(-9, 10) if m.detail else (-9, -5, 5, 9)):
                x = c + j*.32
                r = .056 if abs(j) in (5, 9) else .032
                m.beam(w.pt(x, deck-.02, 1.12), w.pt(x, rail, 1.12), r, iron, 4)
        for low, high in zip(decks, decks[1:]):
            m.beam(w.pt(c-1.6, low-.07, .86), w.pt(c+1.6, high-.07, .86),
                   .26, iron, 4)
            m.beam(w.pt(c-1.6, low+1, 1.12), w.pt(c+1.6, high+1, 1.12),
                   .052, iron, 4)


def build(m):
    m.prism(plan, 0, 51.9, brick("955f50"), cap="d2cfc2")
    walls = list(m.walls(plan))
    street(walls[0], True)
    street(walls[4], False)
    for i in range(5, 11):
        z = levels[i]+.64
        for k, bays in [(5, (6.85, 8.62)), (6, (2, 6.84, 9.21)),
                        (7, (1.33, 3.31)), (8, (5.88, 7.22, 8.56) if i==9 else (5.88,))]:
            if k == 8 and i in (5, 10):
                continue
            for s in bays:
                opening(walls[k], s, z, 1.07, 2.18, small=True)
    # Parapet and three registered rooftop masses.
    for w in walls:
        w.box(w.length/2, 51.9, w.length, .16, .37, "b5947c", -.08)
    for x, y, width, depth, top in [(11.68,-2.72,7.05,2.94,54.2),
                                    (-12.19,-2.19,2.84,7.49,55.3),
                                    (-5.74,3.80,16.46,3.16,56.2)]:
        m.box(x, y, 51.9, width, depth, top-52.06, brick("a36c56"), bottom=False)
        m.box(x, y, top-.16, width+.07, depth+.07, .16, "dddacc")
    # Two dark glass roof lights and a tank beside the Broome bulkhead.
    for x in (7.22, 13.78):
        m.box(x, 1.36, 51.9, 2.23, 2.18, .27, iron)
        m.box(x, 1.36, 52.17, 1.92, 1.87, .09, metal("647880"))
        if m.detail:
            m.box(x, 1.36, 52.26, .09, 1.87, .06, iron)
    m.column(-15.45, .35, 51.9, 1.03, .83, iron, 8)
    m.column(-15.45, .35, 52.73, 1.35, 2.78, "94694a", 14)
    for z in (53, 54.13, 55.27):
        m.column(-15.45, .35, z, 1.39, .085, iron, 14)
    m.column(-15.45, .35, 55.51, 1.46, .67, "aa8662", 14, .09)
