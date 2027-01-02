"""Brown Building. Local X runs along Washington Place toward Greene."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="Brown Building", group="building", at=[-73.99536379, 40.73008409],
             angle=-32.76, replace=[[0, 0, 4, 4]], view=[2, -9, 18, 19.30, 51, -36],
             frame=394)

# Waverly (command 12) is taller than both roofs. Round its southern
# face toward Brown on the 5 mm mesh grid, preserving both exposed returns.
# Keep PLAN corner indices stable for the street and court windows.
SHARED = [(9.675, 15.585), (7.995, 15.545), (1.665, 15.560),
          (-.640, 15.560), (-.645, 16.28)]
PLAN = [(-15.55, -15.03), (15.52, -15.03), (15.52, 16.28), (-1.23, 16.28),
        (-1.23, 14.47), (-6.85, 14.47), (-6.85, 13.18), (-14.76, 13.18),
        (-14.76, 8.19), (-17.11, 8.19), (-17.10, -1.41), (-16.45, -1.41),
        (-16.45, -12.91), (-15.55, -12.91)]
LAB = [(-16.45, -12.16), (-11.88, -12.16), (-11.88, -8.96), (-9.86, -8.96),
       (-9.86, -12.16), (12, -12.16), (12, 13.33), (13.69, 13.33),
       (13.69, 15.585), *SHARED, (-1.23, 16.28), (-1.23, 11.59), (-10, 11.59),
       (-10, 7.18), (-1.23, 7.18), (-1.23, 2.15), (-17.10, 2.15),
       (-17.10, -1.41), (-16.45, -1.41)]

STONE = "e5d1ad"
LIGHT = "f4e3c6"
SHADE = "b49776"
IRON = metal("393a3b")
ZINC = metal("a5abad")
PLANT = metal("71797b")


def course(m, z, h, depth, tint):
    # Wrap the arris with one continuous folded profile.
    r, f = 15.52 + depth, -15.03 - depth
    m.prism([(-15.55, f), (r, f), (r, 16.28), (15.40, 16.28),
             (15.40, -14.91), (-15.55, -14.91)], z, z+h, tint, bottom=True)


def base(m, wall, greene):
    edges = [0.6, 7.7, 11.65, 15.65, 19.65, 23.6, 30.71] if greene else [
        .6, 8.05, 15.53, 23.02, 30.47]
    wall.panel(wall.length/2, 0, wall.length, 9.16, STONE)
    wall.panel(wall.length/2, .03, wall.length, 1.08, "645956", .065)
    for i, x in enumerate(edges):
        end = i in (0, len(edges)-1)
        width = 1.17 if end else 1.02
        wall.box(x, .02, width, .30, 8.47, LIGHT if end or not greene else SHADE, .04)
        wall.box(x, 8.49, width+.02, .46, .55, STONE, .09)
        if m.detail:
            for z in (.12, 1.35, 2.65, 4.95, 6.62, 8.18):
                wall.panel(x, z, width, .29, "82756a", .23)
            wall.box(x, 8.85, width+.025, .54, .18, LIGHT, .12)
        if i == 0:
            continue
        mid = (edges[i-1]+x)/2
        span = x-edges[i-1]-1.15
        door = i == (6 if greene else 1)
        wall.panel(mid, .1 if door else 1.14, span, 4.45 if door else 2.62, IRON, .095)
        if door:
            wall.box(mid, 4.33, span+.26, .85, .29, SHADE, .24)
            wall.box(mid, 4.62, span+.42, 1, .19, LIGHT, .28)
            for side in (-1, 1):
                wall.panel(mid+side*.59, .24, 1.04, 2.62, glass("52616a"), .14)
                wall.box(mid+side*1.27, 0, .19, .49, 4.33, IRON, .14)
                wall.panel(mid+side*2.13, 1, 1.27, 1.86, glass("495257"), .14)
                if m.detail:
                    wall.box(mid+side*(span/2-.26), 3.72, .34, .64, .61, STONE, .21)
                    wall.panel(mid+side*.16, .98, .07, .61, LIGHT, .18)
            wall.panel(mid, 3.02, span-.9, .82, glass("283842"), .16)
        elif m.detail:
            for k in range(6):
                wall.panel(mid, 1.32+.39*k, span, .065, "535054", .135)
            for side in (-1, 1):
                wall.panel(mid+side*span*.19, 1.14, .09, 2.62, "232934", .17)
        n = 3 if span > 5 else 1
        wall.panel(mid, 5.29, span, 3.57, IRON, .085)
        for j in range(n):
            s = mid+span*((j+.5)/n-.5)
            if not greene and i == 2:
                if m.detail:
                    for k in range(13):
                        wall.panel(s, 5.45+k*.26, span/n-.16, .08, PLANT, .13)
            else:
                wall.panel(s, 5.43, span/n-.19, 3.26,
                           room_window("526575", *wall.pt(s, 5.43)), .13)


def arcade(m, wall, x, w, pane):
    wall.arch(x, 39.16, w+.38, 2.97, LIGHT, .08, 8 if m.detail else 4)
    wall.arch(x, 39.16, w, 2.78, pane, .13, 8 if m.detail else 4)
    if m.detail:
        wall.panel(x, 40.64, w, .11, IRON, .18)
        wall.box(x, 41.83, .32, .41, .46, STONE, .15)
        r = w/2+.035
        for j in range(8):
            def arc(k):
                return wall.pt(x+r*cos(k*pi/8), 41.94-w/2+r*sin(k*pi/8), .17)
            m.wire(arc(j), arc(j+1), .055, SHADE)


def street(m, wall, greene):
    base(m, wall, greene)
    bays = ([1.57, 3.87, 6.17, 9.68, 13.68, 17.63, 21.63, 25.14, 27.44, 29.74]
            if greene else [1.55, 3.84, 6.13, 9.32, 12.28, 14.29,
                            16.78, 18.79, 21.75, 24.94, 27.23, 29.52])
    for i, x in enumerate(bays):
        outer = i < 3 or i >= len(bays)-3
        width = 1.54 if outer else 1.77
        for floor in range(7):
            z = 10.07+floor*4.04
            pane = room_window("465966", *wall.pt(x, z))
            vent = not greene and (i, floor) in ((1, 0), (2, 0), (2, 2), (3, 2), (3, 6))
            wall.panel(x, z, width, 2.99, IRON, .06)
            if not vent:
                wall.panel(x, z+.15, width-.22, 2.69, pane, .105)
            if m.detail:
                if vent:
                    for k in range(11):
                        wall.panel(x, z+.2+k*.25, width-.16, .075, PLANT, .11)
                else:
                    wall.panel(x, z+1.57, width-.18, .10, IRON, .15)
                wall.box(x, z-.13, width+.19, .31, .13, LIGHT, .06)
                if floor and (outer or floor in (3, 5)):
                    wall.panel(x, z-.88, width+.1, .55, SHADE, .055)
                    wall.panel(x, z-.79, width-.07, .37, STONE, .09)
                if not greene and i in (4, 6):
                    wall.box(x+1.005, z, .17, .34, 2.99, IRON, .07)
                    wall.box(x+1.005, z+2.71, .31, .39, .28, SHADE, .1)
        arcade(m, wall, x, width, room_window("465966", *wall.pt(x, 39.16)))
        if m.detail and outer:
            for side in (-1, 1):
                for k in range(6):
                    wall.panel(x+side*.934, 10.1+k*.5, .28, .45, LIGHT, .06)
    for x in (.52, 7.38, wall.length-7.38, wall.length-.52):
        wall.box(x, 12.75, .62, .41, .73, STONE, .12)
        if m.detail:
            for d in (-.18, .18):
                wall.box(x+d, 36.88, .23, .64, .81, LIGHT, .16)
    if m.detail:
        for i in range(23):
            x = (i+.5)*wall.length/23
            wall.box(x, 42.12, .32, .86, .46, "665344", .33)
            wall.box(x, 42.43, .46, .99, .15, SHADE, .38)


def plant(m):
    m.prism(LAB, 42.9, 45.9, brick("ad9274"), "807b74")
    for a, b, n in [(LAB[4], LAB[5], 10), (LAB[5], LAB[6], 12)]:
        wall = m.wall(a, b)
        wall.row(n, 43.74, 1.49, 1.27, lambda i: glass("495258"), .6)
        if m.detail:
            for i in range(1, n):
                wall.box(.6+i*(wall.length-1.2)/n, 42.9, .31, .62, 2.85, STONE, .15)
    # Central tank on a continuous drum, and a smaller court tank.
    for x, y, z, r in [(-2, -.48, 45.9, 2.13), (-12, 5, 42.9, 1.12)]:
        n = 16 if m.detail else 10
        m.column(x, y, z, r, 1.42, IRON, n, cap=False)
        m.column(x, y, z+1.42, r, 2.1*r, "9d7955", n, cap=False)
        m.column(x, y, z+1.42+2.1*r, r, .46*r, "ceb08a", n, upper=.12)
        if m.detail:
            for k in range(5):
                m.column(x, y, z+1.5+k*r*.48, r+.04, .09, IRON, n)
    m.box(-13.93, -4.82, 45.9, 4.1, 12.6, 1.34, PLANT)
    for i in range(9):
        y = -10.25+i*1.32
        m.column(-13.7, y, 47.24, .41, 5.83, ZINC, 8 if m.detail else 5)
        if m.detail:
            m.column(-13.7, y, 52.84, .48, .23, IRON, 8)
            m.beam((-13.7, y, 48), (-15.7, y, 48), .32, ZINC)
            m.column(-15.7, y, 47.24, .32, .79, ZINC, 6)
    for x, y in [(-3, -5), (5, 6), (8, 11)]:
        m.box(x, y, 45.9, 4.5, 2.9, 1.84, ZINC)
        for dx in (-1, 1):
            m.column(x+dx, y, 47.74, .78, .28, IRON, 10)
            if m.detail:
                m.column(x+dx, y, 48.02, .52, .08, PLANT, 10)
    for x, y, w, d in [(-8, -4.4, 1, 12.2), (-3.1, -10, 8.8, 1), (5, -3, 1.35, 12),
                        (7.375, 2.6, 3.4, 1), (9.5, 5, .85, 5.8), (1, 10, 1, 9)]:
        m.box(x, y, 45.9, w, d, 1.1, PLANT, top=ZINC)
    # Low risers and headers across the north plant wing.
    m.box(-5.4, 9.4, 45.9, 7.9, 1.25, 1.48, PLANT)
    m.box(8.7, -2, 45.9, 2.55, 5.2, 1.53, PLANT)
    if m.detail:
        for i in range(6):
            m.box(-8.85+i*1.37, 9.4, 47.38, .18, 1.23, .14, ZINC)
        for i in range(3):
            x = 7.95+i*.74
            m.column(x, -4, 47.43, .22, 1.1, ZINC, 8)
            m.beam((x, -4, 48.53), (x, -.1, 48.53), .22, ZINC, 8)
            m.column(x, -.1, 47.43, .22, 1.1, ZINC, 8)
        for i in range(5):
            m.column(2.6, -7+i*2.4, 45.9, .33, 3.3, ZINC, 8)


def build(m):
    body = PLAN[:3] + [(14.88, 16.28), (14.88, 15.585)] + SHARED + PLAN[3:]
    m.prism(body, -.6, 42.9, brick("d0b591"), "ada093")
    street(m, m.wall(*PLAN[:2]), False)
    street(m, m.wall(*PLAN[1:3]), True)
    for j, n in [(4, 2), (6, 3), (7, 2)]:
        wall = m.wall(*PLAN[j:j+2])
        for k in range(9):
            z = 5.72+4.08*k
            for i in range(n):
                x = (i+.5)*wall.length/n
                wall.panel(x, z, 1.26, 2.39, room_window("4e585d", *wall.pt(x, z)))
    for z, h, d, tint in [(9.11, .55, .31, STONE), (9.66, .23, .49, LIGHT),
                          (13.48, .29, .34, STONE), (37.68, .64, .37, STONE),
                          (38.32, .32, .58, LIGHT), (38.64, .43, .22, STONE),
                          (42.58, .51, 1.03, IRON), (43.09, .22, 1.16, "68594e"),
                          (43.31, .37, .27, SHADE)]:
        course(m, z, h, d, tint)
    if m.detail:
        for k in range(1, 7):
            course(m, 9.85+k*4.04, .09, .11, STONE)
            course(m, 9.05+k*4.04, .14, .10, STONE)
    plant(m)
