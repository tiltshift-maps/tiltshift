"""Gran Parque La Plancha, Mérida. Northern grounds in local metres."""
from math import cos, pi, sin, sqrt, tau
from art import along, circle, glass, glow, metal, pavers, rectangle, seats, warm, water

PLACE = dict(at=[-89.61149167, 20.97821389],
             name='Gran Parque La Plancha', group='attraction', view=[-2, 5, 4.2, 17.035, 45, 22],
             detail=88, angle=-8,
             replace=[[[-66.56, -27.89], [-6.07, 36.03], [-71.44, 97.89], [-131.93, 33.97]],
                      [[174.0, -60.0], [169.28, -36.27], [155.84, -16.16], [135.73, -2.72], [112.0, 2.0], [88.27, -2.72], [68.16, -16.16], [54.72, -36.27], [50.0, -60.0], [54.72, -83.73], [68.16, -103.84], [88.27, -117.28], [112.0, -122.0], [135.73, -117.28], [155.84, -103.84], [169.28, -83.73]],
                      [[-4.3, 29.08], [68.45, 110.24], [54.3, 122.92], [-18.45, 41.76]]],
             lot=dict(surface="lawn", ground=[[159.7, -12.3],
                                               [170.4, -26.3],
                                               [177.1, -42.6],
                                               [179.4, -60.0],
                                               [177.1, -77.4],
                                               [170.4, -93.7],
                                               [159.7, -107.7],
                                               [145.7, -118.4],
                                               [129.4, -125.1],
                                               [112.0, -127.4],
                                               [94.6, -125.1],
                                               [88.5, -122.6],
                                               [80.4, -129.3],
                                               [51.0, -145.0],
                                               [19.1, -154.6],
                                               [-14.0, -157.9],
                                               [-47.1, -154.6],
                                               [-79.0, -145.0],
                                               [-108.4, -129.3],
                                               [-134.1, -108.1],
                                               [-155.3, -82.4],
                                               [-171.0, -53.0],
                                               [-180.6, -21.1],
                                               [-183.9, 12.0],
                                               [-180.6, 45.1],
                                               [-171.0, 77.0],
                                               [-155.3, 106.4],
                                               [-134.1, 132.1],
                                               [-108.4, 153.3],
                                               [-79.0, 169.0],
                                               [-47.1, 178.6],
                                               [-14.0, 181.9],
                                               [19.1, 178.6],
                                               [51.0, 169.0],
                                               [80.4, 153.3],
                                               [106.1, 132.1],
                                               [127.3, 106.4],
                                               [143.0, 77.0],
                                               [152.6, 45.1],
                                               [155.9, 12.0],
                                               [153.9, -7.9]]))


def rot(x, y, u, v, a):
    return x+u*cos(a)-v*sin(a), y+v*cos(a)+u*sin(a)


def basin(m, x, y, z, w, d, a=0, tint="49a4b0"):
    m.box(x, y, z, w+.76, d+.76, .23, "e3d9c6", a, bottom=False)
    m.cap(rectangle(x, y, w, d, a), z+.28, water(tint))
    if m.detail:
        for s in (-1, 1):
            m.box(*rot(x, y, 0, s*(d*.5+.28), a), z+.23, w+.76, .21, .12, "f1e5d2", a, bottom=False)
    for s in (-1, 1):
        m.light(*rot(x, y, s*w*.32, 0, a), z+.57, min(w*.28, d), "70e1f4")


def deck(m, x, y, z, w, d, tint="e5cfaa", a=0, h=.38, top="c0a68d"):
    m.box(x, y, z, w, d, h, tint, a, top=top)


def bollard(m, x, y, z, height=3.3, radius=5.2, tint="ffca91"):
    if m.detail:
        m.column(x, y, z, .091, height, metal("595752"), 5)
        m.column(x, y, z+height-.08, .17, .25, glow("f0c991"), 6)
    m.light(x, y, z+height+.12, radius, tint, True)


def promenade(m, x, y, z, n, delta, size=7.4, a=0, species="palm"):
    for i in range(n):
        p = rot(x, y, (i-(n-1)/2)*delta, 0, a)
        m.tree(*p, z, size*(.89+.045*((i*7+2)%6)), species)


def path(m, points, w, z, tint):
    for a, b in zip(points, points[1:]):
        f = m.wall(a, b)
        m.cap([f.xy(0, -w/2), f.xy(0, w/2), f.xy(f.length, w/2),
               f.xy(f.length, -w/2)], z, tint)
    for p in points[1:-1]:
        m.cap(circle(*p, w/2, 10), z, tint)


