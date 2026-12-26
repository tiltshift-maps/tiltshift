"""Century Park, the lawn and grove between 2000 Avenue of the Stars and the towers.

Shares the axes of 2000 Avenue of the Stars: +X runs southeast along its back
wall and +Y points at the towers. Zero is the promenade behind the building.
"""
from art import glass, metal, warm

LOT = [(-83.6, 20.7), (41.5, 20.7), (41.5, 37), (86.6, 37), (86.6, 92), (80.5, 95.6), (26, 130),
       (17, 133.5), (-16, 133.5), (-25, 130.4), (-79, 96), (-83.6, 94)]

NORTH = [(-82, 42.3), (-64, 42.3), (-57.5, 50), (-54, 60), (-54.6, 70), (-57, 83.2), (-59.6, 83.2), (-59.6, 92), (-77.6, 92),
         (-77.6, 80.8), (-82, 80.8)]
TERRACE = [(12.6, 30), (23.2, 30), (23.2, 37), (86, 37), (86, 51.6), (82.6, 51.6), (82.6, 60), (85.9, 60), (85.9, 90.2), (52.6, 90.2)]

PLACE = dict(name="Century Park", at=[-118.414658534, 34.058264195], angle=-50.45, group="park",
             view=[0, 74, 4, 17.9, 52, 150], detail=60, frame=420, anchor=[2, 88, 5], replace=[NORTH, TERRACE],
             lot=dict(ground=LOT, surface="plaza"))

# Tree tops found in the survey: x, y, height.
TREES = [
    (-32.6, 35.4, 6.1), (-45.0, 35.8, 6.2), (-9.0, 35.8, 5.4), (-52.6, 36.2, 6.4), (-49.4, 36.2, 6.9),
    (-41.4, 36.2, 6.5), (-37.4, 36.2, 6.4), (-25.4, 36.2, 7.3), (-21.4, 36.2, 6.0), (-16.6, 36.2, 6.3),
    (-13.4, 36.2, 6.5), (11.0, 43.4, 12.2), (-41.4, 44.2, 7.0), (-45.8, 44.6, 5.8), (-48.2, 45.0, 5.7),
    (-29.4, 45.0, 7.0), (-25.8, 45.0, 6.5), (-37.4, 45.4, 6.4), (-21.8, 45.4, 6.7), (-15.4, 45.4, 7.2),
    (-5.4, 45.4, 14.6), (-9.8, 52.6, 13.7), (15.0, 52.6, 12.5), (-33.8, 53.4, 7.2), (-27.0, 53.4, 8.4),
    (-38.6, 53.8, 7.0), (-19.8, 53.8, 6.4), (-43.8, 54.2, 6.2), (-7.4, 58.6, 18.1), (-13.8, 61.0, 12.6),
    (-39.0, 61.4, 7.0), (12.2, 61.4, 4.9), (-41.8, 61.8, 6.6), (-32.2, 61.8, 6.6), (-27.4, 61.8, 7.0),
    (-35.4, 62.2, 6.4), (-24.2, 62.2, 6.5), (-9.4, 67.0, 9.4), (12.6, 67.8, 8.4), (24.2, 68.6, 9.3),
    (-33.4, 69.4, 6.3), (-43.4, 70.2, 6.6), (-29.8, 70.2, 6.4), (-19.0, 70.2, 10.3), (-39.8, 71.0, 6.0),
    (15.0, 76.2, 14.6), (-44.6, 79.4, 6.4), (-41.0, 79.8, 6.7), (-34.6, 80.2, 6.9), (29.4, 83.8, 13.2),
    (-22.6, 84.6, 20.7), (44.2, 87.4, 9.9), (-43.4, 88.2, 6.1), (-39.0, 88.6, 5.8), (-30.2, 88.6, 9.5),
    (46.2, 92.2, 10.5), (77.4, 92.6, 5.7), (32.6, 94.2, 9.9), (-35.8, 96.6, 7.4), (26.2, 96.6, 5.8),
    (37.8, 97.0, 10.2), (42.6, 100.6, 12.4), (-32.2, 103.4, 6.0), (35.8, 104.6, 14.6), (-23.8, 105.4, 13.3),
    (-38.2, 105.8, 10.7), (-32.6, 109.8, 5.7), (20.6, 109.8, 11.6), (-20.6, 112.2, 5.7), (-12.6, 112.6, 13.7),
    (16.6, 113.8, 6.1), (0.6, 116.6, 11.8), (5.8, 116.6, 14.3), (-6.2, 118.6, 10.3), (-0.2, 121.0, 14.6),
    (71.0, 41.8, 3.0), (67.0, 45.4, 3.2), (72.2, 46.6, 2.9), (33.8, 50.6, 3.6),
]

