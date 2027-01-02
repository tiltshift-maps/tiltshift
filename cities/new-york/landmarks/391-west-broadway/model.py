"""Twin loft elevations on a stepped block-through site."""
from art import circle, brick, glass, metal, room_window

PLACE = dict(name="391–393 West Broadway", group="building",
             at=[-74.0018646, 40.72394717], angle=-32.682,
             replace=[[0, 0, 2, 2]], view=[-24, .5, 13, 19.78, 53, 135], frame=350)

plan = [(-29.61, -7.923), (31.54, -7.923), (31.535, 7.016),
        (-4.512, 7.016), (-4.512, 9.067), (-29.61, 9.067)]
red = brick("a84f43")
iron = metal("39414a")
zinc = metal("899094")
stone = "e1bda0"
shade = "682f2d"
floors = [(6.05, 3.88), (11.17, 3.01), (15.35, 2.79), (19.29, 2.53), (22.79, 2.0)]


def escape(m, wall, s, terrace=False):
    for i, (z, _) in enumerate(floors):
        z = 6.13 if terrace and not i else z-.32
        wall.box(s, z, 2.72, 1.11, .13, iron, .52)
        wall.box(s, z+1, 2.73, .08, .075, iron, 1.03)
        for sign in (-1, 1):
            wall.box(s+sign*1.32, z+1, .07, 1.08, .075, iron, .52)
            if m.detail and (i or not terrace):
                m.beam(wall.pt(s+sign, z-.72), wall.pt(s+sign, z+.04, .96), .048, iron, 4)
        count = 12 if m.detail else 3
        for j in range(count+1):
            wall.box(s-1.32+2.64*j/count, z+.08, .05, .05, .95, iron, 1.03)
        if i:
            low = 6.22 if terrace and i == 1 else floors[i-1][0]-.22
            for out in (.26, .83):
                m.beam(wall.pt(s-.95, low, out), wall.pt(s+.95, z+.06, out), .078, iron, 4)
            if m.detail:
                for k in range(1, 13):
                    wall.box(s-.95+1.9*k/13, low+(z-low)*k/13, .19, .64, .055, zinc, .55)


def elevation(m, wall, west):
    width = wall.length
    mid = width/2
    pitch = (width-.86)/6
    bay = pitch*.73
    # The iron storefront has a high glazed transom above each leaf.
    wall.box(mid, .02, width-.05, .14, 5.47, iron, .035)
    for j in range(7):
        s = .43+j*pitch
        wall.box(s, .08, .32, .29, 5.13, iron, .18)
        if m.detail:
            for z in (.13, 4.91):
                wall.box(s, z, .42, .38, .22, metal("535960"), .19)
            wall.panel(s, .63, .14, 4.11, "292f36", .34)
    for j in range(6):
        s = .43+(j+.5)*pitch
        door = j in ((1, 4) if west else (1, 5))
        if not (west and j == 0):
            base = .16 if door else .78
            wall.panel(s, base, pitch-.4, 3.73-base, room_window("60767b", *wall.pt(s, base)), .14)
            wall.panel(s, 3.87, pitch-.4, 1.02, glass("435359"), .14)
            if door or m.detail:
                wall.box(s, base, .09, .13, 3.75-base, iron, .16)
            if door and m.detail:
                for side in (-.16, .16):
                    wall.box(s+side, 1, .052, .18, .73, stone, .21)
        for i, (z, h) in enumerate(floors):
            blind = west and j == 0
            pane = brick("944338") if blind else room_window(
                ("516672", "647985", "405364")[(j+2*i)%3], *wall.pt(s, z))
            wall.panel(s, z, bay+.13, h+.065, shade, .031)
            wall.panel(s, z, bay, h, pane, .058)
            if i == 4:
                # Shallow segmental brick arches, with the same room behind the head.
                for layer, (r, paint, out) in enumerate(((bay/2+.075, shade, .04), (bay/2, pane, .06))):
                    def curve(t):
                        return wall.pt(s+r*t, z+h+(.39-.08*layer)*(1-t*t), out)
                    for k in range(8):
                        m.tri(wall.pt(s, z+h, out), curve(k/4-1), curve((k+1)/4-1), paint)
            if not blind:
                wall.panel(s, z+h*.54, bay, .085, iron, .084)
                if m.detail:
                    wall.panel(s, z, .049, h+(.29 if i == 4 else 0), iron, .09)
                    for side in (-1, 1):
                        wall.box(s+side*(bay/2+.105), z-.045, .18, .18, h+.13, red, .082)
            wall.box(s, z-.14, bay+.22, .24, .14, stone, .095)
            if i < 4 and m.detail:
                wall.box(s, z+h+.045, bay+.18, .235, .16, "c89777", .091)
            if i in (0, 2):
                wall.panel(s, z+h+.24, bay, .59, brick("893930"), .042)
                if m.detail:
                    for col in range(9):
                        for row in range(3):
                            wall.panel(s+bay*(col-4)/10, z+h+.28+row*.175, .1, .103, shade, .073)
    for z in (5.6, 10, 14.39, 18.32, 22.04, 24.65):
        wall.panel(mid, z, width-.02, .105, "d69e81", .019)
    for z, depth, height, paint in ((5.26, .43, .27, iron), (5.76, .33, .14, red),
                                    (25.28, .35, .2, red), (25.5, .49, .82, zinc),
                                    (26.32, .78, .28, metal("69777e"))):
        wall.box(mid, z, width-.016, depth, height, paint, depth*.42)
    if m.detail:
        for k in range(36):
            wall.box(width*(k+.5)/36, 25.55, .14, .31, .73, metal("b0b3ae"), .484)
    if not west:
        escape(m, wall, width-.43-pitch/2)


