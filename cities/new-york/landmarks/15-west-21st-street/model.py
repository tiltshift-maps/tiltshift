"""Birkmire's through-block loft. X runs east along 21st Street."""
from art import ashlar, brick, circle, glass, metal, room_window

PLACE = dict(name="16 West 22nd Street", group="building",
             at=[-73.99142923, 40.74104812], angle=-29.012,
             view=[-1, 23, 20, 19.65, 24, -158], frame=320,
             replace=[[0, 0, 3, 4]])

# Collinear survey vertices consolidated. The little east corner reliefs
# accommodate the existing garage and lobby returns at the two sidewalks.
S, N = -29.363, 30.52
PLAN = [(-7.978, S), (9.527, S), (9.527, -2.043), (3.755, -2.043),
        (3.756, 6.261), (7.286, 6.26), (7.288, N), (-9.28, N),
        (-9.281, 6.517), (-3.33, 6.517), (-3.33, -2.342), (-7.977, -2.342)]
LOW = [PLAN[0], (9.32, S), (9.32, -28.91), (9.527, -28.91),
       *PLAN[2:6], (7.288, 30.08), (7.19, 30.08), (7.19, N), *PLAN[7:]]
stone = ashlar("dfcfb7")
pale = "f1e4cc"
shade = "aa9076"
frame = metal("35363a")
iron = metal("21252c")
buff = brick("d9c4a2")
slate = "514f52"


def elevation(m, wall, north):
    L = wall.length
    mid = L/2
    step = (L-1.48)/3
    bay = step-1.02

    def ledge(z, h, projection, paint):
        wall.box(mid, z, L-.06, projection+.04, h, paint, (projection-.04)/2)

    # Black two-storey shop frame with distinct outer doors and transoms.
    wall.box(mid, 0, L-1.74, .24, 8.56, iron, .09)
    for x in (.55, L-.55):
        wall.box(x, 0, .99, .36, 2.44, "9a8074", .15)
        wall.box(x, 2.44, .92, .32, 5.78, stone, .14)
        wall.box(x, 8.22, 1.06, .4, .29, pale, .17)
        if m.detail:
            for i in range(11):
                wall.panel(x, 2.65+i*.51, .91, .05, shade, .32)
            wall.box(x, 2.91, .39, .28, .26, iron, .39)
    for x in (2.14, L-2.14):
        wall.panel(x, .18, 1.81, 3.58, glass("495660"), .23)
        wall.panel(x, 3.94, 1.81, .81, glass("647481"), .23)
        wall.box(x, 0, 2, .64, .16, shade, .3)
        if m.detail:
            wall.panel(x, .18, .065, 2.42, iron, .255)
            wall.panel(x, 2.6, 1.81, .12, iron, .255)
            for dx in (-.13, .13):
                wall.box(x+dx, .4, .045, .11, 1.27, metal("c4b49d"), .265)
    for row, count, z, h, margin in [(0, 7 if north else 4, .61, 4.17, 3.2),
                                      (1, 9, 5.88, 2.49, 1.14)]:
        w = (L-2*margin)/count
        for i in range(count):
            x = margin+(i+.5)*w
            tint = room_window("54636b", *wall.pt(x, z))
            wall.panel(x, z, w-.12, h, tint, .24)
            wall.panel(x, z+h-.93, w-.12, .115, iron, .265)
            if m.detail and i:
                wall.box(x-w/2, z, .075, .14, h, frame, .258)
    ledge(5.52, .22, .42, frame)
    ledge(8.52, .8, .41, stone)
    ledge(9.32, .18, .56, pale)

    # Short enriched third storey, tall brick shaft, paired attic storeys.
    for i in range(4):
        x = .74+i*step
        for z, h, paint in [(9.5, 2.83, stone), (13.34, 24.31, buff),
                            (38.08, 7.33, stone)]:
            wall.box(x, z, .99, .22, h, paint, .09)
        for z in (10.08, 44.19):
            wall.box(x, z, .66, .16, .83, shade, .205)
            if m.detail:
                wall.box(x, z+.13, .51, .12, .57, pale, .29)
                wall.box(x, z+.25, .28, .11, .31, stone, .37)
        if m.detail:
            for dx in (-.37, .37):
                wall.panel(x+dx, 38.23, .055, 6.82, pale, .22)

    for z, h, d, color in [(12.33, .18, .29, pale), (12.51, .61, .23, shade),
                            (13.12, .22, .48, pale), (37.65, .43, .36, pale),
                            (45.41, .23, .33, stone), (45.64, .22, .42, pale)]:
        ledge(z, h, d, color)
    if m.detail:
        for i in range(37):
            wall.box((i+.5)*L/37, 12.63, .26, .12, .34, stone, .26)

    for i in range(3):
        x = .74+(i+.5)*step
        for floor in range(3, 13):
            if floor == 3:
                z, h = 9.59, 2.62
            elif floor <= 10:
                z, h = 13.62+(floor-4)*3.47, 2.42
            else:
                z, h = 38.43+(floor-11)*3.55, 2.57
            wall.panel(x, z, bay, h, frame, .049)
            pitch = (bay-.13)/3
            for j in (-1, 0, 1):
                s = x+j*pitch
                tint = room_window("526473", *wall.pt(s, z))
                wall.panel(s, z+.09, pitch-.107, h-.18, tint, .071)
                if m.detail:
                    wall.panel(s, z+h*.49, pitch-.107, .07, frame, .097)
            wall.box(x, z-.09, bay+.04, .29, .105, pale, .112)
            if m.detail and floor != 10:
                wall.box(x, z+h, bay+.025, .22, .14, stone, .085)
                wall.panel(x, z+h+.15, bay, .055, shade, .04)
            if floor == 10:
                # Shallow segmental heads with a central projecting key.
                for j in range(8):
                    def edge(k, rise):
                        t = k/4-1
                        return wall.pt(x+t*bay/2, z+h+.35*(1-t*t)+rise, .143)
                    m.quad(edge(j, 0), edge(j+1, 0), edge(j+1, .19), edge(j, .19), pale)
                    m.quad(wall.pt(x+(j-4)*bay/8, z+h-.01, .12),
                           wall.pt(x+(j-3)*bay/8, z+h-.01, .12),
                           edge(j+1, 0), edge(j, 0), frame)
                wall.box(x, z+h+.18, .4, .33, .57, stone, .168)
            if floor == 11 and m.detail:
                for j in range(9):
                    wall.box(x+(j-4)*bay/9, 41.26, .31, .145, .38, pale, .08)


