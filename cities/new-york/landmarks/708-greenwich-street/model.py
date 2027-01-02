"""Greenwich Street, from the former stable north to the 1912 annex."""
from art import ashlar, brick, glass, metal, room_window


def pt(x, y):
    # Station along Greenwich, depth westward
    return x - 19, y - 12.35


PLACE = dict(name="708 Greenwich Street", group="building",
             at=[-74.00754091, 40.73388903], angle=78.72726,
             view=[0, -3, 12, 19.48, 37, -94],
             replace=[[0, 0, 4, 4]],
             buildingCut=[[pt(36.9, 17.54), pt(37.957, 17.54),
                           pt(37.919, 24.57), pt(36.9, 24.56)]])

stone = "c3ae90"
iron = metal("383437")
sash = "302a2b"
oxide = brick("995346")
felt = "d8d3c6"
zinc = metal("898c87")


def opening(m, wall, s, z, width, h, arch=False, unit=False):
    pane = room_window("476172", *wall.pt(s, z))
    shape = wall.arch if arch else wall.panel
    shape(s, z, width, h, sash, .04)
    shape(s, z+.09, width-.19, h-.19, pane, .077)
    if m.detail:
        wall.panel(s, z+h*.47, width-.11, .077, iron, .115)
        wall.box(s, z-.115, width+.2, .29, .115, stone, .09)
        if arch:
            wall.panel(s, z+h-width*.5, width-.1, .08, iron, .12)
        if unit:
            wall.box(s, z+.04, .72, .45, .39, "c6bfb0", .18)
            wall.panel(s, z+.1, .58, .26, zinc, .42)


def base(m, w):
    # Separate rusticated jambs and a pair of narrow entries between coach bays
    for i, (s, width) in enumerate(((1.45, 1.33), (4.23, 3.43), (6.78, .98),
                                    (8.17, .98), (10.76, 3.42), (13.5, 1.27))):
        shape = w.arch if i in (0, 5) else w.panel
        shape(s, .15, width, 3.61, iron, .055)
        shape(s, .35, width-.23, 3.24, glass("627775"), .095)
        if m.detail:
            for j in range(1, int(width*3)):
                w.panel(s+width*(j/int(width*3)-.5), .32, .045, 2.62, iron, .14)
            for j in range(1, 8):
                w.panel(s, .35+.34*j, width-.11, .05, iron, .155)
            w.box(s, 3.81, width+.18, .3, .22, "926453", .1)
    for s in (.42, 2.35, 6.14, 7.48, 8.94, 12.68, 14.5):
        w.box(s, 0, .32, .25, 4.16, ashlar("88604e"), .085)

    for i in range(4):
        s = 15.59 + i*7.25
        w.box(s, .32, .93, .32, 7.45, brick("cca271"), .11)
        w.box(s, 0, 1.04, .39, .32, "776454", .125)
        w.box(s, 7.48, 1.12, .43, .29, stone, .15)
    for s, width, tint in ((17.22, 1.93, "473635"), (20.15, 3.14, "392d2a"),
                           (26.49, 5.57, "b45534"), (32.86, 3.01, None),
                           (35.92, 1.93, None)):
        w.panel(s, .05, width, 3.86, iron, .05)
        w.panel(s, .31, width-.23, 3.41, glass("43575c"), .095)
        w.box(s, 3.91, width+.21, .27, .22, "92806b", .1)
        if m.detail:
            divisions = round(width/.95)
            for j in range(1, divisions):
                w.panel(s+width*(j/divisions-.5), .25, .09, 3.5, sash, .14)
            w.panel(s, 2.86, width, .12, sash, .16)
        if tint:
            depth = 2.08 if s < 18 else 1.23
            w.box(s, 3.25, width+.12, depth, .44, tint, depth/2-.04)
            w.box(s, 3.07, width+.12, .09, .18, tint, depth-.09)


