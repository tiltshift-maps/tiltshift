"""The Fanwood. Street is local +Y. East is at the left of the portrait."""
from math import cos, sin, pi
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="The Fanwood", at=[-73.98809854, 40.73597546], angle=-29.05,
             group="building", view=[.12, 10, 14, 20.32, 43, 197], frame=418,
             replace=[[0, 0, 2, 2]])

plan = [(-7.53,12.065),(-7.53,2.09),(-5.90,2.09),(-5.90,-4.78),
        (-6.884,-5.895),(-6.884,-8.04),(-6.146,-8.79),(-6.146,-13.42),
        (6,-13.42),(6,2.18),(7.77,2.18),(7.77,12.065)]
red = brick("b9674b")
buff = brick("c49e7c")
stone = ashlar("936e5d")
sand = "bc9278"
shade = "715044"
iron = metal("31353b")
sash = "284444"
coping = metal("894434")
deck = "bcb7a8"


def build(m):
    box = m.box
    fine = m.detail
    m.prism(plan, 0, 22.2, brick("906658"), cap=deck)
    # The front is laid in courses over the common backing.
    def relief(x, z, w, h, depth, paint):
        if not fine and w < 2 and depth < .25:
            face(x,12.065+depth,z,w,h,paint)
            return
        box(x, 12.065+depth/2, z, w, depth, h, paint, bottom=False)

    def face(x, y, z, w, h, paint):
        l,r = x-w/2,x+w/2
        m.quad((r,y,z),(l,y,z),(l,y,z+h),(r,y,z+h),paint)

    def bow(x, y, z, r, thickness, paint, fill=None):
        n = 12 if fine else 4
        def point(i, radius):
            return x+radius*cos(i*pi/n), y, z+radius*sin(i*pi/n)
        for i in range(n):
            a,b = point(i,r),point(i+1,r)
            if fill:
                m.tri((x,y,z),b,a,fill)
            m.quad(a,b,point(i+1,r+thickness),point(i,r+thickness),paint)

    for base,top,paint in [(0,4.98,stone),(4.98,18.55,buff),(18.55,22.2,red)]:
        relief(.12,base,15.30,top-base,.055,paint)
    for z,h,d,c in [(1.06,.19,.24,sand),(4.48,.21,.31,shade),(4.69,.13,.35,sand),
                    (5.25,.10,.20,shade),(8.31,.21,.32,shade),(8.52,.11,.37,sand),
                    (18.32,.27,.32,stone),(18.59,.09,.39,sand),
                    (21.32,.2,.27,coping),(21.92,.28,.66,coping)]:
        relief(.12,z,15.30,h,d,c)
    if fine:
        for i in range(26):
            relief(-7.18+.584*i,4.85,.53,.35,.13,sand)
            relief(-7.18+.584*i,21.16,.29,.16,.22,sand)
    for i in range(20) if fine else range(0,20,2):
        relief(-7.13+i*.762,21.52,.27,.40,.55,shade)
        if fine:
            relief(-7.13+i*.762,21.73,.37,.14,.59,coping)

    # Six long lights around a narrower central panel. Colossal brick
    # arcade spans three stories, with a smaller arcade above the belt.
    centers = [-6.25,-4.12,-2.02,2.02,4.12,6.25]
    for i in range(8):
        x = .12 + (i-3.5)*2.07
        relief(x,8.65,.46,8.34,.172,red)
        relief(x,16.82,.61,.26,.24,stone)
        relief(x,18.72,.29,1.75,.15,red)
        if fine:
            for z in (8.65,16.69,20.31):
                relief(x,z,.49,.12,.205,sand)
            for k in range(7):
                relief(x,1.31+.36*k,.84,.29,.17,stone)

    for b in centers+[0]:
        x = b+.12
        bow(x,12.29,17.03,.82,.22,stone)
        if fine:
            bow(x,12.325,17.03,.98,.06,sand)
        for z in (10.92,14.22):
            relief(x,z,1.57,.77,.145,stone)
            if fine:
                face(x,12.225,z+.10,1.37,.56,shade)
                for dx in (-.46,0,.46):
                    u,t=x+dx,z+.38
                    m.quad((u+.2,12.24,t),(u,12.24,t-.22),
                           (u-.2,12.24,t),(u,12.24,t+.22),sand)
        for floor,(z,h) in enumerate([(1.44,2.68),(5.46,2.31),(8.81,2.04),
                                     (12.04,2.1),(15.33,2.21),(18.99,1.99)]):
            if not b and floor<4:
                continue
            curve = floor in (0,4,5)
            w = .99 if floor==0 else 1.11
            t = h-(w/2 if curve else 0)
            pane = room_window("49626b",x,12.065,z)
            face(x,12.255,z-.05,w+.16,t+.05,sash)
            face(x,12.28,z,w,t,pane)
            if curve:
                bow(x,12.28,z+t,w/2,.085,sash,pane)
                if floor!=4:
                    bow(x,12.30,z+t,w/2+.085,.165,stone)
            if fine:
                face(x,12.31,z+h*.49,w,.072,sash)
                relief(x,z-.105,w+.23,.095,.265,shade)
                if floor in (0,1):
                    for k in range(-3,4):
                        a = k*.31
                        u = x+(.74*sin(a) if not floor else k*.208)
                        v = z+h+(.74*cos(a)-.475 if not floor else .18-.035*abs(k))
                        m.beam((u,12.33,v),(u+.18*sin(a),12.33,v+.23*cos(a)),.076,sand,4)
    for s in (-1,1):
        m.beam((.12,12.29,18.36),(.12+s*1.21,12.29,17.83),.14,sand,5)

    # Paired entrance leaves beneath a stone balcony reached from both sides.
    relief(.12,.81,1.92,2.97,.21,"50332a")
    face(.12,12.30,3.27,1.68,.41,glass("a67e4d"))
    box(.12,13.15,0,3.76,2.05,.84,stone)
    box(.12,13.24,4.18,3.92,2.32,.4,stone)
    box(.12,13.24,4.58,4.06,2.45,.17,sand)
    for s in (-1,1):
        face(.12+s*.415,12.31,1.23,.66,1.90,glass("453c37"))
        x=.12+s*1.56
        box(x,14,.84,.59,.59,1.02,stone)
        for dx,dy in [(0,0),(-.15,.14),(.15,.14)] if fine else [(0,0)]:
            m.column(x+dx,14+dy,1.86,.14 if fine else .24,2.06,sand,8)
        box(x,14,3.92,.68,.68,.26,stone)
        for i in range(5):
            box(.12+s*(1.99+.25*i),13.04,0,.25,1.57,.84-i*.168,sand)
        box(.12+s*2.54,13.96,0,1.32,.24,1.03,stone)
    for z in (.84,4.75):
        box(.12,14.12,z,3.28,.26,.14,sand)
        for i in range(11 if fine else 6):
            box(-1.33+i*(.29 if fine else .58),14.12,z+.14,.12,.17,.58,stone)
        box(.12,14.12,z+.72,3.31,.29,.12,sand)

    # Stacked iron landings with continuous returns and raking stair strings.
    def rod(a,b,r=.034):
        m.wire(a,b,r,iron)
    levels=[5.37,8.66,11.94,15.19,18.86]
    for i,z in enumerate(levels):
        L,R=-2.8,3.04
        box(.12,12.84,z-.13,5.84,1.58,.13,iron)
        rod((L,13.61,z+.86),(R,13.61,z+.86),.05)
        count=32 if fine else 8
        for j in range(count+1):
            x=L+(R-L)*j/count
            rod((x,13.61,z),(x,13.61,z+.86))
        for x in (L,R):
            rod((x,12.12,z+.86),(x,13.61,z+.86))
            rod((x,12.13,z-.94),(x,13.53,z-.1),.055)
        if i:
            low=levels[i-1]
            for y in (12.68,13.42):
                rod((-1.25,y,low),(1.49,y,z),.086)
                rod((-1.25,y,low+.86),(1.49,y,z+.86))
                for f in (0,.5,1):
                    a=-1.25+f*2.74
                    v=low+f*(z-low)
                    rod((a,y,v),(a,y,v+.86))
            if fine:
                for j in range(1,15):
                    x=-1.25+2.74*j/15
                    t=low+(z-low)*j/15
                    box(x,13.05,t,.19,.76,.05,iron)

    # Rear and narrow courts. Small sashes follow the west canted bay.
    for a,b,n in [(3,4,1),(4,5,1),(5,6,1),(6,7,2),(2,3,3),(7,8,6),(8,9,6)]:
        wall=m.wall(plan[a],plan[b])
        for i in range(n):
            u=wall.length*(i+.5)/n
            for z in (1.55,5.59,8.94,12.19,15.48,19.06):
                color=room_window("46555d",*wall.pt(u,z))
                w=min(.99,wall.length/n*.61)
                wall.panel(u,z,w,1.77,color,out=.04)
                if fine:
                    wall.panel(u,z+.87,w,.075,sash,out=.07)
                    wall.box(u,z-.12,w+.15,.16,.12,stone)

    # Roof upstand and surveyed lift/stair bulkhead.
    for a,b in zip(plan,plan[1:]+plan[:1]):
        wall=m.wall(a,b)
        wall.box(wall.length/2,22.2,wall.length,.18,.31,stone,out=-.18,top=sand)
    head=[(-2.33,2.21),(1.48,2.18),(1.49,5.62),(.12,6.43),(-2.30,5.37)]
    m.prism(head,22.2,25.48,brick("76584d"),cap=False)
    m.prism(head,25.48,25.7,metal("625958"),cap="555253")
    box(-.43,2.055,22.2,1.15,.28,2.28,iron)
    for y in (-1.3,-5.4,-9.5):
        box(-.35,y,22.2,2.12,3.3,.47,"817970")
        box(-.35,y,22.67,1.79,3,.12,glass("586368"))
        if fine:
            for j in range(5):
                box(-.35,y-1.4+.70*j,22.79,1.83,.075,.08,deck)
    for x,y in [(-5.42,-11),(5.47,-6),(7.13,6),(-7,8)]:
        box(x,y,22.2,.77,1.35,.88,stone)
        box(x,y,23.08,.88,1.46,.14,sand)
        if fine:
            for d in (-.34,.34):
                m.column(x,y+d,23.22,.19,.35,iron,8)
