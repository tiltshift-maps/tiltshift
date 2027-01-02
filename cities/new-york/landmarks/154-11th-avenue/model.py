"""Former Chelsea Art Museum, now the upper school on West 22nd."""
from math import degrees
from art import brick, glass, metal, room_window

PLACE = dict(name="BASIS Independent Manhattan Upper School",
             at=[-74.00732442, 40.74790253], angle=degrees(-.506),
             group="building", view=[-2, 1, 7, 19.42, 61, 144],
             replace=[[0, 0, 3, 3]])

# Start at the northeast party wall and walk along 22nd, then south.
plan = [(15.599, 15.457), (-15.731, 15.458), (-15.734, -10.285),
        (-15.735, -11.169), (-14.496, -13.913), (-13.740, -15.586),
        (15.595, -15.587)]
stone = "eedfca"
chalk = "fff4df"
iron = metal("39434a")
zinc = metal("a6b0b6")


def surround(m, w, s, z, i):
    shade = ("65808b", "83969b", "526d78", "789098")[i % 4]
    pane = room_window(shade, *w.pt(s, z))
    w.panel(s, z, 1.48, 2.87, stone, .045)
    w.panel(s, z+.13, 1.04, 2.4, pane, .093)
    if m.detail:
        # Alternating projecting jamb stones around each tall light.
        for side in [-1, 1]:
            for j in range(5):
                w.panel(s+side*.73, z+.19+j*.49, .2, .25, chalk, .071)
            w.panel(s+side*.55, z+.1, .06, 2.47, "ac9f90", .105)
        w.box(s, z+2.83, 1.59, .22, .105, chalk, .065)
        w.panel(s, z+2.29, 1.04, .055, iron, .12)
        w.panel(s, z+2.36, 1.04, .15, "a6b2b1", .126)


def frontage(m, w, count):
    length = w.length
    for z in (5.29, 9.18):
        w.box(length/2, z-.11, length, .21, .14, chalk, .065)
        for i in range(count):
            surround(m, w, (i+.5)*length/count, z, i+int(z*2))
    w.box(length/2, 12.7, length, .51, .56, zinc, .18)
    w.box(length/2, 13.26, length, .7, .16, "d9dddc", .27)
    if m.detail:
        for z, d, h in [(12.37, .18, .105), (12.69, .38, .14), (13.13, .61, .085)]:
            w.box(length/2, z, length, d, h, stone, d/2-.035)


def glazing(m, w, start, bays, span, entry=False):
    width = span*bays
    w.box(start+width/2, 4.27, width+.68, .48, .42, stone, .17)
    for j in range(bays+1):
        w.box(start+j*span, 0, .38, .32, 4.27, chalk, .12)
    for j in range(bays):
        x = start+(j+.5)*span
        w.panel(x, .08, span-.38, 4.12, iron, .05)
        for k in range(4):
            s = x+(k-1.5)*(span-.48)/4
            door = entry and j == 0 and k in (1, 2)
            sill = .17 if door else .42
            w.panel(s, sill, (span-.48)/4-.085, 3.83-sill,
                    room_window("314c56", *w.pt(s, sill)), .098)
            if m.detail and door:
                w.box(s+(.37 if k == 1 else -.37), .99, .055, .13, .71, zinc, .14)
        w.panel(x, 2.94, span-.38, .1, iron, .13)


def base(m, north, west, bevel):
    glazing(m, west, 2.95, 3, 5.54)
    glazing(m, north, north.length-5.87, 1, 4.42)
    glazing(m, north, 1.34, 2, 4.48, True)
    for x in (12.3, 17, 21.7):
        surround(m, north, x, 1.22, int(x))
    west.panel(23.68, .02, 3.46, 4.08, iron)
    west.panel(23.68, .08, 3.28, 3.87, metal("909598"), .075)
    if m.detail:
        for j in range(22):
            west.panel(23.68, .18+j*.17, 3.28, .032, "62686c", .11)
    for w, s in [(west, 20.68), (bevel, 3.7)]:
        w.panel(s, .07, 1.21, 4, glass("647075"))
        w.panel(s, 2.1, 1.24, .09, zinc, .09)
    bevel.panel(1.56, 0, 1.75, 2.64, zinc)
    bevel.panel(1.56, .04, 1.52, 2.47, "635e59", .08)


def roof(m):
    # Open terrace around the high western enclosure and east stair.
    m.prism([(-12.17, -.8), (-8.94, -5.76), (-1.78, -5.76), (-1.78, -.8)],
            13.8, 18, metal("939598"), "c2c1bb")
    m.box(-6.97, 1.59, 13.8, 10.4, 4.78, 3.86, glass("394952"))
    m.box(-6.97, 1.59, 17.66, 10.65, 5, .14, iron)
    if m.detail:
        for i in range(10):
            m.box(-11.8+i*1.07, 4, 13.8, .07, .11, 3.86, zinc)
        for i in range(6):
            m.box(-12.18, -.43+i*.8, 13.8, .12, .07, 3.86, zinc)
        for i in range(1, 7):
            m.box(-6.97, -.78+i*.65, 17.8, 10.5, .24, .055, zinc)
    m.prism([(13.36, 4.16), (15.57, 4.16), (15.57, 14.78),
             (12.31, 14.78), (12.31, 12.63), (13.36, 12.63)],
            13.8, 17.6, "857e75", "a69e91")
    for x, y, dx, dy in [(4, -10, 3.2, 6), (9, -11.6, 5.8, 2.4),
                         (9, -8.4, 5.8, 2.4), (9, -4, 3.2, 2.2)]:
        m.box(x, y, 13.8, dx+.28, dy+.28, .36, iron)
        m.box(x, y, 14.16, dx, dy, 1.36, zinc)
        if m.detail:
            for f in (-.23, .23):
                m.column(x+dx*f, y, 15.52, .64, .1, iron, 10)
    for x, y in [(-11, 12), (-6, 12), (-2, 12), (3, 11), (4, 6), (5, 2)]:
        m.box(x, y, 13.8, 1.52, 1.52, .54, "776654")
        m.tree(x, y, 14.34, 2.52)
    for w in m.walls([(-15.42, 15.14), (-15.42, -11.1), (-13.5, -15.25),
                      (15.26, -15.25), (15.26, 15.14)]):
        w.box(w.length/2, 13.8, w.length, .32, .24, "787674")
        n = int(w.length/2)+1
        for j in range(n+1):
            w.box(w.length*j/n, 14.04, .085, .085, 1.79, iron)
        for z in [14.25, 15.8]:
            m.wire(w.pt(0, z), w.pt(w.length, z), .04, "535c62")
        if m.detail:
            for j in range(n*7):
                if j % 7:
                    s = w.length*j/(7*n)
                    m.wire(w.pt(s, 14.25), w.pt(s, 15.8), .016, "697075")


def build(m):
    m.prism(plan, 0, 2.21, "633b37", cap=False)
    m.prism(plan, 2.21, 5.18, "92534a", cap=False)
    m.prism(plan, 5.18, 13.8, brick("8d4335"), "bcb7af")
    north, west, bevel = [m.wall(plan[a], plan[b]) for a, b in [(0,1), (1,3), (3,5)]]
    for wall, bays in [(north, 14), (west, 13), (bevel, 2)]:
        frontage(m, wall, bays)
    base(m, north, west, bevel)
    roof(m)
