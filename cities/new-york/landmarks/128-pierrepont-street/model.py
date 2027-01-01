"""Pierrepont faces local north. Clinton runs up the east elevation."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window, rectangle

PLACE = dict(name="Center for Brooklyn History", group="building",
             at=[-73.99241327, 40.69479962], angle=-19.78,
             view=[0, 3, 14, 19.42, 38, 162], frame=410, detail=52,
             replace=[[0, 0, 4, 4]])

clay = brick("b5553d")
terra, lip, shade = "b95940", "de8861", "823c31"
iron, slate, flashing = "392e30", "49515d", metal("76808a")
plan = [(-11.60,-12.52), (-6.16,-12.52), (-6.16,-13.46),
        (11.46,-13.46), (11.44,13.24), (-11.61,13.24)]


def build(m):
    fine = m.detail
    m.prism(plan, -.35, .46, shade)
    m.prism(plan, .46, 21.55, clay, "49464a")
    front = m.wall(plan[4], plan[5])
    side = m.wall(plan[3], plan[4])
    back = m.wall(plan[2], plan[3])

    def arcade(w, s, base, spring, r, door=False):
        # Stepped archivolt around a single room, including the fanlight.
        pane = room_window("455364" if base>5 else "384451", *w.pt(s, base))
        height = spring-base
        n = 12 if fine else 7
        w.arch(s, base, 2*r, height+r, pane, .08, n)
        def pt(i, radius, out):
            a = pi*i/n
            return w.pt(s+radius*cos(a), spring+radius*sin(a), out)
        for i in range(n):
            for a,b,d,c in ([(0,.12,.12,iron),(.12,.25,.15,shade),(.25,.45,.19,terra),
                              (.45,.54,.22,lip)] if fine else [(0,.42,.12,shade)]):
                m.quad(pt(i,r+a,d),pt(i,r+b,d),pt(i+1,r+b,d),pt(i+1,r+a,d),c)
        for sign in [-1,1]:
            w.panel(s+sign*(r+.09),base,.18,height,shade,.11)
            if fine:
                w.box(s+sign*(r+.22),base,.21,.18,height,terra,.08)
        w.panel(s,base,.115,height,iron,.15)
        w.panel(s,spring-.09,2*r+.12,.16,iron,.16)
        if fine:
            w.box(s,spring+r+.19,.38,.3,.52,lip,.16)
            w.box(s,base-.14,2*r+.54,.28,.17,terra,.11)
            for f in ([.4,.73] if base>5 else [.71]):
                w.panel(s,base+height*f,2*r,.105,iron,.14)
            if door:
                for sign in [-1,1]:
                    w.panel(s+sign*r/2,base,r-.08,.65,iron,.17)
                    w.panel(s+sign*.18,base+.93,.06,.46,"d6ac70",.2)

    for w, centers in [(front,[2.65,7.15,11.65,19.13]),
                       (side,[3.15,8.25,13.35,18.45,23.55]),
                       (back,[2.9,8.81,14.72])]:
        length = w.length
        for z,h,d,c in [(5.85,.26,.25,shade),(6.15,.33,.44,terra),
                        (14.44,.37,.23,shade),(15.42,.25,.38,lip),
                        (19.9,.46,.33,shade),(20.89,.43,.72,terra),(21.32,.23,.88,lip)]:
            w.box(length/2,z,length,d,h,c,d*.45)
        if fine:
            for z in [3.59,5.62,6.5,11.94,14.87,15.25,19.73,20.36]:
                w.box(length/2,z,length,.24,.11,lip,.11)
            for i in range(round(length/1.05)):
                s = (i+.5)*length/round(length/1.05)
                w.box(s,20.32,.34,.54,.57,terra,.27)
                w.box(s,20.65,.39,.68,.24,lip,.34)
        for i,s in enumerate(centers):
            portal = w is front and i==3
            arcade(w,s,.2 if w is front else .55,3.65,1.68 if portal else 1.18,w is front)
            arcade(w,s,6.98,12,1.52 if portal else 1.34)
            # Paired upper lights under a common lintel.
            w.panel(s,15.98,3.23,3.65,shade,.05)
            for a in [-.78,.78]:
                w.panel(s+a,16.16,1.19,3.29,room_window("516073",*w.pt(s+a,16.16)),.1)
                if fine:
                    w.panel(s+a,17.98,1.24,.11,iron,.14)
            if fine:
                for a in [-1.56,0,1.56]:
                    w.box(s+a,15.95,.25,.24,3.72,terra,.13)
                    w.box(s+a,19.34,.42,.33,.31,lip,.17)
                for a in [-1.75,1.75]:
                    w.box(s+a,11.69,.46,.26,.34,terra,.14)
                w.box(s,15.88,3.6,.33,.18,terra,.17)
                if i and not portal:
                    # Round terracotta recesses, omitting figurative relief.
                    x = (s+centers[i-1])/2
                    for j in range(10):
                        def rim(k):
                            return w.pt(x+.43*cos(k*pi/5),13.38+.43*sin(k*pi/5),.13)
                        m.tri(w.pt(x,13.38,.13),rim(j),rim(j+1),shade)
    for s in [16.12,22.14]:
        front.box(s,.14,1.38,.64,5.79,terra,.28)
        front.box(s,.14,1.54,.88,.73,shade,.37)
        front.box(s,.87,.79,.46,4.36,"816f64",.56)
        front.box(s,5.23,1.23,.91,.48,"bf9162",.44)
    front.box(19.13,5.73,7.78,1.23,.48,shade,.58)
    front.box(19.13,6.21,7.78,1.37,.21,lip,.65)
    if fine:
        for w,span in [(side,26.2),(front,13.3)]:
            for z in [.18,.94,1.06]:
                w.box(span/2,z,span,.07,.067,iron,1.08)
            for j in range(round(span/.33)):
                w.box(.15+.33*j,0,.047,.05,1.1,iron,1.08)
        west = m.wall(plan[5],plan[0])
        for s in [19,22.4]:
            for z in [3,8,13,17.4]:
                west.panel(s,z,1.2,2.4,glass("434450"))
    # Three connected pitches around a low service deck.
    a,b,c,d = [(x,y,21.55) for x,y in [(-6.16,-14.23),(12.22,-14.23),
                                        (12.2,14.02),(-3.8,14.02)]]
    e,f,g,h = [(-6.16,-6.7,27.71),(4.68,-6.7,27.71),
               (4.68,6.48,27.71),(-3.8,6.48,27.71)]
    m.quad(a,b,f,e,slate)
    m.quad(b,c,g,f,slate)
    m.quad(c,d,h,g,slate)
    m.quad(e,f,(0,-2,21.55),(-6.16,-2,21.55),"3a424f")
    m.quad(f,g,(0,1.8,21.55),(0,-2,21.55),"404855")
    m.quad(g,h,(-3.8,1.8,21.55),(0,1.8,21.55),"394151")
    m.tri(a,e,(-6.16,-2,21.55),shade)
    m.tri(h,d,(-3.8,1.8,21.55),shade)
    if fine:
        for p,q in [(a,e),(b,f),(c,g),(e,f),(f,g),(g,h)]:
            m.beam(p,q,.09,flashing,5)
    for w, xs in [(front,[4.1,9.35]),(side,[5.5,13.35,21.2]),(back,[5,11])]:
        for x in xs:
            w.box(x,22.0,1.66,2.4,1.86,slate,-2.33)
            w.panel(x,22.12,1.24,1.62,glass("313947"),-1.08)
            l,r,t = w.pt(x-.99,23.86,-.96),w.pt(x+.99,23.86,-.96),w.pt(x,24.6,-.96)
            m.tri(l,r,t,flashing)
            for p,q in [(l,t),(t,r)]:
                m.quad(p,q,w.pt(x+(q==r)*.99,q[2],-3.73),
                       w.pt(x-(p==l)*.99,p[2],-3.73),slate)
            if fine:
                m.beam(t,w.pt(x,25.05,-.96),.049,iron,5)
                w.panel(x,22.1,.11,1.65,flashing,-1.02)
    for x,y,width,depth,z in [(-8.82,-5.8,5.1,2.7,24),(-9,2.5,4.3,2.9,23.1),
                              (-3.4,.1,3.2,3.8,22.12),(-8.7,-.78,3.7,3.2,22.45)]:
        m.box(x,y,21.55,width,depth,z-21.55,"777170",top="a3a2a0")
        if x in [-3.4,-8.7]:
            m.box(x,y,z,width-.3,depth-.3,.14,glass("849399"))
            if fine:
                for j in range(5):
                    m.box(x,y+(j-2)*.61,z+.14,width,.09,.08,flashing)
    # Clock pavilion over the former entrance.
    x,y = -7.7,9.44
    m.box(x,y,21.55,7.8,7.6,3.36,clay)
    m.box(x,y,24.91,7.81,8.1,.41,terra)
    m.prism(rectangle(x,y,7.81,8.1,0),25.32,31.22,slate,roof=rectangle(x,y,.51,.53,0))
    m.column(x,y,31.22,.09,1.48,iron,6)
    m.column(x,y,31.74,.31,.32,iron,8,.21)
    m.box(x,13.13,20.41,5.42,.92,5.65,terra)
    front.box(19.14,25.76,5.97,.9,.35,lip,.35)
    # Open-ended return from the pavilion to the existing face perimeter.
    segments = 36 if fine else 20
    def dial(j, out=.44):
        a = 2*pi*j/segments
        return front.pt(19.14+1.84*cos(a),23.55+1.84*sin(a),out)
    for j in range(segments):
        m.quad(dial(j,.35),dial(j+1,.35),dial(j+1),dial(j),shade)
    if fine:
        front.clock(19.14,23.55,1.84,.44,face="c77151",ink="73392d")
    else:
        for j in range(segments):
            m.tri(front.pt(19.14,23.55,.44),dial(j),dial(j+1),"c77151")
        for s,z in [(18.3,23.55),(20.2,24.55)]:
            m.beam(front.pt(19.14,23.55,.51),front.pt(s,z,.51),.1,iron,4)
    for s in [16.81,21.47]:
        front.box(s,20.41,.42,.45,5.35,lip,.27)
    for out in [.78,-1.96]:
        m.tri(front.pt(16.15,26.11,out),front.pt(22.13,26.11,out),front.pt(19.14,28.42,out),terra)
    for s in [16.15,22.13]:
        m.quad(front.pt(s,26.11,.78),front.pt(19.14,28.42,.78),
               front.pt(19.14,28.42,-1.96),front.pt(s,26.11,-1.96),shade)
        m.beam(front.pt(s,26.11,.78),front.pt(19.14,28.42,.78),.14,lip,5)
    front.box(19.14,26.36,1.69,.16,.89,shade,.81)
