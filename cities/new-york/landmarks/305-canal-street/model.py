from art import ashlar, brick, glass, metal, window

PLACE = dict(name="305 Canal Street / 47 Howard Street",
             at=[-74.00206301, 40.71996667], angle=-32.902,
             group="building", replace=[[0, 0, 3, 4]],
             view=[.25, -17, 11, 20.35, 62, 24])

# Local x across Howard, y along the party walls. Follow the west tile
# including the little jog under its stair house.
PLAN = [(-3.36, -20.657), (3.875, -21.884), (3.879, -10.265),
        (3.894, -2.624), (3.895, 4.935), (3.897, 21.224),
        (-3.306, 21.228), (-3.306, 20.519), (-3.34, 15.509),
        (-3.309, 11.435)]
STONE = ashlar("e6d9c5")
LIGHT = "f8ecd7"
SHADE = "bba992"
IRON = metal("38373b")
RIM = metal("666060")
SASH = "403937"


def elevation(m, w, canal):
    length = w.length
    c = length / 2
    base = RIM if canal else IRON
    w.box(c, 0, length-.06, .13, 5.45, base)
    pitch = (length-.56)/4
    for i in range(4):
        s = c+(i-1.5)*pitch
        door = i in ((1, 3) if canal else (0, 3))
        sill = .17 if door else (.38 if canal else .81)
        pane = pitch-.24
        if canal and i == 3:
            w.panel(s, sill, pane, 2.45, "827d76", .09)
        else:
            w.panel(s, sill, pane, 2.62-sill, glass("47616a"), .09)
        w.panel(s, 2.76, pane, 1.67, glass("738287"), .09)
        if m.detail:
            w.box(s, 2.62, pane+.07, .13, .14, IRON, .13)
            w.box(s, sill-.11, pane+.06, .22, .11, SASH, .13)
            if door:
                w.box(s, sill, .06, .08, 2.62-sill, IRON, .12)
                w.box(s+.09, 1, .03, .07, .39, "c2a577", .18)
            if canal and i != 3:
                w.box(s, 2.76, .048, .07, 1.67, RIM, .12)
    for i in range(5):
        s = c+(i-2)*pitch
        width = .34 if i in (0, 4) else .16
        w.box(s, 0, width, .21, 4.61, base, .12)
        if m.detail:
            for dx in (-.32, 0, .32):
                w.box(s+width*dx, .29, .028, .048, 4, "78736f", .23)
            for z in (.1, 4.31):
                w.box(s, z, width+.1, .31, .17, base, .16)
    w.box(c, 5.13, length-.09, .41, .25, base, .18)
    if m.detail:
        w.box(c, 5.38, length-.08, .54, .08, RIM, .23)
        for i in (0, 1):
            w.box(.24+i*(length-.48), 4.68, .31, .51, .91, base, .23)

    for level, (z, h) in enumerate(((6.11, 3.12), (10.46, 2.79),
                                    (14.39, 2.57), (18.03, 2.18))):
        for i in range(3):
            s = c+(i-1)*2.18
            occupied = ((0, 1), (2, 2)) if canal else ((1, 0), (3, 1))
            pane = window if (level, i) in occupied else glass
            tint = pane(("415967", "52616b", "374954")[(level+i)%3])
            w.panel(s, z-.06, 1.39, h+.12, SASH, .041)
            w.panel(s, z, 1.22, h, tint, .08)
            w.box(s, z+h*.49, 1.28, .092, .082, SASH, .104)
            w.box(s, z-.15, 1.67, .29, .15, LIGHT, .1)
            w.box(s, z+h+.04, 1.68, .32, .17, LIGHT, .12)
            if m.detail:
                for dx in (-.73, .73):
                    w.box(s+dx, z, .13, .16, h+.04, "d2c1a9", .064)
                    w.box(s+dx, z+.04, .06, .055, h-.05, LIGHT, .155)
                w.box(s, z+h+.21, 1.8, .38, .07, LIGHT, .14)
                w.box(s, z-.24, 1.48, .19, .09, SHADE, .07)
            if canal and level == 0:
                if i == 1:
                    for sign in (-1, 1):
                        m.beam(w.pt(s+sign*.94, 9.48, .19),
                               w.pt(s, 9.81, .19), .095, LIGHT, 6)
                    w.panel(s, 5.48, 1.36, .39, SHADE, .063)
                    for k in range(-2, 3):
                        w.box(s+k*.255, 5.45, .105, .15, .52, LIGHT, .13)
                        if m.detail:
                            w.box(s+k*.255, 5.57, .166, .18, .13, LIGHT, .14)
                else:
                    w.panel(s, 5.57, 1.28, .24, "cabaac", .052)
        if level < 3:
            w.box(c, (9.95, 13.84, 17.48)[level], length-.04, .28, .115, LIGHT, .08)

    crown = IRON if canal else RIM
    w.box(c, 20.62, length-.08, .23, 1.03, crown, .085)
    w.box(c, 21.58, length-.09, .75, .27, crown, .31)
    w.box(c, 21.85, length-.08, .86, .15, RIM, .365)
    for i in range(4):
        s = c+(i-1.5)*2.17
        w.box(s, 20.46, .36, .44, 1.15, crown, .19)
        if m.detail:
            w.box(s, 21.06, .42, .61, .48, crown, .33)
            w.box(s, 21.15, .21, .15, .26, RIM, .61)
            if i < 3:
                for j in range(1, 6):
                    w.box(s+j*.361, 21.32, .13, .44, .26, RIM, .34)
    if not canal:
        escape(m, w, c)


