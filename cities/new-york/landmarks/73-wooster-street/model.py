"""73 Wooster. Local Y runs through the court to West Broadway."""
from art import brick, metal, room_window, glass, pavers, leaf

PLACE = dict(name="73 Wooster Street", group="building",
             at=[-74.00195973, 40.72381824], angle=57.3233,
             replace=[[0, 0, 2, 2]], view=[0, -29, 12, 19.55, 38, -49], frame=350)

X, Y = 8.469, 30.575
buff = brick("dfad80")
toast = brick("cb976e")
iron = metal("32363b")
cap = "f1ce9f"
deck = pavers("ba9980")
zinc = metal("868889")


def opening(w, s, z, width, height, cols, rows, fine, shop=False):
    assert width > .36 and height > .4
    w.box(s, z, width, .12, height, iron, .05)
    tint = room_window("49606a" if shop else "56717f", *w.pt(s, z))
    w.panel(s, z+.09, width-.18, height-.18, tint, .13)
    # Recessed steel sash and deeper joint at the paired casements.
    for i in range(1, cols):
        major = i*2 == cols or (shop and i in (cols//3, cols-cols//3))
        if fine or major:
            w.panel(s+width*(i/cols-.5), z+.08, .085 if major else .046,
                    height-.16, iron, .151)
    for i in range(1, rows):
        if fine or i == rows//2:
            w.panel(s, z+i*height/rows, width-.15, .052, iron, .17)
    if fine:
        w.box(s, z-.08, width+.12, .25, .085, zinc, .075)
        w.box(s, z+height, width+.08, .16, .21, toast, .025)
        for i in range(cols*2):
            w.panel(s+width*((i+.5)/(2*cols)-.5), z+height+.01,
                    .038, .19, cap, .13)


def street(m, west):
    w = m.wall((0, Y), (-1, Y)) if west else m.wall((0, -Y), (1, -Y))
    bays = [(-6.96, 1.92), (-3.48, 3.94), (1.24, 3.94),
            (5.04, 1.98), (7.2, 1.79)] if west else [
                (-6.8, 2.04), (-3.28, 2.04), (-.38, 2.04),
                (2.52, 2.04), (6.14, 2.04)]
    for z in (6.3, 10.86, 15.42):
        for s, width in bays:
            opening(w, s, z, width, 2.92, 10 if width > 3 else 5, 5, m.detail)
    shops = [(-4.96, 6.05), (.36, 3.78), (5.48, 4.62)] if west else [
        (-6.8, 1.96), (-.36, 8.16), (6.14, 2.94)]
    for j, (s, width) in enumerate(shops):
        w.box(s, .04, width, .18, 4.53, iron, .075)
        n = 3 if j == 1 or width > 4 else 2
        for i in range(n):
            center = s+width*((i+.5)/n-.5)
            pane = width/n-.14
            assert pane > .24
            door = (j == 1 and i == 1) or (not west and j == 0)
            w.panel(center, .21, pane, 3.02, room_window("374c54", *w.pt(center, .21)), .19)
            if j != 1 or i != 1 or west:
                w.panel(center, 3.39, pane, .98, glass("687879"), .19)
                if m.detail:
                    for k in range(1, 6):
                        w.panel(center+pane*(k/6-.5), 3.39, .044, .98, iron, .22)
                    w.panel(center, 3.86, pane, .05, iron, .24)
            if door and m.detail:
                if j == 1:
                    w.panel(center, .21, .095, 3.02, iron, .23)
                w.box(center+.11, 1.02, .05, .13, .62, "cda373", .22)
        w.box(s, 4.57, width+.08, .36, .19, iron, .13)
    h = 20.8 if west else 21
    w.box(0, 19.03, 16.89, .22, .16, toast, .055)
    w.box(0, h-.15, 16.91, .28, .15, cap, .06)
    s, width, high = (0, 5.24, 24.7) if west else (5.93, 5.06, 24.5)
    w.box(s, high, width*.62, .44, .31, buff, -.2)
    w.box(s, high+.31, width*.64, .54, .095, cap, -.18)
    w.box(s, high-.18, width, .34, .18, cap, .04)
    w.box(s, h+.92, width*.71, .12, .89, toast, .025)
    w.panel(s, h+1, width*.71-.18, .73, buff, .105)
    for pos in ([-7.97, 7.97] if west else [-8, -2.53, 3.03]):
        w.box(pos, h, .87, .38, .21, buff, -.17)
        w.box(pos, h+.21, .51, .41, .14, cap, -.16)


def build(m):
    # Two street wings enclosing a lower planted court.
    m.box(0, 0, 0, 2*X, 2*Y, 12, buff, top=pavers("877b6a"))
    for side, edge, height in ((-1, 5.54, 21), (1, 6.82, 20.8)):
        m.box(0, side*(Y+edge)/2, 12, 2*X, Y-edge, height-12, buff, top=deck)
        wall = m.wall((0, side*edge), (side, side*edge))
        for z in (12.68, 16.69):
            for x in (-1.65, 1.12, 3.89, 6.66):
                opening(wall, side*x, z, 2.24, 2.88, 4, 4, m.detail)
        street(m, side > 0)
    # Stepped spine connects the two wings on the southern party wall.
    m.box(-5.70, .64, 12, 5.538, 12.36, 13.6, toast, top=zinc)
    for a, b, h in [(-7.61, -5.54, 21), (6.82, 9.84, 20.8)]:
        m.box(-6.85, (a+b)/2, h, 3.238, b-a, 25.6-h, toast, top=zinc)
    spine = m.wall((-2.931, 0), (-2.931, 1))
    for s in (-3.57, -.76, 2.05, 4.86):
        for z in (13, 17.1, 21.2):
            opening(spine, s, z, 1.83, 2.62, 3, 4, m.detail)
    m.box(-6, .2, 25.6, 2.6, 4.1, .61, zinc, top="bdc1bc")
    for x in (-1.8, 7.25):
        for y in (-3.9, .48, 4.72):
            m.box(x, y, 12, 1.42, 3.1, .54, "79594b")
            m.box(x, y, 12.54, 1.25, 2.93, .84, leaf("637b46"))
    # Rooftop rooms, with Wooster return pulled back from the facade.
    m.prism([(-.04, -28.25), (3.39, -28.25), (3.39, -Y), (X, -Y),
             (X, -20.66), (-.04, -20.66)], 21, 24.5, buff, cap="b5b0a5")
    m.box(-.45, (22.07+Y)/2, 20.8, 5.24, Y-22.07, 3.9, buff, top="acaba2")
    for x, y, direction, z, count in [(-.04, -27, -1, 21, 3), (-3.07, 23, -1, 20.8, 3),
                                        (2.17, 23, 1, 20.8, 3)]:
        wall = m.wall((x, y), (x, y+direction))
        for i in range(count):
            opening(wall, direction*i*2.33, z+.22, 2.08, 2.77, 3, 3, m.detail)
    for x, y, z in [(3.9, -14, 21), (-4.3, -10, 21), (4.84, 13.3, 20.8),
                    (-5.68, 15.2, 20.8)]:
        m.box(x, y, z, 2.45, 3.36, .32, iron)
        for dy in (-.79, .79):
            m.box(x, y+dy, z+.32, 2.18, 1.45, 1.08, zinc, top="d1cfc4")
            if m.detail:
                for dx in (-.52, .52):
                    m.column(x+dx, y+dy, z+1.4, .43, .065, iron, 12)
                    m.column(x+dx, y+dy, z+1.465, .14, .04, zinc, 8)
    for i in range(6):
        m.box(-6.92+i*1.26, -29.12, 21, 1.19, 1.72, .24, zinc, top=glass("455464"))
    for x, y, z in [(3.25, -23, 24.5), (-.52, 26, 24.7)]:
        m.box(x, y, z, 2.58, 3.3, .29, iron)
        for i in range(3):
            m.box(x, y+(i-1)*1.05, z+.29, 2.4, .98, .14, glass("8da2a2"))
