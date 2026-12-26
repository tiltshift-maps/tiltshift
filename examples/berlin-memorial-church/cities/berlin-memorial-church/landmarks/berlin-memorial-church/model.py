"""Kaiser Wilhelm Memorial Church, Berlin. The 1895 tower ruin between Egon Eiermann's 1961 buildings.

The 71 m ruin and 53.5 m bell tower are published. Everything else is a rounded estimate judged by eye.
Metres, with the origin at the ruin. +X runs east along the podium and +Y north.
"""
from math import cos, pi, sin, tau
from art import circle, glow, metal, pavers, rectangle, scale, washed, window

APOTHEM = 6.8                 # upper tower, an octagon with flat sides to the four fronts
R8 = APOTHEM/cos(pi/8)
CHURCH, CHURCH_R, CHURCH_H = (-42.1, 7.3), 18.6, 20.5
BELLS, BELLS_R, BELLS_H = (22.8, -2.7), 6.1, 53.5
CHAPEL = (36.6, 15.9)
FOYER = (-73.5, 9.8)
P = .45                       # podium

PLACE = dict(name="Kaiser Wilhelm Memorial Church", at=[13.335204, 52.504776], angle=-9.7,
             group="attraction", view=[-12, 3, 26, 17.8, 60, 40], detail=60, anchor=[0, 0, 74],
             replace=[[-83.5, -19, 49, 30]],
             lot=dict(ground=[-84, -19.6, 49.4, 31], surface="plaza"))

STONE = washed("b09a76")
STONE_LIGHT = washed("c1ac87")
STONE_DARK = washed("85755b")
RUBBLE = washed("9f8465")
SOOT = washed("5d5547")
SLATE = washed("6b665c")
VOID = "28241f"
COPPER = washed("82a894")
COPPER_DARK = washed("6b8f7d")
PATCH = washed("b9b3a4")
COPING = "71543f"
GOLD = metal("dba63a")
BLUE = glow("36445f")
GRID = "98978f"
FRAME = "50575d"
ROOF = "75695a"
ROOF_DARK = "474a4c"
CONCRETE = "9b9c98"
PAVING = pavers("b7aca2")
STEP = "8d9088"


def octagon(r, chamfer=None, x=0, y=0):
    """Eight points. The first side faces south. Chamfer sets the length of the corner cuts."""
    a = r
    c = a*(1-(2**.5-1)) if chamfer is None else chamfer
    b = a-c
    return [(x+u, y+v) for u, v in ((-b, -a), (b, -a), (a, -b), (a, b), (b, a), (-b, a), (-a, b), (-a, -b))]


def opening(wall, s, z, w, h, n=10, rim=True):
    """Dark arched opening with a lighter ring of stones."""
    m = wall.model
    if rim:
        wall.arch(s, z, w+1.5, h+.8, STONE_LIGHT, .1, n if m.detail else 5)
    wall.arch(s, z, w, h, VOID, .16, n if m.detail else 5)


def podium(m):
    for i in range(3):
        e = .5*(2-i)
        m.prism([(-66.7-e, -15.2-e), (33.8+e, -15.2-e), (33.8+e, 29.6+e), (-66.7-e, 29.6+e)], P*i/3, P*(i+1)/3, STEP, PAVING)


