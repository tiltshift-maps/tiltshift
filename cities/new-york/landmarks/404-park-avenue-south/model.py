"""Huys at East 28th. Local X runs down the cross street toward Park."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="Huys, 404 Park Avenue South", at=[-73.98421612, 40.74362749],
             angle=-28.92, group="building", view=[3, -3, 32, 18.53, 33, -9],
             detail=72, replace=[[0, 0, 4, 4]])

body = brick("c4a88e")
stone = ashlar("d9c6b0")
edge = "eadac4"
iron = metal("394043")
shadow = "544f4c"
roof = "898582"
west, east, south, north = -12.624, 10.667, -13.456, 14.605
outline = [(west, south), (east, south), (east, north), (-9.03, north),
           (-9.03, -1.821), (west, -1.821)]


def build(m):
    m.prism(outline, 0, 12.15, stone, cap=False)
    m.prism(outline, 12.15, 49.5, body, cap=False)
    # Three high loggia tiers. Leave a real recess behind the rails.
    upper = [(west, south)]
    for x in (-4.3, 2.34):
        upper.extend([(x-2.66, south), (x-2.66, south+1.48),
                      (x+2.66, south+1.48), (x+2.66, south)])
    upper.extend([(east, south), (east, -1.86), (east-1.48, -1.86),
                  (east-1.48, 3.02), (east, 3.02)] + outline[2:])
    m.prism(upper, 49.5, 61.12, body, cap=False)
    m.prism(outline, 61.12, 62.8, stone, cap=roof, bottom=True)

    def casement(w, s, z, width, h, pop=False, inset=0, storefront=False):
        assert min(width, h) > .42
        tint = room_window("527079" if pop else "435b65", *w.pt(s, z))
        d = .39 if pop else .06
        if pop:
            w.box(s, z-.08, width+.16, d+.02, h+.16, iron, d/2-.01)
        elif m.detail:
            w.panel(s, z-.08, width+.16, h+.16, iron, d-inset-.04)
        w.panel(s, z, width, h, tint, d-inset+.02)
        if m.detail:
            count = 6 if width > 4 else 4
            if storefront:
                count = 3
            for j in range(1, count):
                w.panel(s+width*(j/count-.5), z, .073, h, iron, d-inset+.06)
            for ratio in ((.74,) if storefront else (.23, .50, .77)):
                w.panel(s, z+h*ratio, width, .061, iron, d-inset+.092)
            if pop:
                w.box(s, z-.15, width+.24, .49, .12, shadow, .21)
        elif width > 3:
            w.panel(s, z, .1, h, iron, d-inset+.06)

    def loggia(w, s, z, width):
        casement(w, s, z+.23, width-.28, 3.15, inset=1.48)
        w.box(s, z, width, 1.54, .21, shadow, -.73)
        w.box(s, z+.21, width, .12, .86, iron, -.06)
        w.box(s, z+1.07, width, .15, .085, "958e83", -.06)
        if m.detail:
            for j in range(14):
                w.panel(s+width*(j-6.5)/14, z+.24, .065, .8, "867e70", .025)

    for avenue in (True, False):
        w = m.wall(outline[1], outline[2]) if avenue else m.wall(*outline[:2])
        mid = w.length/2
        bays = [3, 8.28, 14.036, 19.79, 25.06] if avenue else [3.03, 8.324, 14.964, 20.26]
        for z, h, depth, paint in [(12, .37, .38, stone), (12.37, .12, .52, edge),
                                    (16, .22, .27, stone), (49.32, .24, .29, stone),
                                    (61.04, .24, .36, edge), (62.56, .24, .48, edge)]:
            w.box(mid, z, w.length, depth, h, paint)
        for i, s in enumerate(bays):
            end = i in (0, len(bays)-1)
            width = 3.46 if end else (4.55 if avenue else 5.31)
            lobby = avenue and i == 4
            casement(w, s, .13, width, 3.81 if lobby else 4.34, storefront=True)
            if lobby:
                w.box(s, 4.06, 4.72, 2.38, .19, iron, 1.11)
                w.box(s, 4.25, 4.64, 2.32, .1, edge, 1.11)
                for side in (-1, 1):
                    w.box(s+side*1.8, .02, .24, .46, 4.04, shadow, .13)
                    m.wire(w.pt(s+side*2, 4.34, 2.2), w.pt(s+side*2, 6.1), .035, iron)
            if not end:
                w.panel(s, 4.56, width+.17, 7.23, iron, .018)
            for z, h in ((5.22, 3.02), (8.98, 2.79), (12.93, 2.74)):
                casement(w, s, z, width, h)
            for k in range(9):
                casement(w, s, 16.61+k*3.69, width, 2.88, k % 2 == 0)
            for k in range(3):
                z = 49.5+3.84*k
                if (avenue and i == 2) or (not avenue and not end):
                    loggia(w, s, z, 4.88 if avenue else 5.32)
                else:
                    casement(w, s, z+.38, width, 2.68)
                    if k < 2:
                        w.panel(s, z+3.21, width, 1.08, stone if end else iron, .05)
                        if m.detail:
                            for j in range(5):
                                w.panel(s+(j-2)*width/5, z+3.4, .38, .64,
                                        "b09880" if end else shadow, .09)
            if end:
                # Projecting oval bosses abstract the corner cartouches.
                m.ellipsoid(*w.pt(s, 61.97, .15), .32 if avenue else .84,
                            .84 if avenue else .32, 1.03, stone, 12 if m.detail else 7, 6 if m.detail else 3)
                if m.detail:
                    m.ellipsoid(*w.pt(s, 61.97, .39), .16 if avenue else .53,
                                .53 if avenue else .16, .68, "ae9882", 10, 5)
        for a, b in zip(bays, bays[1:]):
            x = (a+b)/2
            w.box(x, 12.75, .4, .23, 3, edge)
            if m.detail:
                w.box(x, 11.45, .83, .46, .52, edge)
                for j in range(3):
                    w.panel(x+(j-1)*.16, .2, .07, 11.15, "b69f88", .045)
        if m.detail:
            for j in range(int(w.length/.4)):
                x = .22+j*.4
                w.box(x, 61.45, .15, .19, .87, edge)
                w.box(x, 11.85, .21, .32, .15, stone)

    # Light court beyond the low western party wall.
    for a, b, n, start in [(outline[3], outline[4], 6, 2),
                            (outline[5], outline[0], 3, 5), (outline[4], outline[5], 1, 5)]:
        w = m.wall(a, b)
        for k in range(start, 16):
            for j in range(n):
                s = (j+.5)*w.length/n
                z = 2.18+3.69*k
                w.panel(s, z, 1.45, 2.22, room_window("51636a", *w.pt(s, z)), .06)
                if m.detail:
                    w.panel(s, z, .075, 2.22, iron, .1)
                    w.panel(s, z-.12, 1.65, .12, stone, .08)

    # Registered survey planes with the western dogleg and paired north cores.
    wing = [(west, south), (-8.25, south), (-8.25, -11.55), (-2.56, -11.55),
            (-2.56, -.31), (-.97, -.31), (-.97, 5.53), (-9.03, 5.53),
            (-9.03, -1.821), (west, -1.821)]
    m.prism(wing, 62.8, 66.6, "9b9184", cap="686768")
    m.box(-1.85, 12.445, 62.8, 5.7, 4.32, 8.3, "99938b", top="d6d1c6", bottom=False)
    m.box(2.575, 12.445, 62.8, 3.15, 4.32, 3.8, "aba39b", bottom=False)
    m.box(4.6, 5.35, 62.8, 9.1, 8.4, .13, "ded1bb", bottom=False)
    for w in m.walls(outline)[:2]:
        w.box(w.length/2, 62.8, w.length, .25, .52, stone, -.14)
    for x, y, z, count in [(-6.2, 1.7, 66.6, 3), (-5.35, -7, 66.6, 2),
                           (4.3, -6.4, 62.8, 4), (-6.7, 9, 62.8, 2)]:
        for i in range(count):
            cy = y+(i-(count-1)/2)*1.97
            m.box(x, cy, z, 3.45, 1.88, 1.15, "a7a7a1", bottom=False)
            if m.detail:
                for dx in (-.8, .8):
                    m.column(x+dx, cy, z+1.15, .65, .13, iron, 10)
                    m.column(x+dx, cy, z+1.28, .22, .07, "c3c0b5", 8)
        for side in (-1, 1):
            m.box(x+side*1.94, y, z, .23, count*1.97, 1.55, "676663", bottom=False)
    if m.detail:
        for i in range(7):
            m.box(-1.85, 10.25, 67+i*.39, 4.5, .15, .19, iron)
