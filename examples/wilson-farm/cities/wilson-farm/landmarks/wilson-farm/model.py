"""Wilson Farm, Lexington, Massachusetts. The farm stand's glass-fronted market with its two crossed
barns, the row of glasshouses behind, the working barns, the car park, and the fields
and ditches that run south to the woods.

Plan and heights come from 2021 federal lidar, the state's roofprints and its 2025 aerial. The site
drops about 4 m from the car park to the glasshouses; each part is drawn from its own ground on one
flat level. Metres, with +X east and +Y north. The market and glasshouses share a frame turned 25
degrees: u runs along the glasshouses to the east-south-east and v across them.
"""
from math import atan2, cos, hypot, pi, radians, sin
from art import clear_glass, glass, glow, leaf, masonry, rectangle, shingle, standing_seam, water, window

A = radians(-25)
CLAPBOARD, SHADOW = "dcc4a4", "c0a685"
WHITE_WALL, WHITE_SHADOW = "eeece4", "d2cfc4"
TRIM = "f6f2e6"
SHINGLES = shingle("8d857b")
SEAM = standing_seam("c3b89a")
MEMBRANE = "eceeed"
DARK_ROOF = "6d747a"
STONE = masonry("b7a790")
PANE = glass("4a5866")
LIT = window("6c7478")
GREEN = "38614a"
RED = "a8453c"
GLASS = clear_glass("cfe6e8")
FRAME = "f2f5f4"
CONCRETE = "cfcbc2"
ASPHALT, LINE, KERB = "a3adb5", "f4f4f0", "c9b8a4"
POND = water("5fa3b8")
SOIL, LANE = "9c8267", "c2ae92"
IRON = "3a4045"
CRATE = "cf9f62"
CARS = ["e9ebec", "c3c8cc", "555c63", "35404c", "a8433f", "4a6a94", "8b9198"]
LEAVES = [leaf("6d9a52"), leaf("5f8c4a"), leaf("86ad5c")]
KALE, LETTUCE, FLOWER = leaf("74688a"), leaf("a5c768"), ["d9607a", "f0c04c", "ece6ee", "9a6bb0", "e58a3c"]
PUMPKINS = ["e2812e", "d96f24", "eeeadd", "e9b48c", "7f9a5e", "e8a13a"]


def F(u, v):
    """The turned frame, on the map."""
    return u*cos(A)-v*sin(A), u*sin(A)+v*cos(A)


def ring(u0, v0, u1, v1):
    return [F(u0, v0), F(u1, v0), F(u1, v1), F(u0, v1)]


PLACE = dict(name="Wilson Farm", at=[-71.206353, 42.42709], angle=0,
             group="attraction", view=[-14, 8, 3, 19.2, 60, 58], detail=420, anchor=[*F(-28.3, 19.3), 13],
             replace=[ring(-47.8, -8, -37, 6), ring(-47.8, 5.5, -2, 33), ring(-30.4, 32, -1.8, 52.8), ring(-2, 30, 23.2, 46), ring(-2, 3.8, 31, 23.4),
                      ring(-2, -6, 37.4, 4), ring(-2, -35.6, 63.2, -6), ring(-57, 5.7, -49.8, 10.8),
                      [(-17.1, 63.3), (-4.1, 62.5), (-3.3, 77.7), (-16.2, 78.4)], [(-1.7, 69.1), (14.2, 68.4), (14.8, 81.3), (9.3, 81.6), (9.7, 91.4), (1.8, 91.8), (1.4, 82), (-1.1, 82.1)],
                      [(-38, 62.4), (-30.2, 59.8), (-21, 87), (-31.2, 85.8)],
                      [(56.7, 56.2), (63.7, 56), (63.9, 63.2), (65.2, 63.2), (65.6, 79.9), (35.2, 80.7), (35, 75.3), (52.4, 74.8), (52.2, 66.3), (58.3, 66.2)]],
             # From the walk along Pleasant Street, round the pond, to the woods beyond the far fields.
             lot=dict(ground=[(-46.5, 80), (-49.5, 62), (-53, 38), (-56, 20), (-58.5, 9), (-61, 0), (-65, -20), (-69, -40), (-73.5, -60), (-77, -78), (-80, -98), (-85, -125), (-91, -160), (-97, -200), (-102, -235), (-101, -300), (-95, -338), (-62, -357), (-12, -367), (18, -373), (84, -384), (105, -392), (128, -390),
                              (143, -315), (160, -275), (168, -225), (184, -205), (199, -130), (202, -95), (193, -66), (166, -40), (130, -23), (93, -22), (88, -60), (88, -122), (81, -128), (74, -122),
                              (71, -100), (68, -60), (69, -40), (73, -33), (74, -19), (60, -14), (51, -3), (49, 8), (51, 24), (56, 32), (70, 44), (70, 82), (40, 86), (12, 94), (-20, 92), (-42, 92)]))


def pick(*key):
    n = 7
    for k in key:
        n = (n*7919+int(k*10)*104729+1017) % 1000003
    return n//7


def ccw(r):
    return r if sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(r, r[1:]+r[:1])) > 0 else r[::-1]


def slab(m, r, tops, wall, roof, z=0, lip=.18):
    """Walls round a convex ring under a sloping roof. `tops` gives the height at each corner."""
    top = [(*p, h) for p, h in zip(r, tops)]
    for i in range(len(r)):
        j = (i+1) % len(r)
        m.quad((*r[i], z), (*r[j], z), (*r[j], tops[j]-lip), (*r[i], tops[i]-lip), wall)
        m.quad((*r[i], tops[i]-lip), (*r[j], tops[j]-lip), top[j], top[i], TRIM)
    for i in range(1, len(r)-1):
        m.tri(top[0], top[i], top[i+1], roof)


def boards(m, w, z, top, shade):
    if m.detail:
        for i in range(1, int((top-z)/.55)+1):
            w.panel(w.length/2, z+.55*i, w.length, .05, shade, .015)


