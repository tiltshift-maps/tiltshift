"""William Wheeler Smith's corner store, excluding the connected warehouse."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="W. & J. Sloane Store Building (888 Broadway)",
             at=[-73.98970426, 40.73814233], angle=0, group="building",
             view=[-3, 4, 17, 19.25, 51, 155], detail=52, replace=[[0, 0, 4, 4]])

CORNER = (-13.27067, 24.76741)
SOUTH = (-20.30901, -13.36992)
EAST = (24.98265, 3.25191)
PLAN = [CORNER, SOUTH, (2.33350, -17.35126), (12.49088, -19.13727),
        EAST, (-12.70221, 24.44764)]

RUSSET = brick("b05a46")
IRON = metal("464949")
SAND = ashlar("d4bea0")
TRIM = "bd9272"
SHADE = "795648"
DECK = "c5b49e"


def frontage(m, w, counts, broadway):
    # Walk counterclockwise. The two triple lights mark different bays.
    pitch = (w.length - 1.36) / sum(counts)
    mid = w.length / 2
    for z, h, depth, color in [
            (6.4, .7, .47, SAND), (7.1, .27, .86, "ead6b7"),
            (16.96, .64, .46, TRIM), (17.6, .25, .76, SAND),
            (26.05, .57, .61, SHADE), (26.62, .32, 1.04, SAND),
            (31.38, .38, .71, TRIM), (32.38, .24, .88, SAND)]:
        w.box(mid, z, w.length, depth, h, color, .08)
        if m.detail:
            w.box(mid, z-.12, w.length, depth+.07, .12, SHADE, .09)
    if m.detail:
        for j in range(sum(counts)*5):
            s = .68 + (j+.5)*pitch/5
            for z in (6.66, 26.22):
                w.box(s, z, .25, .33, .37, TRIM, .33)

    s = .68
    for i, count in enumerate(counts + [0]):
        # Raised brick shafts with band courses and simplified terra cotta.
        w.box(s, 0, 1.33, .54, 6.4, SAND, .06)
        w.box(s, 7.37, 1.22, .38, 24, RUSSET, .045)
        w.box(s, 32.62, 1.18, .94, .78, RUSSET, -.18)
        w.box(s, 33.4, 1.34, 1.04, .18, SAND, -.18)
        if m.detail:
            for z in (0, 5.98, 7.37, 16.42, 17.85, 25.54, 26.94):
                w.box(s, z, 1.31, .53, .41, SAND if z < 9 else TRIM, .13)
                w.box(s, z+.41, 1.36, .63, .1, "e0c4a1", .14)
            for z in (9.1, 10.65, 13.8, 15.32, 21.25, 22.32):
                w.panel(s, z, 1.22, .29, "d8b598", .27)
            for z in (11.74, 21.45):
                w.box(s, z, 1.03, .18, .85, TRIM, .26)
                w.panel(s, z+.12, .83, .61, SHADE, .37)
                w.panel(s, z+.22, .49, .41, TRIM, .4)
        if not count:
            break
        width = pitch*count
        c = s + width/2
        opening = width - 1.2
        entry = i == 2
        w.panel(c, .1, opening, 6.3, IRON)
        if entry:
            w.box(c, 6.18, opening+.55, 1.13, .26, SAND, .24)
            m.column(*w.xy(c, .24), .12, .36 if broadway else .28, 6.06, SAND, 10)
            for z in (.13, 5.68):
                w.box(c, z, .95, .94, .5, SAND, .24)
        divisions = 2 if entry else count
        spacing = opening/divisions
        for j in range(divisions):
            u = c + (j-(divisions-1)/2)*spacing
            sill = .14 if entry else .5
            pane = room_window("435053" if entry else "789092", *w.pt(u, sill))
            w.panel(u, sill, spacing-.21, 5.96-sill, pane, .09)
            if m.detail:
                w.panel(u, 3.52 if entry else 4.22, spacing, .15, IRON, .15)
                w.panel(u, sill, .085, 5.96-sill, IRON, .16)
                if entry:
                    w.panel(u, 1.23, .28, .67, TRIM, .18)
        for z, h in ((7.37, 9.59), (17.85, 8.2), (26.94, 4.44)):
            w.panel(c, z, opening, h, IRON, .045)
            if m.detail:
                for j in range(1, count):
                    w.box(s+.6+j*opening/count, z, .19, .2, h, metal("68635a"), .14)
                for dz in (.08, h-.22):
                    w.box(c, z+dz, opening, .25, .14, TRIM, .15)
        for floor, (z, h) in enumerate(((7.76, 4), (12.78, 3.8), (18.23, 3.23),
                                         (22.21, 3.47), (27.32, 3.66))):
            step = opening/count
            for j in range(count):
                u = s+.6+(j+.5)*step
                color = ("536672", "647782", "485d68")[(i+floor+j)%3]
                pane = room_window(color, *w.pt(u, z))
                w.panel(u, z, step-.29, h, pane, .095)
                if m.detail:
                    w.panel(u, z+h*.54, step-.27, .105, IRON, .16)
                    w.box(u, z-.14, step-.06, .24, .14, metal("807568"), .14)
        s += width


def roof(m):
    # Oblique axes follow Broadway and 19th, respectively.
    def xy(a, b):
        return (CORNER[0]-.18149*a+.87156*b, CORNER[1]-.98339*a-.49029*b)

    def slab(ring, lo, hi, face, cap):
        m.prism([xy(a, b) for a, b in ring], lo, hi, face, cap=cap)

    slab([(1, 1), (37, 1), (35, 8), (4, 8), (4, 35), (1, 35)],
         32.61, 32.73, TRIM, DECK)
    for a, b in zip(PLAN[:4], PLAN[1:5]):
        edge = m.wall(a, b)
        edge.box(edge.length/2, 32.61, edge.length-.32, .3, .51, SAND, -.18)
    # Glazed rooftop lounge behind the planted terrace.
    lounge = [(4, 8), (12, 8), (12, 30), (16, 30), (16, 35), (4, 35)]
    slab(lounge, 32.61, 36.02, glass("526569"), False)
    slab(lounge, 36.02, 36.32, IRON, "b6afa2")
    for a, b in [(4, 8), (4, 35), (12, 30)]:
        if m.detail:
            for j in range(12 if b == 8 else 3):
                u, v = (a, b+j*2) if b == 8 else (a+j*1.5, b)
                m.box(*xy(u, v), 32.73, .16, .16, 3.29, IRON)
    for j in range(4):
        m.column(*xy(7, 11+j*5.7), 36.32, .52, .08, "eae5dc", 8)
    for a, b in ((1.4, 36), (5, 30)):
        slab([(a, b), (a+.65, b), (a+.65, b+3), (a, b+3)],
             32.73, 33.25, TRIM, "647352")
    # Two CityGML housings re-registered to the party lines.
    m.prism([(-17.34,-13.90), (-8.07,-15.53), (-7.15,-10.44),
             (-11.15,-9.75), (-11.46,-11.56), (-13.59,-11.19),
             (-13.21,-9.32), (-16.53,-8.75)], 32.61, 36.4, brick("966251"), cap="d7d0c6")
    m.prism([(17.41,-2.88), (20.56,-4.61), (24.94,3.23), (21.54,5.16),
             (19.41,1.31), (19.66,1.18)], 32.61, 34.7, TRIM, cap="dcd4c4")
    for j in range(2):
        x, y = xy(20, 20+4*j)
        m.box(x, y, 32.61, 3.8, 3.45, 1.68, metal("9b9b92"), -.512)
        m.column(x, y, 34.29, 1.27, .2, IRON, 12)
        if m.detail:
            m.column(x, y, 34.49, .4, .12, "bdb9ae", 8)
            m.box(x, y, 34.49, 2.43, .18, .08, "cdc7bb", -.512)
    if m.detail:
        for a, b, length in [(24, 12, 7), (24, 19, 6), (17, 27, 4)]:
            m.box(*xy(a, b), 32.61, length, 1.1, 1.05, metal("9d9992"), -.512)
            m.box(*xy(a, b), 33.66, length+.07, 1.16, .12, "e6e0d6", -.512)
        for j in range(3):
            m.box(*xy(14, 11+4*j), 32.61, 2.7, 1.65, .61, glass("8babb3"), -.512)
        for j in range(7):
            a = 3+j*4.6
            slab([(a, 2), (a+3, 2), (a+3, 3), (a, 3)], 32.73, 33.32, SHADE, "687552")


def build(m):
    m.prism(PLAN, 0, 32.61, brick("975645"), cap="d6d0c4")
    frontage(m, m.wall(CORNER, SOUTH), [2, 2, 3, 2, 2], True)
    frontage(m, m.wall(EAST, CORNER), [2, 2, 2, 2, 2, 3], False)
    roof(m)
