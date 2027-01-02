"""Spring Street, looking into the block along the two parallel lot walls."""
from art import brick, glass, metal, room_window

A, B = (-4.04042, -14.77315), (4.05994, -14.35919)
C, D = (4.05988, 14.56635), (-4.04038, 14.56807)
# Command 249 projects past AD. Intersect its three wall runs with
# Spring and the rear, keeping A as the datum for every facade bay.
WEST = [(-3.43375, -14.74215), (-3.45111, -11.49648),
        (-3.41057, 2.16511), (-3.45425, 14.56795)]
# Stop the iron bands just inside the party line at station 0.6075.
MID, SPAN = 4.37, 7.44

PLACE = dict(name="83 Spring Street", group="building", at=[-73.99811447, 40.72295514],
             angle=-32.5022, view=[0, -13, 13.5, 21.55, 27, 29], frame=320, detail=52,
             replace=[[0, 0, 2, 2]])

iron = metal("e7dfcc")
lip = metal("faf1de")
shade = "b3a999"
sash = metal("788381")
escape = metal("ada48e")
slate = metal("575c5b")


def build(m):
    f = m.wall(A, B)
    rear = m.wall(C, D)
    m.prism([WEST[0], B, C, *WEST[:0:-1]], 0, 21.2, brick("ab8069"), "dad4c6")
    f.panel(MID, 0, SPAN, 21.2, brick("e0d9c6"), .022)

    # Three storefront divisions with separate transoms and a pair of doors.
    for s, w in ((1.92, 1.87), (4.05, 1.77), (6.19, 1.94)):
        f.panel(s, .16, w, 4.22, sash, .055)
        f.panel(s, 3.21, w-.1, 1.08, glass("796f62"), .08)
        f.panel(s, .48, w-.1, 2.6, room_window("516069", *f.pt(s, .48)), .08)
        f.box(s, 3.08, w, .13, .13, iron, .13)
        f.box(s, .08, w, .15, .39, iron, .11)
        if m.detail:
            for edge in (-1, 1):
                f.box(s+edge*(w/2-.054), .47, .09, .09, 2.61, iron, .11)
            if s > 3:
                f.box(s, .47, .105, .11, 2.61, iron, .115)
                for edge in (-1, 1):
                    f.box(s+edge*.14, 1.21, .04, .1, .55, slate, .12)
    for s, w in ((.802, .28), (2.995, .35), (5.09, .34), (7.56, .76)):
        pier(m, f, s, 0, 4.37, w)
    ledge(m, f, 4.37, .66)

    for level, (z, top) in enumerate(((5.03, 9.11), (9.11, 13.03),
                                      (13.03, 16.86), (16.86, 20.66))):
        sill = z + (.71 if not level else .37)
        h = top - sill - .58
        for j in range(4):
            s = 1.485 + 1.715*j
            if level == j == 0:
                f.panel(s, sill, 1.42, h, brick("cec6b3"), .06)
                continue
            f.panel(s, sill-.065, 1.5, h+.13, "626258", .055)
            f.panel(s, sill, 1.34, h, room_window("52717a", *f.pt(s, sill)), .085)
            f.box(s, sill+h*.51, 1.41, .08, .084, iron, .115)
            if m.detail:
                f.panel(s, sill, .052, h, sash, .135)
                f.box(s, sill-.13, 1.53, .24, .12, lip, .113)
                for sign in (-1, 1):
                    f.box(s+sign*.705, sill, .06, .074, h, iron, .097)
                if not level:
                    f.panel(s, z+.1, 1.38, .39, shade, .06)
                    f.panel(s, z+.15, 1.22, .28, iron, .09)
        # Only a narrow reveal remains beside the first sash.
        f.box(.676, z, .105, .32, top-z-.37, iron, .15)
        f.box(.676, top-.64, .12, .46, .27, lip, .205)
        pier(m, f, 7.75, z, top-z-.37, .61)
        for s in (2.3425, 4.0575, 5.7725):
            if m.detail:
                m.column(*f.xy(s, .157), z+.29, .13, top-z-1.01, iron, 10, .097)
                f.box(s, z, .31, .31, .29, shade, .15)
                f.box(s, top-.72, .32, .35, .34, iron, .15)
                f.box(s, top-.38, .39, .39, .055, lip, .16)
            else:
                f.box(s, z, .22, .28, top-z-.37, iron, .13)
        ledge(m, f, top-.37, .37)
        balcony(m, f, z+.25, top-z, level)
    f.box(MID, 21.2, SPAN, .4, .49, brick("dfd6c3"), -.1)
    f.box(MID, 21.69, SPAN, .48, .1, lip, -.1)

    for z in (1, 5.65, 9.66, 13.56, 17.39):
        for s in (1.45, 4.05, 6.65):
            rear.panel(s, z, 1.54, 2.56, "705649")
            rear.panel(s, z+.1, 1.33, 2.34, room_window("556b71", *rear.pt(s, z)), .067)
            if m.detail:
                rear.box(s, z, 1.66, .28, .1, shade, .085)
                rear.panel(s, z+1.22, 1.4, .075, sash, .098)
    roof(m)


