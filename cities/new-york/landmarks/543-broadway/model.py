from math import cos, sin, pi, sqrt
from art import circle, brick, metal, glass, room_window

PLACE = dict(name="543 Broadway / 114 Mercer Street",
             at=[-73.99886682, 40.72367442], angle=56.690643,
             group="building", replace=[[0, 0, 2, 2]],
             view=[0, -27, 21, 19.53, 49, -64])

cream, ivory, shade = "e2d7c4", "f7edd9", "b6a58d"
iron, sash = metal("353438"), "433f3a"
red, flash = brick("ad634d"), metal("777674")
F = 31.0295


def build(m):
    box = m.box
    fine = m.detail
    ring = [(-3.7494, -F), (3.736, -F), (3.7486, F), (-3.7369, F)]
    m.prism(ring, 0, 39.4, brick("996955"), cap="aaa399")
    box(-.007, -F, 0, 7.475, .05, 39.4, cream)
    box(.006, F, 0, 7.47, .05, 39.4, red)

    def front(x, z, w, h, col, depth=.17):
        box(x, -F-depth/2, z, w, depth, h, col)

    def panel(x, z, w, h, col, d=.08, side=-1):
        a, b = x+side*w/2, x-side*w/2
        y = side*(F+d)
        m.quad((a,y,z), (b,y,z), (b,y,z+h), (a,y,z+h), col)

    def pane(x, z, w, h, side=-1):
        if z == 28.4 and side < 0:
            color = room_window("384951", 1.71 if x>0 else -1.71, -F, 29.16)
        else:
            color = room_window("506271", x, side*F, z)
        if fine:
            panel(x, z-.07, w+.14, h+.14, sash, .056, side)
            panel(x, z+h*.52, w, .085, sash, .11, side)
            box(x, side*(F+.09), z-.14, w+.23, .2, .12,
                shade if side < 0 else "874b3d")
        panel(x, z, w, h, color, .083, side)

    # Broadway display, separate side doors and deep transom.
    front(0, 0, 5.65, 4.24, "928d80", .065)
    for x, w in [(-2.16, 1.03), (-.73, 1.55), (.91, 1.55), (2.28, .91)]:
        panel(x, .22, w, 2.66, glass("40515a"), .09)
        panel(x, 3.02, w, .94, glass("61737a"), .09)
        if fine and abs(x)>2:
            front(x, .1, w, .16, iron, .13)
            front(x*.85, .95, .045, .58, iron, .16)
    panel(0, 4.26, 5.6, .59, "514e49")
    for s in [-1, 1]:
        if not fine:
            front(s*3.265, 0, .9, 9.42, cream)
        for j in range(16 if fine else 0):
            front(s*3.265, .59*j, .9, .55, ivory if j<8 else cream)
        front(s*3.265, 9.43, .94, .22, shade, .24)
        front(s*3.265, 9.65, .94, .18, ivory, .32)
        for x,w in [(2.31,.82), (.84,1.29)]:
            pane(s*x, 5.31, w, 2.44)
            panel(s*x, 8.01, w, .83, glass("333637"))
    for z in [4.94, 9.33, 13.59, 17.19, 31.85, 35.38, 39.29]:
        front(0, z, 7.46, .13, ivory, .27)

    # A half-disc divided by stone mullions. One room colour per arch.
    def arch(cx, z, r, cuts):
        n = 24 if fine else 10
        paint = room_window("384951", cx, -F, z)
        def point(i, radius, d):
            return (cx+radius*cos(pi*i/n), -F-d, z+radius*sin(pi*i/n))
        for i in range(n):
            m.tri((cx,-F-.075,z), point(i,r,.075), point(i+1,r,.075), paint)
            for scale, width, d, col in [(.99,.045,.1,sash),(1.04,.075,.14,ivory),
                                         (1.14,.04,.2,shade)]:
                a,b = scale*r,(scale+width)*r
                m.quad(point(i,a,d), point(i,b,d), point(i+1,b,d), point(i+1,a,d),col)
                if fine:
                    m.quad(point(i,b,d),point(i,b,.025),point(i+1,b,.025),point(i+1,b,d),col)
        for x in cuts:
            front(cx+x,z-.03,.24,sqrt(r*r-x*x)+.06,cream,.16)
        front(cx,z+r-.08,.38,.64,shade,.28)
        front(cx,z+r+.47,.49,.12,ivory,.33)
        if fine:
            panel(cx,z+r*.42,1.76*r,.069,sash,.092)

    arch(0, 9.84, 2.71, [-1.54,0,1.54])
    for s in [-1,1]:
        for radius,depth,col in [(.395,.14,shade),(.316,.18,ivory),(.247,.21,cream)]:
            if not fine and radius < .39:
                continue
            rim = [(u,-F-depth,v) for u,v in circle(s*3.01,12.64,radius,16)]
            for a,b in zip(rim,rim[1:]+rim[:1]):
                m.tri((s*3.01,-F-depth,12.64),a,b,col)
            m.beam((s*3.01,-F,12.64),(s*3.01,-F-depth,12.64),radius,col,16)
        arch(1.71*s,29.16,1.33,[0])
    for j,z in enumerate([14.05,17.99,21.46,24.93,28.4,32.45,35.95]):
        for x in [-2.37,-1.06,1.06,2.37]:
            pane(x,z,1.07,.76 if j==4 else (2.03 if j>=5 else 2.54))
        if j in (1,2,3):
            for x in [-1.72,1.72]:
                front(x,z+2.69,2.57,.46,"d2c5b0",.1)
                front(x,z+3.15,2.69,.105,ivory,.19)
    for x in [-3.405,0,3.405]:
        front(x,17.67,.62,11.47,cream,.16)
        front(x,29.07,.66,.16,ivory,.26)
        if fine:
            for k in range(-2,3):
                front(x+k*.109,17.79,.044,11.22,ivory,.205)
    for z,over in [(17.32,.43),(31.25,.71)]:
        front(0,z,7.46,.23,shade,over*.67)
        front(0,z+.23,7.46,.15,ivory,over)
        if fine or z>30:
            for k in range(-8,9,1 if fine else 2):
                front(k*.426,z-.19,.18,.25,cream,over*.82)

    # Mercer brick loft front and escape, positive X is left from Mercer.
    box(0,F+.04,0,5.4,.08,4.64,iron)
    for x in [-1.92,-.65,.65,1.92]:
        panel(x, .27 if x<0 else 1.3, 1.15, 3.03 if x<0 else 2, glass("47535a"), .12, 1)
        panel(x,3.48,1.15,.94,glass("68777a"),.12,1)
    for i in range(6):
        box(-.57,F+1.29-i*.223,i*.2,1.31,.24,.2,iron)
    box(-.57,F+.09,1,1.31,.29,.2,iron)
    for j in range(9):
        z = 5.38+j*3.72
        for x in [-2.37,-.79,.79,2.37]:
            pane(x,z,1.03,2.54,1)
            if fine:
                box(x,F+.07,z+2.63,1.26,.17,.23,brick("894536"))
        box(0,F+.073,z-.48,7.46,.16,.17,"935442")
        y = F+.98
        box(0,F+.48,z-.31,3.39,1.05,.13,iron)
        box(0,y,z+.64,3.38,.083,.08,iron)
        count = 18 if fine else 4
        for i in range(count+1):
            x = -1.64+i*3.28/count
            if fine:
                box(x,y,z-.2,.046,.05,.86,iron)
            else:
                panel(x,z-.2,.065,.86,iron,.98,1)
        if j:
            m.beam((-1.35,y-.18,z-3.94),(1.35,y-.18,z-.21),.104,iron,4)
            if fine:
                for i in range(13):
                    box(-1.29+i*.21,y-.39,z-3.86+i*.289,.235,.59,.067,iron)
    # Windows in the exposed returns above the two shorter adjoining lofts.
    for s in [-1,1]:
        for j,z in enumerate([28.47,32.4,35.98]):
            for y in [-26,-19,-12,-5,5,12,19,26]:
                x = s*3.78
                a,b = y-.56*s,y+.56*s
                m.quad((x,a,z),(x,b,z),(x,b,z+2.13),(x,a,z+2.13),
                       room_window("49505a",x,y,z))

    for s in [-1,1]:
        box(3.61*s,0,39.4,.21,62,.36,"baa58e")
    for x,y,w,d,h in [(2.15,-25.3,3.12,3.1,43.9),(-2,26.14,3.45,3.14,43.3)]:
        box(x,y,39.4,w,d,h-39.56,brick("9b6d55"))
        box(x,y,h-.16,w+.055,d+.09,.16,flash)
    for y in [-17,7,10]:
        box(.91,y,39.4,2.36,2.19,.91,flash)
        box(.91,y,40.31,2.15,1.98,.11,"c5c3b9")
        if fine:
            m.column(.91,y,40.42,.68,.08,iron,12)
    for y,r in [(-4,1.67),(.26,1.39)]:
        n = 16 if fine else 10
        for x in [-.83,.83]:
            for dy in [-.81,.81]:
                box(x,y+dy,39.4,.19,.19,1.54,iron)
        box(0,y,40.94,2.41,2.41,.22,iron)
        rim = circle(0,y,r,n)
        for a,b in zip(rim,rim[1:]+rim[:1]):
            m.tri((0,y,41.16),(*b,41.16),(*a,41.16),shade)
        m.column(0,y,41.16,r,3.2,"aa7954",n)
        if fine:
            for i in range(5):
                m.column(0,y,41.3+i*.7,r+.033,.068,iron,n)
        m.column(0,y,44.36,r+.1,.86,"c09067",n,upper=.09)
