"""Grove Street, looking into the lot. Positive x runs towards No. 40."""
from art import brick, glass, metal, room_window, window

PLACE = dict(name="42–44 Grove Street · Buvette", group="building",
             at=[-74.00431041, 40.73262352], angle=-156.71,
             replace=[[0, 0, 1.6, 1.6]], view=[0, -10.6, 10.8, 20.17, 44, 174], frame=320)

F = -12.05
PLAN = [(-6.025, F), (6.396, F), (6.396, -4.87), (4, -4.87),
        (4, 14.4), (-4.21, 14.4), (-4.21, -4.87), (-6.025, -4.87)]
IRON = "302f32"
SAND = "d2ba95"
CREAM = "efdfc2"
DARK = "453936"
BAY = [-4.82, -3.15, -.96, 1.33, 3.52, 5.19]


def apartments(m):
    for i in (0, 3, 4, 5):
        w = m.wall(PLAN[i], PLAN[i+1])
        if i == 0:
            centers = [x+6.025 for x in BAY]
        elif i == 4:
            centers = [1.1, 2.81, 5.4, 7.11]
        else:
            centers = [1.75, 3.65, 6.7, 9.62, 11.4, 14.85, 17.25]
            if i == 5:
                centers = [w.length-s for s in centers]
        for floor in range(1 if i == 0 else 0, 6):
            z = 1 if not floor else 5.13 + (floor-1)*3.32
            for j, s in enumerate(centers):
                front = i == 0
                h = 2.14 if front else 1.92
                width = 1.21 if front else 1.02
                pane = room_window(("516373", "655e57", "435566")[(j+floor)%3],
                                   *w.pt(s, z))
                assert width > .18 and h > .2 and width/2 < s < w.length-width/2
                w.panel(s, z, width, h, DARK, .035)
                w.panel(s, z+.09, width-.16, h-.18, pane, .066)
                if m.detail or front:
                    w.panel(s, z+h*.49, width-.14, .068, IRON, .094)
                    w.box(s, z-.12, width+.22, .22, .12, SAND, .072)
                if front and floor in (2, 4):
                    w.box(s, z+h, 1.44, .15, .26, SAND, .05)
                    if m.detail:
                        w.box(s, z+h-.05, .28, .19, .39, CREAM, .09)
                        for d in (-.49, .49):
                            w.panel(s+d, z+h+.02, .04, .22, DARK, .15)
                if m.detail and front:
                    for d in (-.59, .59):
                        w.box(s+d, z, .088, .14, h, "614e3d", .052)
                    if (j, floor) in ((0, 5), (4, 3), (2, 2)):
                        w.box(s, z+.02, .84, .48, .45, "b5ada0", .245)
                        for k in range(4):
                            w.panel(s, z+.08+k*.082, .7, .036, DARK, .5)


def shop(m):
    # Dark café joinery surrounds a narrow grille and the door marked 42.
    w = m.wall((-6.025, F), (6.396, F))
    w.box(6.21, .04, 11.68, .14, 3.86, IRON, .055)
    for j, s in enumerate((1.1, 2.49, 3.88, 5.27, 7.05, 8.74, 10.03, 11.32)):
        door = j in (2, 4)
        width = 1.18 if j != 4 else 1.29
        low = 1.81 if j == 0 else .38 if door else .71
        assert width > .16 and low < 2.79
        w.panel(s, low, width, 2.79-low, window("77594a") if j in (1, 3, 6)
                else glass("415052"), .152)
        w.panel(s, 2.94, width, .84, glass("526266"), .152)
        if door:
            w.box(s, .02, width+.1, .52, .12, SAND, .24)
            w.panel(s, .16, width, .16, "b68a54", .16)
            w.box(s+.42, .93, .05, .115, .44, "d7a460", .197)
        if m.detail:
            w.box(s, low-.055, width+.06, .1, .055, "5b5046", .164)
            if j == 4:
                w.panel(s, .4, .07, 2.38, IRON, .18)
                for k in range(4):
                    w.panel(s, .86+k*.49, width, .046, IRON, .19)
            if j == 0:
                for k in range(8):
                    w.box(s-.49+k*.14, .06, .04, .08, 1.59, "514745", .151)
            if j in (1, 3):
                w.box(s, .46, 1.1, .4, .08, "99664a", .41)
                for d in (-.44, .44):
                    w.box(s+d, 0, .052, .31, .46, IRON, .404)
    for s in (6.16, 7.94):
        w.box(s, 0, .36, .44, 3.85, "bfad8e", .19)
        w.box(s, 0, .43, .49, .7, SAND, .21)
        w.box(s, 3.54, .57, .73, .34, CREAM, .34)
        if m.detail:
            w.panel(s, .88, .21, 1.91, CREAM, .44)
            for k in range(4):
                w.box(s, 2.98+k*.14, .31, .41+.08*k, .14, SAND, .26)
    w.box(6.21, 3.88, 11.94, .55, .29, CREAM, .25)
    w.box(6.21, 4.17, 12.12, .68, .11, SAND, .31)


