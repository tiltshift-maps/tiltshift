"""Irving Plaza, with the ballroom behind the corner bays."""
from art import glass, metal, room_window, lit

PLACE = dict(name="Irving Plaza", at=[-73.98845796, 40.73492628],
             angle=-28.46, group="building", replace=[[0, 0, 3, 3]],
             view=[13, 0, 7.2, 20.16, 36, -19], frame=320, detail=50)

# Building axes along East 15th and Irving, respectively.
PLAN = [(-15.60, -9.787), (15.818, -9.782), (15.814, 9.603),
        (-7.917, 9.599), (-7.917, 10.331), (-15.60, 10.33)]
STONE = "e4dacc"
IRON = metal("30313a")
ZINC = metal("abb2b5")
BRASS = metal("b99568")


def sash(m, wall, s, z, h, i):
    w = 1.06
    tint = room_window(("536471", "445768", "61717a")[i % 3], *wall.pt(s, z))
    wall.panel(s, z, w, h, IRON, .045)
    wall.panel(s, z+.08, w-.16, h-.16, tint, .085)
    if m.detail:
        wall.box(s, z-.10, w+.24, .27, .12, STONE, .095)
        wall.box(s, z+h, w+.20, .22, .19, STONE, .07)
        wall.panel(s, z+h*.52, w-.10, .06, IRON, .13)
        for dx in (-.5, .5):
            wall.box(s+dx, z+.04, .06, .15, h-.08, "59433c", .06)
    else:
        wall.panel(s, z-.10, w+.24, .12, STONE, .12)
        wall.panel(s, z+h, w+.20, .19, STONE, .12)


def shop(m, wall, s, width, count, sill, doors=False):
    step = width/count
    assert step > .2 and .04 <= sill < 2.4
    wall.box(s, sill, width, .22, 2.75-sill, IRON, .11)
    for i in range(count):
        mid = s-width/2+(i+.5)*step
        wall.panel(mid, sill+.11, step-.12, 2.53-sill,
                   room_window("344956", *wall.pt(mid, sill)), .265)
        if m.detail:
            wall.panel(mid, 2.17, step-.06, .07, IRON, .31)
            if doors:
                wall.panel(mid, .14, step-.08, .18, BRASS, .32)
                wall.box(mid+(.29 if i%2 == 0 else -.29), .87,
                         .05, .14, .57, BRASS, .29)
    if m.detail:
        for i in range(count+1):
            wall.box(s-width/2+i*step, sill+.03, .07, .13, 2.67-sill,
                     BRASS if doors else "49454a", .235)


def entrance(m, w):
    # Pale double-height blank with the suspended, unlettered marquee.
    w.panel(12.89, 3.5, 12.98, 7.22, "eee6d9", .045)
    w.panel(12.82, .01, 12.84, 3.49, "22232c", .065)
    s = 10.31
    shop(m, w, s, 4.13, 4, .06, True)
    w.box(s, 2.82, 4.47, .43, .64, "f5ebce", .2)
    w.box(s, 3.51, 4.84, 3.73, .91, "c52438", 1.85, top="784043")
    for z in (3.46, 4.42):
        w.box(s, z, 4.94, 3.80, .07, ZINC, 1.88)
    for sign in (-1, 1):
        w.box(s+sign*2.39, 4.53, .15, .24, 3.77, "934e4d", .1)
        m.beam(w.pt(s+sign*2.37, 7.51, .12),
               w.pt(s+sign*2.18, 4.46, 3.34), .032, IRON)
    w.box(s, 8.3, 4.93, .25, .15, "934e4d", .1)
    w.box(7.58, 1.18, .86, .25, 1.18, IRON, .12)
    w.panel(7.58, 1.27, .7, 1, glass("514759"), .29)
    # Roller grille beside the entrance
    w.box(15.98, .04, 5.62, .19, 2.89, glass("33404a"), .11)
    w.box(15.98, 2.93, 5.87, .53, .44, IRON, .25)
    if m.detail:
        for j in range(21):
            w.panel(15.98, .12+.132*j, 5.6, .043, ZINC, .26)
        for j in range(4):
            w.panel(s, 2.94+.128*j, 4.45, .032, "826b56", .46)
        for j in range(13):
            m.box(*w.xy(s-2.19+j*.365, 3.73), 3.76, .12, .08, .08, lit("ffc87e"))
        for j in range(7):
            w.box(s, 3.42, 4.63, .08, .055, "e1ccb1", .42+j*.49)