def build(m):
    def mass(path, z, top, paint, roof=felt):
        m.prism([pt(*p) for p in path], z, top, paint, cap=roof)

    def block(x, y, z, width, depth, h, paint, top=None):
        m.box(*pt(x, y), z, width, depth, h, paint, top=top, bottom=False)

    def wall(a, b):
        return m.wall(pt(*a), pt(*b))

    left, seam, right = (.247, -.372), (15.04, -.37), (38.056, -.366)
    elbow = (15.054, 24.463)
    tail = [(15.044, 26.396), (14.108, 26.391), (12.755, 28.23),
            (6.134, 26.974), (6.155, 23.124), (.118, 23.091)]
    stall = [left, seam, elbow] + tail
    warehouse = [seam, right, (37.919, 24.589), (22.88, 24.506),
                 (22.88, 20.33), (15.052, 20.33)]
    mass(stall, 0, 4.18, ashlar("795242"), False)
    mass(stall, 4.18, 17.4, brick("aa5f49"))
    mass([(15.052, 20.33), (22.88, 20.33), (22.88, 24.506), elbow],
         0, 6.7, oxide)
    mass(warehouse, 0, 8.07, brick("bc905e"), False)
    mass(warehouse, 8.07, 24, brick("934e45"))
    mass([(.133, 20.38), (15.05, 20.38), elbow]+tail, 17.4, 17.8, oxide)
    w = wall(left, right)
    base(m, w)
    for z, h, d, paint in [(4.15, .19, .29, "64453b"), (8.28, .2, .26, "784438"),
                            (12.41, .18, .29, "754036"), (16.55, .31, .38, iron),
                            (16.86, .37, .59, metal("4b4542")), (17.23, .17, .74, iron)]:
        w.box(7.4, z, 14.8, d, h, paint, d*.42)
    for i in range(6):
        s = 1.46+i*2.38
        opening(m, w, s, 4.97, 1.22, 2.44)
        opening(m, w, s, 8.9, 1.24, 2.91, unit=i == 0)
        opening(m, w, s, 12.98, 1.25, 2.76, True)
        if m.detail:
            for side in (-1, 1):
                a, b = s, s+side*.66
                m.tri(w.pt(a, 12.0, .08), w.pt(min(a,b), 11.81, .08),
                      w.pt(max(a,b), 11.81, .08), sash)
    for z, h, d, paint in [(7.74, .25, .47, "958472"), (7.99, .21, .62, stone),
                            (22.73, .13, .21, "683b34"), (22.86, 1.05, .28, oxide),
                            (23.91, .17, .43, "773c34")]:
        w.box(26.3, z, 23, d, h, paint, d*.41)
    for i, s in enumerate((17.39, 20.04, 25.13, 27.79, 32.81, 35.44)):
        for j, z in enumerate((4.96, 8.99, 12.54, 16.09, 19.64)):
            opening(m, w, s, z, 1.47, 2.17, unit=(i,j) in
                    {(0,0), (0,2), (1,4), (3,1), (3,3), (5,2), (4,1)})
            if not j:
                w.box(s, 7.13, 1.73, .23, .19, stone, .06)
    if m.detail:
        for i in range(38):
            w.box(.31+i*.38, 16.31, .17, .39, .24, iron, .145)
        for i in range(54):
            w.box(15.18+i*.42, 22.53, .21, .22, .2, oxide, .07)
        for z in (10, 13.55, 17.1, 20.65):
            for sign in (-1, 1):
                m.wire(w.pt(15, z-.16*sign, .11), w.pt(15.36, z+.16*sign, .11), .04, iron)

    south = wall(tail[-1], left)
    for j, z in enumerate((5.12, 9.27, 13.48)):
        for s in ((2, 6, 11, 16, 21) if j == 1 else (2, 6, 11)):
            opening(m, south, s, z, 1.17, 2.1)
    south.box(23.14, 4.2, .5, .12, 13.2, "bcb4a7", .03)
    for a, b, count, levels in [
            ((37.919, 24.589), (22.88, 24.506), 6, (4.9, 9, 12.55, 16.1, 19.65)),
            ((22.88, 20.33), (15.052, 20.33), 3, (9, 12.55, 16.1, 19.65)),
            ((6.155, 23.124), tail[-1], 2, (5, 9.2, 13.4)),
            (tail[2], tail[3], 2, (5, 9.2, 13.4)),
            ((37.96, 17.9), (37.919, 24.589), 2, (16.1, 19.65))]:
        face = wall(a, b)
        for i in range(count):
            for z in levels:
                opening(m, face, (i+.5)*face.length/count, z, 1.23, 2.02)

    # Stepped stucco penthouse behind the old cornice and its roof terrace
    plaster = "d1c6ae"
    block(3.21, 11.47, 17.4, 5.89, 14.82, 3.1, plaster, "a3917b")
    mass([(7.705, -.32), (14.975, -.32), (14.975, 1.62), (13.4, 1.62),
          (13.4, 4.04), (7.705, 4.04)], 17.4, 20.6, plaster)
    mass([(6.16, 4.04), (13.4, 4.04), (13.4, 1.62), (15.03, 1.62),
          (15.03, 20.35), (7.83, 20.35), (7.83, 19.18), (6.16, 19.18)],
         17.4, 24, plaster)
    # Long common terrace between the two service roofs, returning south
    # at the courtyard. A second, smaller deck sits on the addition.
    deck = [(22.55, 2.5), (28.13, 2.5), (28.13, 22.96), (23.84, 22.96),
            (23.84, 19.32), (18.66, 19.32), (18.66, 14.97), (22.55, 14.97)]
    private = [(7.37, 4.58), (12.88, 4.58), (12.88, 18.56), (7.37, 18.56)]
    mass(private, 24, 24.16, "897363", "a48c75")
    mass(deck, 24, 24.16, "65534b", "695953")
    for a, b in [(right, warehouse[2]), (warehouse[2], warehouse[3]),
                 (warehouse[4], warehouse[5]), (tail[2], tail[3])]:
        edge = wall(a, b)
        edge.box(edge.length/2, 17.8 if a == tail[2] else 24,
                 edge.length, .24, .36, "a99a86", -.12, felt)
    for y in (5, 10.7, 16.1, 20.64):
        block(26.95, y, 24.16, .63, 2.78, .4, "4e4742", "968778")
    for y in (7.35, 13.46):
        block(24.75, y, 24.16, 1.02, 2.56, .38, zinc, glass("738388"))
    for x in (2, 4.8):
        block(x, 2.9, 17.4, 2.54, .76, .44, "725c50", "5c7147")
    block(16.79, 7.82, 24, 3.18, 7.14, 2.8, "b6afa1", felt)
    block(34, 17.9, 24, 3.78, 10.1, 3.7, "ada79c", felt)
    for x, y, width, depth in [(11.4, 9, 1.18, 2.3), (11.3, 16.2, .94, 2.1),
                                (3.6, 12, 1.16, 1.8)]:
        z = 24.16 if x > 6 else 20.5
        block(x, y, z, width, depth, .38, zinc, glass("84989a"))
    for x, y in [(29.7, 4), (29.7, 19), (36.45, 22), (14, 2.4)]:
        block(x, y, 24, 1.17, 1.48, 1.88, "ad9682")
        for dy in (-.36, .36):
            m.column(*pt(x, y+dy), 25.88, .21, .48, iron, 8)
    for i in range(5):
        opening(m, wall((6.16, 19.18), (6.16, 4.04)), 1.6+i*2.93, 21, 2.27, 2.34)
    for i in range(3):
        opening(m, wall((7.705, -.32), (14.975, -.32)), 1.23+i*2.4, 17.85, 1.73, 2.22)
    for path, level in [(deck, 24.16), (private, 24.16), ([(.3, 4.1), (.3, 18.8), (6, 18.8)], 20.5)]:
        for a, b in zip(path, path[1:]+path[:1] if level == 24.16 else path[1:]):
            edge = wall(a, b)
            n = max(1, round(edge.length/(1.12 if m.detail else 2)))
            for j in range(n+1):
                s = edge.length*j/n
                m.wire(edge.pt(s, level), edge.pt(s, level+1), .045, iron)
            for h in ((.5, 1) if m.detail else (1,)):
                m.wire(edge.pt(0, level+h), edge.pt(edge.length, level+h), .05, iron)
    if m.detail:
        for i in range(18):
            block(3.12, 4.5+i*.81, 20.5, 5.54, .052, .03, "6f6053")
        for x in (8.55, 9.67):
            for y in (12, 15):
                block(x, y, 24.16, .72, 2, .32, "b49c7c")
    # Tank borne directly on a circular curb above the north service block
    xy = pt(33.82, 18.35)
    n = 18 if m.detail else 12
    m.column(*xy, 27.7, 1.68, .58, iron, n)
    m.column(*xy, 28.28, 1.68, 3.14, "977359", n)
    m.column(*xy, 31.42, 1.77, .87, "725340", n, upper=.1)
    if m.detail:
        for i in range(5):
            m.column(*xy, 28.4+i*.7, 1.71, .068, iron, n)
