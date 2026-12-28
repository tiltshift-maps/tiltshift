"""The Archive, Manhattan. Local metres from the footprint centroid."""
from art import brick, glass, room_window, standing_seam, ashlar

PLACE = dict(name="The Archive", at=[-74.00817218, 40.73226921], angle=0,
             group="building", view=[0, 0, 25, 17.8, 59, -141], detail=110,
             replace=[[0, 0, 4, 4]])

# NYC BUILDING, clockwise from the Barrow / Greenwich bend.
PLAN = [
    (20.94, -41.73), (20.43, -41.83), (20.17, -41.82), (-5.59, -38.56),
    (-35.1, -34.82), (-36.35, -34.67), (-36.81, -34.59), (-37.26, -34.45),
    (-37.68, -34.27), (-38.08, -34.02), (-38.44, -33.74), (-38.77, -33.4),
    (-39.05, -33.03), (-39.12, -32.92), (-39.33, -32.51), (-39.5, -32.08),
    (-39.61, -31.63), (-39.66, -31.17), (-39.65, -30.7), (-39.59, -30.24),
    (-38.33, -21.63), (-37.82, -18.19), (-35.74, -3.99), (-35.58, -2.91),
    (-31.16, 27.26), (-31.07, 27.84), (-30.98, 28.26), (-30.83, 28.68),
    (-30.62, 29.08), (-30.37, 29.45), (-30.07, 29.78), (-29.99, 29.86),
    (-29.65, 30.15), (-29.27, 30.39), (-28.86, 30.58), (-28.44, 30.71),
    (-28.0, 30.8), (-2.12, 35.87), (28.67, 41.91), (30.28, 42.23),
    (36.28, 43.41), (36.34, 43.41), (36.77, 43.42), (37.19, 43.37),
    (37.6, 43.27), (37.99, 43.12), (38.37, 42.92), (38.71, 42.68),
    (39.02, 42.39), (39.28, 42.09), (39.41, 41.9), (39.52, 41.73),
    (39.63, 41.51), (39.71, 41.36), (39.84, 40.96), (39.93, 40.54),
    (39.97, 40.12), (39.95, 39.7), (39.88, 39.28), (32.34, 2.28),
    (27.49, -21.54), (24.03, -38.53), (23.89, -39.04), (23.68, -39.53),
    (23.62, -39.63), (23.42, -39.98), (23.1, -40.4), (22.73, -40.78),
    (22.37, -41.07), (21.93, -41.35), (21.45, -41.57), (21.07, -41.69),
]

RED = brick("a55140")
PIER = brick("b85d46")
STONE = ashlar("e1cbb0")
IRON = "303b40"
COPPER = standing_seam("7da99b")
DECK = "a48e7e"


def facade(m, wall, count, street):
    near = m.detail
    pitch = (wall.length - 1.4) / count
    for bay in range(count):
        s = .7 + (bay + .5) * pitch
        door = (street, bay) in {(1, 6), (2, 0), (3, 0), (0, 4)}
        # Retail arcade and stone springers.
        if near:
            wall.arch(s, 0, pitch-.12, 6.83, STONE, .06, 10)
            wall.arch(s, 0, pitch-.41, 6.64, RED, .11, 10)
            wall.arch(s, 0, 3.94, 5.8, "622f29", .16, 9)
        wall.arch(s, 0, 3.64, 5.51, glass("304751"), .21, 8 if near else 3)
        if near:
            for dx in (-1, 1):
                wall.panel(s+dx*2.19, 0, .72, 3.36, STONE, .23)
                wall.box(s+dx*2.19, 3.36, .89, .38, .24, STONE, .16)
                wall.panel(s+dx*.73, .1, .12, 4.9, IRON, .27)
            wall.panel(s, 3.24, 3.64, .19, IRON, .29)
            if door:
                wall.panel(s, 0, .13, 3.24, IRON, .3)
                wall.panel(s, 0, 3.6, .25, IRON, .33)
            else:
                wall.panel(s, 0, 3.66, 1.39, RED, .31)
                wall.panel(s, 1.39, 3.66, .21, STONE, .32)
            for dx in (-.74, .74):
                wall.panel(s+dx, 7.47, 1.06, 2.85, glass("453738"), .07)
        else:
            wall.panel(s, 7.47, 2.56, 2.85, glass("453738"), .07)

        if near and bay:
            wall.box(s-pitch/2, 11.9, pitch-3.78, .46, 19.2, PIER, .05)
            wall.box(s-pitch/2, 30.84, pitch-3.56, .59, .29, "ce8965", .1)
        elif bay:
            # Keep the face and one shaded return of each projecting pier.
            center = s-pitch/2
            width = pitch-3.78
            wall.panel(center+.16, 11.9, width-.32, 19.2, PIER, .21)
            wall.panel(center-width/2+.16, 11.9, .32, 19.2, "793829", .21)

        # Four stacked pairs below a broad lunette, then two narrow arches.
        for level, z in enumerate((12.32, 16.98, 21.64, 26.3, 36.24, 40.72, 45.98)):
            paint = room_window("53717b", *wall.pt(s, z))
            if level < 5:
                wall.panel(s, z+3.05, 3.63, .49, STONE, .1)
                if near:
                    wall.panel(s, z-.13, 3.63, .15, "c89b7e", .11)
            for dx in (-1, 1):
                x = s + dx*.99
                if level < 5:
                    if near:
                        wall.panel(x, z, 1.66, 3.05, "542f2b", .07)
                    wall.panel(x, z+.08, 1.4, 2.86, paint, .14)
                elif near:
                    h = 3.52 if level == 5 else 3.06
                    wall.arch(x, z, 1.74, h, "682e24", .07, 5)
                    wall.arch(x, z+.08, 1.43, h-.27, paint, .14, 5)
                else:
                    wall.panel(x, z, 1.44, 3.2 if level == 5 else 2.78, paint, .14)
                if near:
                    wall.panel(x, z+1.47, 1.41, .088, IRON, .2)
        if near:
            wall.arch(s, 30.98, 4.12, 2.67, "703426", .07, 9)
            wall.arch(s, 31.02, 3.78, 2.41, PIER, .13, 9)
            for dx in (-.73, .73):
                wall.panel(s+dx, 31.18, .13, 1.72, IRON, .29)
            wall.arch(s-pitch/2, 45.98, 1.27, 3.04, "873b31", .08, 5)
        wall.arch(s, 31.16, 3.41, 2.03, room_window("486672", *wall.pt(s, 31.16)),
                  .22, 8 if near else 3)
        if street == 1 and bay == 6:
            wall.box(s, 3.19, 4.5, 3.25, .69, "245051", 1.62)
            for dx in (-2.08, 2.08):
                wall.box(s+dx, 0, .11, .11, 3.2, IRON, 3.08)


