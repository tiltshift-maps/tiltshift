"""Forté, looking up the prow from the Ashland plaza."""
from math import atan2, cos, sin
from art import glass, metal, room_window

PLACE = dict(name="Forté", at=[-73.97871994, 40.68827478], angle=0,
             group="building", view=[0, 0, 48, 18.05, 45, -39],
             detail=52, replace=[[0, 0, 4, 4]])

# CCW from the Harvey end of Fulton. Snap only the common western edge.
PLAN = [(-16.642, -4.322), (9.27, -18.23), (11.21, -17.64),
        (12.12, -15.81), (12.25, -14.22), (8.62, 11.98),
        (7.19, 13.41), (6.7, 16.93), (-3.51, 16.36),
        (-4.25, 14.24), (-6.3135, 15.1484)]
BAYS = [19, 1, 1, 1, 17, 1, 2, 6, 1, 1, 14]
STONE = "ded8c9"
RIM = metal("ede9dd")
SHADOW = "918e84"
FRAME = "909fa6"
LIP = "e7e3d8"
TINTS = ["436079", "54758b", "66899d", "496881", "7497a8"]


def between(a, b, t):
    return tuple(x + (y-x)*t for x, y in zip(a, b))


def build(m):
    # The glass skin recedes from the noses of the precast bands.
    shaft = PLAN.copy()
    for k in range(1, 5):
        x, y = shaft[k]
        shaft[k] = x-.2, y+.43
    shaft[0] = between(PLAN[0], PLAN[-1], .022)
    shaft[5] = (8.39, 11.94)

    def course(ring, z, top, floor):
        for i, n in enumerate(BAYS):
            a, b = ring[i], ring[(i+1) % len(ring)]

            def panel(l, r, low, high, paint):
                p, q = between(a, b, l), between(a, b, r)
                m.quad((*p, low), (*q, low), (*q, high), (*p, high), paint)

            if i == 10:
                # Punched stair core and the short glazed return above BAM.
                if floor < 8:
                    panel(0, 1, z, top, STONE)
                    continue
                panel(0, .31, z, top, STONE)
                if m.detail:
                    panel(.31, .37, z, z+.54, STONE)
                    panel(.31, .37, z+.54, top-.34, glass("4c6070"))
                    panel(.31, .37, top-.34, top, STONE)
                else:
                    panel(.31, .37, z, top, glass("4c6070"))
                panel(.37, 9/n, z, top, STONE)
                if floor < 14:
                    panel(9/n, 10/n, z, top, STONE)
                    panel(11/n, 13/n, z, top, STONE)
                    bays = (10, 13)
                else:
                    bays = range(9, n)
            elif i in (8, 9) or (floor < 8 and i == 7):
                panel(0, 1, z, top, STONE if i != 8 else SHADOW)
                continue
            else:
                bays = range(n)
            for j in bays:
                l, r = j/n, (j+1)/n
                color = TINTS[(j*7+i+floor//4+(j*floor % 7 == 1)) % 5]
                paint = room_window(color, *between(a, b, (j+.5)/n), z)
                if not floor:
                    paint = glass("304959" if i == 4 and j in (11, 12) else "466578")
                if m.detail:
                    bar = (.14 if not floor else .063)/n
                    panel(l, l+bar, z, top, FRAME if floor else RIM)
                    l += bar
                    if floor in (0, 6, 13, 20, 27):
                        panel(l, r, top-.36, top, glass("50697e"))
                        panel(l, r, top-.43, top-.36, FRAME)
                        panel(l, r, z, top-.43, paint)
                        continue
                panel(l, r, z, top, paint)

    def band(ring, z, end, f):
        if not m.detail:
            m.sides(ring, z, ring, end, STONE)
            return
        lip = [(x*1.012, y*1.012) if 1 <= k <= 5 else (x, y)
               for k, (x, y) in enumerate(ring)]
        m.sides(ring, z, lip, z+.09, SHADOW)
        m.sides(lip, z+.09, lip, z+.26, LIP)
        for i, a in enumerate(lip):
            b = lip[(i+1) % len(lip)]
            vents = {0: (1, 5, 8, 11, 14, 17), 4: (2, 5, 9, 12, 15)}
            start = 0
            for j in vents.get(i, ()) if f not in (0, 27) else ():
                for t, tint in [(j/BAYS[i], STONE), ((j+.9)/BAYS[i], "797e7c")]:
                    p, q = between(a, b, start), between(a, b, t)
                    m.quad((*p, z+.26), (*q, z+.26), (*q, end-.18), (*p, end-.18), tint)
                    start = t
            p = between(a, b, start)
            m.quad((*p, z+.26), (*b, z+.26), (*b, end-.18), (*p, end-.18), STONE)
        m.sides(lip, end-.18, lip, end-.11, SHADOW)
        m.sides(lip, end-.11, ring, end, LIP)

    m.prism(PLAN, 0, .34, "777b79", cap=False)
    course(PLAN, .34, 4.52, 0)
    band(PLAN, 4.52, 5.5, 0)
    for f in range(1, 28):
        ring = PLAN if f <= 6 else shaft
        z = 5.5 + (f-1)*3.18
        course(ring, z+.08 if f == 7 else z, z+2.29, f)
        band(ring, z+2.29, z+3.18, f)
        if f == 6:
            m.sides(PLAN, z+3.18, shaft, z+3.26, LIP if m.detail else RIM)
    m.prism(shaft, 91.36, 91.84, STONE, cap="b6ad9b")

    # Shallow marquee centered on the double doors facing the plaza.
    a, b = PLAN[4:6]
    angle = atan2(b[1]-a[1], b[0]-a[0])
    x, y = between(a, b, 12/17)
    m.box(x+.88, y+.12, 3.26, 5.2, 2.3, .31, metal("575e63"), angle)
    if m.detail:
        m.box(x+1.97, y+.27, 3.31, 5.25, .18, .18, RIM, angle)
        for j in (11, 12):
            x, y = between(a, b, (j+.5)/17)
            m.box(x, y, .34, 1.36, .22, 2.76, metal("888c86"), angle, bottom=False)
            m.box(x+.11, y+.02, .49, 1.17, .1, 2.47, glass("243d4e"), angle)

    # Roof coordinates along Fulton and perpendicular to it.
    angle = atan2(-13.908, 25.912)

    def deck(u, v):
        return u*cos(angle)-v*sin(angle), u*sin(angle)+v*cos(angle)

    def plant(u, v, w, d, h, color):
        m.box(*deck(u, v), 91.84, w, d, h, color, angle, bottom=False)

    plant(-7.38, 3.25, 10.1, 10.3, 6.64, "d3d2ca")
    m.box(*deck(-7.38, 3.25), 98.48, 10.22, 10.42, .18, RIM, angle, bottom=False)
    m.box(*deck(-7.38, 3.25), 98.66, 9.8, 10, .09, "ada497", angle, bottom=False)
    m.column(*deck(-9, 5), 98.75, .34, .92, metal("535762"), 8)
    for u, v, h in [(-9, -6, 1.55), (-4, -7, 1.2), (4, -5, 1.14)]:
        plant(u, v, 3, 3.6, h, metal("969998"))
        if m.detail:
            for s in (-.82, .82):
                m.column(*deck(u, v+s), 91.84+h, .67, .16, "535c60", 10)
    if m.detail:
        for j in range(3):
            plant(3+j*1.42, -9, .8, 2, .5, "e1d7bf")
        for j in range(5):
            plant(10+j*.85, -9, .52, 1.3, .36, "d4c3ac")
