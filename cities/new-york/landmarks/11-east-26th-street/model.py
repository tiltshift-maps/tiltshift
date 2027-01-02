from math import cos, sin, tau
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="11 East 26th Street – West Building",
             at=[-73.98722489, 40.74345188], angle=-29.07,
             group="building", replace=[[0, 0, 5, 6]],
             view=[0, -13, 43, 18.25, 60, 48])

# +y toward 27th Street. West ends follow the built Grand Madison.
F, R = -29.337, 28.8
plan = [(-8.834, F), (9.054, F), (9.059, -7.652), (4.61, -7.654),
        (4.614, 7.404), (9.063, 7.407), (9.067, R), (-8.935, R),
        (-8.889, 2.105), (-5.584, 2.101), (-5.582, -12.989), (-8.862, -12.985)]
stone = ashlar("e6d8c2")
trim = "f7ebd4"
shadow = "998371"
iron = metal("384047")
sash = "343b40"
buff = brick("ab886d")
deck = "bbaea1"
bays = [-6.8, -4.63, -3.03, -.7, .9, 3.23, 4.83, 7]
piers = [-8, -5.72, -1.86, 2.06, 5.92, 8.2]


def pointed(m, x, z, width, rise, out, paint):
    m.tri((x-width/2, F-out, z), (x+width/2, F-out, z),
          (x, F-out, z+rise), paint)


def tracery(m, x, z, r):
    # A circular surround with four small inward cusps.
    def loop(cx, cz, radius, count, start, sweep, depth):
        def at(i, size):
            t = start + sweep*i/count
            return (cx+size*cos(t), F-depth, cz+size*sin(t))
        for j in range(count):
            m.quad(at(j, radius), at(j+1, radius), at(j+1, radius-.09),
                   at(j, radius-.09), trim)
    loop(x, z, r, 16, 0, tau, .27)
    for i in range(4):
        t = i*tau/4
        loop(x+.41*r*cos(t), z+.41*r*sin(t), .44*r, 6, t-1.92, 3.84, .31)


def lobby(m, w):
    for x in (-6.95, 7.15):
        w.arch(x, 0, 2.48, 5.36, shadow, .07)
        w.arch(x, 0, 2.14, 5.05, iron, .11)
        w.arch(x, .14, 1.87, 4.73, room_window("476071", x, F, .14), .15)
        if m.detail:
            w.panel(x, .1, .1, 4.8, iron, .2)
            w.panel(x, 2.76, 2, .12, iron, .2)
            pointed(m, x, 4, 2.24, 1.25, .23, iron)
            pointed(m, x, 4, 1.94, 1, .25, glass("516470"))
    w.panel(.1, 0, 11.05, 5, iron, .09)
    for x in (-3.53, .1, 3.73):
        w.panel(x, .16, 3.38, 4.65, room_window("618799", x, F, .16), .14)
        if m.detail:
            for dx in (-.58, .58):
                w.panel(x+dx, .16, .065, 4.65, iron, .19)
            w.panel(x, 3.52, 3.45, .13, iron, .2)
            w.panel(x, 4.19, 3.45, .08, iron, .2)
    w.box(.1, 3.17, 4.55, 2.1, .17, iron, .96)
    for x in (-1.37, .1, 1.57):
        w.box(x, 0, .13, .43, 3.17, metal("977559"), .25)
    for x in piers:
        w.box(x, 0, .52, .34, 6.2, stone, .06)
        w.box(x, 0, .56, .4, 1.36, "504940", .08)
        pointed(m, x, 6.2, .52, .86, .23, stone)


def park(m):
    w = m.wall((0, F), (1, F))
    w.panel(.1, 0, 17.84, 14.2, stone, .04)
    lobby(m, w)
    for x in piers:
        w.box(x, 14.2, .83, .26, 50, buff, .04)
        for z, h in ((13.95, 1.53), (64.2, 5.22)):
            w.box(x, z, .93, .44, h, stone, .11)
            pointed(m, x, z+h, .93, 1.29, .34, trim)
            if m.detail:
                for dx in (-.22, 0, .22):
                    w.panel(x+dx, z+.12, .08, h-.24, shadow, .37)
        for z in (18.42, 29.66):
            w.box(x, z, .88, .35, .32, trim, .09)
        w.box(x, 69.42, .51, .4, 16.85, stone, .1)
        pointed(m, x, 86.27, .51, .48, .31, trim)
    w.panel(.1, 81.05, 16.65, 2.65, stone, .06)
    for z, h, d in ((5.1,.38,.36), (14,.31,.44), (69.42,.54,.68),
                    (81.03,.22,.38), (83.49,.36,.5), (85.82,.24,.5)):
        w.box(.1, z, 17.73, d, h, stone, .14)
    for i, x in enumerate(bays):
        w.box(x, 83.7, 1.51, .18, 2.12, glass("52646a"), -.02)
        if m.detail:
            tracery(m, x, 84.82, .87)
            w.arch(x, 81.48, 1.34, 1.84, shadow, .1)
            w.arch(x, 81.48, 1.13, 1.68, trim, .15)
            w.panel(x, 81.78, .37, .58, stone, .2)
        for j in range(20):
            z = 6.05 + j*3.79
            h = 2.86 if j < 2 else 2.56
            col = ("415967", "557080", "496479")[(i+2*j)%3]
            pane = room_window(col, x, F, z)
            if m.detail:
                w.panel(x, z-.11, 1.49, h+.23, sash, .08)
                w.panel(x, z+1.25, 1.4, .09, sash, .18)
                w.panel(x, z-.16, 1.5, .11, shadow, .14)
            w.panel(x, z, 1.28, h, pane, .125)
            if j >= 17:
                w.panel(x, z-.94, 1.52, .77, stone, .13)
                if m.detail:
                    for dx in (-.48, 0, .48):
                        pointed(m, x+dx, z-.72, .36, .39, .22, shadow)
                    for dx in (-.734, .734):
                        w.panel(x+dx, z-.18, .11, 3.1, trim, .21)
    for x in (-3.83, .1, 4.03):
        w.panel(x, 8.99, 3.06, .76, iron, .09)
        if m.detail:
            for dx in (-1, 0, 1):
                w.panel(x+dx, 9.07, .86, .58, "606061", .14)


