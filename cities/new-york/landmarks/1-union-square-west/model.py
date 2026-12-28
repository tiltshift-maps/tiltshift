"""Robertson's Lincoln Building, seen across East 14th Street."""
from math import cos, sin, pi
from art import ashlar, brick, glass, metal, room_window, standing_seam

PLACE = dict(name="Lincoln Building", at=[-73.99187916, 40.73550913],
             group="building", angle=-29.014, view=[0, 0, 18, 19.45, 62, -14],
             detail=55, replace=[[0, 0, 4, 4]])

# Street lines from BUILDING. Intersect the two party walls with them.
plan = [(-17.831, -7.57), (17.38, -7.57), (17.38, 6.43),
        (16.51, 6.43), (16.54, 7.52), (-4.69, 7.53),
        (-6.22, 7.53), (-6.22, 6.14), (-17.852, 6.14)]
cream, buff, shade = "f3e4cc", "d6c3a9", "a18b76"
iron = metal("393637")


def opening(m, wall, x, z, w, h, pane, arch=False, large=False):
    # Semicircular head on the same room as the rectangular light below.
    r = w / 2
    if arch:
        n = (12 if large else 8) if m.detail else 5
        spring = z + h - r
        wall.arch(x, z, w, h, pane, .085, n)
        if m.detail:
            def point(i, radius, depth):
                a = i * pi / n
                return wall.pt(x + radius*cos(a), spring + radius*sin(a), depth)
            t = .33 if large else .19
            for i in range(n):
                for a, b, depth, paint in (
                    (r, r+.09, .11, iron), (r+.09, r+t, .16, cream if i%2 else buff),
                    (r+t, r+t+.065, .13, shade)):
                    m.quad(point(i, a, depth), point(i, b, depth),
                           point(i+1, b, depth), point(i+1, a, depth), paint)
    else:
        wall.panel(x, z, w, h, pane, .085)
    if large:
        wall.panel(x, z, .13, h, iron, .14)
    if m.detail:
        jamb = h-r if arch else h
        for side in (-1, 1):
            wall.panel(x+side*r, z, .105, jamb, iron, .12)
        wall.panel(x, z+(jamb if large else h*.51), w, .093, iron, .155)
        if not arch:
            wall.panel(x, z+h, w+.15, .12, shade, .12)
        wall.panel(x, z-.10, w+.21, .12, cream, .135)


def elevation(m, wall, count):
    L = wall.length
    pitch = L/count
    east = count == 4
    # Progressively stronger shadows toward the attic loggia.
    for z, h, d in [(5.23,.22,.25), (13.6,.15,.14), (17.57,.26,.31),
                    (21.47,.19,.23), (28.75,.21,.26), (32.85,.42,.57),
                    (36.23,.31,.39)]:
        wall.box(L/2, z, L, d+.05, h, cream, (d-.05)/2)
        if m.detail:
            wall.panel(L/2, z-.17, L, .16, shade, .055)
            wall.box(L/2, z-.09, L, d*.68, .095, buff, d*.29)
    if m.detail:
        for i in range(count*6):
            s = (i+.5)*pitch/6
            wall.box(s, 32.43, .29, .39, .41, buff, .18)
            wall.box(s, 17.38, .19, .21, .19, cream, .105)
        for i in range(count+1):
            s = min(L-.29, max(.29, i*pitch))
            for j in range(9):
                wall.box(s, .15+j*.49, .55, .17, .42, buff, .07)
            for z in (11.14, 26.44):
                wall.box(s, z, .57, .31, .28, cream, .1)

    for i in range(count):
        x = (i+.5)*pitch
        if east and i == 3:
            opening(m, wall, x, .08, 2.36, 4.23, glass("323334"), True, True)
            for side in (-1, 1):
                m.column(*wall.xy(x+side*1.36,.12), .1, .16, 3.04, buff, 7)
        else:
            w = pitch - (1.73 if not east and i == 0 else .98)
            wall.panel(x, .06, w+.26, 4.43, iron, .07)
            wall.panel(x, .33, w, 2.94, glass("426070"), .12)
            wall.panel(x, 3.48, w, .83, "283644", .12)
            wall.box(x, 4.48, w+.37, .42, .19, iron, .17)
            if m.detail:
                for side in (-1, 1):
                    wall.panel(x+side*w*.22, .33, .09, 2.94, iron, .17)
                wall.panel(x, 2.57, w, .09, iron, .17)
        for floor, (z,h) in enumerate([(5.86,3.29),(10.14,3.01),(14.04,3.02),
                                       (18.21,2.88),(22.02,2.56),(25.21,3.12),
                                       (29.36,2.65),(33.73,1.97)], 2):
            color = ("455560","52636c","3d4e58")[(floor+i)%3]
            pane = room_window(color, *wall.pt(x,z))
            if floor in (3,7):
                opening(m, wall, x, z, pitch*.736, h, pane, True, True)
                if m.detail:
                    wall.panel(x, z-.66, pitch*.64, .39, buff, .045)
                    wall.panel(x, z-.59, pitch*.59, .25, "e5d6bf", .08)
                continue
            num = 3 if floor == 9 else 2
            step = pitch * (.285 if num == 3 else .404)
            for j in range(num):
                s = x+(j-(num-1)/2)*step
                opening(m, wall, s, z, step*.776, h, pane, floor in (4,8))
            if m.detail and floor in (2,4,6):
                wall.box(x, z, .19, .2, h-.61, buff, .085)
                wall.box(x, z+h-.63, .39, .3, .22, cream, .105)


