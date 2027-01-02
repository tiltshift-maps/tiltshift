"""The market loft at the northwest corner of Ninth and West 14th."""
from art import brick, glass, metal, room_window

PLACE = dict(name="401 West 14th Street", at=[-74.00553687, 40.74135648],
             group="building", angle=-28.00822, replace=[[0, 0, 4, 4]],
             view=[2, -3, 8, 19.36, 44, -12], detail=56)

# Street axes. Meet the existing north wall along its generated face.
PLAN = [(-19.018, -16.35), (18.565, -16.35), (19.082, 15.877), (-18.36, 16.733)]
CLAY = brick("ceb296")
STUCCO = "ebd7b9"
STONE = "e6cdb0"
IRON = metal("313337")
STEEL = metal("485056")
DECK = 13.65


def lozenge(m, w, x, z, r):
    m.quad(*(w.pt(x+u, z+v, .126) for u, v in [(0, -r), (r, 0), (0, r), (-r, 0)]),
           "923f30")


def opening(m, w, x, z, width, height, shop=False, door=False):
    assert width > 2 and height > 2
    pane = room_window("638590" if shop else "526f7b", *w.pt(x, z))
    w.panel(x, z, width, height, IRON, .047)
    w.panel(x, z+.09, width-.18, height-.18, pane, .085)
    if shop:
        w.panel(x, z+height-.98, width-.15, .11, IRON, .13)
        if door:
            w.box(x, z, 2.24, .24, height-.98, STEEL, .105)
            for dx in (-.535, .535):
                w.panel(x+dx, z+.11, .97, height-1.2, pane, .25)
                if m.detail:
                    w.box(x+dx*.33, z+.86, .05, .12, .69, STONE, .29)
        else:
            for dx in (-.18, .18):
                w.panel(x+width*dx, z, .088, height, IRON, .163)
        return

    w.box(x, z-.115, width+.12, .245, .115, STONE, .08)
    # Four lights high. Stronger divisions flank the central five lights.
    for j in range(1, 14):
        major = j in (4, 9)
        if major or m.detail:
            w.panel(x+width*(j/13-.5), z, .096 if major else .044, height, IRON, .15)
    for j in ((1, 2, 3) if m.detail else (2,)):
        w.panel(x, z+height*j/4, width, .05, IRON, .122)