PAVING = "dcd7cc"
WALK = "cfcabf"
GRAVEL = "a79c8c"
GRASS = "a9cd86"
LAWN = "b3d68e"
STONE = "8d8a83"
WALL = "d5d0c6"
WHITE = "e4e2db"
ROOF = "cbc8c0"
PANE = glass("4c5f69")
FRAME = metal("8f959a")

# Outlines read from the survey's ground reflectivity.
GROVE = [(-59.5, 33.6), (-4.6, 33.6), (-34, 85.5), (-41.8, 94), (-47.6, 94), (-46.9, 75), (-46.2, 55.5), (-50, 48.5)]
FRONT = [(-77, 27.2), (-62.4, 27.2), (-61, 31.4), (-77, 31.4)]
STRIP = [(-59.6, 27.2), (-2.2, 27.2), (-3.6, 30.4), (-58.4, 30.4)]
MAIN = [(3, 31), (8.8, 40.5), (18.5, 60.5), (31.5, 83), (43.6, 103.4), (38, 111.2), (28, 120.4), (17, 127.4), (10, 131),
        (0, 132.3), (-10, 131), (-19, 126.4), (-30, 116.8), (-41.2, 106.6), (-37, 99), (-20, 69.6), (-1, 36.5)]
DIAGONAL = [(-1.2, 27.2), (1.4, 28.4), (-40.6, 104), (-44, 102.4)]
SQUARE = [(-49, 94.4), (-41.4, 94.4), (-38.2, 99.4), (-43.6, 105), (-49, 101)]


def flat(m, ring, z, tint):
    area = sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(ring, ring[1:]+ring[:1]))
    m.cap(ring if area > 0 else ring[::-1], z, tint)


def ground(m):
    flat(m, LOT, .03, PAVING)
    flat(m, GROVE, .1, GRASS)
    flat(m, FRONT, .1, GRASS)
    flat(m, STRIP, .1, GRASS)
    flat(m, MAIN, .1, LAWN)
    flat(m, DIAGONAL, .1, GRAVEL)
    flat(m, SQUARE, .1, GRAVEL)
    # Gravel terrace in the lawn. Its sculpture is left out.
    lens = [(-7.6, 66), (-4.5, 70), (1.5, 71.8), (7, 70.2), (10.8, 65.4), (6, 62.6), (0, 61.6), (-5, 62.8)]
    m.prism(lens[::-1], 0, .5, WALL, cap=GRAVEL)
    flat(m, [(-19.6, 70.6), (-18.6, 72), (-6.4, 67.4), (-7.4, 65.6)], .1, GRAVEL)
    # Walk beside the grove, and the long one past the cafes.
    flat(m, [(-62.2, 26.6), (-59.8, 26.6), (-46.6, 54.4), (-47.2, 75), (-48, 94), (-50.6, 94), (-49.7, 75), (-49.2, 55)], .09, WALK)
    # Low dark stone benches cross the promenade in line with the columns.
    for x in (-70.3, -51.1, -31.9, -14, 16.2):
        m.box(x, 25, 0, 1.7, 8.4, .5, STONE, bottom=False)
    for x in (-60.7, -41.5, -23, 1):
        m.light(x, 24, 3.2, 7, "ffdca8")
    for x, y in ((-25, 74.5), (-10, 48), (-38, 96), (14, 55), (27, 78), (38, 97)):
        m.column(x, y, .1, .07, 3.8, FRAME, 5)
        m.light(x, y, 4, 7, "ffdca8", True)


def glazed(m, a, b, z, h, key, bays):
    """A shopfront wall with a few warm bays."""
    w = m.wall(a, b)
    n = w.length
    w.panel(n/2, z, n-.6, h, PANE, .04)
    for i in range(bays):
        if (i*7+key) % 5 < 2:
            w.panel((i+.5)*n/bays, z+.1, n/bays-.4, h-.3, warm("b7a27c"), .07)
    if m.detail:
        for i in range(bays+1):
            w.panel(.3+(n-.6)*i/bays, z, .16, h, FRAME, .1)


