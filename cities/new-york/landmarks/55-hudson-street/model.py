"""Hudson, Jay and Staple Streets, former American Express warehouse."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="55 Hudson Street", at=[-74.00931712, 40.71775307],
             angle=-8.97, group="building", replace=[[0, 0, 4, 4]],
             view=[0, 0, 18.8, 19.02, 46, -139])

X, Y = 15.09, 15.748
red = brick("a85d4c")
deep = brick("884436")
trim = "bd7458"
iron = metal("424441")
shadow = "482e29"
stone = "927c6b"


def arch(m, w, s, z, r, rise, paint, offset, rim=0):
    n = 12 if m.detail else 6
    def arc(i, d):
        a = pi*i/n
        return w.pt(s+(r+d)*cos(a), z+(rise+d)*sin(a), offset)
    for i in range(n):
        if rim:
            m.quad(arc(i, 0), arc(i, rim), arc(i+1, rim), arc(i+1, 0), paint)
        else:
            m.tri(w.pt(s, z, offset), arc(i, 0), arc(i+1, 0), paint)


def sash(m, w, s, z, width, h, curve=0, split=True):
    pane = room_window("516268", *w.pt(s, z))
    if m.detail:
        w.panel(s, z-.1, width+.29, h+.1, shadow, .058)
    w.panel(s, z, width, h, pane, .092)
    if curve:
        arch(m, w, s, z+h, width/2, curve, pane, .092)
        arch(m, w, s, z+h, width/2, curve, shadow, .11, .14)
    if m.detail:
        if split:
            w.panel(s, z, .105, h+curve, iron, .135)
        w.panel(s, z+h*.57, width, .095, iron, .14)
        if curve:
            w.panel(s, z+h-.065, width, .095, iron, .14)
        w.box(s, z-.18, width+.38, .31, .13, stone, .095)


def avenue(m, w, hudson):
    L = w.length
    mid, step = L/2, L/6
    def course(z, h, depth, color):
        w.box(mid, z, L, depth, h, color, depth/2)
    course(0, .98, .12, iron)
    course(4.55, .26, .27, stone)
    course(8.65, .58, .29, metal("64615a"))
    course(12.31, .31, .39, deep)
    course(25.92, .2, .31, trim)
    course(29.34, .26, .34, trim)
    course(36.06, .42, .37, deep)
    course(36.48, .28, .62, stone)
    if m.detail:
        for j in range(1, 20):
            w.panel(mid, .58+j*.4, L, .046, "633a32", .031)
        for z in (4.81, 9.23, 12.62, 29.6, 36.76):
            course(z, .11, .42, "d49472")
        for j in range(54):
            w.box((j+.5)*L/54, 35.77, .23, .26, .31, trim, .17)
        for j in range(34):
            w.panel((j+.5)*L/34, 36.97, .56, .37, deep, .048)

    # The paired portals on Hudson occupy the middle of the loading base.
    for i in range(7):
        s = (i+.5)*L/7
        entry = (hudson and i in (1, 2)) or (not hudson and i == 4)
        if entry:
            w.panel(s, .04, 2.98, 4.39, "241f20", .15)
            w.panel(s, .52, 2.16, 2.95, glass("37464b"), .18)
            w.panel(s, .51, .14, 3, iron, .21)
            w.box(s, 4.12, 3.22, .53, .21, iron, .29)
            if m.detail:
                for j in range(3):
                    w.box(s, .15*j, 2.76, .92-.28*j, .15, stone, .49-.14*j)
        else:
            sash(m, w, s, 1.06, 2.66, 3.17)
        sash(m, w, s, 5.09, 2.03, 2.93)
        if m.detail:
            for k in range(-4, 5):
                a = s+k*.265
                w.model.quad(w.pt(a-.12, 8.04, .07), w.pt(a+.12, 8.04, .07),
                             w.pt(a+.13+k*.055, 8.61, .07),
                             w.pt(a-.13+k*.055, 8.61, .07), trim)
    for i in range(6):
        s = (i+.5)*step
        inner = 0 < i < 5
        if inner:
            w.panel(s, 12.72, 3.13, 11.35, deep, .028)
            arch(m, w, s, 24.07, 1.565, 1.565, deep, .028)
            arch(m, w, s, 24.07, 1.56, 1.56, trim, .245, .32)
            if m.detail:
                arch(m, w, s, 24.07, 1.51, 1.51, shadow, .19, .085)
                arch(m, w, s, 24.07, 1.88, 1.88, deep, .29, .12)
                for d in (-1, 1):
                    w.box(s+d*1.73, 12.73, .32, .24, 11.32, red, .13)
                    w.box(s+d*1.73, 23.86, .6, .4, .24, trim, .21)
        for j in range(3):
            z = 13.11+j*3.37
            sash(m, w, s, z, 2.06, 2.45)
            if m.detail:
                w.box(s, z+2.46, 2.56, .27, .17, deep, .12)
        sash(m, w, s, 23.18, 2.08, .92 if inner else 2.18, 1.04 if inner else 0)
        for d in (-1, 1):
            a = s+d*.94
            sash(m, w, a, 9.56, 1.29, 2.36, split=False)
            if inner:
                sash(m, w, a, 26.72, 1.19, 1.93, split=False)
            sash(m, w, a, 30.02, 1.25, 2.12, split=False)
            sash(m, w, a, 32.88, 1.25, 1.98, .65, False)
            arch(m, w, a, 34.86, .78, .8, trim, .22, .15)
            if m.detail:
                for edge in (-.79, .79):
                    w.box(a+edge, 29.74, .15, .21, 5.12, trim, .12)
        if not inner:
            sash(m, w, s, 26.72, 2.08, 1.93)


def roof(m):
    # CityGML in the corrected street frame. Keep the two reentrant corners.
    def house(path, top):
        m.prism(path, 37.3, top, brick("995448"), "dfd9c9")
    house([(-X,-Y),(-7.74,-Y),(-7.74,-9.74),(-11.65,-9.74),
           (-11.65,-11.76),(-X,-11.76)], 41.4)
    house([(9.76,-5.2),(X,-5.2),(X,5.65),(9.31,5.65),(9.31,2.9),
           (5,2.9),(5,.17),(9.76,.17)], 41.5)
    house([(3.75,-9.96),(5.7,-9.96),(5.7,-9.02),(8.04,-9.02),
           (8.04,-5.56),(3.75,-5.56)], 39.9)
    for y, depth in [(-1.6,3.03),(7.16,5.32)]:
        m.box(-13.24,y,37.3,3.7,depth,3.2,stone,top="e1dbce")
    for x,y,width,depth in [(0,Y-.13,2*X,.26),(3.675,-Y+.13,22.83,.26),
                            (-X+.13,-7.4375,.26,8.645),(-X+.13,2.2075,.26,4.685),
                            (-X+.13,12.654,.26,5.668),(X-.13,-10.344,.26,10.288),
                            (X-.13,10.569,.26,9.838)]:
        m.box(x,y,37.3,width,depth,.31,red,top=trim)
    # Roof gardens, skylights and small vents
    for x,y in [(-2,5),(-1,-4),(11,10),(11,-11)]:
        m.box(x,y,37.3,5,4,.18,"98806a")
        for k in (-1,1):
            m.box(x+k*1.78,y,37.48,.72,3.5,.56,"606950")
    for x,y,z in [(-13,7,40.5),(-13,-1.6,40.5),(5,-13,37.3),
                  (4,9,37.3),(-8,8,37.3),(6,-7.4,39.9),(-5,-7,37.3)]:
        m.box(x,y,z,2.25,2.52,.32,"dedacb",top=glass("77878a"))
        if m.detail:
            for k in (-.46,.46):
                m.box(x+k,y,z+.32,.09,2.52,.075,"eee9d8")
    if m.detail:
        for x,y in [(-8,-3),(-6,12),(2,12),(2,-8),(7,6),(-5,2)]:
            m.box(x,y,37.3,1.32,1.62,.82,"bbb8aa")
            m.column(x,y,38.12,.48,.12,iron,8)
    x,y = 12.68,.55
    m.column(x,y,41.5,1.34,2.84,"976a49",16)
    for z in (41.65,43.85):
        m.column(x,y,z,1.39,.11,iron,16)
    m.column(x,y,44.34,1.5,.59,metal("97795f"),16,upper=.09)


def build(m):
    a,b,c,d = (-X,-Y),(X,-Y),(X,Y),(-X,Y)
    m.prism([a,b,c,d], 0, 37.3, red, "c8c3b7")
    avenue(m, m.wall(b,c), True)
    avenue(m, m.wall(c,d), False)
    rear = m.wall(d,a)
    for i in range(9):
        s = (i+.5)*rear.length/9
        rear.box(s, 4.3, 2.86, .21, .24, iron, .115)
        sash(m, rear, s, .68, 2.51, 3.57)
        for j in range(9):
            sash(m, rear, s, 5.38+3.44*j, 1.69, 2.22, .28)
    roof(m)
