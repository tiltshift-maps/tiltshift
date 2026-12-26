"""Century Plaza Towers, two triangular shafts turned half a circle apart.

Pale aluminium piers run from a clear-span arcade to a plain crown. Only the
three solid corners reach the ground. Each tower is drawn in its own frame. Face 0 looks along +u and carries the
entrance canopy, d is the distance from the middle of the plan to a face.
"""
from math import cos, pi, radians, sin

from art import glass, metal, warm

FACE, RIM = 22.4, 22.76          # wall line and roof rim, from the middle
CUT = 43.1                       # blunt corner, from the middle
BEAM, SHAFT = 7.3, 7.9           # arcade beam under the first office floor
ROOF, TOP = 173.8, 174.8
LOBBY = 14.6                     # lobby wall, behind a 7.8 m walkway
BAY, PIERS = 3.1, 24             # measured pier spacing, symmetrical on each side
BAND = 164.6                     # plain crown from here to the roof
FLOORS = 41
FLOOR = (BAND-SHAFT)/FLOORS

# Middle, direction of face 0, where its canopy starts and ends, window rig.
TOWERS = (((35.0, -42.37), 69.4, (-6.0, 16.0), (18.3, 30.8)),
          ((-35.0, 42.37), 9.5, (-17.0, 5.8), (-35.4, .6)))

ALUMINUM = "e6e6e2"
JOINT = "b9bbb8"
BRONZE = metal("5e5147")
GLASS = glass("262b30")
DARK = metal("3a3632")
GREEN = glass("5f8583")
MEMBRANE = "dcdad5"
ROOMS = [warm("6f675a"), warm("6a665f"), warm("756c5d")]


def noise(*n):
    """A quiet scatter that is the same at both levels of detail."""
    v = 2166136261
    for q in n:
        v = ((v ^ (q+977))*16777619) & 0xffffffff
        v ^= v >> 13
    return (v % 9973)/9973


class Plan:
    def __init__(self, centre, angle):
        self.c, self.a = centre, radians(angle)

    def pt(self, face, s, d):
        """s runs along a face, counterclockwise. d is out from the middle."""
        a = self.a+face*2*pi/3
        return (self.c[0]+d*cos(a)-s*sin(a), self.c[1]+d*sin(a)+s*cos(a))

    def half(self, d, cut):
        return (cut-d/2)/cos(pi/6)

    def ring(self, d, cut=None):
        cut = CUT+(d-FACE)*1.4 if cut is None else cut
        h = self.half(d, cut)
        return [self.pt(f, s, d) for f in range(3) for s in (-h, h)]


REPLACE = [Plan(c, a).ring(RIM) for c, a, *_ in TOWERS]


# A metre of paving around both towers. A hairline joins them into the one
# outline that a lot needs, too thin to cover the plaza paths it crosses.
LOT = [(5.31, -8.33), (5.31, -8.33), (-7.17, 6.81), (-5.14, 8.48),
       (-17.8, 84.13), (-20.58, 85.18), (-79.77, 36.39), (-79.28, 33.45),
       (-7.43, 6.59), (-7.4, 6.62), (5.18, -8.64), (5.22, -8.6),
       (17.72, -84.1), (20.51, -85.15), (79.78, -36.46), (79.29, -33.53),
       (7.49, -6.54)]

PLACE = dict(
    name="Century Plaza Towers", at=[-118.413489163, 34.059052921], group="tower", angle=0, frame=420,
    view=[0, 0, 84, 17.1, 62, -75], detail=70, replace=REPLACE,
    lot=dict(ground=LOT, surface="plaza"))


def face(m, p, f, tower):
    half = p.half(FACE, CUT)
    wall = m.wall(p.pt(f, -half, FACE), p.pt(f, half, FACE))
    n = wall.length
    first = n/2-BAY*(PIERS-1)/2
    for floor in range(FLOORS):
        z = SHAFT+floor*FLOOR
        wall.panel(n/2, z+1.75, n-2.4, FLOOR-1.75, GLASS, .02)
        # Tenants light a few neighbouring bays and leave most floors dark.
        busy = .05+.22*noise(tower, floor, 5)**2
        i = 0
        while i < PIERS-1:
            k = min(PIERS-1-i, 1+int(3*noise(tower, floor, i, f)))
            if noise(tower, floor, i, f, 3) < busy:
                for b in range(i, i+k):
                    wall.panel(first+(b+.5)*BAY, z+1.8, BAY-.7, FLOOR-1.85, ROOMS[(b+floor) % 3], .05)
            i += k
    for i in range(PIERS):
        s, w, out = first+i*BAY, .62, .3
        wall.panel(s, SHAFT, w, BAND-SHAFT, ALUMINUM, out)
        if m.detail:
            for a in (-1, 1):
                (s0, o0), (s1, o1) = [(s+a*w/2, out), (s+a*w/2, 0)][::a]
                m.quad(wall.pt(s0, SHAFT, o0), wall.pt(s1, SHAFT, o1),
                       wall.pt(s1, BAND, o1), wall.pt(s0, BAND, o0), ALUMINUM)
        if i < PIERS-1:
            # A thin post splits each bay into two windows.
            wall.panel(s+BAY/2, SHAFT, .3, BAND-SHAFT, BRONZE if m.detail else DARK, .09)
            if m.detail:
                wall.panel(s+BAY/2, BAND, .06, ROOF-BAND, JOINT, .37)