def arc(x, y, r, a0, a1, n):
    return [(x+r*cos(a0+(a1-a0)*j/n), y+r*sin(a0+(a1-a0)*j/n)) for j in range(n+1)]


def annulus(x, y, r, thickness, start, end, n):
    return arc(x, y, r, start, end, n)+arc(x, y, r-thickness, end, start, n)


def vault(m, left, right, z, w, h, pane, rim, pitch=6):
    # Parallel ribs run across the span. The rise is independent of the radius.
    f = m.wall(left, right)
    subdivisions = 10 if m.detail else 6
    def point(s, a, add=0):
        return f.pt(s, z+(h+add)*sin(a), (w*.5+add)*cos(a))
    for i in range(subdivisions):
        a, b = pi*i/subdivisions, pi*(i+1)/subdivisions
        m.quad(point(0, a), point(f.length, a), point(f.length, b), point(0, b), pane)
        for s in (0, f.length):
            m.tri(f.pt(s, z), point(s, a), point(s, b), glass("68858f"))
    n = max(1, round(f.length/pitch))
    for k in range(n+1):
        s = k*f.length/n
        if m.detail or k in (0, n):
            for i in range(subdivisions):
                a, b = pi*i/subdivisions, pi*(i+1)/subdivisions
                m.quad(point(s-.23, a, .16), point(s+.23, a, .16),
                       point(s+.23, b, .16), point(s-.23, b, .16), rim)
    if m.detail:
        for j in (-1, 1):
            f.box(f.length/2, z-.04, f.length, .65, .47, rim, j*w/2)


LIME = "e6dfd1"
PEARL = "ede9de"
WALK = "d2b99c"
GREY = "a99e8c"
STONE = "cbb89d"
STEEL = metal("747e7b")
ZINC = metal("d6d9d7")
CX, CY = -14, 12


def circular_walk(m, x, y, r, columns, start, sweep):
    # The big canopy stops where it meets the smaller loop around the theater.
    n = columns if m.detail else columns//2
    def line(rad):
        return arc(x, y, rad, start, start+sweep, n)
    def ribbon(radius, width, z, tint):
        m.cap(line(radius+width/2)+line(radius-width/2)[::-1], z, tint)
    ribbon(r, 10.22, .19, WALK)
    ribbon(r, 8.57, 6.18, PEARL)
    outside, inside = line(r+4.28), line(r-4.28)
    if m.detail:
        for side in (outside, inside):
            for a, b in zip(side, side[1:]):
                m.quad((*a, 5.64), (*b, 5.64), (*b, 6.18), (*a, 6.18), LIME)
        ribbon(r, 8.56, 5.64, STONE)
    for k in range(columns):
        a = start+(k+.5)*sweep/columns
        # Place piers along the middle of each chord.
        rad = r*cos(sweep/columns/2)
        u, v = x+rad*cos(a), y+rad*sin(a)
        if r > 100 and -102 < x+r*cos(a) < -86 and y+r*sin(a) < -115:
            continue
        if m.detail:
            m.box(u, v, .19, 1.03, 3.31, 5.47, "b9aa93", a, top=False, bottom=False)
        elif not k%2:
            m.box(u, v, .19, 1.27, 3.22, 5.99, "b9aa93", a, top=False, bottom=False)
        m.light(u-3.78*cos(a), v-3.78*sin(a), 4.47, 10.92, "ffc584", True)