def north(m):
    """Low restaurant building with a taller hall over its northeast half."""
    low, high = 5.2, 8.9
    m.prism(NORTH, 0, low, WHITE, cap=ROOF)
    hall = [(-77.4, 60.2), (-59.8, 60.2), (-59.8, 91.8), (-77.4, 91.8)]
    m.prism(hall, low-.1, high, WHITE, cap=ROOF)
    for i, (a, b) in enumerate(zip(NORTH, NORTH[1:]+NORTH[:1])):
        w = m.wall(a, b)
        if w.length > 5:
            glazed(m, a, b, .3, 3.6, i, max(2, round(w.length/3)))
        w.panel(w.length/2, low-.9, w.length, .9, ROOF, .08)
    for a, b in zip(hall, hall[1:]+hall[:1]):
        w = m.wall(a, b)
        w.panel(w.length/2, low+.7, w.length-1.2, 1.9, PANE, .05)
    m.box(-68.6, 78.5, high-3, 17.8, 3, .1, STONE, bottom=False)
    # Terrace awning that follows the curved front.
    inner = [(-64, 42.3), (-57.5, 50), (-54, 60), (-54.6, 70), (-57, 83.2)]
    outer = [(-60.6, 38.6), (-52.6, 48), (-48.9, 58), (-49.6, 70), (-51.4, 90)]
    for a, b, c, d in zip(inner, inner[1:], outer, outer[1:]):
        m.quad((*a, 3.5), (*c, 3.2), (*d, 3.2), (*b, 3.5), "c3b8a4")
        m.quad((*b, 3.4), (*d, 3.1), (*c, 3.1), (*a, 3.4), "c3b8a4")
        if m.detail:
            m.column(*c, 0, .1, 3.1, FRAME, 6, cap=False)
    # Glazed entrance porch facing the promenade.
    m.box(-69.5, 38, 0, 14, 7.6, 3.2, WALL, top=PANE, bottom=False)
    glazed(m, (-76.5, 34.2), (-62.5, 34.2), .2, 2.7, 1, 5)
    m.box(-80, 37, 0, 4, 10.6, 5.2, WHITE, top=ROOF, bottom=False)


def south(m):
    """Cafes under a raised terrace, with the cultural pavilion on top."""
    deck = 3.9
    m.prism(TERRACE, 0, deck, WALL, cap=PAVING)
    a, b = (52.6, 90.2), (12.6, 30)
    glazed(m, a, b, .2, 3, 2, 20)
    w = m.wall(a, b)
    w.panel(w.length/2, deck-.5, w.length, .5, WHITE, .12)
    w.box(w.length/2, 3.1, w.length-2, 1.8, .16, FRAME, .95)
    w.box(w.length/2, deck, w.length, .15, 1, WALL, -.2)
    # Pavilion with a deep rim, and a lower wing on its southwest side.
    m.box(69.6, 75, deck, 32.4, 31.6, 6.5, WHITE, top=ROOF, bottom=False)
    for p, q in (((85.8, 59.2), (85.8, 90.8)), ((53.4, 90.8), (53.4, 59.2)), ((85.8, 90.8), (53.4, 90.8)), ((53.4, 59.2), (85.8, 59.2))):
        w = m.wall(p, q)
        w.box(w.length/2, deck+6.4, w.length, .6, 1.1, WHITE, -.2)
    glazed(m, (53.4, 88), (53.4, 62), deck+.4, 4.6, 0, 8)
    glazed(m, (83, 90.8), (56, 90.8), deck+.4, 4.6, 3, 8)
    m.box(62, 57.6, deck, 38, 3.4, 4.2, WHITE, top=ROOF, bottom=False)
    glazed(m, (43.6, 55.9), (80.4, 55.9), deck+.3, 3.2, 1, 12)
    # Terrace planting: a round bed, a lawn and a slatted sitting area.
    ring = [(69.4, 38.6), (74, 41), (75.2, 45.6), (72.6, 50), (67.6, 50.6), (64, 47), (64.4, 41.6)]
    m.cap([(60.4, 37.3), (80, 37.3), (80, 44.4), (60.4, 44.4)], deck+.06, GRASS)
    m.prism(ring, deck, deck+.5, WALL, cap=GRASS)
    m.cap([(42, 37.3), (59.6, 37.3), (59.6, 44.8), (42, 44.8)], deck+.05, STONE)
    if m.detail:
        for i in range(7):
            m.box(44+i*1.3, 41, deck+.05, .5, 6.6, .4, "b59d7c", bottom=False)
    m.box(81.2, 38.5, deck, .8, 13, 1.2, STONE, bottom=False)


def build(m):
    ground(m)
    north(m)
    south(m)
    for x, y, h in TREES:
        deck = 4.3 if 60 < x < 76 and 40 < y < 48 or x == 33.8 else .1
        m.tree(x, y, deck, h, "platanus" if h > 9 else "maple" if x < -9 else "")