def registered(points):
    return [(x-.15, y+.9) for x, y in points]


def build(m):
    outer = PLAN[::-1]
    court = registered([(-13.7, 7.8), (8.6, 4.5), (5.6, -15.8), (-16.7, -12.5)])
    inner = registered([(-26.5, -19), (-25.7, -21.8), (-24, -24.2), (-21.7, -25.7),
                        (-19.6, -26.2), (8.2, -29.6), (11.1, -28.7), (13.3, -26.8),
                        (15, -24), (23.9, 19.9), (23.5, 22), (22.4, 23.9),
                        (19.6, 26.4), (17.6, 27.2), (15.3, 27.2), (-15, 21),
                        (-19.1, 18.4), (-21.7, 13.7), (-23.5, 2.2), (-16.7, 1.5),
                        (-19, -14.5), (-25.8, -13.8)])
    m.sides(outer, 0, outer, 50.9, RED)
    m.cap(outer, 50.9, DECK, [inner])
    m.sides(court, 7, court, 57.4, brick("b27861"))
    m.cap(court[::-1], 7, "676960")
    for w in m.walls(court):
        for j in range(9):
            z = 9 + j*5.5
            for i in range(6):
                s = w.length*(i+.5)/6
                w.panel(s, z, 2.22, 3.4, room_window("405663", *w.pt(s, z)), .1)

    for i, (a, b, n) in enumerate(((5, 2, 9), (61, 58, 13), (40, 36, 11), (25, 19, 10))):
        facade(m, m.wall(PLAN[a], PLAN[b]), n, i)

    # Continuous stone courses around the radiused corners.
    trim = [PLAN[i] for i in (2, 0, 68, 65, 61, 58, 55, 51, 48, 44, 40, 36,
                              33, 30, 27, 25, 19, 16, 13, 10, 7, 5)]
    for z, h, color, spread in [(10.3, 1.6, STONE, .38), (35.1, .38, "d69976", .28),
                                 (45.1, .35, STONE, .24), (49.86, 1.04, "77372c", .52),
                                 (0, .61, STONE, .22), (7.16, .3, STONE, .2)]:
        if not m.detail and z in (0, 7.16, 35.1):
            continue
        lip = [(x*(1+spread/34), y*(1+spread/36)) for x, y in trim]
        m.sides(lip, z, lip, z+h, color)
        m.sides(lip, z+h, trim, z+h, "c9a38a")
    if m.detail:
        # Recessed blind attic bays wrap the three solid corner drums.
        for i in (6, 11, 16, 41, 46, 51, 62, 67):
            a = (i+4) % len(PLAN)
            w = m.wall(PLAN[a], PLAN[i])
            w.arch(w.length/2, 45.92, 1.45, 3.16, "71332c", .24, 6)
            w.arch(w.length/2, 45.92, 1.25, 2.94, "934432", .29, 6)
        for i in (27, 32):
            w = m.wall(PLAN[i+2], PLAN[i])
            for j in range(7):
                w.panel(.44, 12.6+4.6*j, .61, 1.65, glass("392f2f"), .17)
            w.arch(.44, 46, 1.36, 3, glass("425757"), .24, 6)
        for a, b in ((5, 2), (61, 58), (40, 36), (25, 19)):
            w = m.wall(PLAN[a], PLAN[b])
            for k in range(int(w.length)):
                w.panel(k+.5, 49.48, .4, .6, "793829", .24)
            w.box(w.length/2, 11.68, w.length, .8, .28, "d0af8e", .26)

        # Low parapet with a pale coping, and curb around the court.
        curb = [(x*.991, y*.991) for x, y in trim]
        m.sides(trim, 50.9, trim, 51.54, PIER)
        m.sides(curb[::-1], 50.9, curb[::-1], 51.54, "775142")
        m.sides(trim, 51.54, curb, 51.54, STONE)
        for w in m.walls(court):
            w.box(w.length/2, 57.4, w.length, .34, .57, "846c5c", -.17, top=STONE)
        for z, r, h in [(51, 2.68, .4), (56.61, 2.37, .35), (58.24, 2.28, .16)]:
            m.column(-35.5, -30.4, z, r, h, "bd7858", 14, cap="562e25")
        m.column(-35.5, -30.4, 58.4, 1.79, .07, "392a25", 14)
        for x, y, angle in [(-11, 14, .19), (13, 12, -.14), (13, -13, -.14)]:
            m.box(x, y, 57.4, 2.14, 3.85, .94, "b3a395", angle, top="dfd8cc")
            for offset in (-.88, .88):
                m.column(x, y+offset, 58.34, .68, .16, "6e6c66", 8, cap="4c5050")

    # Penthouse, recessed cooling bank and independent copper-roofed runs.
    m.sides(inner, 50.9, inner, 57.4, "775749")
    m.cap(inner, 57.4, DECK, [court])
    for w in m.walls(inner):
        if w.length > 10:
            w.row(round(w.length/3), 51.36, 4.78, 2.3, glass("40565a"))
    runs = [[(-29.4,-32.7), (12.8,-38), (13.5,-32.5), (-28.7,-27.2)],
            [(16,-30.6), (21.4,-31.7), (32.8,24.4), (27.5,25.5)],
            [(-18.6,22.7), (23,30.9), (22,36.3), (-19.7,28.1)],
            [(-35,-24.3), (-29.9,-25), (-23.7,17.2), (-28.8,18)]]
    for run in runs:
        path = registered(run)
        m.prism(path, 50.9, 54.6, "765547", COPPER)
        for w in m.walls(path):
            if w.length > 10:
                w.row(round(w.length/3), 51.2, 2.94, 2.42, glass("475d5e"))
    m.prism(registered([(5.8,-9.2),(11.9,-10.1),(13,-2.8),(6.9,-1.9)]),
            57.4, 61.1, "745444", "ac9983")
    m.prism(registered([(-25.4,-13.8),(-19,-14.5),(-16.7,1.5),(-23,2.1)]),
            50.9, 52.6, "87776a")
    m.column(-35.5, -30.4, 50.9, 2.53, 6.5, RED, 14, 2.15)
    m.column(-35.5, -30.4, 57.4, 2.47, .84, "a26450", 14, cap="432f2b")
    rim = inner[21:] + inner[:19]
    inset = [(x*.835, y*.857) for x, y in rim]
    for a, b, c, d in zip(rim, rim[1:], inset, inset[1:]):
        m.quad((*a,57.48), (*b,57.48), (*d,57.48), (*c,57.48), COPPER)
        if m.detail:
            w = m.wall(a, b)
            for k in range(round(w.length/7)):
                w.box((k+.5)*w.length/round(w.length/7), 57.48, 1.3, 1.24, .21,
                      "bbbeac", -1.8, top=glass("486361"))
    m.box(5, 13, 57.4, 5.4, 5.8, .36, "e1d0b9", -.14, top=glass("576369"))
    if m.detail:
        w = m.wall((2.33,13.38), (7.67,12.62))
        for k in range(6):
            w.box(k*1.08, 57.76, .09, 5.8, .08, "cfbfab")
            w.box(2.7, 57.76, 5.4, .09, .08, "cfbfab", k*1.16-2.9)
        for k in range(3):
            x, y = -22.3+.51*k, -10.6+3.29*k
            m.box(x, y, 52.6, 3.13, 3.24, 1.64, "c8c4b8", -.15)
            m.column(x, y, 54.24, 1.24, .29, "737574", 10, cap="373e42")
            m.column(x, y, 54.53, .39, .18, "b9bab0", 8)
        for x, y in [(-12,13), (12,16), (2,-21), (9,-20), (15,7)]:
            m.column(x, y, 57.4, .46, 1.23, "b5a99c", 8, cap="564841")
