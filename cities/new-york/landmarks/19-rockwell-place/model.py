"""One Nine Rockwell. Local west is the lobby and retail frontage."""
from art import clear_glass, glass, metal, room_window

PLACE = dict(name="One Nine Rockwell", group="building", angle=6.1,
             at=[-73.97914555, 40.68921136], replace=[[0, 0, 4, 4]],
             view=[-3, 0, 47, 18.56, 42, 155.5], frame=340)

LOT = [(-15.361, -14.835), (10.031, -14.845), (15.135, -14.691),
       (15.571, 14.799), (-15.352, 14.725)]
PEARL = "d6d2c8"
FRAME = metal("384249")
GUARD = clear_glass("9cc3c6")
BRONZE = metal("786c60")
BASE = 7.54
ROOF = 85.04


def blade(m, wall, s, z, front):
    # Glass carried directly by the folded slab on all three free edges.
    half = 1.73 if front else 1.36
    a, b = s-half, s+half
    left, right = (1.85, .78) if front else (1.2, 1.2)
    xy = [(a, 0), (a, left), (b, right), (b, 0)]
    lower = [wall.pt(x, z-.27, d) for x, d in xy]
    upper = [wall.pt(x, z, d) for x, d in xy]
    rim = [wall.pt(x, z+1, d) for x, d in xy]
    m.quad(*upper, "a6a29c")
    m.quad(*lower[::-1], "827f7c")
    for i in range(3):
        j = i+1
        m.quad(lower[i], lower[j], upper[j], upper[i], PEARL)
        m.quad(upper[i], upper[j], rim[j], rim[i], GUARD)
        if m.detail:
            m.wire(rim[i], rim[j], .025, "c6cecb")


def apartments(m, wall, count, front, rows):
    for k in rows:
        z = BASE+3.1*k
        for i in range(count):
            s = 1.775+i*3.55
            balcony = (i+k+int(front)) % 2 == 1
            w = 2.29 if front else 2.14
            sill = z+(.07 if balcony else .42)
            pane = room_window("48616b", *wall.pt(s, sill))
            wall.panel(s, sill, w, z+2.55-sill, pane, .065)
            if m.detail:
                wall.panel(s, sill-.06, w+.21, z+2.68-sill, FRAME, .028)
                wall.panel(s-.38, sill, .085, z+2.55-sill, FRAME, .097)
                wall.panel(s, z+2.12, w, .08, FRAME, .097)
                if front:
                    p = wall.pt
                    m.quad(p(s+w/2+.11, z), p(s+1.77, z-.27, .29),
                           p(s+1.77, z+2.83, .29), p(s+w/2+.11, z+2.62), "bcb8b0")
                    m.quad(p(s-1.77, z+2.83, .29), p(s-w/2, z+2.62),
                           p(s+w/2+.11, z+2.62), p(s+1.77, z+2.83, .29), "858283")
            if balcony:
                blade(m, wall, s, z, front)


def storefront(m):
    w = m.wall(LOT[-1], LOT[0])
    for start, end in [(0, 10), (10, 15.7), (17, 22.6), (24, 28.5)]:
        lobby = start == 0
        h = 7.49 if lobby else 6.43
        mid = (start+end)/2
        w.panel(mid, .4, end-start, h-.4, glass("365560"), .05)
        w.panel(mid, 3.26, end-start, .32, FRAME, .095)
        if m.detail:
            n = 8 if lobby else 5
            for i in range(n+1):
                w.panel(start+i*(end-start)/n, .4, .085, h-.4, FRAME, .13)
            w.panel(mid, 5.88, end-start, .12, FRAME, .14)
        if not lobby:
            w.box(mid, h, end-start, .36, BASE-h, PEARL, .13)
            w.box(end+.52, 0, 1.04, .38, BASE, PEARL, .13)
            if m.detail:
                p = w.pt
                m.tri(p(end-.37, 0, .17), p(end, 0, .17), p(end, h, .31), "a19e97")
    w.panel(26.25, .05, 3.92, 3.14, "b4b7b5", .19)
    if m.detail:
        for i in range(12):
            w.panel(26.25, .18+.25*i, 3.92, .043, "878a89", .22)
    for s in (5.68, 7.02, 17.86):
        w.panel(s, 0, 1.3, 3.16, metal("92928a"), .19)
        w.panel(s, .14, 1.09, 2.83, glass("29434b"), .23)
    w.box(6.35, 3.25, 3.86, 1.77, .43, PEARL, .81)
    m.wall(LOT[3], LOT[4]).panel(28.49, .4, 4.7, 7.09, glass("43616a"), .05)
    if m.detail:
        for y in (-11, -5, 1):
            m.box(-14, y, BASE, .85, 4, .57, "85827c")
            m.box(-14, y, BASE+.57, .75, 3.79, .46, "68794c")


