"""Middle of the three connected Wythe fronts. Local -Y faces the avenue."""
from art import brick, glass, metal, room_window

PLACE = dict(name="254 Wythe Avenue", group="building",
             at=[-73.96314424, 40.71722399], angle=50.22427,
             replace=[[0, 0, 3, 4]], view=[0, -2.8, 9, 20.42, 44, -25])

PLAN = [(-4.1604, -6.773), (4.1554, -6.773), (4.1573, -1.0001),
        (4.1598, 6.773), (-4.1559, 6.773), (-4.1562, 6.0124)]
IRON = metal("353438")
EDGE = metal("585356")
STONE = "efcf9e"
BAYS = (-3.06, -1.02, 1.02, 3.06)


def upper(m, wall, front):
    for floor, z in enumerate((4.31, 7.64, 10.96)):
        height = (2.33, 2.16, 1.99)[floor]
        head = z + height
        if front:
            # The string course jogs up over each opening.
            last = -4.15
            for x in BAYS:
                left = x - .60
                wall.box((last+left)/2, head-.21, left-last, .075, .135, STONE, .025)
                last = x + .60
            wall.box((last+4.15)/2, head-.21, 4.15-last, .075, .135, STONE, .025)
        for j, x in enumerate(BAYS):
            pane = room_window(("475667", "344450", "566372")[(floor+j)%3],
                               *wall.pt(x, z))
            wall.box(x, z, 1.02, .10, height, IRON, .04)
            wall.panel(x, z+.065, .88, height-.13, pane, .106)
            wall.box(x, z-.115, 1.12, .26, .115, "cfaa80", .09)
            if front:
                wall.box(x, head, 1.20, .135, .205, STONE, .055)
                for side in (-1, 1):
                    wall.box(x+.555*side, head-.21, .09, .125, .21, STONE, .05)
            if m.detail:
                wall.box(x, z+height*.53, .94, .06, .064, IRON, .115)
                for side in (-1, 1):
                    wall.box(x+.475*side, z, .07, .06, height, EDGE, .105)
                if front and j == 0:
                    wall.box(x, z+.02, .73, .47, .43, "b6aea0", .27)
                    for k in range(4):
                        wall.panel(x, z+.09+k*.075, .57, .037, IRON, .516)


def cornice(m, w):
    for z, depth, height, color in [
            (13.71,.29,.11, EDGE), (13.82,.19,1.04, IRON),
            (14.86,.55,.19, EDGE), (15.05,.73,.17, IRON)]:
        w.box(0, z, 8.30, depth, height, color, depth/2-.02)
    for x in (-3.94,-2.04,0,2.04,3.94):
        w.box(x, 13.55, .21, .34, 1.31, IRON, .15)
        w.box(x, 14.37, .27, .52, .49, EDGE, .25)
        if m.detail:
            w.box(x, 13.72, .30, .41, .15, EDGE, .18)
            w.box(x, 14.25, .24, .44, .12, IRON, .21)
    if m.detail:
        for x in BAYS:
            w.box(x, 13.98, 1.42, .09, .51, EDGE, .19)
            w.panel(x, 14.04, 1.29, .38, IRON, .247)
            for k in range(-2, 3):
                w.box(x+k*.30, 14.61, .14, .25, .25, EDGE, .28)


def shop(m, w):
    for z, d, h, paint in [(3.25,.42,.13,IRON), (3.38,.3,.48,EDGE),
                           (3.86,.52,.135,"aba295")]:
        w.box(0, z, 8.30, d, h, paint, d/2-.015)
    for x in (-2.46, 2.46):
        w.box(x, .69, 2.49, .13, 2.37, IRON, .05)
        for s in (-1,1):
            w.panel(x+s*.59, .79, 1.11, 2.18, room_window("485967", *w.pt(x,.79)), .13)
        w.box(x, .55, 2.60, .29, .14, "a38c77", .11)
        if m.detail:
            w.box(x, 2.52, 2.41, .085, .07, IRON, .134)
            w.box(x, .72, .085, .075, 2.31, EDGE, .134)
    w.box(0, 0, 1.56, .17, 3.22, "baada0", .06)
    w.box(0, .12, 1.32, .12, 2.99, IRON, .13)
    w.panel(0, .62, 1.08, 1.73, glass("354653"), .208)
    w.panel(0, 2.49, 1.12, .51, glass("57616a"), .208)
    w.box(0, 0, 1.64, .46, .12, "908a83", .21)
    if m.detail:
        w.box(.44, 1.02, .055, .11, .41, "cdb690", .24)
        for z in (.87,1.22,1.57,1.92,2.27):
            w.box(0,z,1.15,.06,.032,EDGE,.21)
        w.box(0,3.72,8.28,.13,.055,IRON,.30)


def roof(m):
    for x in (-4.06, 4.06):
        m.box(x, 0, 15.22, .18, 13.54, .19, "bab5ac")
    m.box(0, 6.67, 15.22, 7.94, .20, .22, "afa99e")
    m.box(0, -6.66, 15.22, 7.94, .22, .16, "b7afa4")
    m.box(.44, .44, 15.22, 1.33, 2.15, .33, EDGE)
    m.box(.44, .44, 15.55, 1.14, 1.98, .085, glass("74818a"))
    if m.detail:
        for y in (-.16,.44,1.04):
            m.box(.44,y,15.63,1.20,.052,.05,IRON)
    m.box(.55,-1.99,15.22,1.12,1.21,.19,"989691")
    m.box(.55,-1.99,15.41,1.01,1.09,.07,"eee9da")
    m.box(3.79,-4.31,15.22,.67,1.09,.95,brick("895645"))
    m.box(3.76,-4.31,16.17,.76,1.21,.13,"afa398")
    for x,y in [(-2.47,3.5),(-1.88,3.5),(-1.46,1.86),(.11,4.43)]:
        m.column(x,y,15.22,.13,.58,EDGE,8)
        if m.detail:
            m.column(x,y,15.8,.19,.09,IRON,8)


def build(m):
    m.prism(PLAN, 0, 15.22, brick("aa4d39"), cap="d2cfc5")
    front = m.wall((0,-6.773),(1,-6.773))
    rear = m.wall((0,6.773),(-1,6.773))
    upper(m,front,True)
    upper(m,rear,False)
    shop(m,front)
    for x in BAYS:
        rear.box(x,.75,1.15,.12,2.28,IRON,.04)
        rear.panel(x,.83,1.,2.12,room_window("41525b",*rear.pt(x,.83)),.12)
    cornice(m,front)
    roof(m)