def corner(m, p, f):
    """A solid leg from the plaza to the crown, folded around the blunt tip."""
    h, inner = p.half(FACE+.34, CUT+.48), p.half(FACE, CUT)-1.15
    g = (f+1) % 3
    ring = [p.pt(f, inner, FACE-1.3), p.pt(f, inner, FACE+.34), p.pt(f, h, FACE+.34),
            p.pt(g, -h, FACE+.34), p.pt(g, -inner, FACE+.34), p.pt(g, -inner, FACE-1.3)]
    m.sides(ring, 0, ring, BAND, ALUMINUM)


def tower(m, number):
    centre, angle, canopy, rig = TOWERS[number]
    p = Plan(centre, angle)
    m.prism(p.ring(FACE), SHAFT, BAND, BRONZE, cap=False)
    for f in range(3):
        face(m, p, f, number)
        corner(m, p, f)
    # A plain panelled crown, then a membrane that dips behind it and rises
    # to the middle.
    crown = p.ring(FACE+.34, CUT+.48)
    m.sides(crown, BAND, crown, TOP, ALUMINUM)
    m.sides(p.ring(FACE-.1), BAND-.01, crown, BAND, ALUMINUM)
    inner = p.ring(21.85)
    m.sides(crown, TOP, inner, TOP, ALUMINUM)
    m.sides(inner[::-1], ROOF-.05, inner[::-1], TOP, JOINT)
    low, high = p.ring(18.5, 35), p.ring(7, 13)
    m.sides(inner, ROOF-.05, low, ROOF-.12, MEMBRANE)
    m.sides(low, ROOF-.12, high, ROOF+.6, MEMBRANE)
    m.cap(high, ROOF+.6, MEMBRANE)
    # Window washing rig, parked where the survey found it.
    u, v = rig
    a = p.a
    x, y = p.c[0]+u*cos(a)-v*sin(a), p.c[1]+u*sin(a)+v*cos(a)
    m.box(x, y, ROOF, 3.6, 2.4, 2.6, "a3a7a8", a, bottom=False)
    if m.detail:
        m.beam((x, y, ROOF+2.6), (x, y, ROOF+5), .25, "a3a7a8", 4)
        m.beam((x-1.8*cos(a), y-1.8*sin(a), ROOF+5), (x+1.8*cos(a), y+1.8*sin(a), ROOF+5), .2, "a3a7a8", 4)
    # A slim edge beam spans the arcade. The green glass lobby sits well back.
    beam, back = p.ring(FACE+.3), p.ring(FACE-.5)
    m.prism(beam, BEAM, SHAFT, ALUMINUM, cap=False)
    m.sides(back[::-1], BEAM, back[::-1], SHAFT, ALUMINUM)
    m.sides(back, BEAM, beam, BEAM, ALUMINUM)
    m.cap(p.ring(FACE)[::-1], SHAFT-.02, "c9c7c0")
    m.prism(p.ring(LOBBY, 27), 0, SHAFT, GREEN, cap=False)
    for f in range(3):
        h = p.half(LOBBY, 27)
        hall = m.wall(p.pt(f, -h, LOBBY), p.pt(f, h, LOBBY))
        for k in range(12):
            if k % 4 == 1:
                hall.panel(hall.length*(k+.5)/12, .3, hall.length/12-.2, 5.4, warm("b7a27c"), .05)
            if m.detail:
                hall.panel(hall.length*k/12, 0, .14, SHAFT, "9fb0ac", .08)
        x, y = p.pt(f, 0, 19)
        m.light(x, y, 5, 15, "ffdca8")
    # Entrance canopy, a thin slab that lifts toward the lobby.
    a, b = canopy
    section = [(19.7, 6.85), (21, 6.5), (22.5, 6.33), (25.5, 6.35)]
    for (d0, z0), (d1, z1) in zip(section, section[1:]):
        q = [(*p.pt(0, a, d0), z0), (*p.pt(0, a, d1), z1), (*p.pt(0, b, d1), z1), (*p.pt(0, b, d0), z0)]
        m.quad(*q, ALUMINUM)
        m.quad(*[(x, y, z-.25) for x, y, z in q[::-1]], ALUMINUM)
    m.wall(p.pt(0, a, 25.5), p.pt(0, b, 25.5)).panel((b-a)/2, 6.1, b-a, .25, ALUMINUM, 0)


def build(m):
    for i in range(2):
        tower(m, i)
