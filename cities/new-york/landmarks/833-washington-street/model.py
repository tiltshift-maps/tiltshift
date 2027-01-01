"""The two canopy systems at the bend of Washington and Little West 12th."""
from art import metal, room_window, standing_seam

PLACE = dict(name="833 Washington Street", at=[-74.00775735, 40.74006176],
             group="building", angle=0, view=[-1, 2, 4, 20.35, 63, 155],
             frame=410, detail=52, replace=[[0, 0, 2, 2]])

SW = (-9.57044, -7.99366)
SE = (8.53774, -8.20755)
NE = (13.46666, .69281)
NW = (-8.23087, 12.70843)
JOIN = (4.50325, -8.15980)
IRON = metal("32363d")
ZINC = metal("909ca1")
FRAME = "29272a"
CLAY = "b16a53"


def sash(w, s, width):
    w.panel(s, 4.96, width, 1.92, "633e36")
    w.panel(s, 5.04, width-.15, 1.76,
            room_window("506271", *w.pt(s, 5.04)), .064)
    w.panel(s, 5.91, width-.1, .075, FRAME, .095)
    if w.model.detail:
        w.box(s, 4.85, width+.13, .23, .14, "d39072", .075)
        for dx in (-1, 1):
            w.box(s+dx*(width/2-.045), 4.99, .075, .1, 1.88, FRAME, .07)
        w.box(s, 6.83, width, .12, .07, "93523f", .06)


def shop(w, s, width, door=False):
    w.panel(s, .02, width, 3.32, FRAME)
    w.panel(s, .22, width-.17, 3.03,
            room_window("506572" if door else "68808a", *w.pt(s, .22)), .07)
    w.panel(s, 2.42, width, .092, FRAME, .11)
    if door or width > 3:
        w.panel(s, .08, .105, 2.36 if door else 3.2, FRAME, .12)
    if w.model.detail:
        for side in (-1, 1):
            w.box(s+side*(width/2-.045), .02, .095, .14, 3.31, FRAME, .085)
            if door:
                w.box(s+side*.13, .94, .038, .11, .4, ZINC, .18)
        w.box(s, .02, width, .19, .16, FRAME, .075)
        w.box(s, 3.31, width+.05, .16, .065, "794638", .07)


def canopy(w, start, end, depth, hung):
    m = w.model
    span = end-start
    mid = (start+end)/2
    w.box(mid, 4.25, span, depth, .115, IRON, depth/2,
          top=standing_seam("899498" if hung else "a5b2b2"))
    w.box(mid, 4.12, span, .15, .27, IRON, depth)
    for j in range(4 if hung else 5):
        s = (16.46, 18.98, 21.68, 24.16)[j] if hung else start+.35+(span-.7)*j/4
        if hung:
            m.beam(w.pt(s, 4.37, depth), w.pt(s, 7.58), .036, IRON, 5)
            w.box(s, 7.44, .16, .09, .28, IRON, .04)
        else:
            w.box(s, 0, .145, .145, 4.2, IRON, depth-.14)
            if m.detail:
                w.box(s, 0, .22, .22, .27, FRAME, depth-.14)
    if not m.detail:
        return
    n = round(span/.91)
    for j in range(n+1):
        s = start+.07+(span-.14)*j/n
        w.box(s, 4.09, .095, depth, .16, IRON, depth/2)
        w.box(s, 4.365, .038, depth-.05, .036, ZINC, depth/2)
        m.column(*w.xy(s, depth*.68), 3.96, .065, .14, "e7d4ae", 6)
    # Unlettered suspended shop boards
    for s in ([end-4] if hung else [7.7, 16.9]):
        w.box(s, 3.26, .095, 1.39, .42, "e4dacc", 1.36)
        for d in (.88, 1.84):
            w.box(s, 3.68, .04, .04, .58, IRON, d)


def roof(m, south, east, north, west):
    # Registered rear roof room, flush to the south party wall.
    a, b = 5.18, 10.35
    room = [south.xy(a), south.xy(b), south.xy(b, -3.31), south.xy(a, -3.31)]
    m.prism(room, 7.7, 11.35, "6e6260", cap=False)
    m.prism(room, 11.35, 11.5, ZINC, cap="46474e")
    access = m.wall(room[2], room[3])
    access.panel(3.92, 7.71, 1.12, 2.27, IRON)
    access.panel(3.92, 7.75, .97, 2.14, metal("818388"), .07)
    for w, left, right in [(west, 0, west.length), (north, 0, north.length),
                           (east, 0, east.length), (south, 0, a), (south, b, south.length)]:
        s = (left+right)/2
        w.box(s, 7.7, right-left, .25, .39, CLAY, -.14)
        w.box(s, 8.09, right-left, .3, .07, ZINC, -.14)
    # Packaged air unit and small condensers on the short return.
    north.box(4.52, 7.7, 5.12, 1.82, .26, IRON, -2.2)
    north.box(4.52, 7.96, 4.89, 1.64, 1.1, "bbb9ad", -2.2)
    north.box(6.12, 9.06, 1.52, 1.45, .05, IRON, -2.2)
    for w, positions in [(east, [2.35, 4, 5.65]), (south, [3.46, 4.52])]:
        for s in positions:
            w.box(s, 7.71, .93, 1.04, .77, "b2b2ac", -1.08)
            m.column(*w.xy(s, -1.08), 8.48, .37, .08, IRON, 10)
            if m.detail:
                m.column(*w.xy(s, -1.08), 8.56, .12, .05, ZINC, 8)
    if m.detail:
        for i in range(7):
            north.box(5.5+i*.2, 9.11, .055, 1.4, .04, ZINC, -2.2)
        for w in (west, north):
            w.box(w.length/2, 7.88, w.length-2, .065, .065, "cecac0", -1.18)
            for i in range(1, int(w.length)-1, 3):
                w.box(i, 7.7, .12, .22, .2, ZINC, -1.18)
        for x, y in [(-2, 1), (4, -2.3), (1.4, -4.9)]:
            m.box(x, y, 7.7, .63, .63, .15, ZINC)
            m.column(x, y, 7.85, .14, .67, IRON, 8)
            m.column(x, y, 8.52, .23, .1, ZINC, 8)


def build(m):
    m.prism([SW, JOIN, SE, NE, NW], 0, 7.7, CLAY, cap="44444d")
    west, north = m.wall(NW, SW), m.wall(NE, NW)
    roof(m, m.wall(SW, SE), m.wall(SE, NE), north, west)
    for i in range(9):
        sash(west, 1.28+2.27*i, 1.02)
    for s in (1.56, 3.94, 6.32, 8.7, 10.96, 13.07, 15.25, 17.76, 20.21, 23.16):
        sash(north, s, 1.16 if 5 < s < 16 else 1.03)
    for i in range(8):
        shop(west, 1.02+i*2.55, 2.02 if i == 0 else 1.88, i in (3, 6))
    for i in range(5):
        shop(north, north.length-2.51-i*4.95, 4.65 if i == 0 else 4.34, i in (2, 4))
    north.box(7.56, 3.65, 14.94, .22, .21, "8c6354", .08, top=ZINC)
    canopy(north, 15.04, 24.51, 2.09, True)
    canopy(west, .04, west.length-.03, 3.68, False)