def pane(m, w, s, z, wide, high, lit=False, trim=TRIM, bars=2):
    w.panel(s, z-.12, wide+.28, high+.24, trim, .04)
    w.panel(s, z, wide, high, LIT if lit else PANE, .07)
    if m.detail:
        w.panel(s, z+high/2-.04, wide, .08, trim, .09)
        for i in range(1, bars):
            w.panel(s-wide/2+wide*i/bars, z, .07, high, trim, .09)


def barn(m, a, b, half, eave, ridge, wall=CLAPBOARD, shade=SHADOW, roof=SHINGLES, over=.35, other=None, low=None):
    """A gabled barn with its ridge from a to b. `half` is the width to the right, `other` to the left, and `low`
    the left eave. Returns the right wall, the far end, the left wall and the near end."""
    d = hypot(b[0]-a[0], b[1]-a[1])
    ux, uy = (b[0]-a[0])/d, (b[1]-a[1])/d
    other, low = other or half, low or eave

    def at(s, t):
        return a[0]+s*ux-t*uy, a[1]+s*uy+t*ux
    kr, kl = (ridge-eave)/half, (ridge-low)/other
    for t, z, sign in ((-half-over, eave-kr*over, 1), (other+over, low-kl*over, -1)):
        p = [(*at(-over, t), z), (*at(d+over, t), z), (*at(d+over, 0), ridge), (*at(-over, 0), ridge)][::sign]
        m.quad(*p, roof)
        m.quad(*[(x, y, h-.2) for x, y, h in p[::-1]], TRIM)
        for i in range(4):
            q, r = p[i], p[(i+1) % 4]
            if not (q[2] == ridge and r[2] == ridge):
                m.quad((*q[:2], q[2]-.2), (*r[:2], r[2]-.2), r, q, TRIM)
    walls = m.wall(at(0, -half), at(d, -half)), m.wall(at(d, -half), at(d, other)), m.wall(at(d, other), at(0, other)), m.wall(at(0, other), at(0, -half))
    for w, z0, z1, q in ((walls[0], eave, eave, None), (walls[1], eave, low, half), (walls[2], low, low, None), (walls[3], low, eave, other)):
        m.quad(w.pt(0, 0), w.pt(w.length, 0), w.pt(w.length, z1-.2), w.pt(0, z0-.2), wall)
        if q:
            m.tri(w.pt(0, z0-.2), w.pt(w.length, z1-.2), w.pt(q, ridge-.2), wall)
        boards(m, w, .1, min(z0, z1)-.3, shade)
        for s in (.12, w.length-.12):
            w.panel(s, 0, .24, (z0 if s < 1 else z1)-.25, TRIM, .03)
    return walls


def cupola(m, u, v, z, size=1.1, vane=False):
    x, y = F(u, v)
    m.box(x, y, z-.7, size, size, 1.7, CLAPBOARD, A, bottom=False)
    for w in m.walls(rectangle(x, y, size, size, A)) if m.detail else ():
        w.panel(size/2, z+.2, size*.6, .55, PANE, .03)
    m.prism(rectangle(x, y, size+.4, size+.4, A), z+1, z+1.75, SHINGLES, roof=rectangle(x, y, .06, .06, A), bottom=True)
    if vane and m.detail:
        # The rooster, turned to a west wind.
        m.column(x, y, z+1.7, .04, 1.2, IRON, 5)
        c, s = cos(A), sin(A)

        def flat(points):
            p = [(x+a*c, y+a*s, z+2.7+b) for a, b in points]
            for i in range(1, len(p)-1):
                m.tri(p[0], p[i], p[i+1], IRON)
                m.tri(p[0], p[i+1], p[i], IRON)
        flat([(0, 0), (.3, .22), (.42, .52), (.24, .5), (.1, .3), (-.2, .28), (-.3, 0)])
        flat([(-.2, .05), (-.15, .3), (-.42, .62), (-.6, .42), (-.5, .12)])
        flat([(-.55, -.12), (.5, -.12), (.5, -.05), (-.55, -.05)])


def market(m):
    """The glass front: fieldstone below, a window band and a clerestory, under a hipped metal roof."""
    u0, u1, v0, v1, mid = -47.3, -35.2, 5.8, 32.7, 19.3
    eaves = ring(u0-.5, v0-.5, u1, v1+.5)
    a, b = (*F(-42.9, v0+4), 5.6), (*F(-42.9, v1-4), 5.6)
    p = [(*q, 3.55) for q in eaves]
    m.quad(p[3], p[0], a, b, SEAM)
    m.quad(p[1], p[2], b, a, SEAM)
    m.tri(p[0], p[1], a, SEAM)
    m.tri(p[2], p[3], b, SEAM)
    m.prism(eaves, 3.3, 3.55, TRIM, cap=False, bottom=True)
    front = m.wall(F(u0, v1), F(u0, v0))
    south = m.wall(F(u0, v0), F(u1, v0))
    north = m.wall(F(u1, v1), F(u0, v1))
    for w in (front, south, north):
        n = round(w.length/3.05)
        step = w.length/n
        w.panel(w.length/2, 0, w.length, 3.35, TRIM, 0)
        for i in range(n):
            s = (i+.5)*step
            door = w is front and i < 2
            if w is front and abs(s-w.length/2) < 3.6:
                continue
            w.box(s, 0, step-.3, .3, 1.05 if not door else .1, STONE if not door else CONCRETE, .1)
            w.panel(s, 1.15 if not door else .1, step-.3, 1.55 if not door else 2.6, GREEN, .03)
            for k in (-1, 0, 1):
                c, wide = s+k*(step-.4)/3, (step-.4)/3-.09
                w.panel(c, 1.22 if not door else .18, wide, 1.4 if not door else 2.44, LIT if pick(c, w.a[0]) % 5 < 3 else PANE, .06)
                w.panel(c, 2.86, wide, .4, PANE, .04)
    # Skylights near the ridge.
    for lo, hi in ((9.5, 16), (22.5, 29)):
        q = [(*F(-45.4, hi), 4.6), (*F(-45.4, lo), 4.6), (*F(-43.6, lo), 5.36), (*F(-43.6, hi), 5.36)]
        m.quad(*[(x, y, z+.06) for x, y, z in q], glass("7fa3b4"))
    entrance(m, mid)


