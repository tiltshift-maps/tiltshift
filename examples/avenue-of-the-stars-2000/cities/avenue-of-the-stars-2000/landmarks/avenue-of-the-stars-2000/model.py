"""2000 Avenue of the Stars, a glass slab with a stepped opening through it.

+X runs southeast along the building, +Y faces the park and -Y the street.
Zero is the street forecourt.
"""
from art import glass, metal, warm

PLACE = dict(
    name="2000 Avenue of the Stars", at=[-118.414658534, 34.058264195], angle=-50.45, group="building",
    view=[0, 0, 28, 17.3, 60, 74], detail=70, frame=470,
    replace=[[(-85, -19), (85.5, -19), (88.2, -17), (88.2, 17), (80.3, 19), (80.3, 35.8),
              (43, 35.8), (43, 19.3), (-85, 19.3)]],
    lot=dict(ground=[(-87.4, -39.6), (50.5, -39.6), (56, -37.8), (81.9, -36.8), (83.4, -22), (86.2, -19.6), (88.4, -17.4), (88.4, 17.8),
                     (86.4, 20.2), (81.2, 20.2), (81.2, 36.4), (42, 36.4), (42, 20.2), (-87.4, 20.2)], surface="plaza"))

WEST, EAST, SIDE = -81, 85.3, 18.95      # main block
SKIRT, GLAZED = 7.6, 9.7                 # soffit and first office floor
FLOOR, FLOORS = 4.12, 11
CROWN, TOP = 55.0, 61.3
HOLE_W, HOLE_E = -30.1, 32.6             # outer pocket
SLOT_W, SLOT_E = -13.3, 15.5             # way through
DECK, CEILING = 13.9, 47.0
COLUMNS = [-79.9, -70.3, -60.7, -51.1, -41.5, -31.9, 34.4]

# Trees on the forecourt from the survey: x, y, height.
TREES = [(70.6, -35.0, 5.9), (79.8, -35.0, 6.1), (57.8, -34.6, 5.5), (53.4, -31.0, 5.8), (83.0, -29.4, 5.1), (82.2, -22.6, 6.6)]

PANEL = "c9ccd0"
FIN = "e3e6e8"
GLASS = glass("58748f")
SHADE = glass("3d5063")
SEAM = metal("6f8298")
SOFFIT = "6d7074"
ROOF = "c6c5c0"
STEEL = metal("a9adb1")
ASPHALT = "8b9198"
PAVING = "dcd7cc"
WALK = "e9e4d8"
GRASS = "a9cd86"
HEDGE = "7fae68"
WALL = "d5d0c6"
ROOMS = [warm("6f675a"), warm("6a665f"), warm("756c5d")]


def noise(*n):
    """A quiet scatter that is the same at both levels of detail."""
    v = 2166136261
    for q in n:
        v = ((v ^ (q+977))*16777619) & 0xffffffff
        v ^= v >> 13
    return (v % 9973)/9973


def curtain(m, a, b, key, first=0, last=FLOORS, tint=GLASS, bay=9.6):
    """Glass floors between white fins. Rooms light in short runs."""
    wall = m.wall(a, b)
    n = wall.length
    z0, z1 = GLAZED+first*FLOOR, GLAZED+last*FLOOR
    wall.panel(n/2, z0, n, z1-z0, tint, 0)
    cells = max(1, round(n/3.2))
    for floor in range(first, last):
        z = GLAZED+floor*FLOOR
        busy = .05+.2*noise(key, floor, 5)**2
        i = 0
        while i < cells:
            k = min(cells-i, 1+int(3*noise(key, floor, i)))
            if noise(key, floor, i, 3) < busy:
                for c in range(i, i+k):
                    wall.panel((c+.5)*n/cells, z+.75, n/cells-.25, FLOOR-1.1, ROOMS[(c+floor) % 3], .04)
            i += k
        if m.detail:
            wall.box(n/2, z-.18, n, .36, .4, FIN, .18)
        else:
            wall.panel(n/2, z-.18, n, .4, FIN, .12)
    if m.detail:
        count = max(1, round(n/bay))
        for i in range(1, count):
            wall.panel(i*n/count, z0, .22, z1-z0, SEAM, .07)
    return wall