def lower_tower(m):
    """Broken nave walls, porches and the stair turrets of the old church."""
    m.box(0, 0, 0, 17, 17, 21.2, STONE, top=STONE_DARK, bottom=False)
    for s in (-1, 1):
        m.box(0, s*10.8, 0, 14, 5.6, 19.6 if s > 0 else 21, STONE, top=COPING, bottom=False)
        m.box(0, s*10.8, 18.6 if s > 0 else 20, 14.6, 6.2, .7, STONE_DARK)
        front = m.wall((-7, -13.6), (7, -13.6)) if s < 0 else m.wall((7, 13.6), (-7, 13.6))
        opening(front, 7, 8.2 if s < 0 else 11, 6 if s < 0 else 4, 9.4 if s < 0 else 5.4, 12)
        for t in (-1, 1):
            opening(front, 7+t*5.2, 6, 1.3, 5, 6, False)
        # Half-round chapels with a small arcade under the eaves.
        c, r = s*13.6, 4.4
        n = 14 if m.detail else 8
        arc = [(r*cos(pi*i/n), c+s*r*sin(pi*i/n)) for i in range(n+1)]
        ring = arc if s > 0 else arc[::-1]
        h = 7.4 if s < 0 else 14
        m.prism(ring, 0, h, STONE, cap=False)
        m.prism([(x*1.08, c+(y-c)*1.08) for x, y in ring], h, h+.8, STONE_DARK, "9a5b45" if s < 0 else COPING, bottom=True)
        for i in range(5 if m.detail else 3):
            k = 5 if m.detail else 3
            a = pi*(i+.5)/k
            u, v = cos(a), s*sin(a)
            x, y = r*u, c+r*v
            w = m.wall((x+v*1, y-u*1), (x-v*1, y+u*1))
            w.arch(1, 3, 1.2, 3.6 if s < 0 else 5, VOID, .3, 6 if m.detail else 3)
            if s > 0:
                w.panel(1, 11.4, 1.5, 1.5, VOID, .3)
    # East and west fronts. The east side was torn open when the nave fell.
    east = m.wall((8.5, -8.5), (8.5, 8.5))
    east.arch(8.5, 4.6, 11, 13.8, STONE_LIGHT, .4, 14 if m.detail else 6)
    east.arch(8.5, 5.4, 8.4, 11.6, VOID, .5, 14 if m.detail else 6)
    east.panel(8.5, 5.4, 8.4, 2, RUBBLE, .56)
    for t in (-1, 1):
        opening(east, 8.5+t*6.9, 5.4, 1.5, 6.4, 8)
        east.panel(8.5+t*4, 1, 1.4, 2.6, VOID, .1)
    if m.detail:
        # Ragged ends of the lost nave walls.
        for t, d, z, h, w in ((-7.6, 1.6, 0, 17.6, 1.7), (-7.8, 2.4, 0, 12.4, 1.3), (-7.5, 3, 0, 6.2, 1.8),
                              (7.6, 1.5, 0, 16.2, 1.6), (7.7, 2.2, 0, 9.8, 1.6), (7.4, 2.8, 0, 4.6, 2)):
            east.box(8.5+t, z, w, d, h, RUBBLE, d/2, top=STONE_LIGHT)
        for t, z in ((-6, 1.2), (-2.5, 1.2), (2, 1.2), (5.5, 1.2)):
            east.box(8.5+t, z, .8, .5, 2.4, STONE_LIGHT, .3)
    west = m.wall((-8.5, 6.6), (-8.5, -6.6))
    west.box(6.6, 0, 13.2, 1.6, 21.2, STONE, .4)
    gable = [west.pt(0, 21.2, 1.2), west.pt(13.2, 21.2, 1.2), west.pt(6.6, 31, 1.2)]
    back = [west.pt(0, 21.2, -1), west.pt(13.2, 21.2, -1), west.pt(6.6, 31, -1)]
    m.tri(*gable, STONE)
    m.tri(back[1], back[0], back[2], STONE_DARK)
    m.quad(back[0], gable[0], gable[2], back[2], COPPER)
    m.quad(gable[1], back[1], back[2], gable[2], COPPER)
    west.arch(6.6, 1, 6.2, 8, STONE_LIGHT, 1.24, 12 if m.detail else 5)
    west.arch(6.6, 1, 4.2, 6.6, VOID, 1.3, 12 if m.detail else 5)
    for i in range(3):
        west.arch(6.6+3*(i-1), 13.4, 1.8, 6 if i == 1 else 5, VOID, 1.24, 6 if m.detail else 3)
    if m.detail:
        for i in range(9):
            west.arch(1.4+1.3*i, 21.6, .8, 1.8, VOID, 1.24, 5)
        disc(m, west.pt(6.6, 26, 1.24), west, 1.5, STONE_LIGHT, 14)
        disc(m, west.pt(6.6, 26, 1.3), west, 1, VOID, 12)
    m.prism(octagon(8.8, 1.4), 20.9, 21.7, FRAME)


