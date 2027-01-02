"""North house of the three matching Tenth Avenue tenements."""
from art import brick, glass, metal, room_window

PLACE = dict(name="150 Tenth Avenue", at=[-74.00553341, 40.74535216],
             angle=-28.98646, group="building", view=[-8.7, 0, 8.6, 21.02, 47, 100], frame=390,
             replace=[[0, 0, 2, 2]])

iron = metal("302f34")
bronze = metal("594442")
trim = "b9afa1"
sash = "eee6d9"
pitch = 2.95


def escape(m, w):
    def bar(a, b):
        m.beam(w.pt(*a), w.pt(*b), .029, iron, 4)

    for level in range(4):
        z = 4.05 + level*pitch
        w.box(3.94, z, 3.86, 1.06, .105, iron, .54)
        w.box(3.94, z+1, 3.87, .06, .065, iron, 1.04)
        n = 19 if m.detail else 5
        for j in range(n+1):
            w.box(2.04+3.8*j/n, z+.1, .034, .04, .90, iron, 1.04)
        for s in (2.04, 5.84):
            w.box(s, z+1, .06, 1, .065, iron, .54)
            if m.detail:
                bar((s, z-.54, 0), (s, z, .94))
                for d in (.1, .4, .72):
                    w.box(s, z+.1, .04, .04, .9, iron, d)
        if level:
            for d in (.27, .81):
                bar((4.98, z-pitch+.11, d), (2.9, z+.09, d))
            if m.detail:
                for j in range(1, 13):
                    w.box(4.98-2.08*j/13, z-pitch+.1+pitch*j/13,
                          .19, .57, .044, iron, .54)
                bar((5, z-pitch+.95, .81), (2.9, z+.93, .81))
    if m.detail:
        for s in (2.06, 2.55):
            w.box(s, 3.12, .045, .05, 2.12, iron, 1.115)
        for j in range(8):
            w.box(2.305, 3.15+.287*j, .49, .05, .035, iron, 1.115)


def crown(m, w):
    for z, d, h, paint in ((15.25, .18, .11, bronze), (15.36, .13, .71, bronze),
                           (15.98, .38, .18, iron), (16.16, .54, .22, bronze),
                           (16.38, .61, .11, iron)):
        w.box(3.936, z, 7.86, d, h, paint, d/2)
    for j in range(9):
        s = .256+.92*j
        w.box(s, 15.46, .14, .37, .56, iron, .25)
        if m.detail:
            w.box(s, 15.32, .2, .27, .15, bronze, .16)
            w.box(s, 15.83, .24, .46, .16, "705a50", .29)
            w.box(s, 15.56, .061, .16, .34, bronze, .45)
            if j < 8:
                m.beam(w.pt(s+.46, 15.64, .13), w.pt(s+.46, 15.64, .19),
                       .109, iron, 8)
                for k in range(3):
                    w.box(s+.27+.19*k, 15.89, .09, .12, .08, "937966", .2)


def base(w):
    w.box(3.936, 0, 7.87, .09, 3.94, brick("ae7458"), .045)
    for s, width in ((.86, 1.24), (2.68, 1.7), (4.52, 1.7), (6.48, 1.94)):
        door = s < 1
        w.panel(s, .08, width+.14, 2.98, iron, .108)
        w.panel(s, .41, width-.14, 2.05, glass("40525a"), .13)
        w.panel(s, 2.54, width-.14, .38, glass("293740"), .13)
        if door:
            w.box(s+.33, .94, .045, .08, .52, "c19a62", .19)
            w.box(s, 0, 1.34, .32, .09, "93887e", .17)
        else:
            w.box(s, .12, width, .13, .23, bronze, .16)
            w.box(s, .36, .06, .1, 2.63, iron, .17)
    for s in (.13, 1.58, 3.6, 5.41, 7.71):
        w.box(s, .06, .14, .19, 3.04, iron, .16)
        w.box(s, .04, .21, .24, .34, bronze, .16)
    w.box(3.936, 3.04, 7.87, .26, .57, brick("ac654b"), .14)
    w.box(3.936, 3.61, 7.87, .36, .29, iron, .18)
    w.box(3.936, 3.9, 7.87, .47, .1, bronze, .23)


def roof(m):
    for y in (-3.84, 3.84):
        m.box(0, y, 16.49, 21.58, .17, .23, "ada192")
    m.box(10.69, 0, 16.49, .18, 7.5, .23, "aea79d")
    # Raised access enclosure and equipment near the change in roof finish.
    m.box(-6.4, .66, 16.49, 2.84, 3.48, 1.43, brick("886251"))
    m.box(-6.4, .66, 17.92, 3, 3.64, .14, "959594")
    m.box(-4.96, .65, 16.49, .08, 1.04, 1.32, iron)
    m.box(4.7, 0, 16.49, 11.8, 7.45, .045, "dfdcd2")
    for x, y in ((-3.5, 2.6), (-2.9, .94), (-2.62, -1), (7.9, 2.45)):
        m.box(x, y, 16.49, 1.06, 1.15, .68, metal("969795"))
        m.column(x, y, 17.17, .39, .09, iron, 8)
        if m.detail:
            m.column(x, y, 17.26, .14, .05, "bfbfba", 8)
    for x in (-.32, 2.7, 8.65):
        m.box(x, -3.54, 16.49, 1.14, .59, .93, brick("976953"))
        m.box(x, -3.54, 17.42, 1.22, .68, .11, "cdc2af")
    if m.detail:
        for x in (1.18, 2.28):
            m.box(x, 0, 16.54, .085, 6.8, .13, bronze)
        for i in range(8):
            m.box(1.73, -3.1+.87*i, 16.55, 1.12, .062, .09, bronze)
        for x in (5.6, 6.1, 9.6):
            m.column(x, -1.26, 16.53, .11, .49, iron, 6)


def build(m):
    a, b, c, d = (-10.795, 3.936), (-10.796, -3.936), (10.795, -3.936), (10.796, 3.936)
    m.prism([a, b, c, d], 0, 16.49, brick("cfcac1"), cap="c3bba9")
    front = m.wall(a, b)
    base(front)
    for w in (front, m.wall(c, d)):
        for i in range(4):
            z = 4.26 + pitch*i
            if w is front:
                w.panel(3.936, z+1.78, 7.87, .17, trim, .033)
                if i:
                    w.panel(3.936, z-.06, 7.87, .075, trim, .036)
            for j, s in enumerate((.96, 2.91, 4.96, 6.91)):
                w.panel(s, z, 1.05, 1.84, "504b48", .056)
                w.panel(s, z+.07, .91, 1.7, room_window("526470", *w.pt(s, z)), .08)
                w.box(s, z-.09, 1.21, .18, .115, trim, .09)
                if w is front:
                    w.box(s, z+1.84, 1.21, .14, .24, trim, .067)
                if m.detail:
                    w.panel(s, z+.91, .96, .054, sash, .106)
                    for u in (-.475, .475):
                        w.panel(s+u, z, .044, 1.8, sash, .102)
                    if w is front and (i, j) in ((0, 0), (1, 3), (2, 0), (3, 3)):
                        w.box(s, z+.04, .71, .42, .38, sash, .24)
                        w.panel(s, z+.1, .57, .25, "656463", .463)
    crown(m, front)
    escape(m, front)
    roof(m)
