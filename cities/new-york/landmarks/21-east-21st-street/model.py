"""Bruce Price flats on the north side of East 21st."""
from math import cos, sin
from art import brick, glass, metal, room_window, warm

PLACE = dict(name="21 East 21st Street", at=[-73.9888384, 40.73980809],
             angle=-29.45, group="building", replace=[[0, 0, 2, 2]],
             frame=365, view=[0, -14.5, 11.5, 20.86, 35, 42])

F = -14.42
red, back = brick("9d4350"), brick("966854")
plinth, pale, trim = brick("693f38"), "e3d3b7", "b5a182"
iron, slate, deck = metal("303641"), metal("43546a"), "918882"
sash = "f2ebdd"


def build(m):
    # Tile joints, including the breaks at the neighbor's courtyard.
    outline = [(-4.25,F),(4.14,F),(4.16,-12.4),(4.08,-3.62),
               (4.13,.86),(4.09,6.15),(4.1,10.32),(4.12,11.69),
               (2.24,11.71),(2.2,14.2),(-1.89,14.19),(-1.89,-5.26),
               (-4.27,-5.24),(-4.25,-7.82)]
    m.prism(outline, 0, 16.95, back, cap=False)
    roof = [(-4.25,-12.4)] + outline[2:]
    m.prism(roof, 16.95, 19.6, back, deck)
    m.quad((-4.25,F,16.95),(4.14,F,16.95),(4.16,-12.4,19.6),
           (-4.25,-12.4,19.6),slate)
    for x,u in [(-4.25,-4.25),(4.14,4.16)]:
        m.tri((x,F,16.95),(u,-12.4,16.95),(u,-12.4,19.6),back)
    m.prism([(-1.89,14.19),(2.2,14.2),(2.22,16.58),(-1.87,16.57)],0,5.5,back,deck)
    for w in m.walls(roof):
        if w.length > 1:
            w.box(w.length/2,19.6,w.length,.13,.24,trim,-.08)
    for x,y,w,d,h in [(.28,-3,3,2,.72),(-.95,8,.68,.76,.87),
                      (1.55,4,.68,.8,.39),(.4,11,.86,.94,.38)]:
        m.box(x,y,19.6,w,d,h,"776c65",top="c5bfb1")
        if m.detail:
            m.box(x,y,19.6+h,w+.09,d+.09,.08,"cac4b9")
            for i in range(3):
                m.box(x,y-d*.51,19.7+i*.09,w*.67,.05,.04,iron)

    def light(w,c,z,width,h,paint=None,front=True):
        frame = sash if front else trim
        w.panel(c,z-.07,width+.14,h+.14,frame,.055)
        w.panel(c,z,width,h,paint or room_window("405367",*w.pt(c,z)),.088)
        if m.detail:
            w.panel(c,z+h*.49,width,.063,frame,.116)
            if front:
                for j in (1,2):
                    w.panel(c+width*(j/3-.5),z,.033,h,frame,.12)
                for j in (1,3):
                    w.panel(c,z+h*j/4,width,.03,frame,.125)
            w.box(c,z-.12,width+.2,.19,.09,pale,.065)

    for a,b,count,start in [((2.2,14.2),(-1.89,14.19),2,1),
                            ((-1.89,14.19),(-1.89,-5.26),8,0),
                            ((4.08,-3.62),(4.13,.86),2,0),
                            ((2.22,16.58),(-1.87,16.57),2,0)]:
        w=m.wall(a,b)
        for z in [2.42,5.92,9.24,12.36,15.14,17.8][start:1 if a[1]>16 else 6]:
            for i in range(count):
                light(w,w.length*(i+.5)/count,z,.91,1.38,front=False)

    def face(x,z,w,h,color,y=F,depth=.14):
        m.box(x,y-depth/2,z,w,depth,h,color,bottom=False)

    face(-.055,0,8.36,2.04,plinth)
    face(-.055,2.04,8.36,14.91,red)
    front=m.wall((0,F-.14),(1,F-.14))
    for z,h,d,color in [(1.96,.12,.22,trim),(5.08,.16,.28,pale),
                        (11.38,.1,.22,trim),(13.96,.17,.29,trim),
                        (14.31,.14,.4,pale),(16.8,.16,.26,iron)]:
        face(-.055,z,8.38,h,color,F,d)
    if m.detail:
        for i in range(36):
            face(-4.06+.23*i,14.13,.116,.18,pale,F-.145,.13)
        face(-3.96,2.1,.094,14.7,iron,F-.14,.13)

    def pair(w,x,z,h,width):
        tint=room_window("425468",*w.pt(x,z))
        for sign in (-1,1):
            light(w,x+sign*(width+.14)/2,z,width,h,tint)
        w.box(x,z+h+.08,2*width+.48,.22,.16,pale,.08)

    for x in (-.35,2.35):
        pair(front,x,.34,1.1,.75)
        pair(front,x,2.46,2.1,.76)
        if m.detail:
            for j in range(-4,5):
                front.panel(x+j*.19,2.4,.033,2.3,iron,.16)
            front.panel(x,3.36,1.8,.06,iron,.17)
    for z,h in [(5.74,2.42),(9.05,2.18),(11.88,1.95),(14.64,1.85)]:
        pair(front,2.06,z,h,.8)
    # Curved oriel. Each sash sits on a flat chord.
    cx=-1.89
    bow=[(cx+1.88*sin(t),F-.02-1.07*cos(t))
         for t in (-1.51,-.91,-.31,.31,.91,1.51)]
    def band(z,h,k,color):
        ring=[(cx+(x-cx)*k,F+(y-F)*k) for x,y in bow]
        m.prism(ring,z,z+h,color,bottom=True)
    band(5.23,8.87,1,red)
    for z,h,k,col in [(5.16,.16,1.06,pale),(8.52,.13,1.045,pale),
                      (11.21,.64,1.015,trim),(11.82,.12,1.04,pale),
                      (13.89,.29,1.06,trim),(14.18,.22,1.115,pale)]:
        band(z,h,k,col)
    for z,h in [(5.59,2.55),(8.88,2.19),(12.06,1.69)]:
        tint=room_window("394d61",cx,F-1,z)
        for j in range(1,4):
            w=m.wall(bow[j],bow[j+1])
            c=w.length/2
            light(w,c,z,w.length-.18,h,tint)
            if m.detail and z==8.88:
                for p in (-.19,0,.19):
                    w.arch(c+p,11.34,.17,.22 if p else .37,"766657",.08)
    for j in range(5):
        w=m.wall(bow[j],bow[j+1])
        for z in (14.41,15.14):
            w.box(w.length/2,z,w.length+.07,.065,.063,iron,.078)
        for i in range(5 if m.detail else 1):
            w.box(i*w.length/5,14.45,.04,.05,.7,iron,.08)

    # Projecting gabled bay over the balcony, slate cheeks and dormer.
    g=F-.32
    face(cx,14.45,3.96,2.69,red,F,.32)
    for j in (-1,0,1):
        light(m.wall((0,g),(1,g)),cx+j*.94,14.64,.79,1.84)
    def pediment(x,y,z,r,h,d,color):
        peak=(x,y,z+h)
        m.tri((x-r,y,z),(x+r,y,z),peak,color)
        for sign in (-1,1):
            a=x+sign*r
            m.quad((a,y,z),(a,y+d,z),(x,y+d,z+h),peak,slate)
            m.beam((a,y-.05,z),peak,.087,pale,6)
        m.tri((x-r,y+d,z),(x,y+d,z+h),(x+r,y+d,z),color)
    pediment(cx,g,17.14,1.98,3.94,2.25,red)
    m.tri((cx-.66,g-.03,19.76),(cx+.66,g-.03,19.76),(cx,g-.03,21.04),slate)
    face(cx,17.08,3.96,.15,pale,g)
    m.column(cx,g,21.08,.07,.32,iron,6,upper=.02)
    light(m.wall((0,g),(1,g)),cx,17.58,.86,1.7)
    face(2.1,17,1.76,1.93,red,F+1.6,1.55)
    pediment(2.1,F+.05,18.93,1,.61,1.65,slate)
    pair(m.wall((0,F+.05),(1,F+.05)),2.1,17.21,1.38,.55)

    # Raised entrance and cast iron areaway.
    face(-2.99,1.91,1.94,2.81,"492d29",F-.14)
    face(-2.99,2.03,1.12,2.26,"835039",F-.28)
    face(-2.99,2.91,.77,1.16,glass("453639"),F-.42,.04)
    front.panel(-2.99,4.42,1.8,.31,warm("f4ce8c"),.19)
    m.column(-1.77,F-.39,3.17,.15,1.96,pale,8)
    for z,r in [(3.08,.29),(3.41,.23),(4.58,.31),(4.94,.35)]:
        m.column(-1.77,F-.39,z,r,.18,trim,8)
    m.box(-2.99,F-.68,0,2.05,1.36,1.98,"a89b8b")
    for i in range(10):
        y=F-1.49-.26*i
        m.box(-2.99,y,0,2.05,.26,1.8-.18*i,"a39888",top="d4cabb")
        for x in (-3.97,-2.01):
            if m.detail or i in (0,9):
                m.column(x,y,1.8-.18*i,.043,.94,iron,5)
    for x in (-3.97,-2.01):
        m.beam((x,F-1.23,2.92),(x,F-3.83,1.12),.065,iron)
        m.beam((x,F-.36,2.92),(x,F-1.23,2.92),.065,iron)
    m.box(1.53,F-2.55,0,4.8,.27,.39,plinth)
    m.box(1.53,F-2.55,1.09,4.8,.06,.065,iron)
    for i in range(25):
        m.column(-.81+i*.195,F-2.55,.39,.026,.73,iron,4)