def weather(m):
    """Patches of bare brick, new stone and soot on the damaged walls."""
    tints = (RUBBLE, STONE_LIGHT, STONE_DARK, RUBBLE, STONE_DARK)
    faces = [(m.wall((8.5, -8.5), (8.5, 8.5)), 1, 20, 0), (m.wall((7, -13.6), (7, -8.6)), 1, 19, 0), (m.wall((-7, -13.6), (7, -13.6)), 1, 19, 0),
             (m.wall((7, 13.6), (-7, 13.6)), 1, 17, 0), (m.wall((7, 8.6), (7, 13.6)), 1, 17, 0), (m.wall((-9.7, 6.6), (-9.7, -6.6)), 1, 19, 0)]
    faces += [(w, 36.4, 42, 0) for w in m.walls(octagon(APOTHEM+.3))[::2]]
    for f, (wall, z0, z1, _) in enumerate(faces):
        n = round(wall.length*(z1-z0)/11)
        for i in range(n):
            u, v = (i*.618+f*.37) % 1, (i*.381+f*.71+.13) % 1
            w, h = .8+1.5*((i*.27+f*.1) % 1), .35+.7*((i*.43) % 1)
            s = min(max(u*wall.length, w/2), wall.length-w/2)
            wall.panel(s, z0+v*(z1-z0-h), w, h, tints[(i+f) % 5], .03)


def disc(m, p, wall, r, tint, n):
    def at(a):
        return (p[0]+r*cos(a)*wall.cs, p[1]+r*cos(a)*wall.sn, p[2]+r*sin(a))
    for i in range(n):
        m.tri(p, at(tau*i/n), at(tau*(i+1)/n), tint)


def shaft(m):
    """Battered tower that turns from a square into an octagon, with four clocks."""
    low, high = octagon(8.3, 1.2), octagon(APOTHEM+.3)
    m.sides(low, 21.7, high, 36, STONE)
    if m.detail:
        for i in range(40):
            # The same patches on the leaning walls.
            d, z = i % 4, 23+12*((i*.618) % 1)
            r = 8.3-(z-21.7)*1.2/14.3
            u = -5+10*((i*.381+.2) % 1)
            w = m.wall(*[((r, u-.8), (r, u+.8)), ((-r, u+.8), (-r, u-.8)), ((u+.8, r), (u-.8, r)), ((u-.8, -r), (u+.8, -r))][d])
            w.panel(.8, z, 1.6, .7, (RUBBLE, STONE_LIGHT, STONE_DARK)[i % 3], .07)
    for i, (dx, dy) in enumerate(((0, -1), (1, 0), (0, 1), (-1, 0))):
        def face(z, half, out=0):
            """Wall that follows the leaning side at height z."""
            t = (z-21.7)/14.3
            d = 8.3+(APOTHEM+.3-8.3)*t+out
            return m.wall((dx*d+dy*half, dy*d-dx*half), (dx*d-dy*half, dy*d+dx*half))
        big = dx != 0
        # The leaning side hides the foot of a flat arch, so each one stands clear of it.
        w = face(21.9, 5, .1)
        width, height = (6.6, 8.6) if big else (4.4, 4.8)
        lean(m, w, 5, 21.8, width+1.8, height+1, STONE_LIGHT, .08)
        lean(m, w, 5, 21.8, width, height, VOID, .16)
        if m.detail and not big:
            for t in (-.6, .6):
                w = face(31.4, 5, .12)
                w.arch(5+t, 31, .8, 3, VOID, .1, 5)
    upper = octagon(APOTHEM+.3)
    m.prism(upper, 36, 42.4, STONE, cap=False)
    for i, wall in enumerate(m.walls(upper)):
        L = wall.length
        if i % 2 == 0:
            clock(m, wall, L/2, 38.7)
        else:
            # Corner turret with a little copper roof.
            nx, ny = wall.sn, -wall.cs
            x, y = wall.xy(L/2, .4)
            turret = [(x+2.1*cos(a), y+2.1*sin(a)) for a in [wall.angle+tau*(k+.5)/6 for k in range(6)]]
            m.prism(turret, 26, 37.4, STONE, cap=False)
            wide = scale(turret, 1.25, x, y)
            m.prism(wide, 37.4, 38, STONE_DARK, bottom=True)
            for p, q in zip(wide, wide[1:]+wide[:1]):
                m.tri((*p, 38), (*q, 38), (x-nx*.5, y-ny*.5, 42), COPPER)
    # Two arcaded storeys below the bells.
    m.prism(octagon(APOTHEM+.75), 42.4, 43, STONE_DARK, bottom=True)
    m.prism(octagon(APOTHEM), 43, 49.8, STONE, cap=False)
    m.prism(octagon(APOTHEM+.4), 46.4, 47, STONE_LIGHT, STONE_DARK, bottom=True)
    m.prism(octagon(APOTHEM+.8), 49.8, 50.5, STONE_DARK, bottom=True)
    for wall in m.walls(octagon(APOTHEM)):
        L = wall.length
        for k in range(3):
            wall.arch(L/2+1.35*(k-1), 43.6, .95, 2.4, VOID, .06, 6 if m.detail else 2)
        if m.detail:
            for k in range(5):
                wall.panel(L/2+.95*(k-2), 47.8, .5, 1.2, VOID, .06)
                wall.box(L/2+.95*(k-2), 49.2, .4, .5, .6, STONE_LIGHT, .25)


