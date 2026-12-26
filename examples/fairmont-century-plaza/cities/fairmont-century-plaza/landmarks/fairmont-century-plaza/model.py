"""Fairmont Century Plaza, a crescent of balconies on Avenue of the Stars.

The plan follows one circle. s runs along the street front from its middle,
n is the distance behind that front. -Y faces the street.
"""
from math import cos, sin

from art import clear_glass, glass, metal, warm

RADIUS = 179.84
DEEP = 24.3                      # eave to eave
EAVE = 68.1                      # half length of the roof
HALF = 65.9                      # half length of the balcony fronts
BAYS, BAY = 30, 4.312
FIRST, STOREY, ROWS = 8.5, 2.693, 14
SOFFIT, ROOF = 47.1, 48.9

CONCRETE = "cbc1b0"
PALE = "ddd5c6"
FLUTED = "b5a78f"
BRONZE = metal("4b4642")
ZINC = metal("6d747b")
PANE = glass("4a5b63")
RAIL = clear_glass("b8d2d2")
GRAVEL = "c9c5bb"
ROOMS = [warm("7a6a50"), warm("6f675a"), warm("77705f")]


def noise(*n):
    """A quiet scatter that is the same at both levels of detail."""
    v = 2166136261
    for q in n:
        v = ((v ^ (q+977))*16777619) & 0xffffffff
        v ^= v >> 13
    return (v % 9973)/9973


def at(s, n):
    a = s/RADIUS
    return ((RADIUS+n)*sin(a), (RADIUS+n)*cos(a)-RADIUS)


def ring(s0, s1, n0, n1, steps):
    """Counterclockwise outline of a piece of the crescent."""
    k = [s0+(s1-s0)*i/steps for i in range(steps+1)]
    return [at(s, n0) for s in k]+[at(s, n1) for s in k[::-1]]


REPLACE = ring(-EAVE, EAVE, 0, DEEP, 12)
PLACE = dict(
    name="Fairmont Century Plaza", at=[-118.415689071, 34.057527919], angle=129.92, group="building",
    view=[0, 8, 24, 17.5, 58, 252], detail=70, frame=470,
    replace=[REPLACE, ring(-32.5, -18.8, DEEP-.5, 29.3, 2)],
    lot=dict(ground=ring(-EAVE-1, -33.5, -1, DEEP+1, 6)[:7]+ring(-33.5, EAVE+1, -1, DEEP+1, 12)[1:-1]
             + [at(-17.8, DEEP+1), at(-17.8, 30.3), at(-33.5, 30.3), at(-33.5, DEEP+1)]
             + ring(-EAVE-1, -33.5, -1, DEEP+1, 6)[8:], surface="plaza"))


def slab(m, s0, s1, n0, n1, z, top, tint, steps, cap=None):
    m.prism(ring(s0, s1, n0, n1, steps), z, top, tint, cap=cap, bottom=True)


