"""Judge Building, looking into the corner from Fifth and 16th."""
from math import sin, cos, pi
from art import ashlar, brick, metal, glass, room_window

PLACE = dict(name="Judge Building (110 Fifth Avenue)", group="building",
             at=[-73.99291931, 40.73768723], angle=-29.1,
             frame=420, view=[1, -1, 25, 18.79, 37, -38],
             replace=[[0, 0, 3, 3]])

buff = brick("d7b68e")
stone = ashlar("c6bcb1")
clay = "ac8263"
lip = "edd2aa"
shadow = "59463d"
iron = metal("594442")
verdigris = metal("647e7c")
zinc = metal("a2abaa")
roof = "d3cabe"
W, E, S, N = -24.703, 22.759, -13.296, 14.401
step, service = -13.893, -11.754


def build(m):
    fine = m.detail
    # Keep the light court and the inset loading bay through the whole stack.
    def outline(d=0):
        arc = [(E-1+(1+d)*sin(i*pi/8), S+1-(1+d)*cos(i*pi/8)) for i in range(5)]
        return ([(W, service-d), (step-d, service-d), (step-d, S-d)] + arc +
                [(E+d, N), (-3.78, N), (-3.78, 8.573), (-8.942, 8.573),
                 (-8.942, 11.516), (W, 11.516)])

    m.prism(outline(), 0, 10.4, stone, cap=False)
    m.prism(outline(), 10.4, 48.6, buff, cap=roof)
    # Cornices return around both bends. Only build exposed parts of the moulding.
    def course(z, h, deep, color):
        inner, outer = outline(), outline(deep)
        for i in range(8):
            a,b,c,d = inner[i],outer[i],outer[i+1],inner[i+1]
            m.quad((*b,z),(*c,z),(*c,z+h),(*b,z+h),color)
            m.quad((*a,z+h),(*b,z+h),(*c,z+h),(*d,z+h),color)
            m.quad((*d,z),(*c,z),(*b,z),(*a,z),color)
        for i in (0,8):
            a,b = inner[i],outer[i]
            m.quad((*a,z),(*b,z),(*b,z+h),(*a,z+h),color)

    for args in [(10.25,.22,.26,"e0d6c8"),(14.58,.24,.14,clay),
                 (39.36,.32,.49,clay),(47.15,.45,.32,clay),
                 (47.72,.53,.8,verdigris),(48.32,.28,.98,"869896")]:
        course(*args)
    if fine:
        course(39.71,.13,.56,lip)
        course(47.61,.1,.55,shadow)
        course(48.26,.05,.9,shadow)
        for i in range(48):
            z=10.76+i*.75
            if 14.34<z<14.9 or 39<z<40:
                continue
            b = outline(.105)[3:8]
            for p,q in zip(b,b[1:]):
                m.quad((*p,z),(*q,z),(*q,z+.23),(*p,z+.23),clay)

    def elevation(w, small, broad, avenue=False, loading=False):
        L=w.length

        def pane(s,z,width,h,parts=1,rise=0,paint=None):
            assert width>.25 and h>rise>=0 and h>.25
            shade = paint or room_window("50717b",*w.pt(s,z))
            def shape(width,z,h,mat,out):
                w.panel(s,z,width,h-rise,mat,out)
                if rise:
                    n = (12 if width>4 else 8) if fine else 5
                    base = z+h-rise
                    pt = w.pt(s,base,out)
                    arc=[w.pt(s+width*.5*cos(i*pi/n),base+rise*sin(i*pi/n),out)
                         for i in range(n+1)]
                    for a,b in zip(arc,arc[1:]):
                        m.tri(pt,a,b,mat)
            if fine:
                shape(width+.22,z-.09,h+.22,shadow,.042)
            shape(width,z,h,shade,.094)
            if parts>1:
                for k in range(1,parts):
                    w.panel(s+width*(k/parts-.5),z,.145,h-rise,iron,.153)
            if fine:
                w.box(s,z-.13,width+.34,.27,.11,clay,.085)

        # The superimposed arcades resolve into single lights over the pier axes
        # and triples above the big four-pane loft openings.
        def upper(s,width):
            pane(s,14.89,width,3.11)
            pane(s,36.04,width,2.87)
            pane(s,40.12,width+.12,2.85)
            w.panel(s,43.03,width+.29,.92,iron,.056)
            if fine:
                w.panel(s,43.18,width-.02,.58,"856859",.12)
            pane(s,44.09,width+.12,2.83,rise=.85)

        for s in small:
            upper(s,1.52)
            for i in range(4):
                pane(s,19.44+4.15*i,1.28,3.03)
            pane(s,10.66,1.35,3.18,rise=.68)
            if avenue:
                # Three stone portals, black grille transoms and wreath oculi.
                w.panel(s,.05,2.16,3.49,"653c30",.06)
                for sign in (-1,1):
                    w.panel(s+.5*sign,.58,.83,2.68,glass("35464a"),.13)
                    w.box(s+1.31*sign,.06,.39,.44,5.4,stone,.13)
                    if fine:
                        w.box(s+1.31*sign,5.13,.55,.55,.26,"ede0cd",.18)
                        w.box(s+1.31*sign,.11,.54,.54,.62,"aa9d91",.19)
                w.panel(s,3.88,2.14,1.32,"332f30",.11)
                w.box(s,5.49,3.32,.76,.43,stone,.25)
                if fine:
                    for i in range(-4,5):
                        w.panel(s+i*.22,3.9,.06,1.28,iron,.18)
                    w.box(s,5.94,3.55,.84,.16,"ebdfce",.29)
                for r,out,col in [(1.17,.08,"a89580"),(.94,.145,"efe3ce"),(.69,.21,glass("354449"))]:
                    for j in range(16):
                        def point(k):
                            return w.pt(s+r*cos(k*pi/8),8.16+r*sin(k*pi/8),out)
                        m.tri(w.pt(s,8.16,out),point(j),point(j+1),col)
            else:
                pane(s,.99,1.23,3.3,rise=.56 if s<5 else 0)
                pane(s,6.74,1.16,2.79)

        for s in broad:
            axes=[s-2.36,s,s+2.36]
            for j,x in enumerate(axes):
                width=2.13 if loading and j==1 else 1.72
                upper(x,width)
                if loading:
                    for i in range(4):
                        pane(x,19.44+4.15*i,width,3.03)
                    pane(x,6.52,width,3.26)
                    pane(x,10.66,width,3.18,rise=width*.48)
            if loading:
                w.panel(s,.12,6.79,5.34,iron,.079)
                for j in range(6):
                    w.panel(s+(j-2.5)*1.1,.34,.96,4.88,"736d62",.14)
                w.box(s,5.52,7.36,.58,.32,verdigris,.18)
                continue
            pane(s,.96,6.52,4.39,4,1.06,glass("46646b"))
            pane(s,6.34,6.64,3.23,4)
            w.panel(s,9.64,6.85,.52,iron,.08)
            pane(s,10.51,6.65,3.43,rise=3.28)
            if fine:
                for i in (1,2,3):
                    t=i*pi/4
                    m.beam(w.pt(s,10.66,.192),w.pt(s+3.29*cos(t),10.66+3.23*sin(t),.192),.085,iron,4)
                for i in range(10):
                    def spoke(k,r):
                        return w.pt(s+r*cos(k*pi/10),10.66+r*sin(k*pi/10),.232)
                    m.quad(spoke(i,1.46),spoke(i,1.61),spoke(i+1,1.61),spoke(i+1,1.46),iron)
            for i in range(4):
                z=19.33+4.15*i
                pane(s,z,6.56,3.23,4)
                if i:
                    w.panel(s,z-.89,6.77,.84,"735950",.066)
            for z in (18.39,35.01):
                w.box(s,z,7.28,.63,.4,clay,.19)
                if fine:
                    w.box(s,z+.42,7.39,.73,.13,lip,.22)
                    for j in range(11):
                        w.box(s+(j-5)*.62,z-.22,.28,.42,.21,shadow,.15)

        if fine:
            for i in range(round(L/.74)):
                s=(i+.5)*L/round(L/.74)
                w.box(s,47.28,.33,.61,.42,"afc1b8",.37)
                w.box(s,39.07,.26,.41,.28,clay,.16)
            for x in (0.64,L-.64):
                for i in range(48):
                    z=10.76+i*.75
                    if 14.34<z<14.9 or 39<z<40:
                        continue
                    w.panel(x,z,1.23 if i%2 else .94,.23,clay,.107)

    elevation(m.wall((W,service),(step,service)),[],[5.32],loading=True)
    elevation(m.wall((step,S),(E-1,S)),[2.48,33.34],[9.02,17.91,26.8])
    elevation(m.wall((E,S+1),(E,N)),[1.99,13.04,24.36],[7.46,18.67],avenue=True)

    rear=m.wall((-8.942,11.516),(W,11.516))
    for i in range(9):
        for j in range(6):
            rear.panel(1.5+j*2.54,11.2+i*4.03,1.23,2.37,
                       room_window("566976",*rear.pt(j*2.54,11.2+i*4.03)),.07)
    # Service penthouses registered to the north and west walls.
    def plant(x,y,b,w,d,t):
        m.box(x,y,b,w,d,t-b,"a69988",top="e1dace",bottom=False)
        if fine:
            for k in range(4):
                m.box(x,y-d/2-.046,t-.58-.21*k,w*.61,.14,.12,verdigris,bottom=False)
    plant(-22.74,-7.18,48.6,3.91,9.14,53.2)
    plant(8.57,9.4,48.6,7.65,9.99,53.3)
    plant(3.39,10.91,48.6,2.69,6.96,51.2)
    m.box(14,0,48.6,3.56,4.52,.38,zinc,bottom=False)
    m.box(14,0,48.98,3.21,4.2,.18,glass("495963"),bottom=False)
    if fine:
        for i in range(-3,4):
            m.box(14,i*.56,49.16,3.24,.075,.092,zinc,bottom=False)
        m.box(14,0,49.16,.116,4.24,.134,iron,bottom=False)
    plant(-17,5.72,48.6,5.06,4.13,50.43)
    for x in (-18.2,-15.8):
        m.column(x,5.72,50.43,1.02,.27,zinc,12,cap="485152")
        m.column(x,5.72,50.7,.27,.16,zinc,8)
    m.box(-1,6.17,48.6,4.4,4.44,1.28,verdigris,bottom=False)
    m.column(-1,6.17,49.88,2.03,.34,iron,16)
    m.column(-1,6.17,50.22,1.94,5.1,"997153",16,cap=False)
    m.column(-1,6.17,55.32,2.04,1.23,zinc,16,upper=.12)
    if fine:
        for i in range(5):
            m.column(-1,6.17,50.44+1.12*i,1.98,.087,iron,16,cap=False)
        for i in range(11):
            m.box(-12+i*1.58,2.3,48.6,1.46,.59,.083,"90877c",bottom=False)