def roof(m):
    # Registered roof planes and the water tower at the north end of the cross head.
    for x, y, w, d, top in ((-26.44, 7.27, 6.27, 3.49, 29.9), (7.57, -2.48, 3.86, 10.79, 30.6)):
        m.box(x, y, 25.93, w, d, top-26.13, red, top=False)
        m.box(x, y, top-.21, w+.05, d+.05, .21, "d5cec2")
        if m.detail:
            for j in (-1, 0, 1):
                m.box(x+j*.65, y-d/2, 27.4, .47, .14, 1.02, iron)
    for x, y, w, d in ((-25, -5.7, 3, 2.6), (-18, 5, 2, 1.6), (-6, 4, 3.8, 2.6),
                       (13, 1.6, 2.5, 2), (16, 5.3, 4, 1.4)):
        m.box(x, y, 25.95, w, d, .91, zinc, top="b5b6ae")
        if m.detail:
            for k in (-1, 1):
                m.column(x+k*w*.23, y, 26.84, min(w, d)*.21, .14, iron, 8)
    m.box(13, -4.2, 25.96, 3, 2.3, .43, zinc, top=glass("96adb1"))
    if m.detail:
        for j in range(5):
            m.box(11.6+j*.7, -4.2, 26.36, .07, 2.32, .1, "ded9c9")
    x, y = 6.7, 4.94
    for a in (-1, 1):
        for b in (-1, 1):
            m.box(x+a, y+b, 25.94, .18, .18, 3.26, iron)
        m.beam((x+a, y-1, 26), (x+a, y+1, 29.15), .065, iron, 4)
    m.box(x, y, 29.1, 2.94, 2.94, .25, iron)
    n = 16 if m.detail else 10
    m.cap(circle(x, y, 1.68, n)[::-1], 29.32, iron)
    m.column(x, y, 29.32, 1.68, 3.79, "99765a", n, cap=False)
    for z in (29.35, 30.53, 31.78, 32.93):
        m.column(x, y, z, 1.73, .11, iron, n, upper=1.665, cap=False)
    m.column(x, y, 33.08, 1.79, .62, "b49978", n, upper=.19)


def build(m):
    m.prism(plan, 0, 26, red, cap="d8d2c4")
    walls = list(m.walls(plan))
    for w in walls:
        w.box(w.length/2, 25.92, w.length-.05, .24, .66, red, -.066, top="c9bba6")
    elevation(m, walls[5], True)
    elevation(m, walls[1], False)
    side = walls[4]
    for i, (z, h) in enumerate(floors):
        for s in (1.52, 4.25, 8.3, 11, 14.6, 16.6):
            if s > 14 and i in (0, 2):
                continue
            side.panel(s, z+.24, 1.16, h-.42, room_window("42545d", *side.pt(s, z+.24)))
            if m.detail:
                side.panel(s, z+h*.52, 1.17, .095, iron, .07)
                side.box(s, z+.12, 1.37, .2, .12, "ac7860", .07)
    escape(m, side, 8.28, True)
    roof(m)