def side(m, front):
    """Fourteen rows of balconies between piers, on the street or garden side."""
    sign = 1 if front else -1
    edge = .62 if front else DEEP-.62        # balcony front
    door = 2.45 if front else DEEP-2.45      # glazing behind it
    start = -BAYS*BAY/2
    step = 1 if m.detail else 2

    def quad(s0, s1, n, z, h, tint):
        a, b = at(s0, n), at(s1, n)
        if not front:
            a, b = b, a
        m.quad((*a, z), (*b, z), (*b, z+h), (*a, z+h), tint)

    def tower(i):
        s = start+(i+.5)*BAY
        return not front and -29.4 < s < -21.8      # wholly behind the lift tower

    for row in range(ROWS):
        z = FIRST+row*STOREY
        for i in range(0, BAYS, step):
            if tower(i) and tower(i+step-1):
                continue
            s0 = start+i*BAY
            s1 = s0+step*BAY
            quad(s0, s1, door, z, STOREY, PANE)
            for j in range(i, i+step):
                pick = noise(row, j, 1 if front else 2)
                if pick < .13:
                    c = start+(j+.5)*BAY
                    w = 1.75 if pick < .07 else .95
                    quad(c-w, c+w, door-sign*.05, z+.1, 2.15, ROOMS[(row+j) % 3])
            if m.detail:
                # The slab bows out a little between its piers.
                c = (s0+s1)/2
                bow = edge-sign*.3
                p, q, r = at(s0+.2, edge), at(c, bow), at(s1-.2, edge)
                u, v = at(s0+.2, door), at(s1-.2, door)
                if not front:
                    p, r, u, v = r, p, v, u
                for a, b in ((p, q), (q, r)):
                    m.quad((*a, z-.2), (*b, z-.2), (*b, z+.12), (*a, z+.12), PALE)
                    m.quad((*a, z+.12), (*b, z+.12), (*b, z+1.08), (*a, z+1.08), RAIL)
                m.quad((*u, z-.2), (*v, z-.2), (*r, z-.2), (*p, z-.2), CONCRETE)
                m.tri((*p, z-.2), (*r, z-.2), (*q, z-.2), CONCRETE)
                m.quad((*p, z+.12), (*r, z+.12), (*v, z+.12), (*u, z+.12), PALE)
                m.tri((*p, z+.12), (*q, z+.12), (*r, z+.12), PALE)
            else:
                quad(s0, s1, edge, z-.2, .55, PALE)
    for i in range(0, BAYS+1, step):
        if tower(i) and tower(i-1):
            continue
        s = start+i*BAY
        w = .19 if m.detail else .3
        a, b = edge+sign*.05, door
        quad(s-w, s+w, a, 0, SOFFIT, CONCRETE)
        for k in (-w, w):
            p, q = at(s+k, a), at(s+k, b)
            if (k > 0) != front:
                p, q = q, p
            m.quad((*p, 0), (*q, 0), (*q, SOFFIT), (*p, SOFFIT), CONCRETE)


def ends(m):
    """Zinc panels on both ends with one strip of balconies between them."""
    for k in (-1, 1):
        s = k*HALF
        def quad(n0, n1, z, h, tint, out=0.):
            a, b = at(s+k*out, n0), at(s+k*out, n1)
            if k < 0:
                a, b = b, a
            m.quad((*a, z), (*b, z), (*b, z+h), (*a, z+h), tint)
        quad(.7, DEEP-.7, 0, SOFFIT, CONCRETE)
        for n0, n1 in ((1.6, 9.7), (14.6, DEEP-1.6)):
            quad(n0, n1, FIRST-1.5, SOFFIT-FIRST+1.5, ZINC, .12)
        quad(10.1, 14.2, FIRST, SOFFIT-FIRST, PANE, .1)
        for row in range(ROWS):
            z = FIRST+row*STOREY
            quad(10, 14.3, z-.2, 1.2 if m.detail else .7, PALE, .75)
            if m.detail:
                a, b, c, d = at(s, 10), at(s, 14.3), at(s+k*.75, 14.3), at(s+k*.75, 10)
                q = [(*p, z+1) for p in ((a, d, c, b) if k > 0 else (a, b, c, d))]
                m.quad(*q, PALE)