def shell(m):
    left, right = WEST, EAST
    for side in (-1, 1):
        y = side*SIDE
        def run(x0, x1, key, first=0, last=FLOORS):
            a, b = (x0, y), (x1, y)
            return curtain(m, *((a, b) if side < 0 else (b, a)), key+50*(side > 0), first, last)
        run(left+1.9, HOLE_W, 1)
        run(HOLE_E, right-1.9, 2)
        run(HOLE_W, HOLE_E, 3, 0, 1)
        run(HOLE_W, HOLE_E, 4, 9, FLOORS)
        # Metal frame at both ends, over the soffit and along the top.
        for x in (left+.95, right-.95):
            m.box(x, y-side*.6, SKIRT, 1.9, 1.5, CROWN-SKIRT, PANEL, bottom=False, top=False)
        wall = m.wall(*(((left, y), (right, y)) if side < 0 else ((right, y), (left, y))))
        n = wall.length
        wall.panel(n/2, SKIRT, n, GLAZED-SKIRT, PANEL, .12)
        wall.panel(n/2, CROWN, n, TOP-CROWN, PANEL, .12)
        if m.detail:
            for k in range(1, 18):
                wall.panel(n*k/18, CROWN, .07, TOP-CROWN, "aeb2b6", .15)
    # Slim white frame around the street opening.
    street = m.wall((HOLE_W, -SIDE), (HOLE_E, -SIDE))
    n = street.length
    for s, z, w, h in ((n/2, CEILING-.1, n+.8, .5), (n/2, DECK-.3, n+.8, .5),
                       (0, DECK, .45, CEILING-DECK), (n, DECK, .45, CEILING-DECK)):
        street.panel(s, z, w, h, FIN, .3)


def ends(m):
    """Narrower glass bays at both ends, set back at the corners."""
    for x0, x1, k in ((WEST, -84.7, -1), (EAST, 88.6, 1)):
        a, b = (x1, -16.9*k), (x1, 16.9*k)
        curtain(m, a, b, 20+k)
        for y in (-16.9, 16.9):
            p, q = (x0, y), (x1, y)
            if (y < 0) != (x1 > x0):
                p, q = q, p
            curtain(m, p, q, 30, tint=SHADE)
            m.wall(p, q).panel(abs(x1-x0)/2, SKIRT, abs(x1-x0), GLAZED-SKIRT, PANEL, .05)
            m.wall(p, q).panel(abs(x1-x0)/2, CROWN-.2, abs(x1-x0), 3.4, PANEL, .05)
        cap = m.wall(a, b)
        cap.panel(cap.length/2, SKIRT, cap.length, GLAZED-SKIRT, PANEL, .05)
        cap.panel(cap.length/2, CROWN-.2, cap.length, 3.4, PANEL, .05)
        lo, hi = sorted((x0, x1))
        m.quad((lo, -16.9, 58.2), (hi, -16.9, 58.2), (hi, 16.9, 58.2), (lo, 16.9, 58.2), ROOF)
        m.quad((lo, 16.9, SKIRT), (hi, 16.9, SKIRT), (hi, -16.9, SKIRT), (lo, -16.9, SKIRT), SOFFIT)
        # Return of the main block beside the narrower bay.
        for y0, y1 in ((-SIDE, -16.9), (16.9, SIDE)):
            p, q = ((x0, y0), (x0, y1)) if k > 0 else ((x0, y1), (x0, y0))
            m.wall(p, q).panel((y1-y0)/2, SKIRT, y1-y0, TOP-SKIRT, PANEL, 0)
        p, q = ((x0, -17), (x0, 17)) if k > 0 else ((x0, 17), (x0, -17))
        m.wall(p, q).panel(17, 58.1, 34, TOP-58.1, PANEL, 0)


