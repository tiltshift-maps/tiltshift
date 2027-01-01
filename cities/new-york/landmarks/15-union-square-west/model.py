"""15 USW. Local east faces the park, local north faces East 15th."""
from art import clear_glass, glass, metal, room_window

PLACE = dict(name="15 Union Square West", at=[-73.99171381, 40.73589043],
             angle=-29.0065, group="building", view=[2, 0, 27, 18.65, 62, -96],
             detail=75, replace=[[0, 0, 4, 4]])

INK = metal("232934")
EDGE = metal("39424e")
SILL = metal("89989f")
DECK = "aaa69b"
SOUTH = -12.57


def build(m):
    def block(x, y, z, w, d, h, paint):
        m.box(x, y, z, w, d, h, paint, bottom=False)

    # Continuous backing for flush glazing. The low service court reaches
    # behind the loft wing along the south party wall.
    street = [(-25.65, -4), (-4.95, -4), (-4.95, -3), (7.53, -3),
              (7.53, SOUTH), (26.08, SOUTH), (26.08, 12.02),
              (-24.44, 12.02), (-24.44, 10.5), (-25.65, 10.5)]
    court = [(-27.14, SOUTH), (7.53, SOUTH), (7.53, -3),
             (-4.95, -3), (-4.95, -4), (-27.14, -4)]
    m.prism(court, 0, 6.8, "746f68", "716f6b")
    m.prism(street, 0, 29.8, EDGE, DECK)

    def skin(a, b, floors, bays, historic=False, heavy=()):
        wall = m.wall(a, b)
        span = wall.length
        pitch = span / bays
        for k, (lo, hi) in enumerate(zip(floors, floors[1:])):
            band = .62 if hi in heavy else .13
            if lo == 0:
                band = 1.02
            z = lo + (.29 if lo == 0 else .06)
            h = hi - band - z
            if band > .2:
                wall.box(span/2, hi-band, span, .24, band, INK, .09)
                if m.detail:
                    wall.panel(span/2, hi-.09, span, .075, EDGE, .24)
            for i in range(bays):
                s = (i+.5)*pitch
                tone = ("66899b", "7395a8", "638697", "7392a2")[(i*3+k//2)%4]
                if lo >= 29:
                    tone = ("91adbf", "819fb5", "9bb4c5")[(i+k//2)%3]
                if lo == 0:
                    tone = "496777"
                pane = room_window(tone, *wall.pt(s, z))
                if historic and lo and m.detail:
                    # Reflected outer pane over the two iron arch openings.
                    wall.panel(s, z, pitch-.13, h, glass("638396"), .05)
                    for j in (-1, 1):
                        wall.arch(s+j*pitch*.24, z, pitch*.448, h-.18, pane, .10, 6)
                else:
                    wall.panel(s, z, pitch-.14, h, pane, .06)
                if m.detail:
                    # Narrow operable sash and its short upper light.
                    u = s + pitch*(.21 if i%2 else -.21)
                    wall.panel(u, z, .58, h, INK, .15)
                    wall.panel(u, z+.08, .43, h-.16, glass("496373"), .19)
                    for f in (.35, .73):
                        wall.panel(u, z+h*f, .46, .095, INK, .23)
                    wall.panel(s, z, .062, h, EDGE, .14)
                    wall.panel(s, z+.04, pitch-.13, .065, SILL, .16)
        for s in (.18, span-.18):
            wall.box(s, floors[0], .36, .26, floors[-1]-floors[0], INK, .08)
        return wall

    loft = [0, 6.8, 12.65, 18.45, 24.15, 29.8]
    ribs = (12.65, 18.45, 29.8)
    park = skin((26.08, SOUTH), (26.08, 12.02), loft, 5, True, ribs)
    cross = skin((26.08, 12.02), (-24.44, 12.02), loft, 10, True, ribs)
    skin((-25.65, -4), (-4.95, -4), loft[1:], 5, False, ribs)
    skin((-4.95, -3), (7.53, -3), loft[1:], 3)
    skin((7.53, -3), (7.53, SOUTH), loft[1:], 2)

    for wall, s in ((park, 4.7), (park, 14.7), (park, 21.8), (cross, 8), (cross, 37)):
        wall.box(s, 0, 2.75, .35, 4.2, INK, .19)
        for dx in (-.6, .6):
            wall.panel(s+dx, .14, 1.09, 3.73, glass("587383"), .41)
            if m.detail:
                wall.box(s+dx*.35, .95, .065, .09, 1.35, SILL, .49)
        wall.box(s, 4.16, 3.25, .91, .19, EDGE, .46)

    # A continuous two-storey ribbon turns three corners, then breaks
    # forward again above the recessed north loggia.
    lower = [(-25.65, .26), (-4.95, .26), (-4.95, -3), (7.53, -3),
             (7.53, SOUTH), (23.54, SOUTH), (23.54, -2.08), (26.08, -2.08),
             (26.08, 8.35), (5.57, 8.35), (5.57, 12.02), (-4.95, 12.02),
             (-4.95, 6.36), (-20.44, 6.36), (-20.44, 12.02),
             (-24.44, 12.02), (-24.44, 10.5), (-25.65, 10.5)]
    middle = [(-4.95, -3), (7.53, -3), (7.53, SOUTH), (19.79, SOUTH),
              (19.79, -2.08), (23.54, -2.08), (23.54, 8.35), (-4.95, 8.35)]
    upper = [(-4.95, -3), (7.53, -3), (7.53, SOUTH), (19.79, SOUTH),
             (19.79, 5.08), (3.98, 5.08), (3.98, 3.84), (-4.95, 3.84)]
    crown = [(-4.95, -3), (11.18, -3), (11.18, -5.12), (14.2, -5.12),
             (14.2, 3.84), (-4.95, 3.84)]

    def tier(ring, floors, counts):
        m.prism(ring, floors[0], floors[-1], EDGE, DECK)
        for a, b, count in zip(ring, ring[1:]+ring[:1], counts):
            if count:
                skin(a, b, floors, count, heavy=[floors[-1]])

    tier(lower, [29.8, 33.54, 37.25], [5,1,3,2,0,2,1,2,5,1,2,1,4,1,1])
    recess = middle[:6] + [(23.54, 6.45), (11.36, 6.45),
                            (11.36, 8.35), (-4.95, 8.35)]
    m.prism(recess, 37.25, 41.3, EDGE, cap=False)
    m.prism(middle, 41.3, 45.4, EDGE, DECK)
    for a, b, count in zip(middle, middle[1:]+middle[:1], [3,2,0,2,1,0,0,3]):
        if count:
            skin(a, b, [37.25, 41.3, 45.4], count, heavy=[45.4])
    skin((23.54,-2.08), (23.54,6.45), [37.25,41.3,45.4], 2, heavy=[45.4])
    skin((23.54,6.45), (23.54,8.35), [41.3,45.4], 1, heavy=[45.4])
    skin((23.54,6.45), (11.36,6.45), [37.25,41.3], 3)
    skin((11.36,6.45), (11.36,8.35), [37.25,41.3], 1)
    skin((11.36,8.35), (-4.95,8.35), [37.25,41.3,45.4], 4, heavy=[45.4])
    skin((23.54,8.35), (11.36,8.35), [41.3,45.4], 3, heavy=[45.4])
    block(17.45,7.4,41.03,12.18,1.9,.27,INK)
    m.quad((11.36,6.45,41.03), (11.36,8.35,41.03),
           (23.54,8.35,41.03), (23.54,6.45,41.03), INK)
    tier(upper, [45.4, 49], [3,2,0,4,4,0,2,2])
    high = [(14.2, SOUTH), (19.79, SOUTH), (19.79, 5.08), (3.98, 5.08),
            (3.98, 3.84), (14.2, 3.84)]
    tier(high, [49, 52.9], [0,4,4,0,0,0])
    skin((14.2,-5.12), (14.2,SOUTH), [49,52.9], 2, heavy=[52.9])
    m.prism(crown, 49, 57.3, metal("68727d"), "b9b9b1")
    for a, b in zip(crown, crown[1:]+crown[:1]):
        w = m.wall(a, b)
        w.box(w.length/2, 57.3, w.length, .31, 3, EDGE, -.155)
        if m.detail and w.length > 4:
            for j in range(round(w.length/1.3)):
                w.panel((j+.5)*1.3, 52.95, .065, 4.31, EDGE, .06)
            for j in range(6):
                w.panel(w.length/2, 57.6+j*.41, w.length-.5, .13, SILL, .05)
    m.prism([(-4.64,-2.69),(1.53,-2.69),(1.53,-.67),(-2.14,-.67),
             (-2.14,1.1),(-4.64,1.1)], 57.3, 60.3, EDGE, "91979a")

    def rail(z, *points):
        for a, b in zip(points, points[1:]):
            w = m.wall(a, b)
            w.panel(w.length/2, z, w.length, 1.02, clear_glass("a4c3cf"), -.15)
            w.box(w.length/2, z+1, w.length, .085, .075, SILL, -.15)

    rail(29.8, (26.08,SOUTH), (26.08,-2.08))
    rail(29.8, (26.08,8.35), (26.08,12.02), (5.57,12.02))
    rail(29.8, (-4.95,12.02), (-20.44,12.02))
    rail(37.25, (23.54,SOUTH), (23.54,-2.08))
    rail(37.25, (26.08,-2.08), (26.08,8.35), (23.54,8.35))
    rail(37.25, (5.57,8.35), (5.57,12.02), (-4.95,12.02))
    rail(37.25, (23.54,8.35), (11.36,8.35))
    rail(45.4, (23.54,-2.08), (23.54,8.35), (-4.95,8.35))
    rail(52.9, (19.79,SOUTH), (19.79,5.08), (3.98,5.08))

    for x, y, z in ((-13,10,29.8), (10,10.2,29.8), (21.8,-7,37.25),
                    (8,6.9,45.4), (24.7,2,37.25)):
        block(x,y,z,1.25,2.7,.49,"555255")
        block(x,y,z+.49,1,2.5,.69,"526a4c")
    for x, y, z in ((5,0,57.3),(10,0,57.3),(16.9,-8,52.9),(-22,3,37.25)):
        block(x,y,z,3.25,2.4,1.21,metal("959ea0"))
        if m.detail:
            for dx in (-.78,.78):
                m.column(x+dx,y,z+1.21,.61,.12,INK,10)
                m.column(x+dx,y,z+1.33,.23,.08,SILL,8)