def base(m):
    """Tall glass ground floor, set behind the piers."""
    for n, front in ((2.5, True), (DEEP-2.5, False)):
        for i in range(BAYS):
            s0 = -BAYS*BAY/2+i*BAY
            a, b = at(s0, n), at(s0+BAY, n)
            if not front:
                a, b = b, a
            lit_room = noise(i, 7, int(front)) < .45
            m.quad((*a, 0), (*b, 0), (*b, FIRST), (*a, FIRST), PANE)
            if lit_room:
                wall = m.wall(a, b)
                wall.panel(wall.length/2, .4, wall.length-.5, 3.6, warm("b7a27c"), .05)
        if m.detail or front:
            edge = (.8, 2.5) if front else (DEEP-2.5, DEEP-.8)
            slab(m, -HALF, HALF, *edge, 4.0, 4.5, CONCRETE, 15 if m.detail else 8)
    # Arrival canopy, a thin sheet that falls slightly toward the street.
    k = [-16.3+34.5*i/8 for i in range(9)]
    for a, b in zip(k, k[1:]):
        p, q, r, t = at(a, -7.5), at(b, -7.5), at(b, 1), at(a, 1)
        m.quad((*p, 4.6), (*q, 4.6), (*r, 5.1), (*t, 5.1), PALE)
        m.quad((*t, 4.8), (*r, 4.8), (*q, 4.3), (*p, 4.3), warm("d8cdb6"))
        m.quad((*p, 4.3), (*q, 4.3), (*q, 4.6), (*p, 4.6), PALE)
    for s, n0, n1, flip in ((-16.3, 1, -7.5, 0), (18.2, -7.5, 1, 0)):
        a, b = at(s, n0), at(s, n1)
        za, zb = (5.1, 4.6) if n0 > n1 else (4.6, 5.1)
        m.quad((*a, za-.3), (*b, zb-.3), (*b, zb), (*a, za), PALE)
    for s in (-14, -3.5, 5.5, 16):
        m.column(*at(s, -6.6), 0, .28, 4.35, BRONZE, 8, cap=False)
    m.light(*at(1, -4), 3.5, 15, "ffdca8")


def roof(m):
    steps = 24 if m.detail else 12
    # The fluted eave runs all the way round and stands above the deck.
    m.prism(ring(-EAVE, EAVE, 0, DEEP, steps), SOFFIT, ROOF, FLUTED, cap=False, bottom=True)
    outer, inner = ring(-EAVE, EAVE, 0, DEEP, steps), ring(-EAVE+1.6, EAVE-1.6, 1.6, DEEP-1.6, steps)
    m.sides(outer, ROOF, inner, ROOF, PALE)
    m.sides(inner[::-1], 48.0, inner[::-1], ROOF, PALE)
    m.cap(inner, 48.0, GRAVEL)
    if m.detail:
        # Flutes, one shadow line at a time.
        n = 150
        for i in range(n):
            for front in (True, False):
                s = -EAVE+(i+.5)*2*EAVE/n
                a, b = at(s-.16, -.04 if front else DEEP+.04), at(s+.16, -.04 if front else DEEP+.04)
                if not front:
                    a, b = b, a
                m.quad((*a, SOFFIT+.25), (*b, SOFFIT+.25), (*b, ROOF-.3), (*a, ROOF-.3), "8d816d")
    # Penthouse and plant, stepped as surveyed.
    slab(m, -31.8, 35.7, 7, 17.2, 48.0, 53.4, BRONZE, 12, cap=GRAVEL)
    slab(m, 26.7, 35.7, 17.2, 23.2, 48.0, 53.4, BRONZE, 2, cap=GRAVEL)
    slab(m, 35.7, 41.6, 12.8, 19.4, 48.0, 51.9, ZINC, 2)
    slab(m, -36, -31.8, 11.8, 19.6, 48.0, 53.4, ZINC, 2, cap=GRAVEL)
    # Bronze lift tower on the garden side, with its own eave.
    slab(m, -31.6, -19.6, 17.2, 28.3, 0, 53.4, BRONZE, 2, cap=GRAVEL)
    slab(m, -32.5, -18.8, DEEP-.2, 29.3, SOFFIT, ROOF, PALE, 2)
    if m.detail:
        for s, n, w in ((-46, 12, 2.4), (59.5, 16, 2.6), (59.5, 7.8, 3)):
            m.column(*at(s, n), 48.0, w/2, 2.2, ZINC, 10)
        slab(m, 45.4, 56, 10, 13.7, 48.0, 48.15, glass("3f7f94"), 3)


def build(m):
    side(m, True)
    side(m, False)
    ends(m)
    base(m)
    roof(m)
