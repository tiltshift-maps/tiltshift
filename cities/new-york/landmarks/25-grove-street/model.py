"""Berger & Baylies flats, Grove Street elevation looking northwest."""
from art import ashlar, brick, glass, metal, room_window, warm

PLACE = dict(name="25 Grove Street", at=[-74.00512443, 40.7327748],
             angle=23.78858, group="building", replace=[[0, 0, 1, 1]],
             view=[-.35, -10, 9.8, 20.24, 49, -49])

# Street, east court, rear wing, west court and the small service recess.
PLAN = [(-5.347, -12.805), (4.634, -12.805), (4.634, -5.185),
        (3.820, -4.207), (3.820, 5.510), (5.110, 6.587),
        (5.111, 13.204), (-4.448, 13.203), (-4.449, 6.587),
        (-3.889, 5.818), (-3.889, 3.174), (-2.643, 3.174),
        (-2.643, 1.036), (-3.890, 1.036), (-3.890, -4.187),
        (-5.347, -5.198)]
IRON = metal("292932")
SAND = "ad7966"
SHADE = "684640"
RIM = "c8997d"
FLOORS = (6.02, 9.24, 12.46, 15.68)


def sash(w, x, z, width, height, detail):
    assert width > .22 and height > .24
    pane = room_window("506875", *w.pt(x, z))
    w.panel(x, z, width, height, IRON, .036)
    w.panel(x, z+.085, width-.16, height-.17, pane, .067)
    if detail:
        w.panel(x, z+height*.48, width-.08, .067, IRON, .092)
        w.box(x, z-.09, width+.16, .18, .095, SAND, .06)


def arch(w, x, z, detail, color):
    # Segmental brick head with a separate stone hood.
    n = 10 if detail else 4
    for i in range(n):
        a, b = 2*i/n-1, 2*(i+1)/n-1
        def point(t, h):
            return w.pt(x+1.16*t, z+.21*(1-t*t)+h, .152)
        w.model.quad(point(a, 0), point(b, 0), point(b, .275), point(a, .275), color)
        if detail:
            w.model.beam(point(a, .28), point(b, .28), .044, RIM, 4)
    w.box(x, z+.105, .26, .22, .44, SAND, .12)


def entrance(m, w, c):
    for sign in (-1, 1):
        x = c+sign*2.87
        for z, h in ((.14, 1.49), (2.74, 2.17)):
            for dx in (-.526, .526):
                sash(w, x+dx, z, .89, h, m.detail)
            w.box(x, z-.05, .15, .18, h+.22, SHADE, .054)
            arch(w, x, z+h-.075, m.detail, "865456" if z < 1 else "bd6045")
        if m.detail:
            for dx in (-1.57, 1.57):
                for z in (.35, .87, 1.39, 2.33, 3.25, 3.99, 4.68):
                    w.box(x+dx, z, .84, .155, .34 if z < 2 else .16,
                          "99615a" if z < 2 else SAND, .052)
        # Portal pilasters and capitals.
        p = c+sign*.94
        w.box(p, 2.1, .36, .39, 2.48, "bda28a", .15)
        w.box(p, 4.58, .52, .48, .22, RIM, .18)
        w.box(p, 4.8, .33, .54, .58, SHADE, .21)
        w.box(p, 2.1, .45, .62, .84, IRON, .34)
        # Foot of the stoop, upper post, sloping cheek and rail.
        p = c+sign*1.09
        w.box(p, 0, .51, .49, 1.24, IRON, 3.01)
        w.box(p, 1.24, .57, .55, .11, "51474b", 3.01)
        w.box(p, 1.91, .32, .37, 1.08, IRON, .76)
        for h, r in ((.61, .165), (1.2, .057)):
            m.beam(w.pt(p, h, 3.03), w.pt(p, h+1.78, .73), r, IRON, 4)
        for t in (1.42, 3.12, 4.82):
            w.box(c+sign*t, 0, .105, .105, 1.09, IRON, 2.85)
        for h in (.22, .97):
            w.box(c+sign*3.05, h, 3.64, .073, .072, IRON, 2.85)
        if m.detail:
            m.column(*w.xy(p, 3.01), 1.35, .134, .21, IRON, 8, upper=.07)
            for j in range(16):
                t = c+sign*(1.52+j*.21)
                m.wire(w.pt(t, .24, 2.85), w.pt(t, 1, 2.85), .019, IRON)
    w.box(c, 5.38, 2.56, .64, .21, SAND, .26)
    w.panel(c, 2.10, 1.53, 3.04, "482c28", .055)
    w.panel(c, 2.17, 1.18, 2.30, IRON, .085)
    w.panel(c, 4.59, 1.15, .37, warm("e8c78d"), .09)
    if m.detail:
        w.panel(c, 2.84, .91, 1.42, glass("354452"), .113)
        for dx in (-.68, .68):
            w.box(c+dx, 4.64, .088, .15, .24, warm("ffca83"), .13)
    w.box(c, 0, 2.09, .78, 2.10, "905957", .38)
    for i in range(10):
        w.box(c, 0, 2.055, .25, .21*(10-i), "995f58", .895+.25*i)
        if m.detail:
            w.box(c, .21*(10-i)-.056, 2.12, .085, .062, "c48c7e", 1.01+.25*i)