def opening(m):
    """A wide pocket on both faces that narrows to a slot. Deck and dark ceiling."""
    for y0, y1 in ((-SIDE, -15.4), (16.85, SIDE)):
        lo = [(HOLE_W, y0), (HOLE_E, y0), (HOLE_E, y1), (HOLE_W, y1)]
        m.cap(lo, DECK, "b9b6ae")
        m.cap(lo[::-1], CEILING, SOFFIT)
    slot = [(SLOT_W, -15.4), (SLOT_E, -15.4), (SLOT_E+3, 0), (SLOT_E, 16.85), (SLOT_W, 16.85), (SLOT_W-3, 0)]
    m.cap(slot, DECK+.01, "b9b6ae")
    m.cap(slot[::-1], CEILING-.01, SOFFIT)
    # Street walls lean back toward the slot. The park walls run straight.
    walls = [((HOLE_W, -17.7), (SLOT_W, -15.4)), ((SLOT_E, -15.4), (HOLE_E, -17.7)),
             ((SLOT_W, 16.85), (HOLE_W, 16.85)), ((HOLE_E, 16.85), (SLOT_E, 16.85)),
             ((SLOT_W, -15.4), (SLOT_W-3, 0)), ((SLOT_W-3, 0), (SLOT_W, 16.85)),
             ((SLOT_E, 16.85), (SLOT_E+3, 0)), ((SLOT_E+3, 0), (SLOT_E, -15.4))]
    for i, (a, b) in enumerate(walls):
        curtain(m, a, b, 40+i, 1, 9, SHADE, 5.5)
        w = m.wall(a, b)
        w.panel(w.length/2, DECK, w.length, .9, PANEL, .02)
    for x, k in ((HOLE_W, 1), (HOLE_E, -1)):
        for y0, y1 in ((-SIDE, -17.7), (16.85, SIDE)):
            p, q = ((x, y0), (x, y1)) if k > 0 else ((x, y1), (x, y0))
            m.wall(p, q).panel((y1-y0)/2, DECK, y1-y0, CEILING-DECK, PANEL, 0)
    m.light(1, 0, DECK+3, 17, "ffdfb0")


def base(m):
    m.cap([(WEST, SIDE), (EAST, SIDE), (EAST, -SIDE), (WEST, -SIDE)], SKIRT, SOFFIT)
    # Lobby glass well behind the columns.
    lobby = [(-76, -13.5), (84, -13.5), (84, 13.5), (-76, 13.5)]
    m.prism(lobby, 0, SKIRT, SHADE, cap=False)
    for y, k in ((-13.5, 1), (13.5, -1)):
        a, b = ((-30, y), (33, y))[::k]
        hall = m.wall(a, b)
        for i in range(9):
            hall.panel((i+.5)*7, .3, 6.5, 5.6, warm("b7a27c"), .06)
    for x in COLUMNS:
        for y in (-18, 18):
            m.column(x, y, 0, .65, SKIRT, STEEL, 12 if m.detail else 6, cap=False)
    # Street canopy on two rows of posts, with its measured flat top.
    m.box(1.3, -22.2, 6.5, 63, 6.1, .55, PANEL)
    for i in range(5):
        m.column(-29+i*15.1, -24.4, 0, .4, 6.5, STEEL, 10 if m.detail else 5, cap=False)
    m.light(1, -20, 4.5, 16, "ffdca8")
    # Low wings at the southeast end.
    for y0, y1, h in ((-27.1, -SIDE, 9.2), (SIDE, 35.6, 9.4)):
        m.box(61.6, (y0+y1)/2, 0, 37.2, y1-y0, h, PANEL, top=ROOF, bottom=False)
        front = m.wall((43, y0), (80.2, y0)) if y0 < 0 else m.wall((80.2, y1), (43, y1))
        front.panel(18.6, 1, 34, 4.6, SHADE, .05)


# Survey reflectivity separates the paving of the forecourt. All in metres.
DRIVE = [(-40, -31.6), (-31, -31.6), (-21.5, -30.9), (-26, -34.4), (-31, -37.6), (-35, -39.5), (-20.7, -39.5),
         (-18.6, -37), (-12, -33.6), (-3, -31.3), (5, -30.6), (12, -30.9), (22, -32.7), (29, -35.6), (32.9, -39.5),
         (49.4, -39.5), (47.5, -36.5), (41, -30.6), (35, -26.6), (28, -23.8), (20, -22.6), (-12, -22.6),
         (-21, -23.8), (-30, -25.1), (-40, -26.6)]
ISLAND = [(-18.6, -39.3), (-16.2, -37), (-11, -34.8), (-3, -32.8), (5, -32.1), (12, -32.4), (21, -34.1),
          (27, -36.6), (30.5, -39.3)]
BED = [(-9, -39.4), (-4, -36.3), (3.5, -34.7), (12, -34.7), (19.5, -36.2), (25.5, -39.4)]
PLANTER = [(-86.2, -39.2), (-66, -39.2), (-50, -37.4), (-42.3, -33.6), (-42.3, -27.2), (-56, -29), (-83, -31.6)]


def flat(m, ring, z, tint):
    area = sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(ring, ring[1:]+ring[:1]))
    m.cap(ring if area > 0 else ring[::-1], z, tint)


def raised(m, ring, h, tint, side=WALL):
    area = sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(ring, ring[1:]+ring[:1]))
    m.prism(ring if area > 0 else ring[::-1], 0, h, side, cap=tint)