def entrance(m, mid):
    u, half = -49.2, 3.7
    a, b = F(u, mid), F(-42, mid)
    low, top = 3.5, 5.75
    for sign in (1, -1):
        p = [(*F(u-.3, mid-sign*(half+.4)), low), (*F(-42, mid-sign*(half+.4)), low), (*b, top), (*F(u-.3, mid), top)][::sign]
        m.quad(*p, SEAM)
        m.quad(*[(x, y, z-.22) for x, y, z in p[::-1]], TRIM)
    # Raking boards round a glazed gable, on white posts.
    w = m.wall(F(u, mid+half), F(u, mid-half))
    m.tri(w.pt(0, low-.1), w.pt(2*half, low-.1), w.pt(half, top-.2), PANE)
    for s0, s1 in ((-.4, half), (2*half+.4, half)):
        q = [w.pt(s0, low-.3, .32), w.pt(s1, top-.35, .32), w.pt(s1, top, .32), w.pt(s0, low, .32)]
        m.quad(*(q if s0 < s1 else q[::-1]), TRIM)
    w.box(half, 3.12, 2*half+.3, .5, .36, TRIM, -.1)
    w.box(half, 2.98, 2*half+.5, .7, .14, GREEN, .1)
    for s in (.12, half, 2*half-.12):
        w.box(s, 0, .22, .22, 3.15, TRIM)
    if m.detail:
        for s in (1.3, 2.5, half, 4.9, 6.1):
            w.panel(s, low-.1, .09, (top-.5-low)*(1-abs(s-half)/half), TRIM, .05)
    inner = m.wall(F(-47.25, mid+half), F(-47.25, mid-half))
    inner.panel(half, 0, 2*half, 3.1, GREEN, .02)
    for i in range(6):
        inner.panel(.65+i*1.22, .12, 1.08, 2.8, LIT if i in (1, 2, 3, 5) else PANE, .05)
    m.prism(ring(-50.2, mid-4.2, -47.3, mid+4.2), 0, .13, CONCRETE)


def dormer(m, u, side):
    """A gabled dormer on the long barn, facing south (-1) or north (1)."""
    v, half = 19.6+side*8.4, 1.2
    face = m.wall(F(u+side*half, v), F(u-side*half, v))
    m.quad(face.pt(0, 5.5), face.pt(2*half, 5.5), face.pt(2*half, 7), face.pt(0, 7), CLAPBOARD)
    m.tri(face.pt(0, 7), face.pt(2*half, 7), face.pt(half, 7.85), CLAPBOARD)
    pane(m, face, half, 5.95, 1, 1.05)
    for k in (0, 2*half):
        p = [face.pt(k, 5.5), face.pt(k, 7), face.pt(k, 7, -3.6), face.pt(k, 5.5, -.2)]
        m.quad(*(p if k == 0 else p[::-1]), CLAPBOARD)
        e = -.25 if k == 0 else 2*half+.25
        q = [face.pt(e, 6.85, .3), face.pt(half, 7.9, .3), face.pt(half, 7.9, -5.2), face.pt(e, 6.85, -3)]
        m.quad(*(q if k else q[::-1]), SHINGLES)
        r = [face.pt(e, 6.7, .3), face.pt(half, 7.72, .3), face.pt(half, 7.9, .3), face.pt(e, 6.85, .3)]
        m.quad(*(r[::-1] if k else r), TRIM)


def barns(m):
    # The cross barn behind the glass front, whose south gable faces the garden yard.
    _, north, _, south = barn(m, F(-28.3, 5.8), F(-28.3, 32.7), 6.4, 5.3, 9.1, other=6.6, low=3.75)
    mid = 6.6
    for s in (mid-2.7, mid+2.7):
        pane(m, south, s, 4, 1.8, 2, s < mid, bars=3)
        south.arch(s, 0, 3.1, 2.75, TRIM, .04)
        south.arch(s, 0, 2.7, 2.5, PANE, .07)
    p = [south.pt(mid-1.4, 6.75, .07), south.pt(mid+1.4, 6.75, .07), south.pt(mid, 8, .07)]
    m.tri(south.pt(mid-1.8, 6.6, .05), south.pt(mid+1.8, 6.6, .05), south.pt(mid, 8.25, .05), TRIM)
    m.tri(*p, PANE)
    south.box(mid, 3.05, 3.4, .12, .62, GREEN, .08)
    harvest(m, south, mid)
    for s in (3.2, 6.4, 9.6):
        pane(m, north, s, 4.1, 1.3, 1.5)
    # The gable over the entrance.
    _, _, _, face = barn(m, F(-38.6, 19.3), F(-28.5, 19.3), 3.5, 5.3, 8.3)
    pane(m, face, 3.5, 6.1, 1.5, .8, True)
    cupola(m, -36.8, 19.3, 8.4, 1.25, True)
    for v in (12.8, 25.8):
        cupola(m, -28.3, v, 9.2)
    # The long dormered barn.
    south, east, _, _ = barn(m, F(-23, 19.6), F(-2.9, 19.6), 12.1, 4.3, 9.25)
    for i in range(6):
        pane(m, south, 3.2+i*2.9, 1.2, 1.25, 1.6, i in (1, 4), bars=3)
    for s in (9.3, 12.1, 14.9):
        pane(m, east, s, 5.7, 1.2, 1.4, s == 12.1)
    for u in (-20.4, -15.6, -10.8, -6):
        for side in (-1, 1):
            dormer(m, u, side)


def pumpkin(m, x, y, z, r, k):
    m.ellipsoid(x, y, z+r*.75, r, r, r*.78, PUMPKINS[k % len(PUMPKINS)], 7 if m.detail else 4, 4 if m.detail else 2, k)