def pier(m, f, s, z, h, w):
    f.box(s, z, w, .32, h, iron, .15)
    f.box(s, z+h-.27, w+.065, .46, .27, lip, .205)
    if m.detail:
        f.box(s, z+.12, w+.045, .4, .39, shade, .19)
        f.box(s, z+.51, w+.065, .45, .09, lip, .2)
        for k in (-1, 0, 1):
            f.panel(s+k*w*.235, z+.84, w*.104, h-1.52, shade, .32)
            f.box(s+k*w*.235, z+h-.47, w*.147, .115, .19, lip, .353)


def ledge(m, f, z, h):
    f.box(MID, z, SPAN, .42, h, iron, .18)
    if m.detail:
        f.box(MID, z+.04, SPAN, .48, .069, shade, .22)
        f.box(MID, z+h-.095, SPAN, .57, .095, lip, .25)


def balcony(m, f, z, rise, i):
    # Long cream iron landings. A fixed drop ladder sits ahead of the stairs.
    f.box(4.98, z, 6.02, 1.19, .12, escape, .58)
    for s in (2, 7.96):
        f.box(s, z+1, .055, 1.17, .055, escape, .58)
    f.box(4.98, z+1, 6.02, .06, .055, escape, 1.14)
    for j in range(9):
        f.box(2+j*.745, z+.12, .048, .049, .88, escape, 1.14)
    if m.detail:
        for j in range(32):
            if j%4:
                m.wire(f.pt(2+j*.18625, z+.1, 1.14), f.pt(2+j*.18625, z+1, 1.14), .014, escape)
        for s in (2.25, 4.86, 7.64):
            m.beam(f.pt(s, z-.56), f.pt(s, z, 1.07), .046, slate)
    if i < 3:
        for out in (.54, 1.04):
            m.beam(f.pt(2.77, z+.1, out), f.pt(5.63, z+rise, out), .064, escape)
        if m.detail:
            for j in range(1, 16):
                f.box(2.77+2.86*j/16, z+.1+(rise-.1)*j/16, .245, .56, .046, escape, .79)
    for s in (4.59, 5.34):
        f.box(s, z, .074, .19, rise+.015, iron, 1.236)
    for j in range(12 if m.detail else 6):
        f.box(4.965, z+.21+j*rise/(12 if m.detail else 6), .7, .046, .04, escape, 1.26)


def roof(m):
    # Surveyed high rectangle at the left corner, above the old entablature.
    ring = [WEST[0], (-.16, -14.575), (-.26, -11.84), (-3.44837, -12.00815)]
    m.prism(ring, 21.2, 26.0, brick("d2c7b2"), cap=False)
    m.prism(ring, 26, 26.1, shade, "eee9dc")
    edge = [ring[-1], *WEST[1:]]
    m.prism(edge[::-1] + [(x+.24, y) for x, y in edge], 21.2, 21.73, brick("aa846d"), iron)
    m.box(3.92, 1.3, 21.2, .24, 26.48, .53, brick("aa846d"), top=iron)
    m.box(.29, 14.39, 21.2, 6.96, .29, .51, shade)
    m.box(1.57, -9.55, 21.2, 3.34, 5.5, .46, slate)
    m.box(1.57, -9.55, 21.66, 3.08, 5.24, .18, glass("70898a"))
    if m.detail:
        for j in range(6):
            m.box(.07+j*.6, -9.55, 21.83, .061, 5.3, .073, slate)
    for j in range(6):
        y = -9.8+3.73*j
        x = -2.35
        m.box(x, y, 21.2, 1.56, 2.42, .18, slate)
        m.box(x, y, 21.38, 1.37, 2.23, .81, metal("c5c1ae"))
        if m.detail:
            for dy in (-.52, .52):
                m.column(x, y+dy, 22.19, .41, .07, slate, 10)
                m.column(x, y+dy, 22.26, .13, .04, shade, 8)
    m.box(2.5, 5.8, 21.2, 1.84, 13.5, .66, metal("a39f96"))
    for y in (2.1, 6.4, 10.7):
        m.box(2.5, y, 21.86, 1.55, 2.5, .35, metal("ccc6bc"))
