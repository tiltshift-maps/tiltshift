from art import brick, ashlar, glass, metal, room_window, lit

PLACE = dict(name="186 Joralemon Street", group="building",
             at=[-73.99179723, 40.6924545], angle=0,
             view=[3, 9, 32, 19.55, 24, -169], replace=[[0, 0, 3, 3]])

# Clockwise from the Court Street end of the facade. Keep the two light wells.
PLAN = [(13.449, 11.159), (9.877, -.182), (4.978, .813),
        (1.651, -9.128), (6.056, -10.023), (3.235, -17.822),
        (-6.975, -14.655), (-6.602, -12.818), (-9.273, -12.275),
        (-9.157, -11.703), (-11.172, -11.294), (-10.220, -6.602),
        (-6.775, -7.302), (-6.154, -4.242), (-9.409, -3.581),
        (-7.643, 5.118), (-5.673, 14.829)]
BUFF = brick("caa982")
STONE = ashlar("e0cdb6")
IVORY = ashlar("f4ead9")
IRON = metal("464442")
EDGE = metal("928577")
ROOF = "c4bfaf"


def build(m):
    m.prism(PLAN[::-1], 0, 47.4, brick("aa8066"), cap=ROOF)
    front = m.wall(PLAN[0], PLAN[-1])
    mid = front.length / 2
    # Three facing materials, with the cornice standing above the deck.
    for z, h, tint in [(0, 9.3, STONE), (9.3, 29.6, BUFF), (38.9, 8.5, IVORY)]:
        front.panel(mid, z, front.length, h, tint, .024)

    def course(s, z, w, h, paint, depth):
        front.box(s, z, w, depth+.04, h, paint, (depth-.04)/2)

    def pane(s, z, w, h, out=.13, color="50616a"):
        paint = room_window(color, *front.pt(s, z))
        front.panel(s, z-.09, w+.18, h+.18, IRON, out-.045)
        front.panel(s, z, w, h, paint, out)
        if m.detail:
            front.panel(s, z+h*.53, w, .077, IRON, out+.035)
            course(s, z-.15, w+.29, .13, STONE, out+.11)
            front.panel(s, z+h-.15, w, .15, EDGE, out+.022)

    # Paired shallow segmental arches over three lights each.
    def arch(s, z, w, rise, tint, out):
        for i in range(10):
            a, b = i/5-1, (i+1)/5-1
            x, y = s+a*w/2, s+b*w/2
            u, v = z+rise*(1-a*a), z+rise*(1-b*b)
            m.quad(front.pt(x, u, out), front.pt(y, v, out),
                   front.pt(y, v+.19, out), front.pt(x, u+.19, out), tint)

    for side in (-1, 1):
        s = mid+side*2.82
        front.panel(s, .25, 4.86, 7.46, IRON, .07)
        front.panel(s, 3.88, 4.7, 1.18, metal("789491"), .12)
        for i in (-1, 0, 1):
            x = s+1.56*i
            front.panel(x, .4, 1.47, 3.34, glass("476265"), .16)
            pane(x, 5.32, 1.36, 2.19+.22*(1-abs(i)), .2)
        arch(s, 7.64, 4.9, .44, IRON, .23)
        arch(s, 7.91, 5.01, .45, STONE, .28)
        outer = mid+side*7.58
        pane(outer, 5.45, 1.74, 2.12)
        for j in range(-2, 3):
            front.panel(outer+j*.41, 8.15, .24, .38, "b79e82", .107)
        if side == -1:
            front.panel(outer, .28, 2.85, 3.5, glass("648183"), .14)
        else:
            course(outer, 0, 2.94, 4.02, IRON, .1)
            for j in (-1, 1):
                front.panel(outer+j*.624, .07, 1.17, 2.99, glass("615746"), .17)
                if m.detail:
                    front.panel(outer+j*.13, .83, .05, 1.01, EDGE, .22)
                course(outer+j*1.63, 2.26, .22, 1.08, lit("ffedcb"), .3)
            front.panel(outer, 3.17, 2.48, .67, glass("657277"), .17)
            course(outer, 4.05, 3.35, .24, metal("83888b"), 2.02)
            for j in (-1, 1):
                x = outer+1.37*j
                m.beam(front.pt(x, 4.26, 1.83), front.pt(x, 5.09), .045, EDGE)

    for s in (mid-5.64, mid, mid+5.64):
        course(s, 0, .72, 9.68, STONE, .34)
        course(s, 0, .81, .52, "716861", .38)
        course(s, 9.39, .89, .21, IVORY, .41)
    course(mid, 9.01, 19.3, .21, STONE, .25)

    # Recessed triple groups between broad single-window end piers.
    for k in range(8):
        z = 9.79+3.70*k
        for side in (-1, 1):
            pane(mid+side*7.58, z, 1.86, 2.32)
            for j in (-1, 0, 1):
                s = mid+side*2.82+1.68*j
                pane(s, z, 1.15, 2.39)
                if m.detail and k < 7:
                    front.panel(s, z+2.75, 1.22, .56, brick("bb9068"), .074)
                    front.panel(s, z+2.83, .91, .39, BUFF, .114)
    for side in (-1, 1):
        for j in (-1, 1):
            course(mid+side*2.82+j*.84, 9.28, .31, 29.56, BUFF, .32)
        s = mid+side*2.82
        front.panel(s, 39.16, 4.92, 6.98, IRON, .12)
        for j in (-1, 0, 1):
            x = s+j*1.56
            pane(x, 39.45, 1.29, 2.54, .23)
            pane(x, 43.11, 1.29, 2.72+.23*(1-abs(j)), .23)
            front.panel(x, 42.28, 1.1, .57, metal("736a5e"), .24)
            if m.detail:
                front.panel(x, 42.34, .91, .45, IRON, .28)
        arch(s, 46.04, 5.1, .5, STONE, .32)
        outer = mid+side*7.58
        for z in (39.51, 43.21):
            pane(outer, z, 1.72, 2.44)
        course(outer, 42.14, 1.95, .91, STONE, .28)
        for j in range(-2, 3):
            front.panel(outer+.32*j, 42.27, .11, .54, IVORY, .33)

    course(mid, 38.69, 19.34, .32, STONE, .43)
    course(mid, 47.03, 19.38, .68, IVORY, .39)
    for s in (mid-5.64, mid, mid+5.64):
        course(s, 9.22, .71, 29.53, BUFF, .39)
        course(s, 38.25, 1.04, .79, STONE, .52)
        course(s, 39.04, .78, 9.05, IVORY, .57)
        course(s, 47.69, .58, .75, STONE, .65)
        if m.detail:
            for j in (-1, 1):
                course(s+.24*j, 39.22, .105, 8.26, IVORY, .69)
            for k in range(8):
                course(s, 9.52+k*3.7, .17, 2.98, brick("dfbf92"), .44)
    if m.detail:
        for j in range(39):
            course(mid+(j-19)*.485, 46.79, .19, .34, IVORY, .44)

    # Keep party faces bare. Punch only exposed returns and rear courts.
    for index, n in [(1, 2), (2, 4), (3, 2), (5, 5), (11, 1),
                     (12, 1), (13, 1), (14, 3)]:
        wall = m.wall(PLAN[index+1], PLAN[index])
        for i in range(n):
            x = wall.length*(i+.5)/n
            for k in range(11):
                z = 6.05+k*3.7
                if m.detail:
                    wall.panel(x, z-.09, 1.29, 2.25, "5a4439", .04)
                    wall.box(x, z-.17, 1.4, .22, .11, "bfada0", .08)
                wall.panel(x, z, 1.09, 2.03, room_window("546470", *wall.pt(x, z)), .085)

    # Survey headhouses registered to the west return, with a lower south bay.
    m.prism([PLAN[15], (-8.375, 1.52), (-2.88, .46), (-1.43, 7.39),
             (-6.96, 8.46)], 47.4, 52.3, brick("957762"), cap=ROOF)
    m.prism([PLAN[14], PLAN[13], (-4.87, .89), (-8.375, 1.52)],
            47.4, 50.1, brick("9b7764"), cap="aaa694")
    for i, a in enumerate(PLAN[:-1]):
        if i in (14, 15):
            continue
        wall = m.wall(PLAN[i+1], a)
        wall.box(wall.length/2, 47.4, wall.length-.05, .17, .39, "a48a75", -.1)
    for x, y, z in [(3, 10, 47.4), (7, 3, 47.4), (-4, 4, 52.3), (0, -12, 47.4)]:
        m.box(x, y, z, 1.73, 1.26, .52, metal("95948e"), bottom=False)
        if m.detail or z == 52.3:
            for j in (-1, 1):
                m.column(x+j*.41, y, z+.52, .34, .12, IRON, 8)