def harvest(m, w, mid):
    """The autumn display: crates of pumpkins up the gable wall and more piled on the ground."""
    if m.detail:
        for i in range(-8, 9):
            for j in range(9):
                s, z = mid+i*.72, .2+j*.74
                roof = 3.9+(9.1-3.9)*min(1, (s+.4)/6.6) if s < mid else 5.3+(9.1-5.3)*(13-s-.4)/6.4
                if z+.9 > roof-.3 or any(abs(s-mid-d) < 1.95 and z < 2.9 for d in (-2.7, 2.7)) or any(abs(s-mid-d) < 1.4 and 3.2 < z < 6.2 for d in (-2.7, 2.7)):
                    continue
                if abs(s-mid) < 2.1 and (2.3 < z < 3.8 or z > 5.8):
                    continue
                w.panel(s, z, .68, .7, CRATE, .05)
                w.panel(s, z+.07, .55, .56, "8a6236", .07)
                k = pick(i+20, j)
                x, y = w.xy(s, .2)
                m.ellipsoid(x, y, z+.32, .22, .16, .2, PUMPKINS[k % 6], 6, 3, k)
    for a, b, n in ((-3.2, 4.2, 5), (.2, 5, 6), (3.6, 4.2, 5)):
        x, y = w.xy(mid+a, b)
        m.box(x, y, 0, 2.7, 1.5, .5, "a58658", w.angle, bottom=False)
        for i in range(n*2 if m.detail else 0):
            s, t = (i % n-(n-1)/2)*.5 if m.detail else (i-1)*.9, (i//n-.5)*.62 if m.detail else 0
            pumpkin(m, *w.xy(mid+a+s, b+t), .5, .27 if m.detail else .42, pick(i, a+9))


def sheds(m):
    # The white-roofed store room behind the barns and the packing shed beside it.
    slab(m, ring(-24.5, 31.8, -2, 52.5), [4.15, 4.15, 2.75, 2.75], CLAPBOARD, MEMBRANE)
    slab(m, ring(-30.2, 32.7, -24.5, 48), [4.1, 4.1, 3, 3], CLAPBOARD, MEMBRANE)
    slab(m, ring(3.5, 30.8, 23, 46), [4.7]*4, "b9bfc2", DARK_ROOF)
    slab(m, ring(-2, 30.8, 3.5, 49.5), [4.6]*4, "b9bfc2", standing_seam("c9cdcd"))
    east = m.wall(F(23, 30.8), F(23, 46))
    for i in range(5):
        east.panel(1.7+i*2.95, .9, 2.4, 2.9, TRIM, .05)
    # Trailers at the loading docks.
    for u, v, long, tall in ((11, 53.6, 14.5, 3.5), (14.8, 53.6, 14.5, 3.5), (21.6, 53.6, 14.5, 3.4), (25.6, 50.5, 9.5, 3)):
        m.box(*F(u, v), .9, 2.6, long, tall-.9, "f0f1ef", A)
        for k in (-.36, .36) if m.detail else ():
            m.box(*F(u, v+k*long), .1, 2.3, 1.7, .8, IRON, A)
    # The white-roofed flower shop in front, with its two porches.
    r = ring(-47.3, -4, -37.7, 5.5)
    m.prism(r, 0, 3.2, TRIM, cap=False)
    e = ring(-47.8, -4.5, -37.2, 6)
    m.prism(e, 3.1, 3.3, TRIM, bottom=True, cap=False)
    m.sides(e, 3.3, [F(-42.5, .75)]*4, 5.6, "f4f5f3")
    for u0, u1 in ((-47.3, -44), (-40.9, -37.7)):
        slab(m, ring(u0, -7.8, u1, -4.3), [2.5, 2.5, 3.05, 3.05], TRIM, "f4f5f3", 2.2)
        for u in (u0+.15, u1-.15):
            m.box(*F(u, -7.6), 0, .18, .18, 2.3, TRIM, A)
    for k, w in enumerate(m.walls(r)):
        for i in range(3):
            w.panel(w.length*(i+.5)/3, .9, w.length/3-.5, 1.9, LIT if (i+k) % 2 else PANE, .05)
    # Flower stands outside it.
    for i, (u, v) in enumerate(((-42.4, -6.2), (-35.4, -5), (-35.4, -1), (-32, 2.4), (-49.5, 1.5), (-49.5, -2)) if m.detail else ()):
        stand(m, *F(u, v), 2.8, 1.2, i)
    # The red kiosk by the street.
    s, _, n, face = barn(m, F(-56.6, 8.2), F(-50.3, 8.2), 2.4, 2.6, 4.3, RED, "8e372f")
    face.panel(2.4, .1, 2.2, 2.2, GREEN, .05)
    s.panel(3.1, 1, 3.6, 1.1, PANE, .05)
    n.panel(3.1, 1, 3.6, 1.1, LIT, .05)


def stand(m, x, y, w, d, k):
    m.box(x, y, 0, w, d, .6, "a58658", A, bottom=False)
    n = 6 if m.detail else 2
    for i in range(n):
        s = (i-(n-1)/2)*w/n
        m.ellipsoid(x+s*cos(A), y+s*sin(A), .75, w/n*.55, d*.45, .32, FLOWER[(i+k) % 5], 6, 3, A)


# Each glasshouse: ends along u, sides across v, gutter and ridge heights.
HOUSES = [(-1.8, 63, -35.4, -25.6), (-1.8, 63, -25.6, -15.8), (-1.8, 63, -15.8, -6), (-1.8, 37.2, -6, 3.9), (-1.8, 31, 3.9, 10.6), (-1.8, 31, 10.6, 17.6)]


def glasshouses(m):
    low, high = 3.35, 5.35
    for n, (u0, u1, v0, v1) in enumerate(HOUSES):
        c = (v0+v1)/2
        m.prism(ring(u0, v0, u1, v1), .05, .12, "d8cfbf")
        for sign, v in ((1, v0), (-1, v1)):
            p = [(*F(u0, v), low), (*F(u1, v), low), (*F(u1, c), high), (*F(u0, c), high)][::sign]
            m.quad(*p, GLASS)
        for u, sign in ((u0, 1), (u1, -1)):
            r = [F(u, v1), F(u, v0)][::sign]
            m.quad((*r[0], .4), (*r[1], .4), (*r[1], low), (*r[0], low), GLASS)
            m.tri((*r[0], low), (*r[1], low), (*F(u, c), high), GLASS)
        benches(m, n, u0, u1, v0, v1)
        # White frames: gutters, ridge, ribs and end posts.
        N = 4 if m.detail else 3
        for v, z in ((v0, low), (c, high), (v1, low)):
            m.beam((*F(u0, v), z), (*F(u1, v), z), .11, FRAME, N)
        for u in (u0, u1):
            m.beam((*F(u, v0), low), (*F(u, c), high), .1, FRAME, N)
            m.beam((*F(u, v1), low), (*F(u, c), high), .1, FRAME, N)
            m.beam((*F(u, v0), low), (*F(u, v1), low), .08, FRAME, N)
            w = m.wall(F(u, v1), F(u, v0)) if u == u0 else m.wall(F(u, v0), F(u, v1))
            w.box(w.length/2, 0, w.length, .2, .45, CONCRETE)
            for i in range(7 if m.detail else 0):
                s = w.length*i/6
                w.panel(s, .4, .1, low-.4+(high-low)*(1-abs(2*i/6-1)), FRAME, .03)
        if m.detail:
            for sign, v in ((1, v0), (-1, v1)):
                for k in (.2, .4, .6):
                    a, z = v+(c-v)*k, low+(high-low)*k+.03
                    b, h = v+(c-v)*(k+.018), low+(high-low)*(k+.018)+.03
                    m.quad(*[(*F(u0, a), z), (*F(u1, a), z), (*F(u1, b), h), (*F(u0, b), h)][::sign], FRAME)
            count = round((u1-u0)/2.7)
            for i in range(1, count):
                u = u0+(u1-u0)*i/count
                for sign, v in ((1, v0), (-1, v1)):
                    p = [(*F(u-.06, v), low+.04), (*F(u+.06, v), low+.04), (*F(u+.06, c), high+.04), (*F(u-.06, c), high+.04)][::sign]
                    m.quad(*p, FRAME)
            # Ridge vents standing open.
            for sign in (1, -1):
                p = [(*F(u0+2, c-sign*.95), high-.12), (*F(u1-2, c-sign*.95), high-.12), (*F(u1-2, c), high+.08), (*F(u0+2, c), high+.08)][::sign]
                m.quad(*p, "e6eeee")
    # Outer long walls.
    for a, b in (((-1.8, -35.4), (63, -35.4)), ((63, -6), (37.2, -6)), ((37.2, 3.9), (31, 3.9))):
        w = m.wall(F(*a), F(*b))
        w.box(w.length/2, 0, w.length, .2, .45, CONCRETE)
        m.quad(w.pt(0, .45), w.pt(w.length, .45), w.pt(w.length, low), w.pt(0, low), GLASS)
        n = round(w.length/4.05)
        for i in range(n+1 if m.detail else 0):
            w.panel(w.length*i/n, .4, .12, low-.4, FRAME, .04)
    # The raised corridor that joins them to the barn, and the low roof beyond it.
    slab(m, ring(-1.8, 17.6, 31, 20.8), [5.5]*4, TRIM, "e4d9bb")
    slab(m, ring(-1.8, 20.8, 31, 23.3), [3.7, 3.7, 3.4, 3.4], TRIM, "e9ecea")


def benches(m, n, u0, u1, v0, v1):
    """Beds of seedlings under the glass, mostly green with a few in flower, below strips of growing lamps."""
    rows, cuts = (4, 5) if m.detail else (2, 1)
    wide = (v1-v0)/rows
    crops = [LEAVES[0], LEAVES[1], LETTUCE, LEAVES[2], LEAVES[1], leaf("c9788d"), LEAVES[0], LETTUCE, leaf("d8b45a"), LEAVES[2]]
    for i in range(rows):
        for j in range(cuts):
            a, b = u0+1.5+(u1-u0-3)*j/cuts, u0+1.5+(u1-u0-3)*(j+1)/cuts-.8
            v = v0+(i+.5)*wide
            tint = crops[pick(n, j, i) % len(crops)] if m.detail else LEAVES[(n+i) % 3]
            m.prism(ring(a, v-wide*.36, b, v+wide*.36), .1, .85, tint, roof=ring(a+.1, v-wide*.27, b-.1, v+wide*.27))
    k = round((u1-u0)/8)
    for i in range(k):
        for side in (-1, 1):
            if pick(n, i, side*3) % 5 < 4:
                u, v = u0+(u1-u0)*(i+.5)/k, (v0+v1)/2+side*(v1-v0)*.25
                m.quad(*[(x, y, 3.2) for x, y in ring(u-2.6, v-.24, u+2.6, v+.24)], glow("ffc766"))


def yard_barns(m):
    """The older barns and stores in the yard to the north."""
    s, e, n, w = barn(m, (-11.3, 63), (-10.6, 78), 6.5, 5.5, 9.6, WHITE_WALL, WHITE_SHADOW)
    w.panel(6.5, 0, 4, 3.6, TRIM, .04)
    w.panel(6.5, 0, 3.6, 3.4, "8b9696", .07)
    pane(m, w, 6.5, 6, 1.3, 1.5, True)
    for k in (2.2, 10.8):
        pane(m, w, k, 1.4, 1.1, 1.4)
    for k in (3, 7.5, 12):
        pane(m, n, k, 1.6, 1.1, 1.4, k == 7.5)
    m.box(-10.9, 70.5, 9.2, .9, .9, 1.7, "a9614d", .05)
    s, *_ = barn(m, (-1.4, 73.3), (14.5, 72.7), 4.4, 4.7, 7.1, CLAPBOARD)
    for i in range(4):
        pane(m, s, 2+i*4, 1.3, 1.2, 1.5, i == 2)
    slab(m, [(-1.2, 77.6), (14.7, 77), (14.8, 81.2), (-1, 82)], [2.9]*4, "b9bfc2", DARK_ROOF)
    slab(m, [(1.5, 82), (9.4, 81.6), (9.8, 91.3), (1.9, 91.7)], [4.5, 4.5, 4.6, 4.6], WHITE_WALL, MEMBRANE)
    # Seasonal glasshouse and store by the street.
    barn(m, (-34.1, 61.2), (-30, 73), 4.1, 2.2, 3.9, "dfe8e6", "c3cfcd", "e3ebea")
    barn(m, (-30, 73.2), (-26.2, 84.6), 5, 2.6, 4.5, CLAPBOARD, roof=DARK_ROOF)
    # The large barn beside the eastern lane.
    s, e, n, w = barn(m, (58.4, 65.4), (58.9, 79.4), 6.5, 5.4, 9.8, WHITE_WALL, WHITE_SHADOW, DARK_ROOF)
    w.panel(6.5, 0, 3.8, 3.4, RED, .05)
    pane(m, w, 6.5, 6.2, 1.2, 1.4)
    slab(m, [(35.1, 75.4), (52, 75), (52.1, 80), (35.2, 80.5)], [5, 5, 4.4, 4.4], WHITE_WALL, DARK_ROOF)
    slab(m, [(56.8, 56.4), (63.7, 56.2), (63.9, 62.5), (57, 62.6)], [3]*4, CLAPBOARD, DARK_ROOF)


def paving(m):
    m.prism(ccw([(-46.7, 80), (-49.7, 62), (-53.2, 38), (-56.2, 20), (-58.7, 9), (-61.2, 0), (-65.2, -20), (-69.2, -40), (-73.7, -60), (-77, -77.5), (-79.5, -94), (-48, -94), (-42, -88), (-36, -58), (-31.5, -35), (-25.5, 0), (-19, 9), (0, 8),
                 (50, -14), (48.8, 8), (50.8, 24), (55.8, 32), (69.5, 44.2), (69.5, 81.5), (40, 85.5), (12, 93.5), (-20, 91.5), (-41.8, 91.5)]), .02, .09, ASPHALT)
    m.prism(ccw([(-25.4, -2), (-19, 8.5), (-1, 7.5), (49, -13.5), (60, -14.5), (73.6, -19.4), (72.5, -33), (68.4, -40), (67.4, -60), (70.4, -100), (70, -106), (7, -106), (12, -62), (-3, -52), (-32, -45), (-29, -24)]), .01, .08, LANE)
    row(m, (-61, -1.5), (-75, -68), (1,))
    row(m, (-47.2, .5), (-61.5, -78))
    row(m, (-26.6, -1), (-42.6, -84), (-1,))
    # The long planted strip between the bays.
    m.prism(ccw([(-47.8, 1), (-46.6, 1), (-61, -79), (-62.2, -79)]), .05, .24, KERB)
    if m.detail:
        for i in range(26):
            t = (i+.5)/26
            m.ellipsoid(-47.2-14.4*t, 1-80*t, .4, .62, .62, .4, LEAVES[i % 3], 5, 3, i)
    # Cars and vans round the yard.
    for i, (x, y, a) in enumerate(((-7, 89, 1.5), (-4.4, 89.4, 1.5), (-1.8, 89.6, 1.5), (22.5, 80, 1.7), (25.8, 80.5, 1.7), (45.5, 47, 1.2), (43.5, -11, 1.4), (47.5, -12.5, 1.2), (27, 50, 1.2), (-25, 56, -.2))):
        car(m, x, y, a, CARS[i % 7])


def car(m, x, y, a, tint):
    m.box(x, y, .22, 4.4, 1.8, .75, tint, a, bottom=False)
    if m.detail:
        m.box(x-.12*cos(a), y-.12*sin(a), .97, 2.3, 1.6, .55, "3a444e", a, top=tint, bottom=False)


def row(m, a, b, sides=(1, -1), depth=5.2, wide=2.8):
    """Parking bays along a line from a to b, on its left (1), its right (-1) or both."""
    size = hypot(b[0]-a[0], b[1]-a[1])
    u = (b[0]-a[0])/size, (b[1]-a[1])/size
    n = int(size/wide)
    turn = atan2(u[1], u[0])+pi/2

    def at(s, v):
        return a[0]+u[0]*s-u[1]*v, a[1]+u[1]*s+u[0]*v
    for side in sides:
        lo, hi = sorted((side*.9, side*depth))
        for i in range(n+1 if m.detail else 0):
            s = i*wide
            m.quad(*[(*at(*p), .13) for p in ((s-.08, lo), (s+.08, lo), (s+.08, hi), (s-.08, hi))], LINE)
        for i in range(n):
            k = pick(a[0], a[1], side*3, i*.7)
            if k % 9 < (5 if i < n*.6 else 2) and (m.detail or k % 3):
                car(m, *at((i+.5)*wide, side*depth*.58), turn, CARS[k//9 % 7])


def span(r, p, d):
    """Where a line through p along d crosses a convex ring."""
    hits = []
    for a, b in zip(r, r[1:]+r[:1]):
        ex, ey = b[0]-a[0], b[1]-a[1]
        k = d[0]*ey-d[1]*ex
        if abs(k) > 1e-9:
            t = ((a[0]-p[0])*ey-(a[1]-p[1])*ex)/k
            q = ((a[0]-p[0])*d[1]-(a[1]-p[1])*d[0])/k
            if 0 <= q <= 1:
                hits.append(t)
    return (min(hits), max(hits)) if len(hits) > 1 else None


def strip(m, points, wide, tint, z=.1):
    """A flat lane or ditch with mitred bends."""
    left, right = [], []
    for i, (x, y) in enumerate(points):
        a, b = points[max(i-1, 0)], points[min(i+1, len(points)-1)]
        d = hypot(b[0]-a[0], b[1]-a[1])
        nx, ny = -(b[1]-a[1])/d*wide/2, (b[0]-a[0])/d*wide/2
        left.append((x+nx, y+ny))
        right.append((x-nx, y-ny))
    m.prism(right+left[::-1], .01, z, tint)


def crop(m, r, turn, pitch, crops):
    """Rows of a crop across a convex field. `crops` lists the tints, each for a few rows."""
    r = ccw(r)
    m.prism(r, .02, .13, SOIL)
    turn = radians(turn)
    d, e = (cos(turn), sin(turn)), (-sin(turn), cos(turn))
    off = [x*e[0]+y*e[1] for x, y in r]
    pitch = pitch if m.detail else max(pitch*3, 12)
    n = int((max(off)-min(off)-1)/pitch)
    for i in range(n):
        t = min(off)+.5+(i+.5)*pitch
        hit = span(r, (t*e[0], t*e[1]), d)
        if not hit or hit[1]-hit[0] < 4:
            continue
        a, b, w = hit[0]+1, hit[1]-1, pitch*.33

        def q(s, v, z):
            return s*d[0]+(t+v)*e[0], s*d[1]+(t+v)*e[1], z
        tint, h = crops[int(i*len(crops)/n)], .3+.12*pitch
        for v0, z0, v1, z1 in ((-w, .1, -w*.5, h), (-w*.5, h, w*.5, h), (w*.5, h, w, .1)):
            m.quad(q(a, v0, z0), q(b, v0, z0), q(b, v1, z1), q(a, v1, z1), tint)


L0, L1, L2 = LEAVES
STRAW, CORN, CHARD = "d8c184", leaf("8f9f45"), leaf("a05a5c")
# Outline, direction of the rows in degrees, spacing and crops of each field.
FIELDS = [
    ([(-31, -49), (-5, -53.5), (9.5, -64), (4, -92), (-9, -112), (-32, -106), (-37, -84)], -17, 1.9, [LETTUCE, L0, KALE, L2, LETTUCE, L1, KALE]),
    ([(-77, -104), (-46, -102), (-19, -119), (-50, -214), (-62, -228), (-97, -228), (-92, -192)], 77, 2.6, [L1, LETTUCE, KALE, L0, CHARD, L2, L1]),
    ([(-6, -119), (24, -124), (68, -124), (68, -138), (60, -166), (20, -192), (-40, -219), (-13, -124)], -14, 2.8, [L0, LETTUCE, L2, L1, KALE, L0, LETTUCE, L1]),
    ([(-46, -243), (-13, -224), (-11, -255)], 60, 2.8, [STRAW, L2]),
    ([(-5, -220), (76, -200), (84, -216), (79, -286), (10, -266), (-5, -260)], 80, 3.4, [L1, L0, LETTUCE, L2, CORN]),
    ([(-97, -248), (-56, -246), (4, -273), (-2, -327), (-97, -299)], -15, 3.4, [L2, CHARD, L0, LETTUCE, L1]),
    ([(-96, -305), (-5, -334), (-12, -360), (-62, -350), (-91, -334)], -16, 3.2, [STRAW, L0, STRAW]),
    ([(14, -274), (77, -292), (79, -374), (20, -366), (4, -334)], -15, 3.6, [L1, KALE, L0, L2, L1, LETTUCE]),
    ([(96, -28), (129, -29), (163, -46), (188, -70), (196, -95), (194, -126), (112, -126), (94, -114)], -6, 3.8, [CORN, CORN, L0, L2, LETTUCE, L1]),
    ([(121, -135), (192, -132), (179, -203), (165, -219), (112, -218), (119, -165)], -8, 3.8, [LETTUCE, L1, L0, KALE, L1]),
    ([(106, -226), (163, -226), (155, -274), (141, -308), (104, -299)], -8, 3.6, [STRAW, L2, STRAW, L0, LETTUCE]),
    ([(103, -306), (138, -315), (125, -383), (100, -378)], -10, 3.8, [L0, L2, L1])]


def fields(m):
    for f in FIELDS:
        crop(m, *f)
    # Farm lanes, over the ditches where the tracks cross.
    for wide, path in ((5, [(6, -98), (-9, -119), (-16, -122), (-44, -218), (-55, -236), (-56, -242), (-8, -262), (8, -270), (86, -293)]), (4, [(9, -270), (1, -300), (0, -334), (-7, -362)]),
                       (4.5, [(69, -104), (73, -128), (82, -133), (104, -131), (196, -129)]), (4, [(90.5, -40), (90.5, -118), (98, -131)]), (4, [(-46, -98.5), (-19, -115), (-12, -118)]),
                       (3.5, [(73, -133), (68, -160), (62, -170)])):
        strip(m, path, wide, LANE, .11)
    # Irrigation ditches and the settling pond.
    strip(m, [(-101, -238), (-61, -238)], 8, POND, .1)
    strip(m, [(-50, -235), (-28, -228), (4, -208), (40, -200), (75, -189), (97, -182)], 8, POND, .1)
    strip(m, [(93, -140), (103, -141.5), (110, -150), (111.5, -167), (105, -180), (98.5, -195), (97, -240), (90.5, -290), (95, -310), (92, -345), (86, -378)], 8, POND, .105)
    m.prism([(78, -168), (99, -172), (98, -156), (88, -147)], .01, .1, POND)
    # Pumpkins ripening among the vines at the near end.
    for i in range(30 if m.detail else 0):
        k = pick(i, 3)
        pumpkin(m, 4+(k % 60), -126-(k//60 % 14), .3, .5, k % 2)


def tractor(m, x, y, a, tint):
    c, s = cos(a), sin(a)

    def at(u, v):
        return x+u*c-v*s, y+u*s+v*c
    m.box(*at(.7, 0), .7, 2, .9, .85, tint, a)
    m.box(*at(-.8, 0), .7, 1.2, 1.3, .6, tint, a)
    m.box(*at(-.8, 0), 2.3, 1.5, 1.5, .12, tint, a)
    if not m.detail:
        return
    m.box(*at(-.8, 0), 1.3, 1.1, 1.2, 1, PANE, a)
    for u, v, q in ((-1, .85, .75), (-1, -.85, .75), (1.4, .7, .45), (1.4, -.7, .45)):
        m.beam((*at(u, v-.18), q), (*at(u, v+.18), q), q, IRON, 9)


def llama(m, x, y, a):
    """The farm's llama, brown with a white neck."""
    if not m.detail:
        return
    c, s = cos(a), sin(a)

    def at(u, v, z):
        return x+u*c-v*s, y+u*s+v*c, z
    brown, white = "7d4a35", "f1ece2"
    m.ellipsoid(*at(0, 0, 1.05), .68, .34, .36, brown, 8, 5, a)
    for u in (-.42, .42):
        for v in (-.16, .16):
            m.beam(at(u, v, 0), at(u, v, .95), .075, white if u > 0 else brown, 5)
    m.beam(at(.5, 0, 1.1), at(.72, 0, 1.85), .17, white, 6, .11)
    m.ellipsoid(*at(.82, 0, 1.9), .24, .11, .12, brown, 7, 4, a)
    for v in (-.06, .06):
        m.beam(at(.72, v, 1.95), at(.7, v*1.4, 2.18), .035, brown, 4, .01)


def workings(m):
    """What stands about the yard: the fieldstone wall, nursery beds, compost, tractors, crates and the llama."""
    # Fieldstone wall with lantern posts along the edge of the car park.
    a, b = (-25, -1), (-43.6, -86)
    w = m.wall(a, b)
    w.box(w.length/2, 0, w.length, .7, .95, STONE, top="d2c5ae")
    for i in range(5):
        s = 6+i*18.5
        if m.detail:
            w.box(s, .9, .2, .2, 2, IRON)
            w.box(s, 2.9, .42, .42, .5, glow("ffe0a6"))
            w.box(s, 3.4, .55, .55, .1, IRON)
        m.light(*w.xy(s), 2.8, 6, "ffd99a")
    # Beds of potted plants beside the glasshouses.
    crops = [KALE, L0, KALE, LETTUCE, leaf("d08a4a"), L1, CHARD, KALE, L2]
    for i in range(5 if m.detail else 1):
        for j in range(7 if m.detail else 4):
            u, long = (3+j*8.4, 7.4) if m.detail else (4+j*14.5, 13)
            v, deep = (-38.3-i*2.7, 2) if m.detail else (-43.7, 12)
            m.prism(ring(u, v-deep/2, u+long, v+deep/2), .05, .6, crops[(i*4+j) % 9], roof=ring(u+.2, v-deep*.36, u+long-.2, v+deep*.36))
    # Bins of mulch and compost west of the glasshouses.
    for i, tint in enumerate(() if not m.detail else ("6d4c38", "8a6a4c", "b99a6b", "5b4437")):
        u, v = -11, -3-i*6.2
        for du, dv, x, y in ((-3.2, 0, .5, 5.6), (0, -2.8, 6.4, .5), (0, 2.8, 6.4, .5)):
            m.box(*F(u+du, v+dv), 0, x, y, 1.3, "c4c1b9", A)
        m.ellipsoid(*F(u-.2, v), .2, 2.7, 2.2, 1.5, tint, 8 if m.detail else 5, 4 if m.detail else 3, A)
    # Tractors, wagons and stacked crates in the equipment yard.
    for x, y, d, tint in ((33, -83, 80, "3d7a45"), (38, -84, 85, RED), (43.5, -82, 95, "3d7a45"), (-2, -140, -14, RED), (140, -80, 174, "3d7a45")) if m.detail else ():
        tractor(m, x, y, radians(d), tint)
    for i in range(22 if m.detail else 0):
        x, y = 30+(i % 8)*4.4, -98-(i//8)*5.2
        k = pick(i, 7)
        m.box(x, y, .05, 2.4, 1.6, .7+(k % 4)*.7, (CRATE, "b98a52", "a98f6a")[k//4 % 3], radians(-14+k % 9))
    for x, y in ((52, -82), (57, -83)) if m.detail else ():
        m.box(x, y, .6, 2.2, 6, .25, "a58658", .1)
        m.box(x, y, .85, 1.9, 5, .8, "e2812e" if x < 55 else L2, .1)
        for k in (-1.9, 1.9):
            m.box(x, y+k, .05, 2.3, .8, .6, IRON, .1)
    llama(m, -5.5, 60.5, radians(200))
    # Rail fence round its paddock.
    corners = [(-12.5, 62.4), (-13, 57.8), (-2.5, 57.2), (-2.2, 62)]
    for p, q in zip(corners, corners[1:]) if m.detail else ():
        for z in (.55, 1.05):
            m.beam((*p, z), (*q, z), .06, TRIM, 4)
        n = 4 if m.detail else 1
        for i in range(n+1):
            m.box(p[0]+(q[0]-p[0])*i/n, p[1]+(q[1]-p[1])*i/n, 0, .16, .16, 1.25, TRIM)


def planting(m):
    for x, y, h in ((-47.4, -10, 7), (-50, -26, 7.5), (-54, -47, 7), (-58.5, -66, 6.5), (-30.8, -29, 6), (-36, -57, 6), (-24.4, 3.5, 6), (61, 48, 8), (66, 49, 7), (54.5, 33, 7), (199, -112, 13), (198, -84, 15), (186, -61, 13), (172, -49, 12), (190, -160, 14), (183, -195, 13), (166, -240, 14), (157, -268, 12), (145, -300, 13), (137, -340, 14), (128, -372, 12), (-86, -346, 11), (-40, -361, 12), (50, -380, 12), (10, -371, 11), (-101, -262, 8), (70, -178, 7), (118, -30, 9)):
        m.tree(x, y, .1, h, "maple")


def lights(m):
    for v in (9, 14, 24.5, 29.5):
        m.light(*F(-49.2, v), 2, 5.5, "ffd79a")
    m.light(*F(-49.5, 19.3), 2.4, 7, "ffe0ac")
    for s in (-3.5, 0, 3.5):
        m.light(*F(-28.3+s, 4), 3.2, 5, "ffd08a")
    for n, (u0, u1, v0, v1) in enumerate(HOUSES):
        k = round((u1-u0)/9)
        for i in range(k):
            x, y = F(u0+(u1-u0)*(i+.5)/k, (v0+v1)/2)
            if pick(n, i) % 5:
                m.light(x, y, 1.4, 9, "ffc970")
    m.light(*F(-42.5, -6), 2, 5.5, "ffd79a")
    m.light(-11.5, 61, 3, 6, "ffe2b4")
    m.light(58.5, 63, 3, 6, "ffe2b4")
    for x, y in ((-49, -18), (-53, -38), (-57, -58), (-47, 40)):
        if m.detail:
            m.column(x, y, .05, .11, 6.5, IRON, 6)
            m.box(x, y, 6.5, 1.3, .45, .18, IRON, A)
        m.light(x, y, 6, 12, "ffe6c0")


def build(m):
    paving(m)
    fields(m)
    workings(m)
    market(m)
    barns(m)
    sheds(m)
    glasshouses(m)
    yard_barns(m)
    planting(m)
    lights(m)
