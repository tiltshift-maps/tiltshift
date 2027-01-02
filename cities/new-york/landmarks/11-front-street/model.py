from math import sin, cos, pi, hypot
from art import brick, metal, room_window

PLACE = dict(name="NYPD Brooklyn Property Office", group="building",
             at=[-73.99304197, 40.70303302], angle=0, frame=365,
             view=[13, 11, 6, 18.92, 59, -148], replace=[[0, 0, 3, 3]])

# Clockwise survey corners from the western kink. Split only at roof breaks.
A, B, C = (-41.457, 9.596), (-40.623, 27.737), (34.071, 24.299)
D, E, F = (31.209, -37.936), (12.572, -41.150), (9.674, -24.326)
G, H, J = (-1.711, -23.140), (-5.277, -14.275), (-27.532, -23.236)
P, Q = (-34.438, -6.954), (-32.859, 27.380)
R, S = (-33.620, 10.837), (-41.384, 11.194)
masonry = brick("985543")
iron = metal("353d42")
slate = metal("596564")
stone = "b3a599"


def terrace(m, ring, height, surface):
    # Inward parapet, with the roof membrane below the cap.
    normals = []
    for (x, y), (u, v) in zip(ring, ring[1:] + ring[:1]):
        d = hypot(u-x, v-y)
        normals.append(((y-v)/d, (u-x)/d))
    inside = []
    for i, (x, y) in enumerate(ring):
        a, b = normals[i-1]
        c, d = normals[i]
        t = .31 / (1+a*c+b*d)
        inside.append((x+t*(a+c), y+t*(b+d)))
    m.sides(ring, height-.14, ring, height, stone)
    m.cap(ring, height, "c1b6ab", [inside])
    m.sides(inside[::-1], height-.42, inside[::-1], height, brick("764436"))
    m.cap(inside, height-.42, surface)


def sash(m, w, x, z, width, h, grille=False):
    pane = room_window("40565b" if grille else "526a70", *w.pt(x, z))
    w.panel(x, z, width, h, iron, .038)
    w.panel(x, z+.1, width-.20, h-.20, pane, .071)
    w.box(x, z-.14, width+.26, .27, .14, stone, .06)
    if m.detail:
        w.panel(x, z+h, width+.14, .24, brick("814432"), .044)
        w.panel(x, z+.1, .075, h-.2, iron, .102)
        for f in (.34, .67):
            w.panel(x, z+f*h, width-.2, .07, iron, .115)
        if grille:
            for k in (-2, -1, 1, 2):
                w.panel(x+k*width/6, z+.08, .043, h-.16, iron, .126)


def shutter(m, w, x, z, width, h):
    w.panel(x, z, width, h, iron, .04)
    w.panel(x, z+.07, width-.24, h-.16, slate, .08)
    w.box(x, z+h, width+.23, .34, .35, iron, .11)
    if m.detail:
        for j in range(1, int(h/.19)):
            w.panel(x, z+j*.19, width-.25, .053, "303739", .105)


def warehouse(m, w, n, loading):
    step = (w.length-1.5)/n
    start = .06
    for i in range(n):
        x = .75 + (i+.5)*step
        sash(m, w, x, 6.01, 2.33, 2.39, True)
        if i in loading:
            width = min(4.15, step-.35)
            end = x-width/2
            w.box((start+end)/2, .04, end-start, .12, .62, "79675a", .016)
            start = x+width/2
            shutter(m, w, x, .05, width, 4.26)
            if m.detail:
                for side in (-1, 1):
                    w.box(x+side*(width/2+.085), .04, .17, .23, 4.25, iron, .062)
        else:
            shutter(m, w, x, 1.57, 2.38, 2.69)
            w.box(x, 1.39, 2.65, .32, .18, stone, .07)
            if m.detail and i % 4 == 1:
                w.box(x, 1.84, 1.17, .62, .68, metal("948e83"), .24)
                w.panel(x, 1.95, .94, .44, iron, .56)
        if m.detail and i % 4 == 0:
            w.box(x+1.72, 5.09, .43, .36, .21, iron, .11)
            w.panel(x+1.72, 5.11, .32, .11, "d6c6a8", .30)
    end = w.length-.06
    w.box((start+end)/2, .04, end-start, .12, .62, "79675a", .016)