def forecourt(m):
    """The crescent drive under the canopy, its island, planters and terrace."""
    flat(m, [(-87, -39.4), (50.3, -39.4), (56, -37.6), (81.7, -36.7), (83.4, -24), (87.8, -19), (-87, -19)], .03, PAVING)
    flat(m, DRIVE, .07, ASPHALT)
    raised(m, ISLAND, .4, WALK, WALK)
    raised(m, BED, .7, GRASS)
    raised(m, PLANTER, .75, GRASS)
    # A clipped edge along the raised lawn.
    for (x0, y0), (x1, y1) in (((-83, -32.2), (-56, -29.7)), ((-56, -29.7), (-43, -28))):
        w = m.wall((x0, y0), (x1, y1))
        w.box(w.length/2, .75, w.length, .8, .5, HEDGE, -.5)
    # Garage ramp beside the drive, between two parapets.
    flat(m, [(-39.6, -31.2), (-24, -30.6), (-24, -25), (-39.6, -27)], .09, "7b8188")
    for a, b in (((-40, -26.7), (-20, -23.9)), ((-41.4, -33.2), (-21.5, -31))):
        w = m.wall(a, b)
        w.box(w.length/2, 0, w.length, .4, 1.3, WALL)
    m.box(-40.6, -29.9, 0, .5, 6.6, 1.3, WALL, bottom=False)
    m.box(-39.6, -29.2, 0, 1.6, 4.1, 1.05, "3c4046", bottom=False)
    # Shallow terrace steps climb toward the lobby.
    for k in range(11):
        x = -83+3.54*k
        y = -30.8+.093*(x+83)
        m.box(x, (y-19.6)/2, .03, .55, -19.6-y, .45, "a39e94", bottom=False)
    # Planting and low walls at the southeast corner.
    raised(m, [(53, -36.6), (81.6, -36), (81.6, -31.6), (53, -31.6)], .6, GRASS)
    m.box(67.2, -30.9, 0, 28.6, .5, 1.5, WALL, bottom=False)
    m.box(53.2, -30.5, 0, .5, 6, 5.6, PANEL, bottom=False)
    for x, y, h in TREES:
        m.tree(x, y, .4, h, "platanus" if h > 7 else "")
    if m.detail:
        # Bollards along the drop off and small lamps on the island.
        for i in range(14):
            m.column(-26+i*4, -22.1, .05, .13, .95, STEEL, 6)
        for x in (-6, 6, 18):
            m.column(x, -33.6, .1, .07, 3.6, STEEL, 5)
            m.light(x, -33.6, 3.8, 6, "ffdca8", True)


def roof(m):
    m.cap([(WEST, -SIDE), (EAST, -SIDE), (EAST, SIDE), (WEST, SIDE)], 56, ROOF)
    outer = [(WEST, -SIDE), (EAST, -SIDE), (EAST, SIDE), (WEST, SIDE)]
    inner = [(WEST+1, -SIDE+1), (EAST-1, -SIDE+1), (EAST-1, SIDE-1), (WEST+1, SIDE-1)]
    m.sides(outer, TOP, inner, TOP, PANEL)
    m.sides(inner[::-1], 56, inner[::-1], TOP, "a8abae")
    # A thin visor wraps the northwest end and stops over the opening.
    for y in (-19.65, 19.65):
        m.box(-28, y, 58, 122, 1.3, .5, PANEL)
    m.box(-85.1, 0, 58, 7.8, 38, .5, PANEL)
    for x, y, w, d, h, tint in ((-63.2, 0, 25, 31, 6.3, "d2d1cc"), (-39.4, 0, 22.8, 11.2, 6.3, "d2d1cc"),
                                (70, 0, 25, 31, 6.3, "d2d1cc"), (43.8, 0, 27, 11.2, 6.3, "d2d1cc"),
                                (1.2, -4.5, 15.6, 20, 5, "b4b6b6"), (21, -4.2, 7.8, 12.4, 5, "b4b6b6")):
        m.box(x, y, 56, w, d, h, tint, bottom=False)
    if m.detail:
        for x, y, w, d, h in ((47, 13, 6.5, 2.6, 4.4), (-15, 0, 4, 3, 2.4), (-18, 7, 5, 2, 2.4),
                              (33, 10, 2, 8, 2.6), (-30.5, 9, 2.6, 7, 2.6), (27, -13.5, 4, 1.2, 4.6)):
            m.box(x, y, 56, w, d, h, STEEL, bottom=False)


def build(m):
    shell(m)
    ends(m)
    opening(m)
    base(m)
    forecourt(m)
    roof(m)