def escape(m):
    # Open ironwork, sloping runs and a continuous front guard.
    def bar(a, b, radius=.026):
        m.wire(a, b, radius, IRON)

    for k in range(5):
        z = 4.81+k*3.32
        deck = metal("423a37")
        if k == 0:
            m.box(.18, F-.59, z-.105, 8.76, 1.24, .105, deck)
        else:
            # Leave a well for the stair arriving from below.
            m.box(-2.62, F-.59, z-.105, 3.16, 1.24, .105, deck)
            m.box(2.61, F-.59, z-.105, 3.9, 1.24, .105, deck)
            for y in (F-.1, F-1.08):
                m.box(-.19, y, z-.105, 1.7, .26, .105, deck)
        for x in (-4.13, 4.49):
            bar((x, F-1.16, z+1), (x, F, z+1), .04)
            bar((x, F, z-.8), (x, F-1.16, z-.06), .04)
        bar((-4.13, F-1.16, z+1), (4.49, F-1.16, z+1), .045)
        n = 44 if m.detail else 10
        for j in range(n+1):
            x = -4.13+8.62*j/n
            bar((x, F-1.16, z), (x, F-1.16, z+1))
        if m.detail:
            bar((-4.13, F-1.16, z+.22), (4.49, F-1.16, z+.22))
            for x in (-3, -1.5, 0, 1.5, 3):
                bar((x, F, z-.74), (x, F-1.16, z-.06), .045)
        if k == 4:
            continue
        for y in (F-.29, F-.97):
            bar((1.53, y, z), (-.98, y, z+3.32), .065)
            bar((1.53, y, z+.92), (-.98, y, z+4.24), .035)
            for t in (0, .5, 1):
                x, h = 1.53-2.51*t, z+3.32*t
                bar((x, y, h), (x, y, h+.92))
        for j in range(1, 14):
            t = j/14
            x, h = 1.53-2.51*t, z+3.32*t
            bar((x, F-.29, h), (x, F-.97, h), .046)


def roof(m):
    for i, a in enumerate(PLAN):
        w = m.wall(a, PLAN[(i+1)%8])
        w.box(w.length/2, 21.3, w.length, .18, .48, brick("945f47"), -.09,
              top="c59b79")
    for z, h, d, tint in ((20.76, .16, .32, DARK), (20.92, .66, .24, "86553f"),
                          (21.58, .21, .69, DARK), (21.79, .18, .79, "a67051")):
        m.box(.18, F-d/2+.02, z, 12.36, d, h, tint)
    for j in range(9):
        x = -5.62+j*1.45
        m.box(x, F-.26, 21, .24, .35, .58, "623d31")
        if m.detail:
            m.box(x, F-.37, 21.38, .34, .48, .2, "946149")
            if j < 8:
                m.box(x+.72, F-.235, 21.17, .23, .1, .21, SAND)
    # CityGML high plane, registered back to the west edge of the stem.
    m.box(1.58, 1.72, 21.3, 4.84, 2.92, 3.5, brick("915b44"), top="82766b")
    m.wall((4, 3.18), (-.84, 3.18)).panel(3.9, 21.3, 1, 2.24, DARK)
    for x, y in ((1.27, -6.5), (-2.62, -4.74), (-2.25, 7.22),
                 (2.46, 8.44), (-2.53, 10.48)):
        m.box(x, y, 21.3, 1.69, 1.8, 1.43, "73584b")
        m.box(x, y, 22.73, 1.83, 1.94, .16, "e7d9bd", top="faf0dd")
    for x, y, z in ((-4.52, -7.35, 21.3), (2.52, 12.44, 21.3),
                        (.37, 1.72, 24.8)):
        m.box(x, y, z, 1.31, 2.25, .17, "635751")
        m.box(x, y, z+.17, 1.1, 2.08, .13, glass("839393"))
        for t in (-.65, 0, .65):
            m.box(x, y+t, z+.3, 1.12, .055, .04, "c1b09b")
    if m.detail:
        for x, y in ((4.4, -7), (-3.5, 4), (-3.27, 12.78)):
            m.column(x, y, 21.3, .31, .71, "ada397", 8)
            m.column(x, y, 22.01, .41, .14, "695e55", 8)


def build(m):
    m.prism(PLAN, 0, 21.3, brick("af805e"), cap="916755")
    apartments(m)
    shop(m)
    escape(m)
    roof(m)
