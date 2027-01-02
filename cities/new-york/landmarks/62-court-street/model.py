"""60 Court Condominium, including the 62 Court pub frontage."""
from art import glass, metal, room_window

PLACE = dict(name="60 Court Condominium", group="building",
             at=[-73.99147148, 40.69209628], angle=-19.9,
             replace=[[0, 0, 3, 3]], view=[2, -1, 11, 19.93, 28, -80], frame=330)

FRONT, BACK, END = 8.513, -5.732, -13.876
SOUTH, NORTH, ELBOW = -14.023, 11.627, 5.263
STUCCO, EDGE, IRON = "c7b69e", "e1d4be", metal("343840")
ROOF, ZINC = "b6b4aa", metal("959c9e")


def sash(w, s, z, width, height, divisions, ac=False):
    assert width > divisions * .35 and height > .5
    tint = room_window("435967", *w.pt(s, z))
    w.panel(s, z, width, height, IRON, .032)
    w.panel(s, z+.10, width-.19, height-.19, tint, .057)
    if w.model.detail:
        for i in range(1, divisions):
            w.panel(s+width*(i/divisions-.5), z+.05, .086, height-.10, IRON, .09)
        w.panel(s, z+height*.49, width-.08, .078, IRON, .094)
        w.box(s, z-.065, width+.08, .17, .085, "867b70", .073)
    if ac:
        w.box(s, z-.61, 1.48, .39, .45, ZINC, .17)
        w.panel(s, z-.55, 1.34, .32, "55585b", .39)
        if w.model.detail:
            for i in range(3):
                w.panel(s, z-.50+i*.088, 1.30, .035, "bcbcb4", .415)


def shops(w):
    # The lobby shares the third frontage with a narrow shop.
    for a, b, fascia, wood, count, door in [
            (0.39, 6.05, "706455", "493e39", 4, 2),
            (6.05, 12.28, "322f36", "633831", 5, 3),
            (12.28, 14.62, "292d31", "272b31", 2, 0),
            (14.62, 16.95, "973e5c", "57323e", 2, 0),
            (16.95, 25.50, "334993", "33343a", 5, 0)]:
        span, mid = b-a, (a+b)/2
        step = (span-.26)/count
        assert step > .65
        w.box(mid, .01, span-.018, .17, 4.64, wood, .076)
        w.box(mid, 3.42, span-.065, .39, 1.17, fascia, .184)
        w.box(mid, 3.29, span-.03, .51, .12, IRON, .236)
        for i in range(count):
            s = a+.13+step*(i+.5)
            sill = .16 if i == door else (.38 if count == 5 else .62)
            w.panel(s, sill, step-.13, 2.63-sill,
                    room_window("38505a", *w.pt(s, sill)), .194)
            w.panel(s, 2.75, step-.13, .47, glass("647580"), .195)
            if w.model.detail:
                w.box(s, sill-.08, step-.10, .13, .075, ZINC, .194)
                if i == door:
                    w.box(s+.28, .96, .056, .16, .52, "d5b583", .23)
                else:
                    w.panel(s, .095, step-.26, sill-.24, "292a30", .20)
        if w.model.detail:
            for i in range(count+1):
                w.box(a+.13+i*step, .03, .088, .14, 3.25, wood, .21)
            w.panel(mid, 3.53, span-.32, .92, fascia, .41)
    w.box(13.45, 3.09, 2.47, 1.43, .18, IRON, .80)
    w.box(9.15, 3.06, 6.0, .89, .21, "293d39", .54)
    w.box(12.94, 4.68, 25.28, .42, .17, "887668", .19)


def rooftop(m, plan):
    for a, b in zip(plan, plan[1:]+plan[:1]):
        w = m.wall(a, b)
        w.box(w.length/2, 28.4, w.length, .17, .33, EDGE, -.085)
    m.box(.94, -11.14, 28.4, 2.59, 5.64, 2.25, "a59988")
    m.box(.94, -11.14, 30.65, 2.76, 5.76, .15, ZINC)
    m.box(-9.96, 8.46, 28.4, 6.28, 5.11, .13, "d4cdbc")
    for x, y in [(-3.24, 8.27), (5.35, 8.27), (5.35, -2.0), (-3.24, 1.2)]:
        m.box(x, y, 28.4, 1.12, 2.15, .27, ZINC)
        m.box(x, y, 28.67, .92, 1.94, .08, glass("596469"))
    for x, y in [(.8, 6), (-.9, 3.9), (1.1, 2), (-.8, -.5), (1, -3.3), (-.6, -5.5)]:
        m.box(x, y, 28.4, 1.21, 1.31, .82, "dedbd0")
        if m.detail:
            m.column(x, y, 29.22, .45, .09, IRON, 10)
            m.column(x, y, 29.31, .16, .06, ZINC, 8)
            m.box(x, y-.67, 28.58, .87, .05, .43, "657078")
    if m.detail:
        m.box(.08, .66, 28.4, .32, 14.2, .21, ZINC)
        for y in (-7, -3, 1, 5, 9):
            m.column(2.6, y, 28.4, .16, .64, IRON, 8)
            m.column(2.6, y, 29.04, .24, .09, ZINC, 8)


def build(m):
    def plan(y):
        return [(BACK, y), (FRONT, y), (FRONT, NORTH), (END, NORTH),
                (END, ELBOW), (BACK, ELBOW)]

    # Clear the tower's relief and projecting belt below its first setback.
    m.prism(plan(-13.79), -.65, 7.46, STUCCO)
    m.prism(plan(-13.73), 7.46, 8.02, STUCCO, cap=False)
    m.prism(plan(SOUTH), 8.02, 28.4, STUCCO, cap=ROOF, bottom=True)
    w = m.wall((FRONT, SOUTH), (FRONT, NORTH))
    shops(w)
    for i in range(4):
        s = 3.20+6.40*i
        sash(w, s, 5.47, 2.76, 2.37, 3)
        for dx in (-1.55, 0, 1.55):
            w.panel(s+dx, 9.12, .81, .86, IRON)
            w.panel(s+dx, 9.21, .65, .69, glass("475964"), .068)
    for z in (11.64, 15.88, 20.12, 24.36):
        for i in range(8):
            sash(w, 1.75+3.16*i, z, 1.94, 2.17, 2, i % 4 != 1)
    if m.detail:
        for i in range(1, 8):
            w.panel(.17+3.16*i, 4.9, .026, 23.48, "ab9c87", .012)
        for z in (10.62, 14.86, 19.1, 23.34, 27.58):
            w.panel(12.82, z, 25.62, .034, "ac9d87", .016)
    for a, b, n in [((BACK, ELBOW), (BACK, SOUTH), 6),
                    ((END, NORTH), (END, ELBOW), 2),
                    ((END, ELBOW), (BACK, ELBOW), 2)]:
        rear = m.wall(a, b)
        for z in (5.47, 11.64, 15.88, 20.12, 24.36):
            for i in range(n):
                sash(rear, rear.length*(i+.5)/n, z, 1.58, 2.07, 2)
    rooftop(m, plan(SOUTH))
