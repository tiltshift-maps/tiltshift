from math import cos, sin, pi
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="Presbyterian Building · 156 Fifth Avenue",
             at=[-73.99127211, 40.74003262], angle=-28.93, group="building",
             view=[2, -2, 30, 18.88, 57, -26], replace=[[0, 0, 3, 3]],
             buildingCut=[[(12.345,15.76),(28.025,15.76),(28.025,16.545),(12.345,16.545)]])

plan = [(-30.62,-11.82),(28.03,-11.82),(28.03,16.55),(12.34,16.55),
        (12.34,.6),(3.06,.6),(3.06,11.78),(-14.44,11.78),(-14.44,.76),
        (-20.10,.76),(-20.10,11.78),(-30.62,11.78)]
stone, trim, shadow = ashlar("d8cbb6"), "efe3ce", "ab9984"
back, slate, roof = brick("a9816b"), metal("aea99e"), metal("e1dccd")
iron = metal("49454a")


def build(m):
    fine = m.detail
    walls = list(m.walls(plan))
    for i,w in enumerate(walls):
        w.panel(w.length/2,0,w.length,52,stone if i<2 else back,0)
    m.cap(plan,52,"94887d")
    # Plain brick returns, including two deep light wells.
    for i,w in enumerate(walls[2:],2):
        n = int(w.length/2.55)
        for j in range(n):
            s = (j+.5)*w.length/n
            for floor in range(2 if i != 11 else 4,11):
                if i==2 and floor<9:
                    continue
                z=11.45+(floor-2)*4.43
                pane=room_window("54616a",*w.pt(s,z))
                w.panel(s,z,1.18,2.56,pane,.065)
                if fine:
                    w.panel(s,z-.16,1.48,.16,"c3aa91",.08)
                    w.panel(s,z+1.45,1.2,.11,iron,.13)

    def arc(w,s,z,r,band,out,paint,segments):
        for j in range(segments):
            def p(k,b):
                a=pi*k/segments
                return w.pt(s+b*cos(a),z+b*sin(a),out)
            m.quad(p(j,r),p(j,r+band),p(j+1,r+band),p(j+1,r),paint)

    def portal(w,s,main):
        r,z=(3.1,5.25) if main else (2.55,2.15)
        h=z+r+1.15
        w.box(s,0,2*r+2.35,.56,h,stone,.22)
        w.arch(s,0,2*r,z+r,glass("302d33"),.56,16)
        for k in range(3 if fine else 1):
            d=.63+k*.09
            arc(w,s,z,r+k*.28,.28,d,(shadow,trim,"c7b59b")[k],16)
            for sign in [-1,1]:
                x=s+sign*(r+.14+k*.28)
                w.box(x,0,.28,.32,z,trim,d-.13)
                w.box(x,z-.34,.32,.42,.34,shadow,d-.1)
        w.box(s,h-.32,2*r+2.62,.98,.36,trim,.32)
        for j in [-1,0,1]:
            x=s+j*r*.61
            w.panel(x,.1,r*.55,2.69,glass("544748"),.64)
            if fine:
                arc(w,x,2.79,r*.26,.12,.71,"ba9670",10)
                w.panel(x,.1,.08,2.65,"c8a37c",.72)
        if main:
            w.panel(s,3.83,5.98,.64,"bc9872",.68)
            for j in [-1,1]:
                w.panel(s+j*1.16,4.47,.15,3.4,iron,.71)

    for avenue,w in enumerate(walls[:2]):
        count=3 if avenue else 6
        step=w.length/count
        # Projecting ashlar courses and the modillion cornice.
        for z,h,d,c in [(15.35,.47,.51,shadow),(15.82,.25,.62,trim),
                        (46.8,.26,.35,trim),(51,.32,.54,shadow),(51.32,.68,.94,trim)]:
            if not avenue:
                m.prism([(-30.62,-11.82-d),(28.03+d,-11.82-d),
                         (28.03+d,16.55),(27.95,16.55),(27.95,-11.74),
                         (-30.62,-11.74)],z,z+h,c,bottom=True)
        if fine:
            for j in range(count*11):
                w.box((j+.5)*step/11,50.82,.39,.79,.45,stone,.34)
        for b in range(count):
            s=(b+.5)*step
            proud=0 if not avenue and b in (2,3) else .19
            span=step-2.36
            if proud:
                w.box(s,0,step,.44,51,stone,-.03)
            if b==(1 if avenue else 2):
                portal(w,s,bool(avenue))
            else:
                w.panel(s,.15,span,4.86,iron,.26)
                for j in [-1,0,1]:
                    x=s+j*span/3
                    w.panel(x,.31,span/3-.16,3.9,room_window("49505a",*w.pt(x,.31)),.34)
                w.box(s,5.23,span+.16,.41,.32,shadow,.11)
            # Third floor and shaft windows. Split sash shares a single light.
            for f,z in enumerate([6.25,11.15]+[16.6+4.23*i for i in range(6)]):
                if f==0 and avenue and b==1:
                    continue
                ht=[3.62,3.54][f] if f<2 else 3.08
                if fine:
                    w.panel(s,z-.12,span+.16,ht+.24,shadow,proud+.05)
                    w.box(s,z-.3,span+.36,.59,.22,trim,proud)
                for j in [-1,0,1]:
                    x=s+j*span/3
                    color=("586574","697787","56616b")[(b+f+j)%3]
                    w.panel(x,z,span/3-.38,ht,room_window(color,*w.pt(x,z)),proud+.12)
                    if fine:
                        w.panel(x,z,.096,ht,iron,proud+.2)
                        w.panel(x,z+ht*.51,span/3-.38,.098,iron,proud+.26)
                if fine and f==1:
                    for sign in [-1,1]:
                        m.column(*w.xy(s+sign*span/6,.24),z,.21,ht,trim,8)
            r=span/2
            w.arch(s,41.88,span,r+.91,room_window("596776",*w.pt(s,41.88)),proud+.1,12)
            arc(w,s,42.79,r,.37,proud+.24,trim,12)
            if fine:
                arc(w,s,42.79,r+.37,.14,proud+.18,shadow,12)
                w.box(s,41.54,span+.39,.64,.33,shadow,proud)
            if fine:
                for j in [-1,0,1]:
                    w.panel(s+j*2*r/3,43.12,2*r/3-.3,.11,iron,proud+.3)
                    w.panel(s+j*2*r/3,41.88,.095,4.45 if not j else 3.29,iron,proud+.36)
            for sign in [-1,1]:
                x=s+sign*r/3
                w.panel(x,41.88,.29,4.03,stone,proud+.18)
                if fine:
                    x=s+sign*(r+.26)
                    w.box(x,16.08,.44,.62,26.68,trim,proud)
                    w.box(x,42.36,.67,.82,.43,shadow,proud)
            for j in range(6):
                x=s+(j-2.5)*span/6
                w.panel(x,47.45,span/6-.25,3.22,room_window("606978",*w.pt(x,47.45)),.29)
                if fine and j<5:
                    m.column(*w.xy(x+span/12,.27),47.23,.16,3.57,trim,7)

    # L-shaped pale metal hip around a flat service deck.
    eave=[(-30.62,-11.82),(28.03,-11.82),(28.03,16.55),(12.34,16.55),
          (12.34,.6),(-30.62,.6)]
    ridge=[(-25,-5.9),(21.8,-5.9),(21.8,11.4),(18.4,11.4),(18.4,-4.3),(-25,-4.3)]
    m.prism(eave,52,59.5,roof,roof=ridge)
    m.box(-25.36,5.6,52,10.52,9.68,7.5,back,top="817e79",bottom=False)
    m.box(-5.69,6.27,52,17.5,11.02,3,back,top="bfb9ad",bottom=False)
    m.box(-5.69,3.55,55,17.5,5.58,4.5,slate,top="d6d1c5",bottom=False)
    m.box(-9.05,1.72,52.1,3.42,9.22,10.4,stone,top="eee6d5",bottom=False)
    m.box(-2.5,8.46,55,2.36,3.7,2.4,slate,bottom=False)
    m.box(-25.36,11.11,52,10.52,1.34,4.1,back,bottom=False)
    if fine:
        for x in [-30.49,-20.23]:
            m.box(x,5.6,59.47,.26,9.68,.36,trim)
        for y in [.9,10.3]:
            m.box(-25.36,y,59.47,9.98,.26,.36,trim)
        for x in [-23.15,-21.38]:
            m.box(x,2.52,59.48,1.5,2.72,.64,slate)
            for y in [1.92,3.11]:
                m.column(x,y,60.12,.51,.14,iron,10)
        for x in [-13,-11.6,-5.41,-3.89]:
            m.box(x,2.08,59.43,.99,1.67,.44,slate,top="827e75")
        for k in range(7):
            m.box(-7.28,2.69,59.82+k*.29,.18,3.64,.14,iron)
    # Southwest chimney and the tank on the lower north terrace.
    m.column(-28.85,-9.94,52,1.44,9.12,stone,8)
    m.column(-28.85,-9.94,61.12,1.61,.71,shadow,8,cap="474142")
    m.column(1.02,9.42,55,1.84,1.18,iron,12)
    m.column(1.02,9.42,56.18,1.65,4.14,"96725a",12)
    m.column(1.02,9.42,60.32,1.76,.82,"ba9374",12,upper=.13)
    if fine:
        for z in [56.24,57.6,59.13,60.13]:
            m.column(1.02,9.42,z,1.69,.1,iron,12)
    for x in [-20,-18,-2,0,8,10]:
        m.box(x,-5.2,59.42,1.35,1.14,.32,iron,top=glass("84949c"))
    for y in [2,5.5,8.99]:
        m.box(20.04,y,59.48,2.8,2.42,.27,slate,top=glass("738896"))
    for avenue,w in enumerate(walls[:2]):
        n=3 if avenue else 9
        spacing=w.length/n
        for j in range(n):
            center=avenue and j==1
            x=spacing*(j+.5)
            if avenue and j==0:
                x+=.65
            if not avenue:
                x+=(.89-j*.22)
            width=6.1 if center else 4.52
            peak=61.68 if center else 59.43
            base=55.62
            corner=(avenue and j==0) or (not avenue and j==8)
            depth=2.5 if corner else 4.5
            w.box(x,52,width,depth,base-52,stone,.18-depth/2)
            def vertex(sign,z,d):
                # Hips shorten the cheeks where the first two gables meet.
                if corner:
                    d=max(d,-2.32 if sign else -3.44)
                return w.pt(x+sign*width/2,z,d)
            for side in [-1,1]:
                m.quad(vertex(side,base,.18),vertex(0,peak,.18),
                       vertex(0,peak,-5.9),vertex(side,base,-5.9),slate)
            m.tri(vertex(-1,base,.18),vertex(1,base,.18),vertex(0,peak,.18),trim)
            m.tri(vertex(-1,base,-5.9),vertex(0,peak,-5.9),vertex(1,base,-5.9),stone)
            if not center:
                w.box(x,base-.27,width+.37,.58,.27,trim,.08)
            pane=room_window("536271",*w.pt(x,52.44))
            if center:
                w.arch(x,52.44,4.28,4.84,pane,.28,12)
                arc(w,x,55.14,2.14,.28,.38,shadow,12)
            else:
                w.panel(x,52.44,3.3,2.62,pane,.28)
            if fine:
                for sign in [-1,1]:
                    w.panel(x+sign*.64,52.44,.17,2.62,trim,.36)
                    m.wire(vertex(sign,base,.2),vertex(0,peak,.2),.105,shadow)
                m.column(*w.xy(x,.1),peak-.2,.19,.58,trim,6,upper=.08)
            if center:
                for sign in [-1,1]:
                    w.box(x+sign*2.86,52,.56,.75,5.07,trim,.21)
                    m.column(*w.xy(x+sign*2.86,.2),57.07,.36,.95,stone,6,upper=.06)
            if j and (avenue or j%3):
                w.box(x-spacing/2,52,2.86 if avenue else 1.79,2.56,2.98,stone,-1.26)
                w.arch(x-spacing/2,52.37,1.25,2.19,glass("54535a"),.12,8)