def lean(m, wall, s, z, w, h, tint, out):
    """Arch laid on the battered wall. Each point steps back as it rises."""
    n = 12 if m.detail else 5
    r = w/2
    ring = [(s+r, z)]+[(s+r*cos(pi*i/n), z+h-r+r*sin(pi*i/n)) for i in range(n+1)]+[(s-r, z)]
    pts = [wall.pt(u, v, out-(v-21.9)*1.2/14.3) for u, v in ring]
    for a, b in zip(pts[1:], pts[2:]):
        m.tri(pts[0], a, b, tint)


def clock(m, wall, s, z):
    """Open gilt dial over a dark rose window."""
    n = 24 if m.detail else 10
    disc(m, wall.pt(s, z, .08), wall, 2.75, STONE_DARK, n)
    r0, r1 = 2, 2.6

    def at(a, r, out=.2):
        return wall.pt(s+r*sin(a), z+r*cos(a), out)
    for i in range(n):
        a, b = tau*i/n, tau*(i+1)/n
        m.quad(at(b, r0), at(b, r1), at(a, r1), at(a, r0), GOLD)
    disc(m, wall.pt(s, z, .14), wall, 1.5, VOID, 12 if m.detail else 6)
    for a, r in ((tau*.4, 1.5), (tau*.72, 2.1)):
        w = .16
        m.quad(at(a+w/.4, .4, .26), at(a+w/r, r, .26), at(a-w/r, r, .26), at(a-w/.4, .4, .26), GOLD)
    if m.detail:
        for i in range(12):
            a = tau*i/12
            m.quad(at(a+.05, 2.08, .24), at(a+.05, 2.52, .24), at(a-.05, 2.52, .24), at(a-.05, 2.08, .24), VOID)


def belfry(m):
    """Bell storey with tall traceried openings, corner shafts and eight gables."""
    ring = octagon(APOTHEM-.3)
    m.prism(ring, 50.5, 60, SOOT, cap=False)
    for i, wall in enumerate(m.walls(ring)):
        L = wall.length
        wall.arch(L/2, 51, 3.6, 7.8, STONE, .1, 8 if m.detail else 4)
        if m.detail:
            for t in (-1, 1):
                wall.arch(L/2+t*.8, 51.2, 1.3, 4.8, VOID, .18, 6)
            disc(m, wall.pt(L/2, 57.1, .18), wall, .8, VOID, 8)
            wall.box(L/2, 51, .3, .3, 4.4, STONE_LIGHT, .25)
        else:
            wall.arch(L/2, 51.2, 2.8, 6.6, VOID, .16, 3)
        # Gable over each side, with a short copper roof running back.
        a, b, c = wall.pt(.1, 58.8, .35), wall.pt(L-.1, 58.8, .35), wall.pt(L/2, 63.8, .35)
        m.tri(a, b, c, STONE)
        k = wall.pt(L/2, 63.8, -1.6)
        m.quad(a, c, k, wall.pt(.1, 58.8, -1.6), COPPER)
        m.quad(c, b, wall.pt(L-.1, 58.8, -1.6), k, COPPER)
        if m.detail:
            m.beam(wall.pt(.1, 58.8, .4), c, .22, SOOT, 4)
            m.beam(wall.pt(L-.1, 58.8, .4), c, .22, SOOT, 4)
        x, y = wall.a
        q = 1.04
        m.column(x*q, y*q, 50.5, .55, 8.4, STONE_DARK, 7 if m.detail else 4, .5, cap=False)
        m.column(x*q, y*q, 58.9, .85, .9, SOOT, 7 if m.detail else 4)
        if m.detail and i % 2:
            m.beam((x*q, y*q, 59.2), (x*1.32, y*1.32, 59.5), .3, SOOT, 4, .2)