def roof(m):
    # West service runs and southern lift house, corrected to footprint.
    for x, y, w, d, top in [(-6.56, -19.06, 2.65, 9.02, 46.8),
                            (-7.79, 19.72, 2.97, 8.52, 46.8),
                            (.48, -10.13, 6.45, 9.21, 48.5)]:
        m.box(x, y, 45.1, w, d, top-45.1, "736960", top="696569", bottom=False)
        if m.detail:
            m.box(x, y, top, w+.08, d+.08, .12, metal("95918a"), bottom=False)
    for x, y, r, base in [(1.21, -10.87, 2.2, 48.5), (-5.26, -13.72, 1.55, 45.1)]:
        n = 16 if m.detail else 10
        z = 49.34
        m.box(x, y, base, r*1.24, r*1.24, z-base, "4c4847", top=False, bottom=False)
        m.column(x, y, z, r+.09, .24, iron, n, cap=False)
        edge = circle(x, y, r+.09, n)
        for a, b in zip(edge, edge[1:]+edge[:1]):
            m.tri((x, y, z), (*b, z), (*a, z), iron)
        # Match the shell vertices at both seams, shelf up and eave down.
        shell = circle(x, y, r, n)
        m.sides(edge, z+.24, shell, z+.24, iron)
        m.column(x, y, z+.24, r, r*1.73, "976c4c", n, cap=False)
        if m.detail:
            for j in range(4):
                m.column(x, y, z+.49+j*r*.45, r+.04, .066, frame, n)
        rim = z+.24+r*1.73
        m.sides(shell, rim, circle(x, y, r+.15, n), rim, "bc9170")
        m.column(x, y, rim, r+.15, .84, "bc9170", n, upper=.12)
    for x, y in [(-1, 21), (3, 8), (-1.5, 2)]:
        m.box(x, y, 45.1, 1.37, 2.25, .61, "928e86", bottom=False)
        if m.detail:
            m.column(x, y, 45.71, .48, .11, frame, 10)


def build(m):
    m.prism(LOW, -1, 9.05, brick("987766"), cap=False)
    m.prism(PLAN, 9.05, 45.1, brick("ac876d"), cap=slate)
    for a, b, north in [(0, 1, False), (6, 7, True)]:
        w = m.wall(PLAN[a], PLAN[b])
        w.panel(w.length/2, 8.51, w.length-.04, 36.9, buff, .021)
        elevation(m, w, north)
    # Court windows only on exposed returns, leaving party walls blind.
    for i, count in [(2, 3), (3, 4), (4, 2), (8, 3), (9, 4), (10, 2)]:
        w = m.wall(PLAN[i], PLAN[i+1])
        for j in range(count):
            x = (j+.5)*w.length/count
            for k in range(10):
                z = 9.97+3.52*k
                w.panel(x, z, .94, 2.07, room_window("475764", *w.pt(x, z)), .04)
                if m.detail:
                    w.panel(x, z+1, .94, .075, frame, .07)
                    w.panel(x, z-.1, 1.11, .1, stone, .062)
    roof(m)
