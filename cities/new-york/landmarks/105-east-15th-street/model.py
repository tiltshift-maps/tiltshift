"""The Swannanoa. Street to rear runs along local +Y."""
from art import brick, room_window, glass, metal, warm

PLACE = dict(name="The Swannanoa", at=[-73.98904905, 40.73522037],
             angle=-28.46, group="building", replace=[[0, 0, 2, 2]],
             view=[-.5, -13, 16.7, 19.61, 44, 87], frame=320)

F = -14.07
C = -.545
stone = "ddc6a3"
buff = "b79a78"
iron = metal("403b39")
granite = "a7795b"
roof = "cbc5b7"
body = brick("a7694d")
face = brick("967258")


def build(m):
    # Recesses to the east open above the low wing only.
    low = [(6.8, -9.95), (6.8, 10.32), (3.82, 10.32), (3.82, 2.62),
           (5.34, 2.62), (5.34, -2.19), (3.77, -2.19), (3.77, -9.95)]
    plan = [(-7.89, F), (6.8, F), low[0], *low[:0:-1], (6.8, 14.18),
            (-7.94, 14.18), (-7.94, 10.32), (-5.65, 10.32), (-5.65, 2.57),
            (-7.2, 2.57), (-7.2, -2.2), (-5.74, -2.2), (-5.74, -9.95), (-7.89, -9.95)]
    m.prism(plan, 0, 32, body, roof)
    m.prism(low, 0, 9.4, body, "89837a")
    # The high lift enclosure shares two edges with the stair roof.
    m.box(-.32, .65, 32, 3, 5.9, 6.1, brick("95634d"), top="b3ada3")
    m.prism([(-3.59, -4.76), (1.18, -4.76), (1.18, -2.3),
             (-1.82, -2.3), (-1.82, 3.6), (-3.59, 3.6)], 32, 34.9, body, roof)
    m.box(-.1, -7.8, 32, 3.1, 2.15, .58, "948777", top="ede5d3")
    for x in (-3.9, 2.55):
        m.box(x, -7, 32, .87, 1.48, .85, "938d80", top="d9d5c8")
        if m.detail:
            m.column(x, -7, 32.85, .32, .09, iron)
    for x in (-5.9, 4.45):
        m.box(x, 12.5, 32, .91, 1.65, 1.24, body, top=buff)
    for y in (-4.7, -6.4):
        m.box(5.25, y, 9.4, 1.35, 1.15, .68, "b1afa4")
    for i, a in enumerate(plan):
        w = m.wall(a, plan[(i+1) % len(plan)])
        if i:
            w.box(w.length/2, 32, w.length, .15, .45, buff, -.075)
        if i in (3, 5, 7, 10, 13, 15, 17):
            n = 7 if i == 10 else 2 if i in (5, 15) else 3
            for floor in range(3 if i in (3, 5, 7) else 0, 10):
                for j in range(n):
                    s = (j+.5)*w.length/n
                    z = .96+floor*3.1
                    pane = room_window("53616a", *w.pt(s, z))
                    w.panel(s, z, 1.03, 1.78, pane, .018)
                    if m.detail:
                        w.box(s, z-.095, 1.22, .19, .1, buff)
                        w.panel(s, z+.89, 1.08, .07, iron, .04)
        if i in (1, 19, 11, 9):
            s = w.length/2
            w.panel(s, 29.5, 2.48, 1.94, room_window("52616b", *w.pt(s, 29.5)), .02)
            for dx in (-.62, 0, .62):
                w.panel(s+dx, 29.5, .065, 1.94, iron, .045)
            w.box(s, 29.4, 2.6, .2, .1, buff)

    front = m.wall((C, F), (6.8, F))
    front.box(0, 0, 14.67, .13, 32, face, .035)
    front.box(0, 0, 14.64, .23, 6.6, "887260", .065)
    front.box(0, 25.4, 14.65, .2, 3.15, "c1b5a1", .06)
    for z, h, depth, paint in [(6.13, .65, .54, buff), (6.78, .18, .66, stone),
                                (9.74, .24, .48, stone), (25.19, .25, .42, stone),
                                (28.47, .16, .39, buff), (31.57, .33, .48, iron),
                                (31.9, .18, .66, stone)]:
        front.box(0, z, 14.68, depth, h, paint, depth/2-.015)

    def opening(w, s, z, width, height, start, arched=False, key=False):
        assert width > .22 and height > width/2+.2
        pane = room_window("465463", *w.pt(s, z))
        for delta, out, paint in ((.19, .02, stone), (.065, .045, iron), (0, .07, pane)):
            args = s, z-delta, width+2*delta, height+2*delta, paint, start+out
            if arched:
                w.arch(*args, n=8 if m.detail else 5)
            else:
                w.panel(*args)
        w.panel(s, z+height*.5, width, .065, iron, start+.09)
        if m.detail:
            w.box(s, z-.14, width+.45, .22, .115, stone, start+.09)
            if not arched:
                w.box(s, z+height+.09, width+.43, .21, .105, stone, start+.08)
            if key:
                w.box(s, z+height+.015, .23, .25, .36, buff, start+.11)

    for sign in (-1, 1):
        for x in (2.13, 4.03, 6.14):
            for z in (1.04, 3.89):
                opening(front, sign*x, z, 1.16, 1.88, .18)
            if m.detail:
                for k in range(-3, 4):
                    front.panel(sign*x+k*.16, 1.04, .035, 1.88, iron, .29)
        for x in (1.17, 3.09, 5.04, 7.05):
            front.box(x*sign, 0, .54, .47, 5.85, granite, .18)
            front.box(x*sign, 5.85, .59, .56, .28, stone, .22)
        # Paired polished shafts stand clear of engaged piers.
        front.box(sign*2.11, 0, 2.24, 2.05, .73, granite, 1)
        for x in (1.39, 2.83):
            xx = C+x*sign
            yy = F-1.61
            m.lathe(xx, yy, [(.34, .73), (.34, .93), (.25, 1.04), (.215, 5.6),
                             (.27, 5.71)], granite, 12 if m.detail else 8)
            m.column(xx, yy, 5.71, .27, .42, stone, 10, upper=.41, cap=False)
            if m.detail:
                m.column(xx, yy, 5.68, .295, .07, buff)
        for z in (7.54, 8.12, 8.7, 9.28):
            front.box(sign*5.92, z, 2.78, .09, .16, stone, .09)
        for j in range(7):
            z = 7.35+3.08*j
            opening(front, sign*5.9, z, 1.46, 2.06, .16 if j == 6 else .1,
                    j == 6, j in (0, 5, 6))
        if m.detail:
            for x in (4.65, 7.16):
                for j in range(30):
                    front.box(sign*x, 10.2+j*.5, .27, .15, .23, stone, .1)
        # Three broad chords with small returns approximate each bowed oriel.
        axis = C+sign*2.25
        arc = [(axis+x, F-d) for x, d in [(-2.17, .06), (-1.99, .52),
               (-.76, 1.29), (.76, 1.29), (1.99, .52), (2.17, .06)]]
        m.prism(arc, 6.94, 28.55, face)
        for i in range(5):
            w = m.wall(arc[i], arc[i+1])
            for z in (7.54, 8.12, 8.7, 9.28):
                w.panel(w.length/2, z, w.length, .16, stone, .012)
        for j in range(7):
            z = 7.35+3.08*j
            for i in (1, 2, 3):
                w = m.wall(arc[i], arc[i+1])
                s = w.length/2
                opening(w, s, z, 1.01, 2.04, 0, j == 6, j in (0, 5, 6))
                if m.detail and (sign, j, i) in [(-1, 1, 2), (1, 3, 1), (1, 5, 2)]:
                    w.box(s, z+.06, .67, .5, .36, "c9c6b8", .23)
                    w.panel(s, z+.13, .54, .22, iron, .49)
            if j < 6:
                for i in range(5):
                    w = m.wall(arc[i], arc[i+1])
                    w.box(w.length/2, z+2.42, w.length, .22, .33, stone, .05)
                    if m.detail:
                        w.panel(w.length/2, z+2.47, w.length, .19, buff, .18)
                        if i in (1, 2, 3):
                            w.box(w.length/2, z+2.46, .21, .26, .22, stone, .09)

    front.box(0, .03, 1.8, .25, 3.3, iron, .17)
    for sign in (-1, 1):
        front.panel(sign*.39, .34, .68, 2.22, glass("443833"), .31)
        front.box(sign*.97, 2.79, .16, .35, .33, warm("ffd48a"), .25)
    front.panel(0, 2.68, 1.51, .46, warm("db9e56"), .32)
    front.box(0, 6.13, 6.83, 2.05, .61, buff, 1.01)
    front.box(0, 6.74, 9.15, 2.19, .2, stone, 1.08)
    for x in (-5.95, -3.52, -1.23, 1.23, 3.52, 5.95):
        opening(front, x, 29.12, 1.54, 2.04, .1)
        front.panel(x, 29.12, .085, 2.04, iron, .21)
    front.box(0, 28.43, 9.4, 1.73, .21, stone, .85)

    def railing(x, z, span, out, height, count, radius, paint):
        def p(i, h):
            return front.pt(x+span*(i/count-.5), z+h, out)
        for i in range(count+1):
            m.wire(p(i, 0), p(i, height), radius, paint)
        m.wire(p(0, height), p(count, height), radius*1.35, paint)

    railing(0, 6.94, 8.95, 2.01, .71, 34 if m.detail else 18, .07, stone)
    railing(0, 28.64, 9.32, 1.63, .96, 42 if m.detail else 16, .025, iron)
    railing(0, 32.08, 14.42, .22, .88, 52 if m.detail else 24, .024, iron)
    for sign in (-1, 1):
        front.box(sign*5.26, 0, 4, 1.23, .14, buff, .61)
        railing(sign*5.26, .14, 3.96, 1.17, 1.38, 26 if m.detail else 12, .03, iron)