def entrance(m, w):
    # Raised office doorway and side flight in the Front Street recess.
    x = 7.8
    w.panel(x, 1.6, 2.01, 3.07, iron, .06)
    w.panel(x, 1.67, 1.77, 2.87, metal("28435a"), .1)
    w.panel(x, 3.03, 1.33, 1.21, room_window("425560", *w.pt(x, 3.03)), .14)
    w.box(x, 4.72, 2.55, 1.04, .19, iron, .47)
    w.box(x, 0, 2.6, 1.85, 1.62, "706760", .9)
    for i in range(9):
        w.box(x-1.46-i*.32, 0, .32, 1.72, 1.62-.18*i, "877e72", .91)
    for off in (.12, 1.73):
        for i in (0, 3, 6, 9):
            w.box(x-1.3-i*.32, max(0, 1.58-.18*i), .085, .085, 1.06, iron, off)
        for h in (.55, 1.0):
            m.beam(w.pt(x-1.30, 1.62+h, off), w.pt(x-4.18, h, off), .057, iron)
    for i in (0, 1):
        w.box(x+1.22*i, 1.6, .09, .09, 1.05, iron, 1.73)
    for h in (2.17, 2.62):
        w.box(x-.04, h-.045, 2.56, .09, .09, iron, 1.73)


def hood(m, x, y):
    w = m.wall((x-3, y), (x+3, y))
    w.box(3, 10.78, 6, 3.62, .61, slate)
    n = 10 if m.detail else 5
    for i in range(n):
        def edge(j, u):
            a = pi*j/n
            return w.pt(u, 11.39+1.38*sin(a), 1.81*cos(a))
        m.quad(edge(i, 0), edge(i, 6), edge(i+1, 6), edge(i+1, 0), metal("769487"))
        for u in (0, 6):
            m.tri(w.pt(u, 11.39), edge(i, u), edge(i+1, u), iron)
    if m.detail:
        for j in range(1, 6):
            w.panel(3, 10.8+j*.087, 5.76, .04, iron, 1.84)


def build(m):
    for ring, z, roof in [
        ([P, J, H, G, F, E, D, C, Q], 11.2, "bcae99"),
        ([S, R, Q, B], 7, "ad9d86"),
        ([A, P, R, S], 5.4, "958877"),
    ]:
        terrace(m, ring, z, roof)
        for a, b in zip(ring, ring[1:]+ring[:1]):
            base = {(Q, P): None, (S, R): 5.4, (R, Q): None,
                    (P, R): None, (R, S): None}.get((a, b), 0)
            if base is not None:
                w = m.wall(a, b)
                w.panel(w.length/2, base, w.length, z-.14-base, masonry, 0)
    for a, b, z in [(Q, R, 7), (R, P, 5.4)]:
        w = m.wall(a, b)
        w.panel(w.length/2, z, w.length, 11.06-z, masonry, 0)

    warehouse(m, m.wall(C, Q), 14, (0, 11))
    warehouse(m, m.wall(D, C), 13, (2, 3, 10))
    front = m.wall(E, D)
    for x in (3.2, 8.3, 15.1):
        sash(m, front, x, 6.2, 2.52, 2.16)
    shutter(m, front, 14.8, .04, 4.72, 4.34)
    for x in (3.2, 8.3):
        sash(m, front, x, 2.22, 1.6, 1.84, True)
    office = m.wall(G, F)
    entrance(m, office)
    for x in (2.7, 7.8):
        sash(m, office, x, 6.12, 2.97, 2.39)
    sash(m, office, 2.7, 2.6, 2.7, 1.78)
    for a, b in [(H, G), (F, E), (J, H), (Q, B), (B, S)]:
        w = m.wall(a, b)
        count = int(w.length/4)
        for i in range(count):
            x = w.length*(i+.5)/count
            if a in (Q, B):
                shutter(m, w, x, 1.1, 2.16, 2.83)
            elif a != J or i >= 3:
                sash(m, w, x, 6.32, 1.53, 1.85, True)
    hood(m, -27, -11.5)
    hood(m, -24.5, -17.7)
    # Water Street mushroom vent, service penthouse and two smaller cowls.
    m.column(16, 19, 10.78, 1.04, 1.44, slate)
    m.column(16, 19, 12.22, 1.48, .23, iron)
    m.column(16, 19, 12.45, 1.48, .62, metal("abb4aa"), upper=.5)
    m.box(31.26, 20.35, 10.78, 2.55, 5.28, 1.95, slate, -.046)
    m.box(31.26, 20.35, 12.73, 2.79, 5.54, .18, iron, -.046)
    for x, y in [(21, 9), (20, 5)]:
        m.column(x, y, 10.78, .45, 1.16, iron, 8)
        m.column(x, y, 11.94, .73, .33, slate, 8, upper=.53)
    if m.detail:
        for x, y in [(26, 19.9), (27, 14)]:
            m.box(x, y, 10.78, 2.65, 2.4, .1, "918675", -.046)
            for i in (-1, 0, 1):
                m.box(x+i*.76, y-i*.035, 10.88, .64, 2.13, .05, "ad9f8a", -.046)