def crown(m):
    """Shell of the lost spire. It stands high in the west and is torn away in the east."""
    n = 32 if m.detail else 16
    base = 59.4

    def radius(z):
        return 6.5-(z-base)*.2

    def height(i):
        a = tau*(i+.5)/n
        west = (1-cos(a))/2          # 0 east, 1 west
        jag = (0, 1.1, -.5, .7, -1, .3, 1.4, -.8)[(i*5) % 8]
        return min(71, 62.6+8.4*west**.75+jag*(.9 if west > .15 else .3))
    for i in range(n):
        a, b, z = tau*i/n, tau*(i+1)/n, height(i)

        def at(q, h, inset=0):
            r = (radius(h)-inset)
            return r*cos(q), r*sin(q), h
        m.quad(at(a, base), at(b, base), at(b, z), at(a, z), COPPER if i % 2 or not m.detail else COPPER_DARK)
        m.quad(at(b, base, .5), at(a, base, .5), at(a, z, .5), at(b, z, .5), PATCH)
        m.quad(at(a, z), at(b, z), at(b, z, .5), at(a, z, .5), COPPER_DARK)
        # Step between neighbours of different height.
        w = height((i+1) % n)
        lo, hi = sorted((z, w))
        q = (at(b, lo), at(b, hi), at(b, hi, .5), at(b, lo, .5))
        m.quad(*q, COPPER_DARK)
        m.quad(*q[::-1], COPPER_DARK)
    m.cap(circle(0, 0, 6.1, 12), 60.4, PATCH)
    if m.detail:
        for a, z in ((pi*.8, 66.4), (pi*1.15, 66.8), (pi*1.45, 65)):
            r = radius(z)+.06
            w = m.wall((r*cos(a)+.45*sin(a), r*sin(a)-.45*cos(a)), (r*cos(a)-.45*sin(a), r*sin(a)+.45*cos(a)))
            w.arch(.45, z-.7, .8, 1.6, VOID, .12, 5)


def stair_turrets(m):
    n = 8
    x, y = -7.6, -10
    m.box(x, y, 0, 5, 5.6, 22.4, STONE, top=STONE_DARK, bottom=False)
    m.box(x, y, 21.6, 5.6, 6.2, .8, STONE_DARK)
    turret(m, x, y, 22.4, 33, 2.3)
    m.lathe(x, y, [(2.7, 38), (2.2, 39.4), (.35, 50)], SLATE, n)
    m.ellipsoid(x, y, 50.4, .5, .5, .5, SOOT, 6, 4)
    m.box(x, y, 50.8, .3, .3, 2.2, SOOT)
    m.box(x, y, 51.7, 1.3, .3, .35, SOOT)
    if m.detail:
        for i in range(8):
            a = tau*(i+.5)/8
            ux, uy = cos(a), sin(a)
            p = [(x+2.5*ux+t*uy, y+2.5*uy-t*ux, 38) for t in (.95, -.95)]
            m.tri(p[0], p[1], (x+2.25*ux, y+2.25*uy, 40.2), STONE)
    # The northern turret lost its spire.
    x, y = -8.1, 10.4
    m.box(x, y, 0, 4.8, 5, 21.4, STONE, top=STONE_DARK, bottom=False)
    turret(m, x, y, 21.4, 31.8, 2.2)
    m.lathe(x, y, [(2.6, 36.8), (2.5, 38), (2.1, 38.6)], SOOT, n)
    m.cap(circle(x, y, 2.1, n), 38.6, ROOF_DARK)


