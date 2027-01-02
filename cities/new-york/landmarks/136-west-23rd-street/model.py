"""Claret Commons. Local north faces West 23rd Street."""
from math import cos, sin, tau
from art import brick, metal, glass, room_window

PLACE = dict(name="Claret Commons", at=[-73.99438128, 40.74326047],
             angle=-28.98112, group="building", replace=[[0, 0, 3, 3]],
             view=[0, 14, 11.5, 19.72, 34, -139], frame=345)

F = 14.947
W = 9.515
clay = "be7053"
red = brick("a55644")
rust = "914436"
shadow = "66382e"
cream = "ebd8b7"
sash = metal("e2ded0")
iron = metal("384249")
roof = "99938a"


def build(m):
    fine = m.detail
    # The rear shop roof continues beyond the residential stack.
    m.box(0, 0, 0, 2*W, 2*F, 5.2, red, top=roof)
    m.box(0, (F-5.91)/2, 5.2, 2*W, F+5.91, 19.8, red, top=roof, bottom=False)
    m.box(.43, -6.93, 5.2, 7.3, 2.04, 13.9, red, top="ada89e", bottom=False)
    m.box(-W+2.1, 5.2, 25, 4.2, 6.5, 2.2, brick("b46952"),
          top="e2d9c5", bottom=False)

    def panel(x, y, z, w, h, color, sign=1):
        assert w > 0 and h > 0
        a, b = x+sign*w/2, x-sign*w/2
        m.quad((a,y,z), (b,y,z), (b,y,z+h), (a,y,z+h), color)

    def face(x, z, w, h, color, depth=.16):
        assert min(w,h,depth) > 0
        m.box(x, F+depth/2, z, w, depth, h, color)

    def pane(x, z, w, h, y=F, cross=0, tint="456071"):
        s = 1 if y > 0 else -1
        assert w > .3 and h > .3 and 0 <= cross < h
        panel(x, y+s*.035, z, w, h, room_window(tint,x,y,z+h/2), s)
        if fine or s == 1:
            for k in (-.5,.5):
                panel(x+k*w, y+s*.07, z, .075, h, sash, s)
            for k in (0,h):
                panel(x, y+s*.08, z+k-.04, w, .08, sash, s)
        if fine:
            for k in (-.235,.235):
                panel(x+k*w, y+s*.065, z, .061, h, sash, s)
            if cross:
                panel(x, y+s*.09, z+cross, w, .074, sash, s)

    # Glazed shop, paired doors and smaller west residential entrance.
    face(0, 0, 18.22, 3.96, iron, .075)
    for i in range(12):
        x = (i-5.5)*1.49
        door = i in (0,7,8)
        z = .1 if door else .34
        panel(x, F+.11, z, 1.39, 3.02-z, glass("263b45" if door else "53717c"))
        panel(x, F+.11, 3.1, 1.39, .68, glass("739096"))
        if fine and door:
            face(x+(.48 if i==7 else -.48), .98, .06, .76, sash, .18)
    face(0, 3.96, 18.98, .65, iron, .24)
    face(0, 4.61, 19, .12, rust, .31)
    face(-7.94, 2.93, 2.48, .32, iron, .86)
    if fine:
        for i in range(38):
            panel((i-18.5)*.49, F+.26, 4.1, .38, .36, "495259")
        for i in range(1,6):
            face((i-3)*2.98, .02, .15, 3.94, iron, .2)

    # Cast columns below the deep terra-cotta string course.
    for i in (-2,-1,0,1,2):
        x = i*3.56
        pane(x, 5.23, 3.23, 3.14, cross=2.19, tint="3c5962")
        face(x, 4.76, 1.3, .34, shadow, .08)
    for x in (-5.34,-1.78,1.78,5.34):
        m.column(x, F+.04, 4.73, .137, 3.49, clay, 10 if fine else 6)
        face(x, 8.22, .36, .2, rust, .22)
    for x in (-9.18,9.18):
        for i in range(5):
            face(x, 5.19+i*.66, .65, .12, cream, .1)
    face(0, 8.42, 19, .65, rust, .2)
    face(0, 9.07, 19, .19, clay, .38)

    # Five loft bays. Paired recessed spandrel panels and fluted piers.
    for row in range(3):
        z = 9.26+row*3.93
        for i in range(-2,3):
            x = i*3.69
            pane(x, z+.45, 2.64, 2.23, cross=1.76 if row==0 else 0,
                 tint=("526779","455966","607682")[(row+i)%3])
            face(x, z+.085, 1.26, .26, shadow, .095)
            face(x, z+2.83, 2.83, .85, rust, .17)
            if fine:
                for u in (x-.67,x+.67):
                    panel(u, F+.2, z+3.01, 1.2, .46, clay)
                    panel(u, F+.23, z+3.08, 1.07, .32, shadow)
                    for k in (-.32,0,.32):
                        panel(u+k, F+.25, z+3.14, .18, .2, clay)
        for i in range(6):
            x = (i-2.5)*3.69
            if i in (0,5):
                x *= .983
            face(x, z, .84, 3.68, clay, .265)
            face(x, z+2.68, .92, .23, cream, .32)
            if fine:
                if row:
                    for k in (-.245,0,.245):
                        panel(x+k, F+.29, z+.33, .105, 1.99, rust)
                else:
                    for k in range(4):
                        face(x, z+.43+k*.54, .68, .46, "b76149", .33)
                for k in (-.26,.26):
                    face(x+k, z+3.07, .185, .61, clay, .37)
        face(0, z+3.68, 19, .13, rust, .34)
        face(0, z+3.81, 19, .12, cream if row<2 else clay, .43)
    if fine:
        for k in range(-30,31):
            face(k*.304, 8.88, .135, .19, clay, .315)

    # Penthouse gable with a circular surround and a short hipped return.
    for x,w in [(-7.07,2.64),(-4.32,1),(-1.88,2.62),(1.88,2.62),(4.32,1),(7.07,2.64)]:
        pane(x, 21.36, w, 2.44 if abs(x)<3 else 2.1, cross=1.32)
    a,b,c,d = (-3.84,F,25),(3.84,F,25),(0,F,26.82),(0,9.85,25)
    m.tri(b,a,c,red)
    m.tri(a,d,c,"b4aba0")
    m.tri(d,b,c,"d6cbbb")
    for end in (a,b):
        m.beam(end,c,.105,clay,6)
    for r,y,color in [(.41,.06,clay),(.285,.09,rust)]:
        for k in range(12):
            def point(j):
                return (r*cos(j*tau/12), F+y, 24.86+r*sin(j*tau/12))
            m.tri((0,F+y,24.86),point(k+1),point(k),color)

    for side in (-1,1):
        m.box(side*9.4, 4.52, 25, .22, 20.85, .34, rust)
        m.box(side*9.4, -10.43, 5.2, .22, 9, .29, rust)
        m.box(side*9.21, 14.29, 25, .58, 1.18, 1.45, red, top=clay)
    for x,y,w,d in [(4.48,8.65,2.62,3.19),(-4.18,10.39,1.96,2.32)]:
        m.box(x,y,25,w,d,.48,iron)
        m.prism([(x-w/2,y-d/2),(x+w/2,y-d/2),(x+w/2,y+d/2),(x-w/2,y+d/2)],
                25.48,26.21,"cdc6b5",roof=[(x-.1,y-.57),(x+.1,y-.57),(x+.1,y+.57),(x-.1,y+.57)])
    for x,y in [(7.46,5.4),(7.46,7.14),(-7.42,11.71),(-6.2,11.71)]:
        m.box(x,y,25,1,1.31,.79,"b3aca0")
        if fine:
            m.column(x,y,25.79,.38,.08,iron,10)
    for row in range(5):
        z = 5.86+3.92*row
        for x in (-8,-5.33,5.66,8.11):
            pane(x,z,1.62,2.3,-5.91,1.47)
        for x in (-1.57,.43,2.43):
            pane(x,z,1.46,2.3,-7.95 if row<4 else -5.91,1.47)
    if fine:
        for x in (-6,6):
            m.box(x,-11.35,5.2,3.8,3,.12,"aaa59b")
