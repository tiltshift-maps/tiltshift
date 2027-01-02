"""Spring and Wooster. Local x goes along Spring toward Greene."""
from math import cos, sin, pi
from art import ashlar, circle, brick, glass, metal, room_window

PLACE = dict(name="139 Spring Street", at=[-74.0008281, 40.72426758],
             group="building", angle=-32.405, replace=[[0, 0, 3, 3]],
             view=[-1, -2, 14, 19.72, 59, 67])

W, E, S, N = -7.835, 8.014, -14.922, 15.422
plan = [(W, S), (E, S), (E, 13.875), (2.731, 13.875), (2.731, N), (W, N)]
cream = "ecdfc9"
stone = ashlar("d8cbb6")
lip = "c6b59f"
iron = metal("363538")
rail = metal("887969")
roof = "cbc6bc"


def arch(m, wall, x, z, r, band, paint, out):
    n = 16 if m.detail else 8
    def point(i, radius):
        a = pi*i/n
        return wall.pt(x+radius*cos(a), z+radius*sin(a), out)
    for i in range(n):
        m.quad(point(i, r), point(i, r+band), point(i+1, r+band),
               point(i+1, r), paint)


def shop(m, wall, front):
    length = wall.length
    end = length-2.85 if front else length
    bays = 5 if front else 7
    pitch = (end-1.1)/bays
    wall.panel(end/2, .02, end, 4.79, iron, .05)
    for i in range(bays):
        x = .55+(i+.5)*pitch
        door = i == (2 if front else 4)
        width = pitch-.25 if front else pitch-.92
        z = .12 if door else .67
        wall.panel(x, z, width, 4.16-z, room_window("455153", *wall.pt(x, z)), .1)
        if door or not front:
            wall.panel(x, z, .13, 4.16-z, iron, .16)
        if m.detail:
            wall.panel(x, 3.57, width, .12, iron, .17)
            wall.panel(x, 3.72, width-.19, .33, "b9b6a7", .18)
            if door:
                for d in [-.17, .17]:
                    wall.panel(x+d, 1.1, .055, .65, "bfaa83", .22)
    for i in ([0] if front else range(bays+1)):
        x = .55+i*pitch
        width = 1.08 if i in (0, bays) else .88
        wall.box(x, .03, width, .38, 4.56, stone, .09)
        if m.detail:
            for j in range(8):
                wall.box(x, .42+.49*j, width-.02, .21, .4, cream, .235)
    if front:
        x = length-1.45
        wall.box(x, .01, 2.84, .38, 4.59, lip, .08)
        wall.arch(x, .04, 1.88, 3.62, "44352d", .32)
        arch(m, wall, x, 2.72, .97, .27, cream, .36)
        for sign in [-1, 1]:
            wall.box(x+sign*1.12, 0, .32, .48, 2.75, stone, .19)
            wall.panel(x+sign*.43, .35, .69, 1.96, "795641", .37)
            if m.detail:
                wall.panel(x+sign*1.04, 3.96, .38, .38, cream, .33)


def facade(m, wall, front):
    shop(m, wall, front)
    length = wall.length
    groups, count = (3, 3) if front else (7, 2)
    span = (length-.78)/groups
    # Continuous courses separate the three distinct window orders.
    for z, h, reach, color in [
            (4.61, .38, .38, cream), (8.46, .21, .31, cream),
            (11.83, .32, .35, cream), (22.14, .26, .36, cream),
            (26.78, .42, .32, lip), (27.2, .47, .51, stone),
            (27.67, .33, .77, cream)]:
        # Return the Spring mouldings around the projecting corner.
        extra = reach if front else 0
        wall.box((length-extra)/2, z, length+extra, reach+.08, h, color, (reach-.08)/2)
        if m.detail:
            wall.box((length-extra)/2, z-.1, length+extra, reach+.14, .1, lip, reach/2)
    for g in range(groups):
        x = .39+(g+.5)*span
        w = span-(1.02 if front else .84)
        for f, (z, h) in enumerate([(5.21, 2.93), (8.95, 2.55), (12.52, 2.55),
                                    (15.86, 2.55), (19.2, 2.55), (22.58, 2.88)]):
            num = 2 if f == 0 else count
            step = w/num
            if f == 5:
                r = w*.5
                spring = z+h-r
                wall.arch(x, z, w, h, iron, .06)
                arch(m, wall, x, spring, r, .24, cream, .15)
                if m.detail:
                    arch(m, wall, x, spring, r+.24, .075, lip, .16)
            elif f or front:
                wall.panel(x, z-.07, w+.1, h+.14, "675f57", .05)
            for j in range(num):
                s = x+(j-(num-1)*.5)*step
                pw = step-(.45 if not f else .26)
                ph = h-(.81 if f == 5 and (num == 2 or j != 1) else .14)
                pane = room_window("52636a", *wall.pt(s, z))
                wall.panel(s, z, pw, ph, pane, .11)
                if m.detail:
                    wall.panel(s, z+ph*.54, pw, .086, iron, .155)
                    for side in (-1, 1):
                        wall.panel(s+side*pw/2, z, .07, ph, iron, .16)
                if j and (front or f):
                    wall.panel(s-step/2, z-.04, .21, ph+.09, cream, .18)
            if m.detail and 0 < f < 5:
                wall.box(x, z-.19, w+.27, .26, .15, cream, .09)
                wall.panel(x, z+h+.09, w, .15, lip, .08)
        if m.detail:
            for j in range(5):
                s = x+span*(j-2)/5
                wall.box(s, 27.02, .24, .49, .56, cream, .26)
                arch(m, wall, s, 26.08, span*.09, .085, lip, .12)
    for i in range(groups+1):
        x = .39+i*span
        wall.box(x, 12.15, .72, .24, 9.99, stone, .045)
        if m.detail:
            for z in (12.22, 20.99, 21.47, 21.88):
                wall.box(x, z, .84, .36, .145, cream, .1)
            for j in range(6):
                wall.panel(x, 5.13+j*.54, .75, .25, lip, .13)


