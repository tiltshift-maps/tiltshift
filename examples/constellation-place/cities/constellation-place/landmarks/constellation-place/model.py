"""Constellation Place, 10250 Constellation Boulevard.

The plan looks the same after half a turn: each long side runs straight and
then sweeps round one corner. +X runs along the tower, zero is the pavement.
"""
from math import hypot

from art import glass, metal, warm

PLACE = dict(name="Constellation Place", at=[-118.417440756, 34.057089337], angle=39.59, group="tower",
             view=[0, 0, 70, 16.9, 58, 190], detail=70, frame=420, replace=[], lot={})

STOREY, FIRST = 4.0, 15.5            # window floors start above a tall base
MODULE = 4.5                         # pier spacing, shifted half a bay every third floor
LOW, WING, SHOULDER = 43.1, 51.4, 123.9
ROOF, TOP = 139.8, 141.2

PALE = "e0e1dd"
FRAME = "c4c9cb"
GLASS = glass("51687a")
DEEP = glass("39495a")
PANEL = metal("9aa3a9")
DECK = "c7c5bf"
ROOMS = [warm("6f675a"), warm("6a665f"), warm("756c5d")]

# One long side from the northwest shoulder round to the end wall.
SWEEP = [(-31.7, 17.42), (-20.6, 17.42), (-20.4, 18), (12, 18), (16, 17.5), (20, 16.4), (24, 14.75),
         (28, 12.4), (31, 9.85), (34.3, 6.2)]


def turn(points):
    return [(-x, -y) for x, y in points]


def noise(*n):
    """A quiet scatter that is the same at both levels of detail."""
    v = 2166136261
    for q in n:
        v = ((v ^ (q+977))*16777619) & 0xffffffff
        v ^= v >> 13
    return (v % 9973)/9973


# Counterclockwise outlines. The end wall sits a little inside the sweep.
HALF = [(31.7, -17.42), (31.7, 6.2)]
MAIN = HALF+[p for p in SWEEP[::-1] if p != SWEEP[0]]+turn(HALF)+turn([p for p in SWEEP[::-1] if p != SWEEP[0]])
FOOT = ([(42.4, -17.4), (42.4, 5.5), (34, 5.5)]+[p for p in SWEEP[::-1] if p != SWEEP[0]])
FOOT = FOOT+turn(FOOT)


def grow(ring, d):
    """Push every corner outward by about d metres."""
    out, n = [], len(ring)
    for i, (x, y) in enumerate(ring):
        ax, ay = ring[i-1]
        bx, by = ring[(i+1) % n]
        u, v = (y-ay)/(hypot(x-ax, y-ay) or 1), -(x-ax)/(hypot(x-ax, y-ay) or 1)
        p, q = (by-y)/(hypot(bx-x, by-y) or 1), -(bx-x)/(hypot(bx-x, by-y) or 1)
        k = 1+u*p+v*q
        out.append((round(x+d*(u+p)/max(.5, k), 2), round(y+d*(v+q)/max(.5, k), 2)))
    return out


PLACE["replace"] = [FOOT]
PLACE["lot"] = dict(ground=grow(FOOT, 1.1), surface="plaza")


