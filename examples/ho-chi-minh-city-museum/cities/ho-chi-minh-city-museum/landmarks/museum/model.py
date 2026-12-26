"""Museum of Ho Chi Minh City, the former Gia Long Palace. Colonnade, pediment and curved porch.

The plan follows an Open Buildings outline. Heights, bays and the roof are rounded
estimates judged by eye. Metres, with the Ly Tu Trong Street front on -Y.
"""
from math import cos, pi, sin
from art import glass, rectangle, shingle, warm
from details import pediment

HALF, FRONT, BACK, REAR = 33.1, -13.1, 5.3, 20.5
WINGS = ((-33.1, -22.5), (22.0, 33.1))
STAIR = (-6.0, 4.9, 11.8)        # x from, x to, back
PLINTH, CAPITAL, CORNICE, PARAPET = 2.2, 10.2, 12.4, 13.2
CENTRE = 5.7                     # half width of the pedimented middle

PLACE = dict(name="Museum of Ho Chi Minh City", at=[106.69968447, 10.77594367], angle=-132.1,
             group="attraction", view=[0, -4, 6, 17.6, 58, 162], detail=62,
             replace=[[[-HALF, FRONT], [HALF, FRONT], [HALF, REAR], [WINGS[1][0], REAR], [WINGS[1][0], BACK],
                       [STAIR[1], BACK], [STAIR[1], STAIR[2]], [STAIR[0], STAIR[2]], [STAIR[0], BACK],
                       [WINGS[0][1], BACK], [WINGS[0][1], REAR], [-HALF, REAR]]],
             lot=dict(ground=[-36, -26, 36, 22.5]))

WALL = "dcdfe5"
TRIM = "f0f2f5"
SHADE = "b7bfcc"
SHUTTER = "c6ccd6"
DARK = glass("3a414d")
TILE = shingle("9c7063")
DRIVE = "77777a"
HEDGE = "6f8d52"


def opening(m, wall, s, i, w=1.5):
    """A tall shuttered door below, a carved panel, and a window above."""
    lower = warm("a98457") if (i*5+1) % 7 == 0 else DARK
    upper = warm("a98457") if (i*3+2) % 6 == 0 else DARK
    wall.panel(s, PLINTH+.5, w, 3.4, lower, .05)
    wall.panel(s, 7.1, w, 2.5, upper, .05)
    if m.detail:
        for d in (-1, 1):
            wall.panel(s+d*w*.36, PLINTH+.5, w*.27, 3.4, SHUTTER, .1)
            wall.panel(s+d*w*.36, 7.1, w*.27, 2.5, SHUTTER, .1)
        wall.box(s, 6.25, w+.5, .3, .25, TRIM, .08)
        wall.panel(s, 6.55, w, .45, SHADE, .1)


def column(m, x, y, r=.52):
    n = 12 if m.detail else 6
    if m.detail:
        m.box(x, y, PLINTH, 1.35, 1.35, .3, TRIM, bottom=False)
        m.column(x, y, PLINTH+.3, .64, .3, TRIM, n)
    m.column(x, y, PLINTH, r, 7.2, TRIM, n, r*.86, cap=False)
    m.column(x, y, CAPITAL-.85, r*.88, .6, TRIM, n, r*1.35, cap=False)
    m.box(x, y, CAPITAL-.25, 1.3, 1.3, .25, TRIM)


def pier(m, wall, s, w=1.2):
    wall.box(s, PLINTH, w, .5, CAPITAL-PLINTH, WALL, .12)
    if m.detail:
        wall.box(s, PLINTH, w+.25, .7, .5, TRIM, .12)
        wall.box(s, CAPITAL-.8, w+.3, .75, .8, TRIM, .12)


def shell(m, ring):
    """Plinth, wall, entablature and parapet around an outline."""
    m.prism(ring, 0, PLINTH, WALL, cap=TRIM)
    m.prism(ring, PLINTH, CAPITAL, WALL, cap=False)
    m.prism(ring, CAPITAL, CORNICE, WALL, cap=TRIM)
    for wall in m.walls(ring):
        wall.box(wall.length/2, PLINTH-.3, wall.length+.5, .5, .3, TRIM)
        wall.box(wall.length/2, CORNICE-.75, wall.length+.9, .9, .3, TRIM, .1)
        wall.box(wall.length/2, CORNICE-.45, wall.length+1.7, 1.7, .45, TRIM, .1)
        wall.box(wall.length/2, CORNICE, wall.length+.3, .5, PARAPET-CORNICE, SHADE, .1, top=TRIM)
        if m.detail:
            wall.row(round(wall.length/.7), CORNICE-1.1, .3, .38, TRIM, out=.12)


