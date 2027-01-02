"""West 29th corner walk-up. Local X runs toward Tenth Avenue."""
from art import brick, glass, metal, room_window

PLACE = dict(name="501 West 29th Street (329 Tenth Avenue)",
             at=[-74.00162748, 40.75166849], angle=-29.01, group="building",
             view=[0, -1, 8.5, 19.89, 47, -16], frame=420, detail=52,
             replace=[[0, 0, 2, 2]])

red = brick("a25240")
iron = metal("23463f")
edge = metal("507464")
shadow = "483938"
stone = "e1cfb1"
roof = "b8afa0"


def sash(w, s, z, width, detail, ac=False):
    assert width > .4
    pane = room_window("536a76", *w.pt(s, z))
    w.panel(s, z-.08, width+.15, 1.94, shadow, .035)
    w.panel(s, z, width, 1.8, stone, .065)
    w.panel(s, z+.08, width-.14, 1.64, pane, .095)
    if detail:
        w.panel(s, z+.88, width-.12, .065, stone, .125)
        w.box(s, z-.14, width+.24, .21, .105, "b78e77", .06)
        w.box(s, z+1.85, width+.19, .14, .12, "894538", .04)
        if ac:
            w.box(s, z+.08, .61, .39, .39, "cbc5b6", .19)
            w.panel(s, z+.14, .52, .26, "696c66", .405)


def crown(w, n, detail):
    length = w.length
    for z, depth, height, tint in [(16.44, .2, .14, edge), (16.58, .25, .76, iron),
                                   (17.34, .56, .17, edge), (17.51, .75, .19, iron)]:
        w.box(length/2, z, length, depth, height, tint, .025)
    step = (length-.48)/n
    for i in range(n+1):
        s = .24+step*i
        w.box(s, 16.49, .29, .41, .86, edge, .08)
        if detail:
            w.box(s, 17.06, .36, .34, .24, iron, .2)
            w.panel(s, 17.1, .17, .14, "85a288", .39)
            if i < n:
                w.panel(s+step/2, 16.73, step-.6, .42, edge, .17)
                w.panel(s+step/2, 16.8, step-.76, .28, iron, .2)
                for j in range(1, 9):
                    w.box(s+step*j/9, 17.19, .1, .17, .14, edge, .2)


def escape(m, w):
    def rod(a, b, radius=.028):
        m.wire(w.pt(*a), w.pt(*b), radius, "243b32")

    for level in range(4):
        z = 4.57 + level*3.12
        w.box(2.21, z, 2.96, 1.16, .13, iron, .55)
        for s in (.78, 3.64):
            rod((s, z+1.07, 0), (s, z+1.07, 1.09), .042)
            rod((s, z-.63, 0), (s, z, .98), .045)
        rod((.78, z+1.07, 1.09), (3.64, z+1.07, 1.09), .044)
        count = 18 if m.detail else 6
        for i in range(count+1):
            s = .78+2.86*i/count
            rod((s, z+.1, 1.09), (s, z+1.07, 1.09))
        if level:
            for d in (.28, .86):
                rod((1, z-3, d), (3.41, z+.09, d), .074)
            if m.detail:
                for i in range(1, 13):
                    s = 1+2.41*i/13
                    h = z-3+3.09*i/13
                    rod((s, h, .28), (s, h, .86), .046)
    for s in (1.03, 1.61):
        rod((s, 2.72, 1.12), (s, 5.64, 1.12), .036)
    for i in range(9):
        rod((1.03, 2.8+i*.31, 1.12), (1.61, 2.8+i*.31, 1.12))