def amphitheater(m):
    # Nested fans separated by a level aisle. Radial gaps form stairs.
    x, y = 110, -17
    m.column(112, -60, .05, 62, .27, "96b260", 26 if m.detail else 20)
    m.column(111, -53, .32, 48, .09, "e0d8c8", 23 if m.detail else 16)
    fan = annulus(x, y, 61, 40, -2.54, -.60, 16)
    m.prism(fan, .16, 1.16, STONE, cap="d4cfc4")
    m.column(x, y-4.2, .25, 18.2, 1.35, "a79986", 20, cap="c4b5a3")
    banks = 6 if m.detail else 4
    tiers = 9 if m.detail else 4
    for j in range(banks):
        a = -2.51+1.878*j/banks
        b = a+1.878/banks-.024
        for k in range(tiers):
            t = (k+1)/tiers
            h = 1.2+t*6.71
            depth = 30/tiers
            r = 24+depth*(k+1)+(2.6 if t>.55 else 0)
            face = annulus(x, y, r, depth, a, b, 1)
            m.prism(face, 1.12, h, "bbb3a4", cap=seats("9c9a92"))
        slope = m.wall((x+24*cos(a), y+24*sin(a)), (x+57*cos(a), y+57*sin(a)))
        m.quad(slope.pt(0, 1.21, -.62), slope.pt(0, 1.21, .62), slope.pt(33, 7.96, .62),
               slope.pt(33, 7.96, -.62), LIME)
    # The pale shell curls out towards the audience. The lip falls at the ends.
    n = 14 if m.detail else 8
    cross = 4 if m.detail else 3
    def arch(t, s, h=0):
        width = 31.9+s*3.8
        return (x+width*t, y+12.9-17.06*s-10.3*t*t,
                1.74+(1-.78*t*t)*(4.58+11.32*sqrt(s))+h)
    for i in range(n):
        t, u = -1+i*2/n, -1+(i+1)*2/n
        for j in range(cross):
            a, b = j/cross, (j+1)/cross
            m.quad(arch(t, b), arch(u, b), arch(u, a), arch(t, a), "ebece5")
            if m.detail:
                m.quad(arch(t, a, .22), arch(t+.021, a, .22), arch(t+.021, b, .22),
                       arch(t, b, .22), "acafa9")
        m.quad(arch(t, 1), arch(u, 1), arch(u, 1, -.69), arch(t, 1, -.69), LIME)
        v = arch(t, 0)
        m.box(*v[:2], .27, .84, 1.29, v[2]-.27, GREY, bottom=False)
    # Shield the back of the stage below the spring of the cantilever.
    for i in range(n):
        a, b = arch(-1+i*2/n, 0), arch(-1+(i+1)*2/n, 0)
        m.quad((*a[:2], .42), (*b[:2], .42), b, a, GREY)
    for j in range(8):
        m.light(*arch(-.92+.26*j, .72, -.93), 12.1, "f8d4a0", True)
    m.light(x, y-16, 5.14, 18.71, "ffdfab")
    for j in range(-2, 3):
        m.light(x+13.36*j, y-10.81, 9.3, 12.87, "ffce8c", True)
    for i in range(9):
        a = -2.54+.24*i
        m.light(x+55*cos(a), y+55*sin(a), 8.81, 10.69, "ffdda1", True)


def hall(m):
    x, y, a = -69, 35, .813
    m.box(x, y, .17, 88, 90, 9.21, "9b9285", a, "7a817f", False)
    for f in m.walls(rectangle(x, y, 88, 90, a)):
        f.panel(f.length/2, 1.5, f.length, 5.43, glass("46565c"), .18)
        for j in range(9):
            s = f.length*j/9
            if m.detail:
                f.box(s, .23, .58, .62, 9.34, LIME, .37)
            if j%3 == 1:
                f.panel(s+3.87, 1.4, 5.35, 4.12, warm("968777"), .25)
                m.light(*f.xy(s+3.93, 3.25), 5.68, 13.55, "ffc684", True)
    for k in range(-2, 3):
        v = k*17.54
        vault(m, rot(x, y, v, -45.42, a), rot(x, y, v, 45.42, a), 9.41, 17.54, 3.62, ZINC, LIME, 22.42)
    # The higher transverse aisle interrupts all five parallel bays.
    m.box(x, y-7, 9.39, 89, 13.93, 5.02, glass("566069"), a, "a4aaa8", False)
    vault(m, rot(x, y-7, -45, 0, a), rot(x, y-7, 45, 0, a), 14.42, 14.75, 2.83, ZINC, LIME, 22.53)
    m.box(25, 76, .1, 108, 15.71, 4.91, glass("344a4e"), .84, "8f8a81", False)
    deck(m, 25, 76, 5, 111, 19.6, PEARL, .84, .64, "c7ccc8")
    if m.detail:
        for j in range(-5, 6):
            xx, yy = rot(25, 76, j*9.82, -8.86, .84)
            m.column(xx, yy, .11, .29, 4.87, STEEL, 5)
    for j in range(-4, 5):
        u, v = rot(25, 76, j*11.7, -10.37, .84)
        m.light(u, v, 4.71, 10.71, "ffd2a1", True)
    promenade(m, -117, 90, .11, 8, 7.71, 6.43, .83)


def shade_sail(m, x, y, size, a):
    # Alternately high and low corners hold the saddle above the path.
    corners = rectangle(x, y, size, size*.96, a)
    points = [(*p, 9.12 if i%2 else 4.28) for i, p in enumerate(corners)]
    for i, p in enumerate(points):
        n = points[(i+1)%4]
        mid = along(along(p, n, .5), (x, y, 6.67), .29)
        m.tri(p, mid, (x, y, 6.67), PEARL)
        m.tri(mid, n, (x, y, 6.67), PEARL)
        if m.detail:
            m.column(*p[:2], .15, .15, p[2]-.13, STEEL, 5)
    m.light(x, y, 5.84, 11.95, "ffca99", True)