def street(m, w, avenue):
    pitch = w.length/6
    for i in range(6):
        x = (i+.5)*pitch
        width = pitch-.64
        end = i in (0, 5)
        middle = i in (2, 3)
        opening(m, w, x, .1, width, 4.12, True, i in ((5,) if avenue else (1, 3, 5)))
        for z in (5.47, 9.58):
            opening(m, w, x, z, width, 2.84)
        for z in (4.55, 8.63):
            w.panel(x, z, width-.12, .53, STUCCO, .072)
            for k in (-1, 0, 1):
                lozenge(m, w, x+k*width*.24, z+.26, .125)
            if m.detail:
                w.box(x, z-.088, width, .17, .075, "b4967f", .048)
        if middle and i == 3:
            continue
        span = pitch*(2 if middle else 1)
        c = x+pitch/2 if middle else x
        crest = 15.96 if end else 14.55 if middle else 14.19
        w.box(c, DECK, span, .46, crest-DECK, CLAY, -.23)
        w.panel(c, 12.78, span-.76, crest-13.21, STUCCO, .072)
        if not middle:
            for k in (-1, 0, 1):
                lozenge(m, w, c+k*width*.24, 14.14 if end else 13.27,
                        .54 if end and k == 0 else .26)
        if end:
            for sign in (-1, 1):
                post = c+sign*(span/2-.31)
                w.box(post, 12.55, .59, .64, 3.52, CLAY, -.218)
                w.box(post, 16.07, .62, .68, .12, STONE, -.205)
                m.beam(w.pt(post, 15.94, -.22), w.pt(c, 16.12, -.22), .19, STONE, 4)
        else:
            w.box(c, crest, span, .54, .09, STONE, -.22)
    if avenue:
        return
    # Suspended loading canopy over four western bays.
    run = pitch*4-.38
    mid = .19+run/2
    w.box(mid, 4.46, run, 4.05, .085, glass("8da6a7"), 2)
    w.box(mid, 4.19, run, .19, .27, STEEL, 3.96)
    n = 16 if m.detail else 8
    for j in range(n+1):
        x = .30+(run-.22)*j/n
        w.box(x, 4.22, .15, 3.92, .24, IRON, 1.9)
        if j % (n//4) == 0:
            m.beam(w.pt(x, 4.54, 3.85), w.pt(x, 8.55, 0), .048, STEEL, 4)


def sign(m, w):
    mid = w.length/2
    w.box(mid, 19.13, w.length, .28, 6.55, STEEL)
    w.panel(mid, 19.23, w.length-.18, 6.33, "9caebc", .17)
    w.box(mid, 18.91, w.length, 1.18, .22, IRON, .4)
    for j in range(5):
        s = .34+(w.length-.68)*j/4
        w.box(s, DECK, .22, .29, 5.26, IRON)
        if j:
            prev = s-(w.length-.68)/4
            m.beam(w.pt(prev, DECK), w.pt(s, 19), .084, STEEL, 4)
            if m.detail:
                m.beam(w.pt(s, DECK), w.pt(prev, 19), .07, STEEL, 4)
                w.box(s, 19.13, .105, .18, 6.44, IRON, -.21)
                w.box(s, 19.13, .55, .23, .24, STEEL, .83)


def roof(m):
    m.box(-3, 4.75, DECK, 24, 19, 3.88, STEEL)
    m.box(-3, 4.75, 17.53, 24.32, 19.32, .18, "45464b")
    for w in (m.wall((-15, -4.75), (9, -4.75)), m.wall((9, -4.75), (9, 14.25))):
        for i in range(8):
            x = (i+.5)*w.length/8
            w.panel(x, 14, w.length/8-.13, 3.13, room_window("56747e", *w.pt(x, 14)))
    for x in (-7, -.6):
        m.box(x, 3, 17.71, 2.47, 4.42, .24, "aaa89c")
        m.box(x, 3, 17.95, 2.14, 4.14, .11, glass("bfceca"))
        if m.detail:
            for j in range(-2, 3):
                m.box(x, 3+j*.74, 18.06, 2.21, .064, .06, STEEL)
    m.box(-2, 10, 17.71, 4.72, 3, 1.68, brick("935f50"), top="ab8371")
    for x, y, z in [(-13, 4, 17.71), (14, -14, DECK), (16.6, -14, DECK),
                    (16.5, 10, DECK), (-16.6, -12, DECK)]:
        m.box(x, y, z, 2.32, 3.93, 1.45, metal("909593"))
        for dy in (-.95, .95):
            m.column(x, y+dy, z+1.45, .8, .14, IRON, 12 if m.detail else 6)
            if m.detail:
                m.column(x, y+dy, z+1.59, .52, .06, STEEL, 10)
    m.box(-7, -9.2, DECK, 14, 7.6, .11, "967663")
    if m.detail:
        for j in range(6):
            m.box(-7, -12+j, DECK+.11, 13.96, .045, .02, "785a49")
    sign(m, m.wall((-11, -14.3), (5, -14.3)))
    sign(m, m.wall((5, -14.3), (15.7, -.6)))


def build(m):
    m.prism(PLAN, 0, DECK, CLAY, cap="686562")
    front, side, north, west = m.walls(PLAN)
    street(m, front, False)
    street(m, side, True)
    for wall in (north, west):
        wall.box(wall.length/2, DECK, wall.length-1.1, .31, .68, CLAY, -.17)
    roof(m)