def shop(w, start, end, panes, door, detail):
    span = end-start
    c = (end+start)/2
    step = (span-.32)/panes
    assert step > .4
    w.panel(c, .04, span, 3.99, "344846", .04)
    w.box(c, 3.21, span, .26, .8, iron, .055)
    w.box(c, 4.01, span, .39, .13, edge, .06)
    for i in range(panes):
        s = start+.16+(i+.5)*step
        sill = .13 if i == door else .53
        w.panel(s, sill, step-.085, 3.18-sill, glass("64858b"), .083)
        if detail:
            w.box(s, 2.58, step-.06, .07, .07, iron, .105)
            w.panel(s, 3.34, step-.13, .51, edge, .208)
            if i == door:
                w.box(s+.27, .85, .045, .1, .6, stone, .13)
            else:
                w.panel(s, .12, step-.14, .29, edge, .08)


def build(m):
    # Rear registration follows the two segments of the taller generated podium.
    a, b = (-9.6, -3.594), (10.797, -3.586)
    c, d, e = (10.795, 2.878), (2.939, 2.857), (-9.6, 2.827)
    m.prism([a, b, c, d, e], 0, 17.34, red, roof)
    m.prism([(-10.795, -3.594), a, e, (-10.265, 2.825), (-10.265, 3.586),
             (-10.796, 3.586), (-10.795, .11)], 0, 4, red, roof)
    front, avenue = m.wall(a, b), m.wall(b, c)
    rear = m.wall(e, a)
    for level in range(4):
        z = 4.86+level*3.12
        for s in (1.28, 3.23, 5.18, 7.19, 8.02, 10.04, 12.55, 15.24):
            sash(front, s, z, .66 if 7 <= s <= 8.1 else .94,
                 m.detail, (s, level) in [(5.18, 0), (12.55, 2)])
        for s in (1.13, 3.24, 5.35):
            sash(avenue, s, z, 1, m.detail)
        for s in (1.33, 3.23, 5.13):
            sash(rear, s, z, .88, m.detail)
        for w in (front, avenue):
            w.box(w.length/2, z+1.99, w.length, .1, .105, "834338", .025)
            if m.detail:
                w.panel(w.length/2, z+2.12, w.length, .13, "bc694e", .045)
    crown(front, 10, m.detail)
    crown(avenue, 3, m.detail)
    escape(m, front)
    street = m.wall((-10.795, -3.594), b)
    shop(street, .04, 6.81, 5, 4, m.detail)
    shop(street, 11.95, 21.56, 8, 6, m.detail)
    shop(avenue, .04, 6.35, 5, 2, m.detail)
    street.panel(9.37, .02, 5.11, 4.02, "d7c8b2", .03)
    street.box(8.47, .03, 1.97, .22, 3.41, shadow, .04)
    street.panel(8.47, .15, 1.58, 3.12, glass("36454c"), .18)
    street.box(8.47, 3.42, 2.25, .43, .23, stone, .08)
    street.panel(10.86, 1.71, 1.29, 1.42, glass("526568"), .085)
    if m.detail:
        for s in (7.48, 9.46):
            street.box(s, .06, .21, .29, 3.35, stone, .075)
        for z in (.86, 2.61):
            street.panel(8.47, z, 1.62, .08, iron, .21)
    # Low coping, stair enclosure and individual raised lights.
    m.box(-9.51, -.39, 17.34, .18, 6.4, .32, "956955")
    m.box(.67, 2.7, 17.34, 20.15, .19, .32, "97654e")
    m.box(-3.65, 1.14, 17.34, 2.8, 2.8, 1.97, brick("824c3d"))
    m.box(-3.65, 1.14, 19.31, 3, 3, .18, "5e625e")
    for x, y in [(-3.65, 1.14), (.47, 1.02), (.47, -1.21), (4.56, -.9)]:
        z = 19.49 if x < 0 else 17.34
        m.box(x, y, z, 1.48, 1.04, .27, "ded4bd")
        m.box(x, y, z+.27, 1.26, .83, .09, glass("839094"))
        if m.detail or x < 0:
            m.box(x, y, z+.36, 1.29, .07, .05, stone)
    for x, y in [(-7, .74), (8.2, -3.03)]:
        m.box(x, y, 17.34, .94, .71, 1.14, red)
        m.box(x, y, 18.48, 1.03, .8, .14, stone)