def build(m):
    m.prism(LOT, 0, BASE, "bcb9b2", "a6a49e")
    storefront(m)
    step = BASE+10*3.1
    for north, z, h, n, rows in [(14.2, BASE, step, 8, range(10)),
                                 (7.1, step, ROOF, 6, range(10, 25))]:
        m.box(-2.7, (north-14.2)/2, z, 18.4, north+14.2, h-z,
              "aca9a5", top="999792", bottom=False)
        west = m.wall((-11.9, north), (-11.9, -14.2))
        east = m.wall((6.5, -14.2), (6.5, north))
        apartments(m, west, n, True, rows)
        east.panel(east.length/2, z, east.length, h-z, "625f61", .025)
        apartments(m, east, n, False, rows)
        side = m.wall((6.5, north), (-11.9, north))
        width = 18.4 if n == 8 else 8.6
        side.panel(18.4-width/2, z, width, h-z, PEARL, .036)
        if m.detail:
            for j in range(1, int(width/1.2)):
                side.panel(18.4-j*1.2, z, .035, h-z, "b4b1aa", .049)
            for k in rows:
                side.panel(18.4-width/2, BASE+k*3.1, width, .047, "adaaa5", .056)
        for k in rows:
            for s in ([2, 16.9] if n == 8 else [13.1, 16.9]):
                if m.detail:
                    side.panel(s, BASE+k*3.1+.2, 1.93, 2.73, FRAME, .068)
                    side.panel(s+.29, BASE+k*3.1+.3, .08, 2.55, FRAME, .12)
                side.panel(s, BASE+k*3.1+.3, 1.75, 2.55,
                           room_window("56727c", *side.pt(s, k*3.1)), .085)
    south = m.wall((-11.9, -14.2), (6.5, -14.2))
    south.panel(9.2, BASE, 18.4, ROOF-BASE, PEARL, .04)
    for s in (4.35, 14.05):
        south.panel(s, BASE, .88, ROOF-BASE-1, FRAME, .078)
        for k in range(25):
            z = BASE+3.1*k
            south.panel(s, z+.21, .73, 2.64, room_window("435968", *south.pt(s, z)), .12)
    if m.detail:
        for i in range(1, 12):
            south.panel(i*1.53, BASE, .037, ROOF-BASE, "bcb8b1", .065)
        for k in range(1, 25, 2):
            south.panel(9.2, BASE+3.1*k, 18.4, .048, "bcb8b1", .066)

    # North service spine continues through the shoulder to the roof screen.
    m.box(1.4, 10.22, step, 9.4, 6.24, ROOF-step, "86817c", bottom=False)
    m.box(1.4, 1.8, ROOF, 9.4, 23.08, 5.5, BRONZE, bottom=False)
    spine = m.wall((6.1, 13.34), (-3.3, 13.34))
    for i in range(1, 7):
        spine.panel(i*1.34, step, .085, ROOF+5.5-step, FRAME, .05)
    for i in range(1, 17):
        spine.panel(4.7, step+i*3.1, 9.4, .065, FRAME, .07)
    if m.detail:
        for x in (-10.5, -8.9, -7.3, -5.7):
            m.box(x, -3.5, ROOF, 1.54, 20.75, .07, "bcb5aa", bottom=False)
        for y in (-10, -5, 0, 5):
            m.box(-4.55, y, ROOF, .98, 3.9, .54, "797974", bottom=False)
            m.box(-4.55, y, ROOF+.54, .83, 3.72, .39, "67785b", bottom=False)
    for x, sign in [(-3.3, -1), (6.1, 1)]:
        if m.detail:
            for i in range(17):
                y = -9.59+i*1.42
                low = step if y > 7.1 else ROOF
                m.box(x+sign*.055, y, low, .11, .096, ROOF+5.5-low, FRAME)
        m.box(x, 1.8, ROOF+2.82, .19, 23.08, .11, FRAME)
    m.box(1.3, 2.2, ROOF+5.5, 6.35, 8, 2.15, "aaa79f", bottom=False)
    for y in (-6, 8.6):
        m.box(1, y, ROOF+5.5, 3.8, 2.6, .88, "858785", bottom=False)
        if m.detail:
            for x in (0, 2):
                m.column(x, y, ROOF+6.38, .78, .12, FRAME, 10)
    for wall in m.walls([(-11.85, -14.15), (6.45, -14.15), (6.45, 7.05), (-11.85, 7.05)]):
        width = 8.55 if wall.a == (6.45, 7.05) else wall.length
        wall.panel(wall.length-width/2, ROOF, width, 1.16, GUARD, 0)