def turret(m, x, y, z, top, r):
    m.lathe(x, y, [(r, z), (r, top)], STONE, 8)
    m.lathe(x, y, [(r+.35, top-.1), (r+.35, top+.5), (r-.3, top+.5)], STONE_DARK, 8)
    m.lathe(x, y, [(r-.3, top+.5), (r-.3, top+4.6), (r+.4, top+5)], SOOT, 8)
    ring = circle(x, y, r, 8)
    for i, wall in enumerate(m.walls(ring)):
        if m.detail:
            if i % 2:
                wall.arch(wall.length/2, z+3, .5, 5, VOID, .05, 4)
            wall.arch(wall.length/2, top+1, .9, 3.2, VOID, -.18, 5)
            m.column(*ring[i], top+.5, .22, 4.2, STONE_LIGHT, 5, cap=False)


def honeycomb(m, a, b, z, h, cols, rows, tiles, tiers):
    """Blue glass behind a concrete grid. Dark steel separates the tiles."""
    wall = m.wall(a, b)
    L = wall.length
    wall.panel(L/2, z, L, h, BLUE, 0)
    if m.detail:
        w, t = L/cols, h/rows
        for i in range(cols+1):
            wall.panel(min(max(L*i/cols, w*.22), L-w*.22), z, w*.44, h, GRID, .05)
        for j in range(rows+1):
            wall.panel(L/2, z+h*j/rows-t*.22, L, t*.44, GRID, .07)
        for i in range(1, tiles):
            wall.panel(L*i/tiles, z, .22, h, FRAME, .11)
        for j in range(1, tiers):
            wall.panel(L/2, z+h*j/tiers-.1, L, .2, FRAME, .11)
    else:
        # Broad bars keep the same balance of concrete and glass from far away.
        for i in range(tiles+1):
            wall.panel(L*i/tiles, z, L/tiles*.5, h, GRID, .06)
        for j in range(tiers+1):
            wall.panel(L/2, z+h*j/tiers-h/tiers*.15, L, h/tiers*.3, GRID, .09)


def new_church(m):
    x, y = CHURCH
    ring = circle(x, y, CHURCH_R, 8, pi/8)
    inner = circle(x, y, CHURCH_R-.6, 8, pi/8)
    m.prism(ring, P, 1.6, FRAME, cap=False)
    m.prism(ring, 18.9, CHURCH_H, FRAME, FRAME)
    m.cap(inner, CHURCH_H+.05, ROOF)
    for a, b in zip(ring, ring[1:]+ring[:1]):
        honeycomb(m, a, b, 1.6, 17.3, 25, 29, 5, 7)
    for px, py in ring:
        m.column(px, py, P, .32, CHURCH_H+.3-P, FRAME, 6 if m.detail else 4)
    if m.detail:
        for i in range(8):
            a = tau*i/8
            m.beam((x, y, CHURCH_H+.05), (x+13*cos(a), y+13*sin(a), CHURCH_H+.05), .12, "8a8378", 4)
        for u, v in ((-7.6, -1), (8.8, 1.2), (-2.4, -5.6), (-.4, -8.4)):
            m.column(x+u, y+v, CHURCH_H, .9, .5, "5d5a52", 10)
    # Low links to the entrance hall in the west and the sacristy in the east.
    m.box(-20.6, 7.3, P, 7.4, 6.2, 3.8, FRAME, top=ROOF_DARK, bottom=False)
    m.box(-62, 9.3, P, 5, 3.4, 3.2, FRAME, top=ROOF_DARK, bottom=False)
    x, y = FOYER
    hall(m, x, y, 17.8, 12, 0, 4.6, 24, 6, 6)


