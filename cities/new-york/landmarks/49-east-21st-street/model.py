"""East 21st loft. Local x runs towards Park Avenue South."""
from art import ashlar, brick, brass, glass, metal, room_window, warm

X, Y = 11.4686, 12.688
PLACE = dict(name="49 East 21st Street", group="building",
             at=[-73.98768402, 40.73930075], angle=-29.43888,
             replace=[[0, 0, 2, 2]],
             view=[0, -9, 22, 19.3, 26, 78], frame=354)

cream = ashlar("e3d6be")
limestone = ashlar("caba9e")
buff = brick("c1ae92")
umber = brick("988675")
sash = metal("363635")
sage = metal("729887")
rim = metal("91897b")
roof = "b8aa9c"


def build(m):
    m.box(0, 0, 0, 2*X, 2*Y, 46.4, umber, top=roof)
    front = m.wall((-X, -Y), (X, -Y))
    back = m.wall((X, Y), (-X, Y))

    def course(x, z, w, h, d, color):
        assert min(w, h, d) > 0
        front.box(X+x, z, w, d, h, color, d/2)

    def light(wall, x, z, w, h, count, trim=sash):
        # The reveals, glass and meeting rails occupy separate depth planes.
        assert count >= 1 and w/count > .45 and h > .55
        s = X+x
        day = ("536575", "687b86", "485e6c")[int(z*7+x*2)%3]
        pane = room_window(day, *wall.pt(s, z))
        wall.panel(s, z, w, h, trim, .073)
        wall.panel(s, z+.105, w-.22, h-.21, pane, .102)
        for j in range(1, count):
            wall.panel(s-w/2+j*w/count, z+.06, .125, h-.12, trim, .14)
        if m.detail:
            wall.panel(s, z+h*.55, w-.14, .075, trim, .17)
            wall.box(s, z-.11, w+.14, .27, .11, limestone, .135)

    # Two narrow end stacks flanking three loft bays.
    bays = [(-9.54, 1.85, 1), (-5.14, 4.34, 3), (0, 4.34, 3),
            (5.14, 4.34, 3), (9.54, 1.85, 1)]
    front.panel(X, 0, X*2, 13.55, limestone)
    front.panel(X, 13.55, X*2, 32.85, buff)
    for x, w, n in bays:
        light(front, x, 5.25, w, 4.15, n, sage)
        light(front, x, 10.36, w, 2.53, n, sage)
        for level in range(9):
            z = 14.43+level*3.51
            light(front, x, z, w, 2.31, n)
            if n == 3:
                course(x, z-.46, w+.1, .18, .205, limestone)
                if m.detail:
                    course(x, z-.76, w-.12, .26, .13, umber)
                    for dx in (-1.72, 0, 1.72):
                        front.panel(X+x+dx, z-.74, .21, .21, cream, .17)

    for x in (-11.06, -7.95, -2.57, 2.57, 7.95, 11.06):
        internal = abs(x)<3
        width = .6 if internal else .8
        course(x, 4.92, width, 8.35, .31, sage if internal else cream)
        course(x, 13.78, width, 30.62, .33, buff)
        course(x, 44.4, width+.015, .52, .46, cream)
        if m.detail:
            course(x, 44.92, .49, .65, .38, limestone)
            course(x, 14, .11, 29.95, .38, limestone)
            for dx in (-.14, .14):
                course(x+dx, 44.49, .075, .34, .49, limestone)
    for z,h,d,c in [(13.14,.27,.39,cream),(13.41,.37,.61,limestone),
                    (44.92,.23,.34,cream),(45.57,.38,.46,limestone),
                    (45.95,.24,.68,cream),(46.19,.21,.49,rim)]:
        course(0,z,2*X,h,d,c)
    if m.detail:
        for j in range(55):
            course((j-27)*.41, 13.02, .16, .12, .34, cream)
            course((j-27)*.41, 45.34, .19, .23, .41, cream)

    # Glazed shop with oxidised metal spandrels and pale diamond inlays.
    for x in (-5.14, 0, 5.14):
        course(x, 0, 5.14, .38, .26, sash)
        front.panel(X+x, .38, 5.14, 3.7, sash, .085)
        for dx in (-1.54, 0, 1.54):
            front.panel(X+x+dx, .49, 1.43, 3.28, glass("39545b"), .13)
        course(x, 4.08, 5.14, .84, .39, sage)
        course(x, 9.55, 5.14, .7, .29, sage)
        if m.detail:
            for j in range(-5,6):
                for z, out in ((4.5,.43),(9.9,.34)):
                    s = X+x+j*.438
                    m.quad(*[front.pt(s+a,z+b,out) for a,b in
                             ((0,-.24),(.16,0),(0,.24),(-.16,0))], cream)
            course(x, 3.1, 4.77, .1, .2, sash)
    for x in (-7.71,-2.57,2.57,7.71):
        course(x, 0, .32, 4.08, .3, sash)

    # Service door at left and recessed double entry with paired sconces.
    for x in (-9.6, 9.6):
        front.panel(X+x, 0, 2.34, 3.91, sash, .086)
        for sign in (-1,1):
            course(x+sign*1.395, 0, .45, 3.91, .48, metal("494643"))
            front.panel(X+x+sign*.52, .36, .87, 2.42, glass("544d41"), .127)
            if x>0:
                front.box(X+x+sign*1.395, 2.57, .21, .19, .64, warm("ffe3ae"), .545)
                if m.detail:
                    course(x+sign*.115, .74, .054, 1.77, .19, brass("e2b97a"))
                    front.panel(X+x+sign*.52,.08,.95,.26,brass("bfaa88"),.15)
        front.panel(X+x, 3.04, 1.94, .66, glass("756052"), .12)
        course(x,3.91,3.39,.76,.5,cream)
        course(x,4.67,3.55,.25,.68,limestone)
        if m.detail:
            for i in range(-2,3):
                course(x+i*.735,4,.21,.61,.61,limestone)
            for i in range(-9,10):
                course(x+i*.18,4.58,.08,.09,.63,cream)

    for level in range(11):
        for i in range(8):
            light(back, (i-3.5)*2.72, 6.14+level*3.69, 1.82, 2.13, 2)
    # Unfenestrated common walls, with patched flues on exposed west side.
    west = m.wall((-X,Y),(-X,-Y))
    for i in (3,10.5,18):
        west.panel(i,20.1,1.28,26.25,brick("a4917e"),.04)

    # Registered survey housings, with a folded footprint on the central one.
    core = [(1.75,7.86),(-2.81,7.8),(-2.81,4.5),(-4.24,4.48),
            (-4.23,-.25),(-5.65,-.27),(-5.63,-6.93),(-3.47,-6.93),
            (-3.45,-5.05),(1.78,-5.04)]
    m.prism(core,46.4,49.1,brick("b09c87"),cap="ded6c5")
    m.prism([(X,3.87),(7.6,3.84),(7.66,-8.97),(X,-8.98)],
            46.4,49.8,rim,cap="bdb6ab")
    for y,d in ((-10.83,3.7),(8.28,8.8)):
        m.box(X-.12,y,46.4,.24,d,.46,limestone)
    for x in (-X+.12,):
        m.box(x,0,46.4,.24,2*Y,.46,limestone)
    for y in (-Y+.12,Y-.12):
        m.box(0,y,46.4,2*X-.48,.24,.46,limestone)
    for x,y,w,d in [(-8.6,-4,3.2,4.4),(3.39,4.9,3,5),(0,-6.59,5.2,2.47)]:
        m.box(x,y,46.4,w,d,.71,rim,top=glass("718487"))
        for j in range(5):
            m.box(x,y+d*(j-2)/4,47.11,w+.12,.12,.1,cream)
        if m.detail:
            for dx in (-w*.5,0,w*.5):
                m.box(x+dx,y,47.11,.1,d,.13,cream)
    for x,y in [(-8,8),(-8,5),(5.42,-6.3),(5.42,-3.7)]:
        m.box(x,y,46.4,1.9,2.25,1.24,metal("807e79"))
        m.column(x,y,47.64,.72,.16,sash,10)
        if m.detail:
            m.column(x,y,47.8,.25,.08,rim,8)
    for x,y in [(-1,6),(-3,-2),(9,-7),(9,2)]:
        z=49.1 if x<0 else 49.8
        m.column(x,y,z,.29,.43,rim,8)
        m.column(x,y,z+.43,.38,.13,sash,8)
