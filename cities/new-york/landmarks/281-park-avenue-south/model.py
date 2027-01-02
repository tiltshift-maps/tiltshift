"""Church Missions House. The local west and north walls face the streets."""
from math import cos, sin, pi
from art import ashlar, metal, room_window, shingle, standing_seam

PLACE = dict(name="Church Missions House", at=[-73.98670767, 40.73925375],
             angle=-28.9856, group="building", replace=[[0, 0, 4, 4]],
             frame=320, view=[-3, 0, 16, 19.48, 46, 130])

W, E, N, S = -9.75, 11.144, 11.707, -12.986
plan = [(W, S), (6.91, S), (6.91, -3.578), (E, -3.578), (E, N), (W, N)]
stone = ashlar("d2bfaa")
granite = ashlar("a48973")
cream, shadow, bevel = "ead9c1", "786355", "baa38c"
sash = metal("4a433e")
tile, verdigris = shingle("924e48"), standing_seam("6b9287")


def build(m):
    fine = m.detail
    legs = 8 if fine else 5
    m.prism(plan, 0, 5.35, granite, cap=False)
    m.prism(plan, 5.35, 26.4, stone, cap=False)
    # Hipped street slopes and lower return against the chapel.
    deck = [(-6, -9.25), (6.91, -9.25), (6.91, -3.578),
            (E, -3.578), (E, 7.85), (-6, 7.85)]
    m.prism(plan, 26.4, 30.4, tile, roof=deck, cap="736962")
    # Copper upper pitch along the avenue with an inner glazed slope.
    for a,b,color in [((-6,30.4),(-4.9,33.5),verdigris),
                      ((-4.9,33.5),(-1.4,30.4),metal("68818a"))]:
        x,z = a
        u,h = b
        m.quad((x,-9.25,z),(u,-9.25,h),(u,7.85,h),(x,7.85,z),color)
    for y in [-9.25,7.85]:
        m.tri((-6,y,30.4),(-1.4,y,30.4),(-4.9,y,33.5),tile)
    m.box(-4.9,-.7,33.38,.32,17.15,.28,verdigris)
    m.box(-4.9,-.7,34.14,.18,17.14,.16,verdigris)
    for j in range(17 if fine else 9):
        y = -9.17 + 16.94*j/(16 if fine else 8)
        m.box(-4.9,y,33.62,.13,.13,.57,verdigris)
        if fine:
            m.beam((-4.9,y,33.53),(-1.4,y,30.43),.06,sash,4)
    for x in (.05, 2.05):
        m.box(x,-.7,30.38,1.65,13.6,.48,"474646")
        for i in range(6):
            y = -6.3+i*2.24
            m.box(x,y,30.84,1.45,2.02,.51,metal("a19c8d"))
            if fine:
                m.column(x,y,31.34,.59,.09,"4c5150",10)
                m.column(x,y,31.42,.18,.07,"bbb9ac",6)
    m.box(4.75,3,30.37,2.55,3.5,1.45,"b4afa3",top="ddd7c8")
    m.box(4.7,-2,30.39,1.7,3,.7,"948e84")
    m.box(6.9,7.38,30.36,8.38,.45,.44,cream)

    def opening(w, u, z, width, height, arch=False, out=.11, hue="435463"):
        paint = room_window(hue,*w.pt(u,z))
        def layer(b, d, col):
            if arch:
                w.arch(u,z-b,width+2*b,height+2*b,col,d,10 if fine else 5)
            else:
                w.panel(u,z-b,width+2*b,height+2*b,col,d)
        if fine:
            layer(.24,out-.07,cream)
            layer(.15,out-.035,shadow)
        layer(0,out,paint)
        if fine:
            if arch:
                # Recessed inner edge and concentric archivolts.
                spring = z+height-width/2
                def pt(j,r,d):
                    a = pi*j/12
                    return w.pt(u+r*cos(a),spring+r*sin(a),out+d)
                for j in range(12):
                    for ra,rb,da,db,col in [(0,.05,.01,.17,shadow),
                                            (.05,.14,.17,.2,cream),
                                            (.14,.23,.2,.06,bevel)]:
                        a,b = width/2+ra,width/2+rb
                        m.quad(pt(j,a,da),pt(j,b,db),pt(j+1,b,db),pt(j+1,a,da),col)
                for sign in (-1,1):
                    w.box(u+sign*(width/2+.105),z,.15,.28,spring-z,cream,out+.045)
            w.panel(u,z,.095,height,sash,out+.055)
            bar = height-width/2 if arch else height*.74
            w.panel(u,z+bar,width,.11,sash,out+.10)
            if width>3:
                for v in (-.28,.28):
                    w.panel(u+v*width,z,.09,bar,sash,out+.055)

    def pediment(w,u,z,r,h,out):
        for i,col in enumerate([cream,shadow,bevel]):
            t = r-i*.26
            d = out+i*.05
            w1 = z+i*.08
            m.tri(w.pt(u-t,w1,d),w.pt(u+t,w1,d),w.pt(u,w1+h*t/r,d),col)

    def dormer(w,u,r,main):
        high = 30.94 if main else 29.52
        peak = 33.4 if main else 31
        w.box(u,26.25,2*r,4.15,high-26.25,stone,-1.95)
        for side in (-1,1):
            a,b = u+side*r,u
            m.quad(w.pt(a,high,.15),w.pt(b,peak,.15),
                   w.pt(b,peak,-4),w.pt(a,high,-4),tile)
        m.tri(w.pt(u-r,high,-4),w.pt(u+r,high,-4),w.pt(u,peak,-4),tile)
        pediment(w,u,high,r,peak-high,.17)
        w.box(u,high-.26,2*r+.18,.48,.23,cream,.13)
        for sign in (-1,1):
            w.box(u+sign*r,26.35,.22,.48,high-26,cream,.08)
            if main:
                opening(w,u+sign*1.48,26.95,2.16,3.39,out=.26)
        if not main:
            opening(w,u,26.96,1.88,2.01,out=.26)
        else:
            w.box(u,26.31,.42,.55,7.25,stone,.24)
            w.box(u,33.45,.21,.22,1.25,cream,.26)
            w.box(u,34.12,1.02,.27,.21,cream,.26)
            for sign in (-1,1):
                a,b = u+sign*r,u+sign*(r+2.55)
                m.tri(w.pt(a,26.5,.11),w.pt(b,26.5,.11),w.pt(a,high,.11),bevel)
                m.beam(w.pt(b,26.5,.14),w.pt(a,high,.14),.15,cream,5)

    for avenue,w,n in [(True,m.wall((W,N),(W,S)),8),
                       (False,m.wall((E,N),(W,N)),7)]:
        pitch = (w.length-.96)/n
        def pos(j):
            return .48+j*pitch
        for z in (5.28,11.78,16.34,20.9,25.48):
            w.box(w.length/2,z,w.length-.4,.52,.25,cream,.12)
            w.panel(w.length/2,z+.28,w.length-.5,.61,shadow,.05)
            w.box(w.length/2,z+.88,w.length-.54,.48,.16,bevel,.09)
            if fine:
                for j in range(n*6):
                    w.panel(pos((j+.5)/6),z+.28,.17,.61,stone,.16)
                    w.panel(pos((j+.5)/6),z+.68,.27,.12,cream,.21)
        for j in range(n):
            for z in (13.18,17.74,22.3):
                opening(w,pos(j+.5),z,1.96,3.02,z>22)
        # Paired arcade except for the narrow single bay on 22nd.
        for j,count in ([(0,2),(2,2),(4,2),(6,2)] if avenue else
                        [(0,2),(2,1),(3,2),(5,2)]):
            u = pos(j+count/2)
            opening(w,u,6.58,pitch*count-1.12,4.86,True,hue="66504a")
            if avenue and j in (2,4):
                opening(w,pos(2.46 if j==2 else 5.54),.51,1.68,4.41)
            else:
                opening(w,u,.48,pitch*count-1.09,4.5,hue="293842")
            if j:
                w.box(pos(j),0,.86,.47,5.26,granite,.08)
                m.column(*w.xy(pos(j),.15),5.21,.36,6.67,stone,legs)
                if fine:
                    for sign in (-1,1):
                        m.column(*w.xy(pos(j)+sign*.29,.18),5.28,.16,6.47,cream,6)
        for j in range(1,n):
            big = j%2==(0 if avenue else 1)
            r = .36 if big else .21
            x,y = w.xy(pos(j),.19)
            m.column(x,y,11.72,r,15.12 if big else 13.89,stone,legs)
            if big:
                m.column(x,y,26.84,r,1.22,cream,legs,upper=.05)
            if fine:
                for z in (12.62,16.3,17.19,20.86,21.75,25.44):
                    m.column(x,y,z,r+.07,.15,bevel,8)
        if avenue:
            u = w.length/2
            w.box(u,.01,6.1,1.3,5.42,stone,.52)
            w.arch(u,0,5.44,5.15,bevel,1.23)
            for sign in (-1,1):
                opening(w,u+sign*1.22,.06,1.96,3.93,True,1.36,"322d2a")
                w.box(u+sign*2.77,0,.49,1.57,5.54,cream,.65)
            m.column(*w.xy(u,1.34),0,.25,3.14,cream,legs)
            w.box(u,5.36,6.42,1.58,.26,cream,.67)
            for sign in (-1,1):
                m.quad(w.pt(u+sign*3.03,5.61,1.39),w.pt(u,8.14,1.39),
                       w.pt(u,8.14,-.01),w.pt(u+sign*3.03,5.61,-.01),stone)
            pediment(w,u,5.61,3.03,2.53,1.39)
            dormer(w,u,2.96,True)
            for j in (1,7):
                dormer(w,pos(j),1.31,False)
        else:
            for j in (1,3.5,6):
                dormer(w,pos(j),1.26,False)

    for x,y in [(W+.19,N-.19),(W+.19,S+.5),(E-.51,N-.19)]:
        m.column(x,y,11.48,.32,.91,bevel,legs,upper=.66)
        m.column(x,y,12.39,.66,14.32,stone,legs)
        m.column(x,y,26.71,.52,1.99,shadow,legs)
        for j in range(6):
            t = pi*j/3
            m.column(x+.5*cos(t),y+.5*sin(t),26.67,.12,2.1,cream,5)
        m.column(x,y,28.7,.68,1.63,stone,legs,upper=.07)
        if fine:
            for z in (12.47,16.31,17.22,20.87,21.79,25.46,26.57,28.59):
                m.column(x,y,z,.73,.17,bevel,10)

    # Plain service elevations around the rear recess.
    for a,b,k in [(plan[0],plan[1],5),(plan[1],plan[2],3),
                  (plan[2],plan[3],1),(plan[3],plan[4],4)]:
        w=m.wall(a,b)
        for i in range(k):
            if a==plan[3] and i>0:
                continue
            for z in (14.75 if a == plan[0] else 13.4, 17.96, 22.52):
                opening(w,w.length*(i+.5)/k,z,1.35,2.48)
