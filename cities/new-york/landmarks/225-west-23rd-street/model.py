"""West 23rd Street wing of the Chelsea apartment pair."""
from art import brick, metal, glass, ashlar, room_window

PLACE = dict(name="225 West 23rd Street", group="building",
             at=[-73.99646262, 40.7447361], angle=-28.98,
             replace=[[0, 0, 3, 3]],
             frame=320, view=[0, -8, 12, 20.04, 39, 31])

F = -12.235
# Counterclockwise from the eastern street corner, around both side wells and back court.
BACK = [(20.135, -3.72), (17.17, -3.72), (17.18, -1.89), (17.99, -1.89),
        (17.99, 13.58), (1.87, 13.57), (1.87, 7.36), (2.57, 7.36),
        (2.57, 3.97), (-2.69, 3.97), (-2.69, 7.36), (-1.88, 7.36),
        (-1.88, 13.58), (-18.06, 13.58), (-18.06, 1.86), (-17.81, 1.86),
        (-17.81, -2.1), (-17.23, -2.1), (-17.24, -3.8), (-20.13, -3.8)]
WEST, EAST = (-20.13, F), (20.135, F)
COURT = [(-4.55, F), (-4.55, -6), (-2.36, -6), (-2.36, -2.42),
         (2.14, -2.42), (2.14, -6.16), (4.16, -6.16), (4.16, F)]
tan, buff = brick("bd9067"), brick("d2ac80")
iron, stone, roof = metal("273034"), ashlar("e0d9c9"), "948e84"


def escape(m, wall, x, width):
    def line(a, b, r=.024):
        m.wire(wall.pt(*a), wall.pt(*b), r, iron)

    left, right = x-width/2, x+width/2
    for i in range(6):
        z = 4.12 + 2.91*i
        wall.box(x, z-.13, width, 1.08, .13, iron, .54)
        for end in (left, right):
            line((end, z+.9, 0), (end, z+.9, 1))
            if m.detail:
                line((end, z-.74, 0), (end, z-.07, .98), .045)
        line((left, z+.9, 1), (right, z+.9, 1), .037)
        posts = 18 if m.detail else 5
        for j in range(posts+1):
            s = left+width*j/posts
            line((s, z, 1), (s, z+.9, 1))
        if i:
            for depth in (.27, .91):
                line((x-1, z, depth), (x+1, z-2.91, depth), .072)
            if m.detail:
                line((x-1, z+.83, .91), (x+1, z-2.08, .91), .035)
                for j in range(1, 12):
                    s, h = x-1+j/6, z-2.91*j/12
                    line((s, h, .27), (s, h, .91), .043)


