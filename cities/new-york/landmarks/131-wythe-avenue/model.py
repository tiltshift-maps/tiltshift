"""131 Wythe. Local +Y faces the avenue, +X runs towards North 8th."""
from art import ashlar, clear_glass, glass, metal, window

PLACE = dict(name="131 Wythe Avenue", at=[-73.95988121, 40.71977626],
             group="building", angle=50.5224, replace=[[0, 0, 2, 2]],
             view=[0, 4, 8.4, 20.1, 59, 110])

stone = ashlar("c4b6a4")
cement = "948e85"
iron = metal("343338")
edge = metal("514e50")
roof = "837f79"
front, rear = 9.666, -9.746
left, right = -3.94, 3.90


def build(m):
    # Leave deep voids between bedroom and party wall for the open galleries.
    shell = [(left, -4.128), (-3.665, rear), (-3.46, rear), (-3.52, -8.54),
             (-.22, -8.54), (-.22, rear), (right, rear), (right, front),
             (.02, front), (.02, 8.01), (-3.72, 8.01), (-3.72, front),
             (left, front)]
    m.prism(shell, 0, 14.24, cement, cap=roof)
    m.prism([(left, -4.128), (-.22, -4.128), (-.22, -8.54),
             (right, -8.54), (right, front), (.02, front),
             (.02, 5.11), (left, 5.11)], 14.24, 17.5, cement, cap=roof)

    def block(x0, x1, y0, y1, z, h, paint):
        assert x1 > x0 and y1 > y0 and h > 0
        m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, h, paint)

    def facade(x0, x1, y, z, h, paint, out, sign=1):
        assert x1 > x0 and h > 0
        a, b = (x1, x0) if sign == 1 else (x0, x1)
        m.wall((a, y), (b, y)).panel((x1-x0)/2, z, x1-x0, h, paint, out)

    def glazing(a, b, y, z, h, sign, occupied, count=4, tint="789299"):
        assert b-a > count*.2 and h > .25
        facade(a, b, y, z, h, iron, .066, sign)
        pane = window(tint) if occupied else glass(tint)
        for i in range(count):
            x = a+(b-a)*i/count
            facade(x+.04, x+(b-a)/count-.04, y, z+.075, h-.15, pane, .099, sign)
            if m.detail and i:
                block(x-.018, x+.018, y-.13, y+.13, z+.02, h-.04, edge)
        if m.detail:
            block(a, b, y-.16, y+.16, z-.04, .075, iron)

    # Pale stone spine and the alternating shadow of the slab edges.
    facade(.02, right, front, 0, 17.5, stone, .031)
    facade(left, .02, 8.01, 0, 14.2, iron, .03)
    facade(left, -3.72, front, 0, 14.7, iron, .03)
    for i, z in enumerate((.64, 4.04, 7.54, 11.04, 14.95)):
        glazing(.31, 3.55, front, z, 2.08, 1, i == 2, tint="92a9ad")
        if m.detail:
            for j in range(1, 4 if i < 4 else 1):
                facade(.04, 3.88, z=z+2.1+j*.31, y=front,
                       h=.022, paint="a59a8c", out=.049)
            block(.23, 3.65, front-.02, front+.19, z+2.08, .09, "aa9c8b")
        if i < 4:
            glazing(-.04, 3.62, rear, z, 2.15, -1, i == 1)
            glazing(-3.36, -.38, -8.54, .18+i*3.5, 2.81, -1, i == 3, 3)
            if i:
                glazing(-3.54, -.13, 8.01, .16+i*3.5, 2.8, 1, i == 1, 3, "526872")
    glazing(-.05, 3.6, -8.54, 14.81, 2.21, -1, False)
    glazing(-3.61, -.18, 5.11, 14.52, 2.52, 1, False, 3)
    # Corner glazing at the high terrace.
    m.wall((.02, front), (.02, 5.11)).panel(2.22, 14.95, 3.97, 2.08, iron)
    for i in range(4):
        m.wall((.02, front), (.02, 5.11)).panel(.75+i*.98, 15.02, .91, 1.94,
                                               glass("70888f"), .07)

    # Recessed vestibule, sidelight, step, and timber privacy screen.
    glazing(-3.53, -1.79, 8.01, .13, 2.82, 1, False, 2, "48565a")
    glazing(-1.58, -.16, 8.01, .34, 2.39, 1, False, 2)
    block(-3.68, -1.72, 8.02, 9.64, 0, .13, edge)
    block(-1.55, 3.75, front, front+.12, 0, 1.79, "74523f")
    if m.detail:
        for i in range(32):
            x = -1.51+i*.165
            block(x, x+.095, front+.1, front+.18, .06, 1.73, "ad815c")
        block(-2.78, -2.73, 8.09, 8.24, .96, .68, metal("b5ac94"))
        block(-1.74, -1.62, 8.02, 8.14, 1.31, .29, "a49d90")

    def railing(a, b, y, z, count, glazed=False):
        assert b-a > .15 and count > 0
        for j in range(count+1):
            x = a+(b-a)*j/count
            block(x-.026, x+.026, y-.03, y+.03, z, .99, iron)
        block(a-.03, b+.03, y-.046, y+.046, z+.99, .055, iron)
        if glazed:
            facade(a, b, y, z+.03, .95, clear_glass("aac6c8"), .015, 1 if y>0 else -1)
            for h in ((.11,.24,.37,.5) if m.detail else (.12,.43)):
                block(a, b, y-.048, y+.048, z+h, .063, iron)

    for sign, a, b, y, inside in [(1,-3.72,.02,front,8.01),(-1,-3.46,-.22,rear,-8.54)]:
        for i in range(1, 5):
            z = i*3.5 + .04
            if i == 4:
                z = 14.24
            block(a, b, min(y, inside), max(y, inside), z-.38, .38, iron)
            facade(a, b, y, z-.36, .29, edge, .035, sign)
            if sign == 1 or i < 4:
                railing(a+.07, b-.07, y-sign*.09, z, 3, True)
            if m.detail:
                for x in (a+.95, b-.95):
                    m.column(x, (inside+y)/2, z-.405, .095, .026, "c1ae8a", 8)
    # Raised sides of the front terrace, low roof curbs, and upper deck.
    block(left, -3.72, 5.11, front, 14.24, .46, cement)
    block(-3.72, .02, 5.11, 8.01, 14.24, .045, "a1907f")
    m.prism([(-3.665, rear), (right, rear), (right, -8.54),
                 (-.22, -8.54), (-.22, -4.128), (left, -4.128)],
                14.24, 14.9, cement, cap=roof)
    railing(-3.51, -.35, -8.4, 14.9, 5)
    block(.05, 3.86, -8.53, 9.64, 17.5, .13, edge)
    block(.25, 3.6, 5.0, 9.46, 17.63, .07, "ab9076")
    railing(.32, 3.53, 9.37, 17.7, 18 if m.detail else 5)
    for x in (.32, 3.53):
        block(x-.03, x+.03, 5.09, 9.34, 18.69, .055, iron)
        for j in range(17 if m.detail else 5):
            y = 5.12+j*(.25 if m.detail else .87)
            block(x-.022, x+.022, y-.023, y+.023, 17.7, .99, iron)
    for x in (left+.1, right-.1):
        block(x-.08, x+.08, -4.12, 5.1, 17.5, .28, "c3bcb0")
    for x, y in [(-2.68,1.78),(-2.68,.34),(2.83,-2.15),(2.83,-3.59)]:
        block(x-.52,x+.52,y-.59,y+.59,17.5,.64, "b2b3ab")
        m.column(x,y,18.14,.38,.06,iron,10)
        if m.detail:
            m.column(x,y,18.2,.12,.04,edge,8)
            for j in range(5):
                facade(x-.4,x+.4,y+.59,17.69+.08*j,.035,edge,.02)
    block(-1.66, -.41, -2.84, 2.62, 17.5, .36, "665f5b")
    block(-1.58, -.49, -2.77, 2.55, 17.86, .09, glass("576b74"))
    if m.detail:
        for j in range(6):
            block(-1.6,-.47,-2.62+j,-2.56+j,17.95,.055,edge)
