"""200 Kent. Local axes across the block towards Kent and along it to N 3rd."""
from art import glass, metal, rectangle, room_window

PLACE = dict(name="200 Kent Avenue", at=[-73.96467103, 40.71796373],
             angle=-38.2, group="building", view=[0, 0, 12, 18.94, 66, 98],
             detail=62, replace=[[0, 0, 5, 5]])

# Metropolitan, Kent, North Third, River. Keep all four slight skews.
LOT = [(-16.722, -32.081), (16.648, -31.602),
       (18.009, 30.930), (-17.775, 31.288)]
FRAME = metal("354553")
ALLOY = metal("c6cdd0")
SILL = metal("84939d")


def podium(m, face, w):
    length = w.length
    bays = (17, 32, 18, 32)[face]
    step = length / bays
    w.panel(length/2, 4.57, length, .78, glass("829fa8"), .048)
    for i in range(bays):
        s = step*(i+.5)
        portal = i in ((14, 15), (4, 5, 29, 30), (0, 1), ())[face]
        loading = face == 3 and (4 <= i < 14 or 19 <= i < 22)
        if loading:
            w.panel(s, .05, step, 4.42, "29353c", .05)
            if i in (4, 8, 13, 19, 21):
                w.box(s, 0, .4, .24, 4.52, SILL, .08)
            elif m.detail:
                for j in range(10):
                    w.panel(s, .35+.39*j, step, .055, "56626a", .105)
            continue
        sill = .09 if portal else (1.06 if face == 3 else .43)
        w.panel(s, sill, step-.088, 4.47-sill,
                room_window("658591", *w.pt(s, sill)), .055)
        if portal:
            w.box(s, 2.84, step, .32, .2, ALLOY, .14)
            w.panel(s, .12, .11, 2.72, ALLOY, .125)
            w.panel(s, 1.1, step-.09, .09, ALLOY, .125)
        if m.detail:
            w.panel(s, 4.55, .09, .81, FRAME, .115)
            w.panel(s, 0, step-.04, sill-.025, "58626b", .051)
    w.box(length/2, 5.35, length, .24, .15, FRAME, .08)

    # Broad unpunched end sheets alternate with fields of perforated aluminium.
    n = (22, 42, 24, 42)[face]
    pitch = length/n
    for i in range(n):
        solid = (i < 4 or i >= n-4, i < 3 or i >= n-3,
                 8 <= i < 13, i % 13 >= 8 or i >= 38)[face]
        if solid:
            continue
        x = (i+.5)*pitch
        w.panel(x, 5.5, pitch-.042, 7.94, metal("bcc5cb" if m.detail else "a6b1b9"), .06)
        if m.detail:
            for j in range(14):
                z = 5.79+j*.566
                for side in (-1, 1):
                    c = x+side*.344
                    h = (.195 if j%2 else -.195)*side
                    w.model.tri(w.pt(c-.212, z-h, .116), w.pt(c+.192, z-h, .116),
                                w.pt(c+.084, z+h, .116), "667482")
    if m.detail:
        for z in (8.17, 10.84):
            w.panel(length/2, z, length, .047, SILL, .17)
    w.box(length/2, 13.44, length, .25, .15, ALLOY)


def offices(m, ring, levels, counts):
    for face, w in enumerate(m.walls(ring)):
        n = counts[face % 2]
        pitch = w.length/n
        for z in levels:
            for i in range(n):
                s = (i+.5)*pitch
                hue = ("486b80", "52798d", "5d8399", "496b82")[(i//3+face)%4]
                w.panel(s, z+.39, pitch-.092, 3.23, room_window(hue, *w.pt(s, z+.39)), .062)
                if m.detail:
                    w.panel(s, z+3.66, pitch-.085, .52, glass("3b596d"), .051)
                    w.panel(s, z+.045, pitch-.085, .30, glass("405e73"), .051)
            w.box(w.length/2, z+.32, w.length, .23, .085, FRAME, .085)
            if m.detail:
                w.box(w.length/2, z+3.57, w.length, .26, .095, FRAME, .09)


def build(m):
    m.prism(LOT, 0, 5.5, FRAME, cap=False)
    m.prism(LOT, 5.5, 13.45, ALLOY, cap="77787b")
    for face, wall in enumerate(m.walls(LOT)):
        podium(m, face, wall)

    # Recessed third level, open south loggia and exposed concrete piers.
    lower = rectangle(1, 6, 18, 32)
    m.prism(lower, 13.45, 17.65, FRAME, cap=False)
    offices(m, lower, [13.45], (10, 18))
    m.box(-7, -4, 13.45, 4, 10, 4.2, SILL)
    for y in (-24, -17, -10.45, 22.5):
        for x in (-8, -2, 5, 10):
            m.box(x, y, 13.45, .62, .68, 4.2, "babcc0", top=False, bottom=False)
    for w in m.walls(LOT):
        w.box(w.length/2, 13.59, w.length-.42, .095, .94, glass("81959e"), -.05)
        w.box(w.length/2, 14.53, w.length-.42, .14, .075, FRAME, -.05)
        if m.detail:
            for i in range(round(w.length/2)):
                w.panel(1+2*i, 13.58, .065, .98, FRAME, .05)

    upper = rectangle(1, -2, 20, 49)
    m.box(1, -2, 17.65, 20, 49, .16, "989fa3", top=False)
    m.prism(upper, 17.81, 26.21, FRAME, cap="534f54")
    offices(m, upper, (17.81, 22.01), (14, 34))
    for w in m.walls(upper):
        w.box(w.length/2, 26.21, w.length, .29, .34, ALLOY, -.145)

    # Tall north service core penetrates the curtain wall and overlooks the plant deck.
    m.box(1.5, 20, 13.45, 9, 6.8, 17.95, metal("8e999f"), top="d2d1c9", bottom=False)
    m.box(0, -3, 26.21, 3.3, 6.2, 2.65, "a0a6a7", top="cccac3", bottom=False)
    for x, y, z, count in [(-5, -3, 26.21, 3), (4, -3, 26.21, 2),
                           (-5, 15, 26.21, 2), (-11, 25, 13.45, 2),
                           (-5, 26, 13.45, 4)]:
        for i in range(count):
            a, b = (x, y+2.25*i) if count != 4 else (x+2.45*i, y)
            m.box(a, b, z, 2, 2, 1.45, SILL, top="c1c6c5", bottom=False)
            if m.detail:
                m.column(a, b, z+1.45, .69, .12, FRAME, 8)
                m.column(a, b, z+1.57, .23, .08, SILL, 8)
    for x, y, z in [(1.5, 20, 31.4), (0, -3, 28.86)]:
        m.box(x-.76, y+1, z, 1.2, 1.32, .13, FRAME, bottom=False)
    if m.detail:
        for i in range(7):
            m.box(1.5, 23.43, 28+.29*i, 7, .17, .115, FRAME)
        for y in (-16, -14, 10):
            m.box(.5, y, 26.21, .7, .82, .45, SILL, bottom=False)