def build(m):
    front = m.wall((0, F), (1, F))
    m.prism([WEST, EAST]+BACK, 0, 3.8, stone, cap=roof)
    ring = [WEST]+COURT+[EAST]+BACK
    m.prism(ring, 3.8, 22.23, tan, cap=roof)
    for w in m.walls(ring):
        w.box(w.length/2, 22.23, w.length, .16, .28, buff)
        if m.detail:
            w.box(w.length/2, 22.51, w.length, .19, .08, metal("716e64"))

    def stack(w, s, width, primary=False, ground=False):
        for i in range(-int(ground), 6):
            z = 4.43+2.91*i
            pane = room_window("42535b", *w.pt(s, z))
            if m.detail:
                w.panel(s, z-.08, width+.17, 2.01, iron, .055)
                w.panel(s, z, width, 1.84, pane, .11)
                w.panel(s, z+.9, width, .08, iron, .165)
                if width > 1.35:
                    w.panel(s, z, .09, 1.84, iron, .21)
                if primary:
                    w.box(s, z-.14, width+.25, .21, .1, "977356", .09)
                    if (round(s*17)+i*3) % 7 == 0:
                        w.box(s, z, .71, .45, .36, metal("bcb9ac"), .22)
                        w.panel(s, z+.07, .57, .23, "73797a", .49)
            else:
                w.panel(s, z, width+.09, 1.92, pane, .08)

    # Paired sash bays between narrow raised brick ribs and fluted spandrels.
    for sign, edge in ((-1, 4.55), (1, 4.16)):
        for offset, width in ((2.36, .98), (4.02, .98), (6.48, 1.55),
                              (8.58, .98), (10.5, .98), (12.3, .98), (14.18, .98)):
            x = sign*(edge+offset)
            stack(front, x, width, True)
            if m.detail:
                for i in range(5):
                    z = 6.47+i*2.91
                    front.panel(x, z, width+.14, .66, brick("a97a54"), .05)
                    for j in (-1, 0, 1):
                        front.panel(x+j*.29, z, .09, .66, buff, .105)
        for offset in (1.18, 5.12, 9.54):
            x = sign*(edge+offset)
            front.box(x, 3.8, .47, .2, 17.57, buff, .1)
            if m.detail:
                front.box(x, 3.85, .21, .14, 17.49, tan, .27)
        escape(m, front, sign*(edge+12.36), 4.86)
    for j in (0, 1, 3, 5, 6):
        w = m.wall(COURT[j], COURT[j+1])
        count = 3 if j in (0, 6) else 2 if j == 3 else 1
        for k in range(count):
            stack(w, w.length*(k+.5)/count, 1.52 if count < 3 else 1.03)
        if count > 1:
            escape(m, w, w.length/2, w.length-.32)
    for j, count in ((3, 6), (4, 8), (5, 3), (7, 1), (8, 2),
                     (9, 1), (11, 3), (12, 8), (13, 5), (15, 2)):
        w = m.wall(BACK[j], BACK[j+1])
        for k in range(count):
            stack(w, w.length*(k+.5)/count, 1.02, ground=True)

    # Continuous low retail floor across the mouth of the court.
    front.box(0, 3.59, 40.25, .42, .19, stone, .19)
    divisions = [-20.1, -16.95, -11.32, -5.03, -1.42, 1.42, 4.64, 11, 16.7, 20.1]
    for j, (a, b) in enumerate(zip(divisions, divisions[1:])):
        x, span = (a+b)/2, b-a-.38
        entry = j == 4
        h = 2.6 if entry else 2.34
        front.panel(x, .04, span, h, iron, .055)
        if not entry:
            front.box(x, 2.42, span, .35, .86,
                      ("32383c", "293f48", "efe8d6", "313133", "", "722f37",
                       "273842", "383a36", "343841")[j], .18)
        else:
            front.box(x, 2.72, span+.18, .75, .15, metal("887252"), .38)
        n = 2 if entry else round(span/1.25)
        for k in range(n):
            s = x-span/2+span*(k+.5)/n
            front.panel(s, .14, span/n-.11, h-.22, room_window("39555d", *front.pt(s, .14)), .12)
            if m.detail:
                front.panel(s, 1.93, span/n-.11, .08, iron, .18)
                if entry or k == 0:
                    front.box(s+.32, .82, .06, .13, .62, metal("b9a67d"), .17)

    # Survey penthouses in the four quadrants. The rear two have inboard elbows.
    for x, y, width, depth, top in ((-12.65, -2.91, 5.65, 2.44, 25),
                                    (12.19, -2.9, 5.58, 2.26, 25),
                                    (-12.87, 4.63, 6, 2.27, 25),
                                    (12.42, 4.57, 5.65, 2.2, 25.2)):
        m.box(x, y, 22.23, width, depth, top-22.23, tan, top="b7afa1", bottom=False)
        m.box(x, y, top, 2.67, 1.21, .16, iron)
        m.box(x, y, top+.16, 2.38, .96, .1, glass("73888c"))
        for dx in (-.59, 0, .59):
            m.box(x+dx, y, top+.26, .06, .96, .06, iron)
    for x in (-8.93, 8.59):
        m.box(x, 2.45, 22.23, 2.4, 2.12, 2.64, buff, top="ccc6bb", bottom=False)
    for x in (-16, -6, 6, 16):
        for y in (-9, 10):
            m.box(x, y, 22.23, .44, .48, .85, metal("716e64"), bottom=False)