def roof(m):
    # Raised volume translated with the CityGML outline.
    m.box(10.46, -.22, 14.5, 3.57, 6.33, 3.9, "857a71", top="b6b2a4")
    m.box(10.46, -.22, 18.19, 3.73, 6.48, .18, ZINC)
    m.box(10.25, -3.4, 14.57, 1.1, .14, 2.25, IRON)
    for i in range(2):
        m.box(12.26, .1+i*1.18, 15.23, .15, .9, 1.3, IRON)
    # Paired bent ducts, low return and packaged plant
    for i in range(2):
        x, y = 7.35-i*1.16, -7.93+i*1.28
        m.box(x, (8.05+y)/2, 14.51, .94, 8.05-y, 1.14, ZINC)
        m.box((x-.47+2)/2, y+.47, 14.51, x-.47-2, .94, 1.14, ZINC)
        if m.detail:
            for j in range(7):
                m.box(x, y+1.25+j*2, 14.62, 1.03, .07, 1.08, "747e84")
    m.box(-.73, 3.34, 14.51, 1.28, 8.7, 1.04, ZINC)
    m.box(.96, -.44, 14.51, 2.1, 1.14, 1.04, ZINC)
    for x,y,w,d in [(1,-4.05,4.65,2.18), (.69,1.03,2.1,1.84), (-3,-5.8,1.55,1.5)]:
        m.box(x, y, 14.52, w+.22, d+.22, .36, IRON)
        m.box(x, y, 14.88, w, d, 1.25, "a4a19a", top="d3cec2")
        for dx in ([-1.36, 0, 1.36] if w>3 else [0]):
            m.column(x+dx, y, 16.13, .54, .09, IRON, 12 if m.detail else 8)
            if m.detail:
                m.column(x+dx, y, 16.22, .17, .06, ZINC, 8)
        if m.detail:
            for j in range(5):
                m.box(x, y-d/2, 15.05+j*.17, w-.22, .12, .08, "54595a")


def build(m):
    m.prism(PLAN, 0, 14.6, "aa5f50", cap="575458")
    south, east = m.wall(*PLAN[:2]), m.wall(*PLAN[1:3])
    for wall in (south, east):
        for z, h, d in [(10.66,.19,.24), (14.14,.29,.26), (14.43,.27,.39)]:
            wall.box(wall.length/2, z, wall.length, d, h, STONE, d/2)
        span = 6.4 if wall is east else wall.length
        wall.panel(span/2, .02, span, 3.54, "423c3d", .03)
    for i in range(9):
        sash(m, east, 1.12+2.15*i, 11.23, 2.09, i)
    for i in range(3):
        sash(m, south, 30.15-3.16*i, 11.23, 2.09, i)
    for wall, bays, plate in [(east, [1.12,5.42], 3.29),
                              (south, [27,30.15], 28.57)]:
        for i,s in enumerate(bays):
            sash(m, wall, s, 4.55, 1.64, i)
            sash(m, wall, s, 7.57, 2.02, i+2)
        wall.box(plate, 4.49, .91, .14, 5.85, "353845", .09)
    entrance(m, east)
    shop(m, east, 1.48, 1.94, 2, .08, True)
    shop(m, east, 4.52, 3.32, 3, .48)
    shop(m, south, 27.69, 5.5, 5, .71)
    for wall, s, span in [(east, 3.2, 6.4), (south, 25.45, 11.92)]:
        wall.box(s, 3.02, span, .48, .5, IRON, .22)
        wall.box(s, 3.52, span, .55, .12, "706260", .25)
    # Side door and service exits beneath the blind hall wall.
    shop(m, south, 21.51, 2.12, 2, .07, True)
    for s in (3.12, 10.28, 16.56):
        south.box(s, .02, 2.61, .19, 2.93, IRON, .09)
        for dx in (-.59,.59):
            south.panel(s+dx, .1, 1.11, 2.66, "625251", .23)
            if m.detail:
                south.box(s+dx, 1.16, .95, .14, .08, ZINC, .22)
        south.box(s, 2.95, 2.82, .53, .14, "877b70", .24)
    if m.detail:
        for s in (27,30.15):
            south.box(s, 7.61, .83, .56, .5, "c2bcb1", .26)
            south.panel(s, 7.69, .68, .32, IRON, .58)
        for s in (1, 7.2, 13.44, 18.7):
            south.box(s, .1, .13, .2, 13.98, "794839", .08)
    roof(m)