def skin(m, path, low, high, key, tint=GLASS):
    """Glass with pale bands and piers along a run of walls, measured as one length."""
    start = 0
    total = sum(hypot(b[0]-a[0], b[1]-a[1]) for a, b in zip(path, path[1:]))
    for a, b in zip(path, path[1:]):
        wall = m.wall(a, b)
        n = wall.length
        wall.panel(n/2, low, n, high-low, tint, 0)
        level = 0
        while FIRST+level*STOREY < high-1:
            z = FIRST+level*STOREY
            if z >= low-.1:
                strong = level % 3 == 0
                h, out = (.95, .3) if strong else (.42, .16)
                if m.detail or strong:
                    wall.panel(n/2, z-h/2, n+(.3 if strong else 0), h, PALE if strong else FRAME, out)
                # Piers and lit rooms, placed along the whole run.
                shift = (level//3 % 2)*MODULE/2
                k = int((start-total/2-shift)//MODULE)
                while True:
                    s = k*MODULE+shift+total/2-start
                    k += 1
                    if s > n+MODULE:
                        break
                    if strong and .3 < s < n-.3:
                        tall = min(3*STOREY-.95, high-z-.5)
                        wall.panel(s, z+.47, 1.15, tall, PANEL, .1)
                    if not strong and .3 < s < n-.3 and m.detail:
                        # Pale spandrels sit on the piers and give the checkered weave.
                        w = min(2.3, 2*s, 2*(n-s))
                        wall.panel(s, z-.45, w, .9, PALE, .2)
                    c = s+MODULE/2
                    if 1.5 < c < n-1.5 and z+STOREY < high+.5:
                        busy = .06+.2*noise(key, level, 5)**2
                        if noise(key, level, k//2, 3) < busy:
                            wall.panel(c, z+.35, MODULE-1.5, STOREY-.75, ROOMS[(k+level) % 3], .05)
            level += 1
        start += n


def half(m, k):
    """One half of the tower. The other is the same, turned round."""
    f = turn if k else list
    side = f([p for p in SWEEP[::-1]])
    skin(m, side, 0, ROOF, 1+k)
    # End wall above the wings. One bay stops at the upper shoulder.
    skin(m, f([(31.7, -5.5), (31.7, 6.2)]), WING, ROOF, 3+k, DEEP)
    # The sweep runs a little past the end wall, like a fin.
    m.wall(*f([(31.7, 6.2), (34.3, 6.2)])).panel(1.3, WING-6, 2.6, ROOF-WING+6, DEEP, 0)
    skin(m, f([(31.7, -17.42), (31.7, -5.5)]), LOW, SHOULDER, 5+k, DEEP)
    skin(m, f([(27.1, -17.42), (27.1, -5.5)]), SHOULDER, ROOF, 7+k, DEEP)
    m.quad(*[(*p, SHOULDER) for p in f([(27.1, -17.42), (31.7, -17.42), (31.7, -5.5), (27.1, -5.5)])], DECK)
    wall = m.wall(*f([(31.7, -5.5), (27.1, -5.5)])[::-1])
    wall.panel(2.3, SHOULDER, 4.6, ROOF-SHOULDER, DEEP, 0)
    # Two low wings of different heights.
    skin(m, f([(31.7, -17.42), (42.4, -17.4), (42.4, -5.5)]), 0, LOW, 9+k)
    skin(m, f([(42.4, -5.5), (42.4, 5.5), (34, 5.5)]), 0, WING, 11+k)
    skin(m, f([(31.7, -5.5), (42.4, -5.5)]), LOW, WING, 13+k)
    m.quad(*[(*p, LOW) for p in f([(31.7, -17.42), (42.4, -17.4), (42.4, -5.5), (31.7, -5.5)])], DECK)
    m.quad(*[(*p, WING) for p in f([(31.7, -5.5), (42.4, -5.5), (42.4, 5.5), (31.7, 5.5)])], DECK)
    for run, z in (([(31.7, -17.42), (42.4, -17.4), (42.4, -5.5)], LOW),
                   ([(31.7, -5.5), (42.4, -5.5), (42.4, 5.5), (31.7, 5.5)], WING)):
        run = f(run)
        for a, b in zip(run, run[1:]):
            w = m.wall(a, b)
            w.box(w.length/2, z-.4, w.length, .35, 1.5, PALE, -.1)


def crown(m):
    # The notch in each upper shoulder leaves the parapet along the inner wall.
    ring = []
    for part in (0, 1):
        f = turn if part else list
        ring += f([(27.1, -17.42), (27.1, -5.5), (31.7, -5.5), (31.7, 6.2)]+[p for p in SWEEP[::-1] if p != SWEEP[0]][:-1]
                  + [(-20.6, 17.42)])
    m.cap(ring, ROOF, DECK)
    n = len(ring)
    for i in range(n):
        a, b = ring[i], ring[(i+1) % n]
        w = m.wall(a, b)
        if w.length > .7:
            w.box(w.length/2, ROOF-.3, w.length, .4, TOP-ROOF+.3, PALE, -.1)
    # Plant floors behind louvres, stepped the same way round.
    for f in (list, turn):
        block = f([(-26.4, 1), (13.2, 1), (13.2, 17), (-26.4, 17)])
        m.prism(block, ROOF, 147.6, PANEL, cap=DECK)
        for a, b in zip(block, block[1:]+block[:1]):
            w = m.wall(a, b)
            for z in ((1.4, 2.9, 4.4, 5.9) if m.detail else (3,)):
                w.panel(w.length/2, ROOF+z, w.length-.6, .6, "6f787f", .04)
            w.panel(w.length/2, 146.9, w.length, .7, PALE, .06)
        m.prism(f([(13.2, 1), (26.4, 1), (26.4, 5), (13.2, 5)]), ROOF, 147.6, PANEL, cap=DECK)
    m.box(0, 0, 147.6, 17, 17, 2.4, PANEL, top=DECK, bottom=False)


def base(m):
    """Tall lobby glass between pale piers, lit at the entrances."""
    for k in (0, 1):
        f = turn if k else list
        path = f(SWEEP[::-1])
        for a, b in zip(path, path[1:]):
            w = m.wall(a, b)
            w.panel(w.length/2, 0, w.length, 9.4, DEEP, .04)
            if w.length > 20:
                for i in range(7):
                    w.panel((i+.5)*w.length/7, .3, w.length/7-1.3, 5.2, warm("b7a27c"), .08)
            w.panel(w.length/2, 9.4, w.length, 1.1, PALE, .3)
        x, y = f([(0, 21)])[0]
        m.light(x, y, 5, 15, "ffdca8")


def build(m):
    half(m, 0)
    half(m, 1)
    crown(m)
    base(m)