def returns(m):
    # Leave party surfaces blind. Open the west wall above the adjoining cornice.
    for index, n, first in ((6,8,0), (7,9,12), (11,5,12), (9,5,0),
                            (3,5,0), (2,1,0), (4,1,0), (1,2,0)):
        w = m.wall(plan[index], plan[(index+1)%12])
        length = 5.44 if index == 1 else w.length
        start = w.length-length
        for i in range(n):
            s = start + length*(i+.5)/n
            for j in range(first, 20):
                z = 6.05+j*3.79
                if m.detail:
                    w.panel(s, z-.12, 1.59, 2.73, "645246", .045)
                    w.panel(s, z+1.15, 1.42, .095, sash, .14)
                w.panel(s, z, 1.38, 2.44, room_window("536e7c", *w.pt(s,z)), .09)
        if index == 6:
            w.box(9, 0, 17.85, .16, 5.5, stone)
            for s in (3, 8.98, 15):
                w.panel(s, 0, 4.34, 4.47, iron, .14)
                if m.detail:
                    for k in range(9):
                        w.panel(s, .4+k*.41, 4.22, .09, "727372", .21)
            for z in (5.4, 13.6, 69.42, 83.38):
                w.box(9, z, 17.9, .46, .32, stone, .11)


def roof(m):
    for i in range(1, 12):
        w = m.wall(plan[i], plan[(i+1)%12])
        w.box(w.length/2, 83.7, w.length, .23, .81, stone, -.12)
    # Retreat the glass end of the park wing to leave an open terrace.
    m.box(5.48, -19.66, 83.7, 6.86, 11.1, 3.96, glass("638394"), bottom=False)
    m.box(5.48, -19.66, 87.66, 7.04, 11.39, .24, stone)
    m.box(6.78, -12.55, 83.7, 4.4, 3.12, 4.2, stone, bottom=False)
    m.box(.07, -3.12, 83.7, 8.96, 12.14, 3.45, iron, bottom=False)
    m.box(.07, -3.12, 87.15, 9.11, 12.29, .25, "9b9990")
    m.box(-7.16, 4.92, 83.7, 3, 5.19, 3.1, stone, bottom=False)
    m.box(5.6, 13.96, 83.7, 6.64, 2.94, 8.1, brick("977662"), bottom=False)
    m.prism([(2.3,15.43),(8.92,15.43),(8.92,25.8),(6.06,25.8),
             (5.23,25.2),(5.23,20.96),(2.3,20.96)], 83.7, 87.3, stone, "958e83")
    if m.detail:
        for j in range(8):
            m.box(2, -24.96+j*1.49, 83.7, .13, .1, 4, iron)
            m.box(.07, -8.48+j*1.52, 87.4, 8.93, .12, .13, "666568")
        for x in (3.1,4.8,6.5,8.2):
            m.box(x,-25.25,83.7,.09,.13,4,iron)
        for y in (-22,-16,10,19):
            m.box(-7.94,y,83.7,.94,4,.51,shadow)
            for dy in (-1.36,0,1.36):
                m.column(-7.94,y+dy,84.21,.48,1.35,"516344",6,upper=.08)
        for x in (3.8, 6.1):
            m.box(x,18,87.3,1.96,3.7,.91,iron)
            for y in (17.15,18.85):
                m.column(x,y,88.21,.72,.12,"9a9b95",10)
        for i in range(5):
            m.box(5.61,12.43,88.2+i*.5,5.83,.16,.24,iron)


def build(m):
    m.prism(plan, 0, 83.7, buff, deck)
    park(m)
    returns(m)
    roof(m)
