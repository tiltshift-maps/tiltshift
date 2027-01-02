"""West 24th Street loft, in street-aligned metres."""
from art import brick, glass, metal, room_window

PLACE = dict(name="19 West 24th Street", at=[-73.99044715, 40.74302958],
             angle=-28.98359, group="building", view=[0, -4, 23, 18.95, 32, 9],
             replace=[[0, 0, 4, 5]],
             buildingCut=[[3.95, 12.33, 7.30, .87]])

W, D = 7.606, 12.769
cream = "ecdfbf"
sand = "c5ac86"
buff = brick("c6aa80")
iron = metal("38444b")
slate = metal("53616a")
teal = metal("315864")


def build(m):
    ring = [(-W, -D), (W, -D), (W, D), (-W, D)]
    m.prism(ring, 0, 45.68, brick("a08570"), cap="bcbab0")
    front, east, back, west = m.walls(ring)
    f = W

    def ledge(x, z, width, h, reach, paint):
        front.box(f+x, z, width, reach+.02, h, paint, (reach-.02)/2)

    def pane(wall, s, z, width, h, tint, base=0):
        assert width > .14 and h > .16
        if m.detail:
            wall.panel(s, z-.07, width+.14, h+.14, iron, base+.035)
        wall.panel(s, z, width, h, room_window(tint, *wall.pt(s, z)), base+.072)
        if m.detail:
            wall.panel(s, z+h*.48, width, .075, iron, base+.105)

    # The two dark entrance portals frame a six-light shop and paired doors.
    front.panel(f, 0, 2*W, 13.18, cream, .025)
    front.panel(f, 13.18, 2*W, 32.5, buff, .025)
    front.panel(f, .12, 8.8, 4.31, teal, .065)
    for j in range(6):
        s = f-3.85+1.05*j
        pane(front, s, .96, .96, 3.22, "45616b", .06)
        if m.detail:
            front.panel(s, .58, .9, .28, "52757a", .15)
            front.panel(s, .96, .045, 2.32, teal, .19)
    for x in (2.57, 3.77):
        pane(front, f+x, .38, 1.05, 3.8, "344851", .06)
    for sign in (-1, 1):
        x = sign*5.98
        front.panel(f+x, 0, 2.2, 4.18, sand, .07)
        front.panel(f+x, 0, 1.88, 3.96, iron, .11)
        for dx in (-.425, .425):
            front.panel(f+x+dx, .12, .77, 2.94, glass("273746"), .16)
            if m.detail:
                front.panel(f+x+dx*.36, 1.02, .05, .68, sand, .21)
        front.panel(f+x, 3.2, 1.64, .62, glass("584e40"), .16)
        ledge(x, 4.12, .46, .65, .37, sand)
        ledge(x, 4.62, .72, .21, .48, cream)
        ledge(x, 5.02, 3.12, .16, .61, cream)
    ledge(0, 4.47, 15.18, .47, .23, sand)
    ledge(0, 4.94, 15.18, .2, .49, cream)
    if m.detail:
        for j in range(7):
            ledge(-4.38+1.05*j, .7, .07, 3.66, .24, teal)
        ledge(-1.23, .61, 6.35, .13, .29, teal)
        ledge(-1.23, 3.19, 6.35, .12, .27, teal)

    # Two tall metal-framed loft floors, then eight brick floors and attic.
    for i in range(11):
        lower = i < 2
        z = 5.39+4*i if lower else 13.53+(i-2)*3.51
        h = 3.18 if lower else (2.04 if i == 10 else 2.47)
        for j, x in enumerate((-5.99, -3.44, -1.72, 0, 1.72, 3.44, 5.99)):
            width = 1.78 if j in (0, 6) else (1.61 if lower else 1.49)
            pane(front, f+x, z, width, h, "54738a" if i%3 else "648197", .03)
            if m.detail and lower:
                front.panel(f+x, z+h-.57, width, .095, iron, .17)
        for x, span in ((-5.99, 2.12), (0, 8.67), (5.99, 2.12)):
            ledge(x, z-.18, span, .14, .29, cream)
            if m.detail:
                ledge(x, z+h+.07, span, .13, .21, sand)
                if 2 <= i < 10:
                    front.panel(f+x, z+h+.24, span-.2, .36, "927559", .08)
                    front.panel(f+x, z+h+.3, span-.35, .23, "ceb58f", .12)
        if m.detail:
            for x in ((-2.58, 2.58) if lower else (-2.58, -.86, .86, 2.58)):
                ledge(x, z-.03, .13, h+.08, .185, sand if lower else cream)
                ledge(x, z+h-.13, .205, .18, .25, cream)
    for x in (-7.23, -4.62, 4.62, 7.23):
        ledge(x, 5.16, .48, 7.8, .18, cream)
        ledge(x, 13.21, .47, 28.16, .168, buff)
        ledge(x, 41.37, .64, 3.56, .24, cream)
        if m.detail:
            ledge(x, 41.48, .74, .27, .36, sand)
            ledge(x, 44.48, .75, .33, .37, cream)
    for x in (-5.99, 5.99):
        ledge(x, 8.75, 1.79, .39, .155, sand)
        if m.detail:
            for k in range(-3, 4):
                ledge(x+k*.222, 8.8, .107, .27, .25, cream)
    for z, h, reach, color in ((8.83,.31,.26,sand), (12.87,.22,.34,sand),
                                (13.09,.15,.46,cream), (41.25,.21,.35,cream),
                                (44.24,.82,.16,cream), (45.06,.28,.49,sand),
                                (45.34,.34,1.02,iron), (45.68,.19,1.18,slate),
                                (45.87,.14,1.24,iron)):
        ledge(0, z, 8.72 if z < 9 else 15.21, h, reach, color)
    for j in range(-5, 6):
        ledge(j*1.39, 44.94, .42, .4, .91, slate)
    if m.detail:
        for x in (-5.99, -3.44, -1.72, 0, 1.72, 3.44, 5.99):
            ledge(x, 44.32, 1.05, .55, .2, sand)
            ledge(x, 44.4, .82, .39, .27, cream)

    # Plain lot-line walls. Keep openings clear of the lower adjoining roofs.
    for i in range(11):
        z = 5.55+4*i if i < 2 else 13.72+(i-2)*3.51
        for j in range(6):
            pane(back, 1.51+j*2.44, z, 1.53, 2.18, "536976")
        for wall, offsets in ((west, (-9,-6.8,-1,1.2,6.6,8.8)),
                              (east, (-8.9,-6.7,3.8,6,9.1))):
            for y in offsets:
                if wall is east and z < 20 and y < 7.2:
                    continue
                s = D+y if wall is east else D-y
                pane(wall, s, z, 1.18, 2.07, "485c68")
                if m.detail:
                    wall.box(s, z-.16, 1.46, .19, .12, "baa997", .066)
    roof(m)