def escape(m, w, c):
    for z in FLOORS:
        deck = z-.35
        w.box(c, deck, 3.86, 1.04, .105, IRON, .51)
        w.box(c, deck+1, 3.88, .066, .066, IRON, 1)
        for dx in (-1.88, -.64, .64, 1.88):
            w.box(c+dx, deck+.1, .055, .055, .915, IRON, 1)
        for s in (-1, 1):
            x = c+s*1.88
            w.box(x, deck+.99, .054, 1.01, .053, IRON, .49)
            if m.detail:
                m.beam(w.pt(x, deck-.66), w.pt(x, deck, .89), .048, IRON, 4)
        if m.detail:
            for i in range(19):
                x = c-1.8+.2*i
                m.wire(w.pt(x, deck+.1, 1), w.pt(x, deck+1, 1), .017, IRON)
            w.box(c, deck+.52, 3.8, .046, .039, IRON, 1.025)
        if z == FLOORS[-1]:
            continue
        for out in (.26, .83):
            m.beam(w.pt(c+.95, deck+.08, out), w.pt(c-.95, deck+3.24, out),
                   .074, IRON, 4)
        if m.detail:
            for i in range(1, 14):
                w.box(c+.95-1.9*i/14, deck+3.22*i/14, .18, .57, .047, IRON, .545)
    for dx in (-1.14, -.54):
        w.box(c+dx, 4.1, .046, .052, 5.14, IRON, 1.049)
    if m.detail:
        for i in range(16):
            w.box(c-.84, 4.19+.31*i, .6, .039, .044, IRON, 1.065)


def build(m):
    m.prism(PLAN, 0, 2.1, ashlar("784745"), cap=False)
    m.prism(PLAN, 2.1, 19.35, brick("ac513e"), cap="cbc4b6")
    w = m.wall(*PLAN[:2])
    c = w.length/2
    entrance(m, w, c)
    for z in FLOORS:
        for dx in (-3.57, -1.05, 1.05, 3.57):
            x = c+dx
            sash(w, x, z, 1.15, 2.09, m.detail)
            w.box(x, z+2.09, 1.44, .19, .235, SAND, .065)
            if m.detail:
                w.box(x, z+2.325, 1.57, .26, .086, RIM, .09)
                if z == FLOORS[2] and abs(dx) > 3:
                    w.box(x, z-.75, 1.21, .145, .62, SAND, .04)
                    w.panel(x, z-.64, .93, .37, SHADE, .135)
    for z in (2.03, 5.63, 9.015, 15.42, 18.23):
        w.box(c, z, 9.93, .225, .138, SAND, .086)
    escape(m, w, c)
    for z, depth, h in ((18.49, .35, .13), (18.62, .28, .53),
                        (19.15, .63, .20)):
        w.box(c, z, 9.95, depth, h, IRON, depth/2-.02)
    if m.detail:
        for i in range(22):
            w.box(c-4.725+.45*i, 18.7, .145, .31, .45, metal("504345"), .35)
    # Yard and recessed air shafts. Keep party walls blank.
    for k, n in ((3, 4), (6, 5), (9, 1), (11, 1), (13, 2)):
        wall = m.wall(PLAN[k], PLAN[k+1])
        for z in (2.79, *FLOORS):
            for i in range(n):
                sash(wall, (i+.5)*wall.length/n, z, .99, 1.82, m.detail)
    for wall in m.walls(PLAN):
        wall.box(wall.length/2, 19.35, wall.length, .116, .23, "a18a77", -.063)
    m.box(1.93, .75, 19.35, 2.48, 3.19, 1.96, "918373")
    m.box(1.93, .75, 21.31, 2.66, 3.37, .14, metal("646566"))
    for x, y in ((-.6, 1.64), (-2.31, -5.55), (3.17, 8.29)):
        m.box(x, y, 19.35, 1.36, 1.55, .32, "908b82")
        m.box(x, y, 19.67, 1.19, 1.37, .13, glass("68808a"))
    for y in (-9.8, -7.4):
        m.box(-2.13, y, 19.35, 5.62, .21, .29, "ede1cc")
    for x,y in ((-3, 5), (3.93, 11), (.24, -4)):
        m.column(x, y, 19.35, .23, .8, IRON, 8)
        m.column(x, y, 20.15, .32, .12, "afa499", 8)