def water_gardens(m):
    shore = [(73, 103), (90, 91), (94, 76), (91, 59), (80, 45), (66, 40),
             (59, 31), (64, 15), (59, 1), (49, -17), (41, -38),
             (41, -67), (46, -98), (42, -112), (34, -120), (22, -121),
             (9, -114), (5, -101), (9, -77), (7, -60), (-1, -51),
             (-12, -32), (-11, -16), (1, 6), (15, 25), (30, 38),
             (43, 65), (48, 91), (58, 101)]
    m.cap(shore, .14, water("548f7a"))
    path(m, shore+[shore[0]], 6.7, .22, "d7c7aa")
    for a, b in [((7, 19), (67, 21)), ((-3, -53), (45, -52))]:
        f = m.wall(a, b)
        f.box(f.length/2, .34, f.length+4, 4.73, .74, "a58065")
        if m.detail:
            for s in (-1, 1):
                f.box(f.length/2, 1.08, f.length+4, .31, .69, STONE, 2.2*s)
                for k in (1, 2, 3):
                    f.box(k*f.length/4, .14, .88, .96, .35, GREY, s*1.58)
    for x, y, a in ((35, 62, 1.15), (49, -64, 1.62), (53, -96, 1.69), (-3, -99, 1.56)):
        for k in range(5):
            p = rot(x, y, (k-2)*4.5, sin(k*2.4), a)
            m.tree(*p, .14, 2.96+(k%3)*.48, "oak")
    for i in range(0, len(shore), 2):
        m.light(*shore[i], 1.38, 9.16, "ffce92", True)
    for j, (x, y) in enumerate([(-27, -31), (-21, -59), (-18, -94), (-139, -53)]):
        shade_sail(m, x, y, 19.12, .46+j*.24)
    m.cap([(-145, -57), (-98, -117), (-39, -135), (-19, -103),
           (-39, -61), (-94, -37)], .13, pavers("deceae"))
    basin(m, -86, -86, .13, 53, 14.62, -.63, "5db3b3")
    # A last short span rises above the pool on the approach to Calle 43.
    for sign in (-1, 1):
        m.box(-94+sign*5.67, -124.07, 6.47, .45, 66, 1.16, STONE)
    m.box(-94, -124.07, 6.22, 11.48, 66, .38, "d9cab1")
    for j in range(5):
        m.box(-94, -96.9-j*14.6, .14, 1.64, 3.27, 6.08, STONE, bottom=False)
        m.light(-94, -96.9-j*14.6, 7.17, 8.1, "ffd691", True)


def gardens(m):
    # Small tree groups leave the outdoor stage and the long views open.
    clusters = [(-106, 124, 16, 24), (-155, 57, 10, 12), (-146, 0, 13, 20),
                (-103, -58, 8, 14), (-43, -121, 7, 17), (11, -140, 7, 13),
                (63, -112, 8, 11), (126, -102, 13, 21), (152, -58, 10, 14),
                (112, 53, 16, 21), (2, 116, 19, 31), (46, 151, 7, 12),
                (-46, 141, 14, 25), (-46, -24, 6, 8), (146, 19, 8, 13)]
    for i, (x, y, count, span) in enumerate(clusters):
        for j in range(count):
            a = j*2.4+i
            r = span*sqrt(j/count)
            xx, yy = x+cos(a)*r, y+sin(a)*r
            if (xx-110)**2+(yy+17)**2 < 65**2:
                continue
            if ((xx-112)**2+(yy+60)**2)**.5 > 58 and xx>65 and yy<0:
                continue
            m.tree(xx, yy, .32 if xx > 60 and yy < -25 else .13, 4.21+(j*7+i)%6,
                   "palm" if (j+i)%5 == 1 else "oak")
    for i in range(4):
        promenade(m, -145+11*i, -37+19*i, .13, 4, 7.42, 7.32, .77, "oak")
    path(m, [(-183, 9), (-130, 8), (-85, -48), (-32, -99), (-9, -110)], 7.4, .24, WALK)
    path(m, [(-117, 137), (-71, 114), (-24, 105), (45, 139)], 6.88, .23, WALK)
    path(m, [(-172, -62), (-124, -103), (-68, -128), (1, -138), (43, -110)], 4.64, .25, WALK)
    path(m, [(67, 151), (101, 106), (106, 52), (72, 23), (46, -38)], 5.71, .26, WALK)
    for j in range(8):
        bollard(m, -110+12.2*j, -133+3.6*sin(j), .16, 4.84, 10.93)


def build(m):
    circular_walk(m, CX, CY, 175, 70, -.102, tau-.814)
    circular_walk(m, 112, -60, 70, 34, 0, tau)
    water_gardens(m)
    hall(m)
    amphitheater(m)
    gardens(m)