def roof(m):
    for x in (-W+.11, W-.11):
        m.box(x, 0, 45.68, .22, 2*D, 1.22, "968777")
    for y in (-D+.11, D-.11):
        m.box(0, y, 45.68, 2*W-.44, .22, 1.22, "968777")
    # Registered survey tiers, with a short projection on the west.
    m.box(-6.22, -6.03, 45.68, 2.74, 2.96, 4.62, slate)
    m.box(6.15, -1.97, 45.68, 2.86, 8.38, 3.92, slate)
    m.prism([(-2.18,-4.13),(1.66,-4.13),(1.66,5.57),(-2.18,5.57),
             (-2.18,1.12),(-3.2,1.12),(-3.2,-2.43),(-2.18,-2.43)],
            45.68, 51.1, "73695e", cap="837d72")
    n = 16 if m.detail else 10
    for y, paint, cap in ((-2.07,"705549",iron),(2.37,"997353","ae8964")):
        m.column(-.26, y, 51.1, 1.81, 2.57, paint, n)
        m.column(-.26, y, 53.67, 1.94, .89, cap, n, upper=.13)
        if m.detail:
            for z in (51.17, 52.19, 53.48):
                m.column(-.26, y, z, 1.85, .085, iron, n)
    for j in range(6):
        x = -5.7+j*1.81
        m.box(x, 10.86, 45.68, 1.54, 1.61, 1.48, "8c9391")
        if m.detail:
            for dx in (-.35,.35):
                m.column(x+dx, 10.86, 47.16, .31, .09, iron, 8)
    if m.detail:
        for j in range(6):
            m.box(6.16, -5.23+1.3*j, 49.6, 2.5, 1.09, .09, "899697")
        for j in range(4):
            m.box(-6.21, -7+j*.65, 50.3, 2.34, .43, .08, "909997")
        m.box(-4.96, 3.2, 45.68, 1.38, 9.3, .71, "92989a")
        for j in range(4):
            m.box(-4.96, .22+2*j, 46.39, 1.48, .18, .08, cream)