def escape(m, w, c):
    for z in (5.8, 10.17, 14.1, 17.76):
        w.box(c, z, 3.26, 1.18, .115, IRON, .58)
        w.box(c, z+1, 3.24, .075, .075, IRON, 1.13)
        n = 16 if m.detail else 6
        for j in range(n+1):
            w.box(c-1.58+j*3.16/n, z+.11, .048, .055, .91, IRON, 1.13)
        for d in (-1.58, 1.58):
            w.box(c+d, z+1, .06, 1.09, .075, IRON, .55)
            w.box(c+d, z+.11, .06, .055, .91, IRON, .08)
        if z < 17:
            end = {5.8: 10.17, 10.17: 14.1, 14.1: 17.76}[z]
            for out in (.43, .96):
                m.beam(w.pt(c-.87, z+.08, out), w.pt(c+.87, end, out), .056, IRON)
            if m.detail:
                for j in range(1, 13):
                    w.box(c-.87+1.74*j/13, z+.08+(end-z-.08)*j/13,
                          .21, .57, .05, IRON, .695)


def build(m):
    m.prism(PLAN, 0, 21.62, brick("ab8873"), cap="c5bdb0")
    for i in (0, 5):
        wall = m.wall(PLAN[i], PLAN[i+1])
        wall.panel(wall.length/2, 5.41, wall.length-.02, 16.19, STONE, .019)
        elevation(m, wall, i == 0)
    for x in (-3.18, 3.74):
        m.box(x, .07, 21.62, .19, 41.31, .38, "aaa398")
    m.box(1.65, -17.96, 21.62, 4.11, 3.31, 3.12, "978a7c")
    m.box(1.65, -17.96, 24.74, 4.2, 3.39, .16, "c4c0b8")
    # Long raised roof lantern, with sloping ends.
    m.box(1.45, .25, 21.62, 2.63, 8.58, .34, "867d72")
    m.prism([(.15,-4), (2.75,-4), (2.75,4.5), (.15,4.5)], 21.96, 22.96,
            glass("88847d"), roof=[(1.38,-2.9),(1.52,-2.9),(1.52,3.4),(1.38,3.4)])
    if m.detail:
        for y in range(-2, 4):
            for sign in (-1, 1):
                m.beam((1.45+sign*1.3,y,21.97),(1.45+sign*.07,y,22.98),.044,RIM)
    for x,y in ((-1.9,-18), (-1.88,-16.45), (2.27,9), (-1.1,15), (.41,15)):
        m.box(x, y, 21.62, 1.14, 1.23, .74, "938f87")
        if m.detail:
            m.column(x, y, 22.36, .41, .09, IRON, 10)
            for j in range(-2,3):
                m.box(x+j*.13, y, 22.45, .04, .66, .04, RIM)