def crest(m, wall, step=4.1):
    """Shell ornaments spaced along the parapet."""
    if not m.detail:
        return
    n = max(1, round(wall.length/step))
    for i in range(n+1):
        x, y = wall.xy(min(max(wall.length*i/n, .3), wall.length-.3), .1)
        m.ellipsoid(x, y, PARAPET-.1, .42, .42, .95, TRIM, 7, 4)


def roof(m, x0, x1, y0, y1, h, z=CORNICE+.2):
    x, y, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
    k = min(w, d)/2
    m.prism(rectangle(x, y, w, d), z, z+h, TILE, roof=rectangle(x, y, w-2*k+.3, d-2*k+.3))


def building(m):
    ring = [(-HALF, FRONT+1), (HALF, FRONT+1), (HALF, REAR), (WINGS[1][0], REAR), (WINGS[1][0], BACK),
            (WINGS[0][1], BACK), (WINGS[0][1], REAR), (-HALF, REAR)]
    shell(m, ring)
    walls = m.walls(ring)
    front = walls[0]
    # Colonnades either side of the middle, ending in a paired bay at each corner.
    m.box(0, FRONT+.55, 0, 2*HALF, 1.1, PLINTH, WALL, bottom=False, top=TRIM)
    m.box(0, FRONT+.4, CAPITAL, 2*HALF, 1.4, CORNICE-CAPITAL, WALL)
    m.box(0, FRONT+.3, CORNICE-.45, 2*HALF+1.7, 2.6, .45, TRIM)
    m.box(0, FRONT+.1, CORNICE, 2*HALF, .5, PARAPET-CORNICE, SHADE, top=TRIM)
    for s in (-1, 1):
        for i in range(7):
            column(m, s*(CENTRE+2.75+2.55*i), FRONT+.5)
        for i in range(8):
            opening(m, front, HALF+s*(CENTRE+1.5+2.55*i), i+4+s*3)
        for x, square in ((26.1, True), (27.6, False), (31.0, False), (32.4, True)):
            if square:
                m.box(s*x, FRONT+.6, PLINTH, 1.25, 1.2, CAPITAL-PLINTH, WALL, bottom=False)
                m.box(s*x, FRONT+.55, CAPITAL-.8, 1.5, 1.5, .8, TRIM)
            else:
                column(m, s*x, FRONT+.5)
        opening(m, front, HALF+s*29.3, 9+s)
    crest(m, m.wall((-HALF, FRONT+.1), (-CENTRE-1, FRONT+.1)))
    crest(m, m.wall((CENTRE+1, FRONT+.1), (HALF, FRONT+.1)))
    # Pilasters and shutters on the sides and the garden court.
    for k, wall in enumerate(walls[1:], 1):
        n = max(3, round(wall.length/3.3))
        for i in range(n):
            opening(m, wall, wall.length*(i+.5)/n, i+k*3)
        for i in range(n+1):
            pier(m, wall, min(max(wall.length*i/n, .6), wall.length-.6))
    crest(m, walls[1])
    crest(m, walls[7])
    roof(m, -HALF+.7, HALF-.7, FRONT+1.7, BACK-.6, 1.7)
    for x0, x1 in WINGS:
        roof(m, x0+.6, x1-.6, FRONT+1.7, REAR-.6, 1.5)
    # Rear staircase hall.
    x0, x1, y1 = STAIR
    m.box((x0+x1)/2, (BACK+y1)/2, 0, x1-x0, y1-BACK, 11, WALL, bottom=False, top=TRIM)
    m.box((x0+x1)/2, (BACK+y1)/2, 10.6, x1-x0+.8, y1-BACK+.8, .4, TRIM)
    back = m.wall((x1, y1), (x0, y1))
    for i in range(3):
        back.arch(back.length*(i+.5)/3, 3.6, 2, 5.4, warm("a98457") if i == 1 else DARK, .06, 8)
        if m.detail:
            back.box(back.length*i/3+.5, 0, .7, .3, 10.6, TRIM, .1)
    m.box((x0+x1)/2, y1+1.2, 0, 7, 2.4, .7, TRIM, bottom=False)