def hall(m, x, y, w, d, z, h, cols, rows, tiles):
    ring = rectangle(x, y, w, d)
    m.box(x, y, z, w, d, .8, FRAME, bottom=False)
    m.box(x, y, z+h-.7, w+.3, d+.3, .7, FRAME, top=ROOF_DARK)
    for i, (a, b) in enumerate(zip(ring, ring[1:]+ring[:1])):
        k = 1 if i % 2 == 0 else d/w
        honeycomb(m, a, b, z+.8, h-1.5, round(cols*k), rows, max(2, round(tiles*k)), 1)


def bell_tower(m):
    """Slim hexagon in two tiers, with a gilded ball and cross."""
    x, y = BELLS
    ring = circle(x, y, BELLS_R, 6, pi/6+pi/3)
    m.prism(ring, P, 2.2, FRAME, cap=False)
    m.prism(ring, 51.6, BELLS_H, FRAME, FRAME)
    m.cap(scale(ring, .9, x, y), BELLS_H+.04, ROOF)
    m.prism(scale(ring, 1.015, x, y), 32, 33.2, FRAME, cap=False)
    for a, b in zip(ring, ring[1:]+ring[:1]):
        honeycomb(m, a, b, 2.2, 29.8, 12, 58, 2, 8)
        honeycomb(m, a, b, 33.2, 18.4, 12, 36, 2, 5)
    for px, py in ring:
        m.column(px, py, P, .24, BELLS_H+.4-P, FRAME, 6 if m.detail else 3)
    m.column(x, y, BELLS_H, .2, 1, GOLD, 5)
    m.ellipsoid(x, y, BELLS_H+1.4, .75, .75, .75, GOLD, 10 if m.detail else 5, 6 if m.detail else 3)
    m.box(x, y, BELLS_H+2, .35, .35, 3.4, GOLD)
    m.box(x, y, BELLS_H+3.8, 1.9, .35, .4, GOLD)


def chapel(m):
    """Walled court with a taller hall inside. Folded steel frames carry its roof."""
    x, y = CHAPEL
    ring = rectangle(x, y, 22.5, 18)
    m.cap(ring, .3, "6d6f6a")
    for i, (a, b) in enumerate(zip(ring, ring[1:]+ring[:1])):
        k = 1 if i % 2 == 0 else .8
        honeycomb(m, a, b, .9, 2.9, round(30*k), 7, round(5*k), 1)
        wall = m.wall(a, b)
        wall.box(wall.length/2, 0, wall.length, .5, .9, FRAME, -.2)
        wall.box(wall.length/2, 3.8, wall.length+.4, .7, .5, FRAME, -.2)
    hall(m, x, y, 17, 13, .3, 5.6, 22, 7, 4)
    for s in (-1, 1):
        for t in (-1, 1):
            m.box(x+s*8.5, y+t*7.8, 4, .5, 2.6, 2.6, FRAME, bottom=False)


def lights(m):
    for x, y in ((12, -7), (12, 7), (-13, 0), (0, -20), (0, 20.5), (-13, -12)):
        m.light(x, y, 1.5, 11, "ffcf94")
    for a in range(4):
        q = tau*a/4
        m.light(9.6*cos(q), 9.6*sin(q), 25, 10, "ffd8a4")
        m.light(8.4*cos(q), 8.4*sin(q), 47, 9, "ffd8a4")
    m.light(0, 0, 53, 7, "ffcf94")
    for i in range(8):
        a = tau*i/8
        for z in (4, 13):
            m.light(CHURCH[0]+20.5*cos(a), CHURCH[1]+20.5*sin(a), z, 10, "4f7dff")
    for i in range(6):
        a = pi/6+tau*i/6+pi/6
        for z in (4, 18, 32, 46):
            m.light(BELLS[0]+8.2*cos(a), BELLS[1]+8.2*sin(a), z, 10, "4f7dff")
    for t in (-6, 6):
        m.light(CHAPEL[0]+t, CHAPEL[1]-10.5, 2.5, 7, "4f7dff")
        m.light(CHAPEL[0]+t, CHAPEL[1]+10.5, 2.5, 7, "4f7dff")


def build(m):
    podium(m)
    lower_tower(m)
    if m.detail:
        weather(m)
    shaft(m)
    belfry(m)
    crown(m)
    stair_turrets(m)
    new_church(m)
    bell_tower(m)
    chapel(m)
    lights(m)
