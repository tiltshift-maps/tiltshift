"""240 Fifth, looking across the avenue toward the west side of the block."""
from art import brick, glass, metal, room_window

PLACE = dict(name="240 Fifth Avenue", group="building",
             at=[-73.98781685, 40.74450143], angle=-29.04,
             replace=[[0, 0, 2, 2]], view=[10, -.75, 10.6, 20.55, 38, -71], frame=320)

# Keep both short ends on the photogrammetric lines. Fit the long walls
# to the two independently registered generated faces.
F = 12.648
S, N = -5.09, 3.58
W = N - S
bronze = metal("54443b")
edge = metal("ab9475")
slate = "39373b"
stone = "e1d9c9"
sash = "353238"


def segment(m, wall, x, z, w, h, rise, paint, out):
    """Shallow parabolic head with a single material down to the sill."""
    assert w > 0 and h > rise > 0
    wall.panel(x, z, w, h-rise, paint, out)
    center = wall.pt(x, z+h-rise, out)
    count = 8 if m.detail else 4
    for i in range(count+1):
        u = 1-2*i/count
        point = wall.pt(x+u*w/2, z+h-rise*u*u, out)
        if i:
            m.tri(center, previous, point, paint)
        previous = point


def upper(m, wall):
    wall.panel(W/2, 9.32, W, 12.1, "d0c9bc", .025)
    for z, height in [(10.1, 2.83), (14.15, 2.52), (18., 1.82)]:
        for x in (1.56, 4.33, 7.1):
            pane = room_window("506070", *wall.pt(x, z))
            segment(m, wall, x, z, 1.44, height, .18, sash, .06)
            segment(m, wall, x, z+.07, 1.25, height-.16, .15, pane, .095)
            wall.box(x, z-.1, 1.62, .25, .13, stone, .09)
            wall.panel(x, z+height*.49, 1.31, .09, sash, .13)
            if m.detail:
                wall.box(x, z-.18, 1.49, .18, .08, "988b7c", .075)
                for sign in (-1, 1):
                    wall.panel(x+sign*.742, z+.04, .044, height-.24,
                               "b4a999" if sign < 0 else stone, .055)
                wall.panel(x, z+height*.49+.09, 1.23, .028, "998d82", .132)
    wall.box(W/2, 21.29, W-.04, .24, .13, stone, .09)


def shop(m, w):
    # The right-hand doorway is inset behind the display case.
    w.panel(W/2, 4.04, W, 5.28, slate, .03)
    w.panel(3.23, .02, 6.46, 4, slate, .025)
    w.panel(7.48, .02, 1.83, 3.92, bronze, -.83)
    w.panel(7.48, .14, 1.58, 3.34, glass("374452"), -.79)
    w.box(7.48, 0, 1.88, .91, .10, "91887d", -.415)
    for x in (.20, 6.32, 8.52):
        w.box(x, 0, .29, .19, 4.06, slate, .065)
    for i in range(3):
        x = 1.32 + 1.94*i
        w.panel(x, .4, 1.86, 3.32, room_window("425463", *w.pt(x, .4)), .075)
        w.box(x-.95, .36, .085, .145, 3.43, bronze, .085)
    w.box(3.25, .28, 5.84, .17, .115, edge, .1)
    w.box(4.31, 3.8, 8.19, .86, .17, bronze, .38)
    w.box(4.31, 3.84, 8.23, .09, .14, "ac8960", .84)
    w.box(W/2, 4.22, 8.21, .21, .89, bronze, .07)
    w.panel(W/2, 4.29, 8.04, .74, "e5ddca", .20)
    for i in range(4):
        x = 1.08 + 2.16*i
        w.panel(x, 5.35, 2.02, 2.59, room_window("81929a", *w.pt(x, 5.35)), .085)
        if m.detail:
            for dx in (-.89, .89):
                w.panel(x+dx, 5.4, .13, 2.47, "a59f92", .115)
    for x in (.07, 2.16, 4.32, 6.48, 8.56):
        w.box(x, 5.24, .095, .17, 2.81, bronze, .085)
    for z in (5.2, 7.98, 9.22):
        w.box(W/2, z, W-.02, .18, .1, edge, .09)
    if m.detail:
        for i in range(1, 8):
            w.panel(i*1.08, 8.1, .033, 1.1, "585155", .06)
        for x in (6.74, 7.48, 8.22):
            w.box(x, .12, .07, .12, 3.38, edge, -.745)
        for x in (7.36, 7.60):
            w.box(x, .99, .04, .14, .67, edge, -.745)
        w.panel(7.48, 2.84, 1.53, .09, bronze, -.735)
        w.panel(3.25, 3.09, 5.75, .08, bronze, .117)


def roof(m):
    zinc = metal("888782")
    # Low copings around a recessed membrane.
    for y in (S+.105, N-.105):
        m.box(0, y, 21.04, 2*F, .21, .38, "9e887a", top=zinc)
    for x in (F-.11, -F+.11):
        m.box(x, (N+S)/2, 21.04, .22, W-.42, .38, "a6998b", top=zinc)
    m.box(-9.8, -2.83, 21.04, 4.1, 3.54, 2.21, brick("926957"))
    m.box(-9.8, -2.83, 23.25, 4.28, 3.72, .14, zinc)
    m.box(-7.73, -2.35, 21.08, .09, 1.06, 1.9, slate)
    m.box(8.25, .89, 21.04, 2.42, 1.84, .29, "797574")
    m.box(8.25, .89, 21.33, 2.27, 1.68, .10, glass("50606b"))
    for x in (-5.87, -3.95):
        m.box(x, -3.24, 21.04, 1.5, 1.38, .83, zinc)
        if m.detail:
            m.column(x, -3.24, 21.87, .49, .065, slate, 12)
            for j in range(4):
                m.box(x, -2.54, 21.21+j*.14, 1.27, .04, .07, "45494b")
    if m.detail:
        for x in (7.24, 8.25, 9.26):
            m.box(x, .89, 21.43, .065, 1.68, .055, zinc)
        for x in (-6.7, -.82, 3.52):
            m.column(x, 2.68, 21.04, .16, .66, zinc, 8)
            m.column(x, 2.68, 21.7, .22, .08, slate, 8)


def build(m):
    party = brick("986d5b")
    m.prism([(-F,S), (F,S), (F,S+6.46), (F-.88,S+6.46),
             (F-.88,S+8.4), (F,S+8.4), (F,N), (-F,N)], 0, 4.04, party, cap=False)
    m.box(0, (S+N)/2, 4.04, 2*F, W, 17, party, top="676763")
    front = m.wall((F,S), (F,N))
    shop(m, front)
    upper(m, front)
    back = m.wall((-F,N), (-F,S))
    for z in (1.1, 5.7, 10.4, 14.35, 18.1):
        for s in (1.63, 4.31, 6.99):
            back.panel(s, z, 1.2, 1.96, sash)
            back.panel(s, z+.07, 1.04, 1.8, room_window("455360", *back.pt(s,z)), .07)
            if m.detail:
                back.panel(s, z+.96, 1.07, .08, sash, .103)
                back.box(s, z-.08, 1.34, .19, .09, "ae9280", .06)
    roof(m)