def middle(m):
    """Projecting centre with its pediment, and the curved carriage porch of 1943."""
    y = FRONT-.9
    m.box(0, y+1.6, 0, 2*CENTRE, 3.2, 14.6, WALL, bottom=False)
    wall = m.wall((-CENTRE, y), (CENTRE, y))
    wall.box(CENTRE, 14.2, 2*CENTRE+1.4, 1.1, .4, TRIM, .2)
    wall.box(CENTRE, CORNICE-.45, 2*CENTRE+1.2, 1, .45, TRIM, .2)
    wall.panel(CENTRE, 12.9, 8.8, .9, SHADE, .08)
    pediment(wall, CENTRE, 14.7, 2*CENTRE+1.2, 2.9, SHADE, TRIM, .3)
    m.tri((-CENTRE-.6, y+3.2, 14.6), (0, y+3.2, 17.6), (CENTRE+.6, y+3.2, 14.6), SHADE)
    for s in (-1, 1):
        a, b = (s*(CENTRE+.6), y-.3, 14.6), (s*(CENTRE+.6), y+3.2, 14.6)
        c, d = (0, y+3.2, 17.6), (0, y-.3, 17.6)
        m.quad(*((a, b, c, d) if s > 0 else (d, c, b, a)), TILE)
        for x in (4.9, 2.9):
            wall.box(CENTRE+s*x, PLINTH, 1, .4, CORNICE-PLINTH-.4, TRIM, .1)
    wall.arch(CENTRE, 7.7, 3, 3.9, TRIM, .1, 12)
    wall.arch(CENTRE, 7.9, 2.3, 3.4, warm("a98457"), .16, 12)
    if m.detail:
        m.ellipsoid(0, y-.3, 15.2, .8, .2, 1.2, TRIM, 8, 5)
        for s in (-1, 1):
            m.ellipsoid(s*2.2, y-.3, 15, 1.1, .18, .7, TRIM, 8, 4)

    # Porch: straight sides, then a shallow curve toward the street.
    n = 14 if m.detail else 7
    curve = [(-6*cos(pi*i/n), y-3.6-3*sin(pi*i/n)) for i in range(n+1)]
    slab = [(-6, y)]+curve+[(6, y)]
    m.prism(slab, 0, .9, SHADE, cap=TRIM)
    m.prism(slab, 6.1, 7.3, WALL, cap=TRIM, bottom=True)
    rim = [(x*1.05, y-.0 if v == y else v-.3) for x, v in slab]
    m.prism(rim, 7.0, 7.35, TRIM, cap=TRIM, bottom=True)
    rail = [(x*.98, v) for x, v in slab]
    m.rail([(*p, 8.35) for p in rail], .13, TRIM, 4)
    if m.detail:
        for a, b in zip(rail, rail[1:]):
            steps = max(1, round(((b[0]-a[0])**2+(b[1]-a[1])**2)**.5/.45))
            for k in range(steps):
                m.column(a[0]+(b[0]-a[0])*k/steps, a[1]+(b[1]-a[1])*k/steps, 7.35, .11, .95, TRIM, 5, cap=False)
    for s in (-1, 1):
        m.box(s*5.3, y-3.3, .9, 1.2, 1.3, 5.2, WALL, bottom=False, top=False)
        for a in (.32, .42):
            m.column(-s*5.5*cos(pi*a), y-3.6-2.6*sin(pi*a), .9, .4, 5.2, TRIM, 12 if m.detail else 6, .35, cap=False)
    door = m.wall((-3, y-.02), (3, y-.02))
    door.arch(3, .9, 2.8, 4.6, warm("a98457"), .06, 10)
    for s in (-1, 1):
        door.panel(3+s*2.3, .9, 1.1, 3.6, DARK, .06)
    for i in range(5):
        w = 7.4-.5*i
        m.box(0, y-6.6-1.6*(5-i)/5/2, i*.18, w, 1.6*(5-i)/5+.6, .18, SHADE, bottom=False)


def build(m):
    y = FRONT
    m.box(0, y-7, 0, 71, 5.2, .06, DRIVE, bottom=False)
    m.box(0, y-11, 0, 13, 3, .06, DRIVE, bottom=False)
    building(m)
    middle(m)
    if m.detail:
        for x in (-28, -20, -12, 12, 20, 28):
            m.box(x, y-2.6, 0, 6.4, 1.3, .7, HEDGE, bottom=False)
        for x, v, h in ((-15, 13, 7), (15, 14, 7.5), (-10, 18, 6), (9, 19, 6.5)):
            m.tree(x, v, 0, h)
    for x in (-24, -12, 12, 24):
        m.light(x, y-4.5, 3.5, 8, "ffe0b4")
    m.light(0, y-5, 5, 8, "ffd9a0")