def build(m):
    for z, top, paint in [(0,5.4,ashlar("c9b69e")), (5.4,13.67,"e1d2bb"),
                          (13.67,17.7,ashlar("d5c4ad")), (17.7,28.87,brick("e6d6bd")),
                          (28.87,33.1,"d2bb9d"), (33.1,36.32,"e4d4bc")]:
        m.prism(plan, z, top, paint, "747575" if top == 36.32 else False)
    elevation(m, m.wall(plan[0],plan[1]), 7)
    elevation(m, m.wall(plan[1],plan[2]), 4)
    for x,y in (plan[1], (17.38,6.06)):
        m.column(x,y,5.42,.15,11.54,cream,8)
        m.column(x,y,16.96,.15,.52,buff,8,.35)
    if m.detail:
        m.column(*plan[1],27.82,.16,.93,buff,8,.46)
        m.box(*plan[1],28.75,.86,.86,.23,cream)

    # L-shaped coping and metal apron framing the inner roof.
    for a,b in zip(plan, plan[1:]+plan[:1]):
        wall = m.wall(a,b)
        wall.box(wall.length/2,36.32,wall.length,.25,.38,buff,-.13)
    m.quad((-17.82,-7.29,36.42),(17.1,-7.29,36.42),(14.7,-4.89,37.12),
           (-17.82,-4.89,37.12),standing_seam("978b7f"))
    m.quad((17.1,-7.29,36.42),(17.1,6.1,36.42),(14.7,6.1,37.12),
           (14.7,-4.89,37.12),standing_seam("978b7f"))
    m.box(-1.56,-4.75,36.32,32.53,.3,.81,cream)
    m.box(14.56,.62,36.32,.3,10.99,.81,cream)
    m.box(9.35,6.09,36.32,4.51,2.79,4.73,brick("997865"))
    m.box(9.35,6.09,41.05,4.53,2.8,.25,"736b64")
    m.box(-1.65,3.43,36.32,14.8,2.16,1.26,metal("63666a"))
    for j in range(6):
        m.box(-8+j*2.54,3.43,37.58,2.28,1.94,.14,metal("989a98"))
    if m.detail:
        for j in range(3):
            m.box(-5+j*4,.44,36.32,1.74,1.17,.59,"aca699")
            m.column(-5+j*4,.44,36.91,.45,.1,iron,10)
        m.box(9.35,4.67,37.2,2.7,.1,1.4,iron)