def escape(m):
    for i, z in enumerate([5.06, 8.81, 12.36, 15.7, 19.04, 22.48]):
        m.box(.09, S-.76, z, 3.42, 1.58, .13, rail)
        m.box(.09, S-1.49, z+1.06, 3.42, .09, .09, rail)
        n = 16 if m.detail else 4
        for j in range(n+1):
            m.box(-1.57+3.32*j/n, S-1.49, z+.13, .055, .065, .93, rail)
        for x in (-1.57, 1.75):
            m.box(x, S-.74, z+1.06, .08, 1.48, .09, rail)
        if i:
            for d in (1.22, .54):
                m.beam((-1.23, S-d, prev+.08), (1.41, S-d, z+.08), .078, rail, 4)
            if m.detail:
                for j in range(1, 14):
                    m.box(-1.23+2.64*j/14, S-.88, prev+(z-prev)*j/14,
                          .23, .76, .075, rail)
        prev = z


def rooftop(m):
    # CityGML rooftop enclosure and rear corner block, registered to the lot.
    m.prism([(5.06, -9.6), (E, -9.6), (E, -3.39), (4.02, -3.39),
             (4.02, -5.84), (5.06, -5.84)], 28, 31.9, stone, cap=roof)
    m.box(W+1.47, N-1.45, 28, 2.94, 2.9, 2.7, brick("af9681"), top=roof)
    for y, d in [(-7.6, 1.96), (-2.89, 2.84)]:
        m.box(.15, y, 28, 2.2, d, .34, iron)
        m.box(.15, y, 28.34, 1.94, d-.26, .13, glass("9daca9"))
    # Interpret the transverse raised return as plant and tank together.
    m.box(-.43, 7.85, 28, 9.06, 3.4, .52, "988f84")
    for x in (-4, 3.12):
        m.box(x, 7.85, 28.52, 1.66, 2.75, 1.24, metal("ada89e"))
        if m.detail:
            for y in (7.21, 8.49):
                m.column(x, y, 29.76, .5, .13, iron, 10)
    n = 16 if m.detail else 10
    m.column(-.43, 7.85, 28.52, 1.67, 3.1, "91745b", n, cap=False)
    m.column(-.43, 7.85, 31.62, 1.79, .58, metal("a5aaa5"), n, upper=.09)
    outer = circle(-.43, 7.85, 1.79, n)
    inner = circle(-.43, 7.85, 1.67, n)
    for i in range(n):
        m.quad((*outer[i], 31.62), (*outer[i-1], 31.62),
               (*inner[i-1], 31.62), (*inner[i], 31.62), iron)
    if m.detail:
        for z in (28.59, 29.24, 30.19, 31.23, 31.53):
            m.column(-.43, 7.85, z, 1.715, .074, iron, n, cap=False)
        for x in (-5.9, -4.9, -3.9):
            m.box(x, -11, 28, .62, .72, .55, "aea99e")


def build(m):
    m.prism(plan, 0, 28, brick("ddcfbc"), cap=roof, bottom=True)
    facade(m, m.wall(plan[0], plan[1]), True)
    facade(m, m.wall(plan[-1], plan[0]), False)
    escape(m)
    rooftop(m)
