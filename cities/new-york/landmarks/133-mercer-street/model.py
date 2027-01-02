"""Mercer Street loft. Local X follows the facade toward Prince Street."""
from math import atan2, hypot
from art import ashlar, brick, circle, glass, metal, room_window

PLAN = [(-3.944,-9.895), (4.739,-9.894), (4.741,1.612),
        (2.705,1.611), (2.706,11.274), (-3.942,11.274)]
PLACE = dict(name="133 Mercer Street", group="building",
             at=[-73.99898164,40.72446709], angle=57.3163,
             replace=[[0,0,2,2]], buildingCut=[[4.35,-.6,.78,4.42]],
             view=[.4,-8.8,23.7,19.99,41,-94], frame=320)

iron = metal("343337")
sash = metal("514942")
trim = ashlar("e4cfac")
stone = ashlar("ccb495")
zinc = metal("838581")
front = -9.895
center = .398


def build(m):
    box = m.box
    m.prism(PLAN, 0, 31.6, brick("ac5947"), cap="bcb4a1")

    # Face blocks start at the wall and project toward Mercer.
    def face(x,z,w,h,d,color,start=0):
        box(center+x,front-start-d/2,z,w,d,h,color)

    def rod(a,b,r=.045,paint=iron):
        m.beam(a,b,r,paint,4)

    # Black shop surround, display to left, two independent entrances.
    face(0,0,8.66,3.08,.085,iron)
    face(0,3.08,8.66,5.78,.09,stone)
    face(0,.04,6.28,4.36,.155,sash)
    for x,w in [(-1.54,2.82),(.75,1.4),(2.28,1.28)]:
        face(x,.17,w,2.58,.09,glass("48525a"),.14)
        face(x,2.9,w,1.23,.09,glass("855d60" if x<0 else "504946"),.14)
        if m.detail:
            if x>0:
                face(x-.44,.92,.055,.65,.06,trim,.23)
                face(x,.38,w,.1,.045,iron,.23)
            else:
                for i in range(-6,7):
                    face(x+i*.21,2.9,.024,1.23,.03,iron,.23)
                for i in range(5):
                    face(x,3.05+i*.22,w,.023,.03,iron,.23)
    face(0,4.17,6.56,.19,.34,iron)
    face(0,8.43,8.68,.26,.33,trim)
    face(0,8.69,8.68,.18,.23,stone)
    # Shallow segmental arch and pendant keystone.
    for s in (-1,1):
        face(3.21*s,4.36,.32,2.68,.21,trim)
        face(3.97*s,3.08,.33,5.35,.16,trim)
    for i in range(-7,7):
        a,b=i*.465,(i+1)*.465
        def spring(t):
            return (center+t,front-.19,7.77-.072*t*t)
        rod(spring(a),spring(b),.24,trim)
    face(0,7.54,.53,1.07,.41,trim)
    face(0,7.81,.26,.62,.13,stone,.41)
    if m.detail:
        for i in range(-12,13):
            face(i*.335,8.23,.16,.2,.19,trim,.08)

    levels = [4.5,8.93,12.76,16.45,20.14,23.92,27.65]
    # Three-part glazing, with a canted metal oriel on floors four to six.
    for i,z in enumerate(levels):
        bay = 2 <= i <= 4
        span = 3.04 if i==0 else 2.32 if bay else 2.55
        half = 1.01
        h = [2.49,2.58,2.83,2.83,2.83,2.48,2.46][i]
        lip = .69 if bay else .21
        end = .175
        path = [(center-span,front-end),(center-half,front-lip),
                (center+half,front-lip),(center+span,front-end)]
        outline = path+[(center+span,front+.03),(center-span,front+.03)]
        m.prism(outline,z-.12,z+h+.51,metal("625d54") if bay else sash,bottom=True)
        for j,((x,y),(u,v)) in enumerate(zip(path,path[1:])):
            length = hypot(u-x,v-y)
            theta = atan2(v-y,u-x)
            def strip(d,w,bottom,height,paint,offset):
                box((x+u)/2+(v-y)*offset/length,(y+v)/2-(u-x)*offset/length,
                    bottom,w,d,height,paint,theta)
            pane = room_window("708997" if (i+j)%3 else "536974",
                               (x+u)/2,(y+v)/2,z+.22)
            strip(.066,length-.14,z+.22,h,pane,.026)
            if m.detail:
                strip(.054,length-.12,z+.22+h*.54,.065,iron,.08)
                strip(.045,length-.12,z+h+.02,.05,iron,.08)
        for x,y in path[1:3]:
            box(x,y-.04,z,.18,.21,h+.44,trim if not bay else zinc)
            if m.detail:
                for t in (.06,h+.16):
                    box(x,y-.06,z+t,.25,.26,.11,stone)
        if bay:
            m.prism([(x,y-.08) for x,y in path]+[(center+span,front),(center-span,front)],
                    z+h+.24,z+h+.44,zinc,bottom=True)
        if i in (1,5,6):
            face(0,z+h+.39,5.51,.23,.34,zinc if i==1 else trim)
    for s in (-1,1):
        face(3.43*s,21.41,1.28,2.32,.13,stone)
        face(3.77*s,23.73,.62,3.52,.17,trim)
        face(3.43*s,12.12,.62,.62,.14,stone)
        for z,r in [(22.28,.59),(12.43,.237)]:
            x = center+3.43*s
            m.beam((x,front-.11,z),(x,front-.3,z),r,trim,12)
            if m.detail:
                m.beam((x,front-.28,z),(x,front-.35,z),r*.73,stone,12)
    for z,h,d in [(23.58,.32,.38),(27.27,.39,.31),(30.83,1.15,.22),(31.98,.14,.32)]:
        face(0,z,8.68,h,d,trim)
    escape(m,levels)
    court(m,levels)
    roof(m)


def escape(m,levels):
    # Full balconies alternate with short half-landings on the right.
    box = m.box
    y = front-1.56
    left,right,outer = center-2.65,center+2.48,center+4.02

    def landing(a,b,z,n):
        if m.detail:
            # Open grating on cross members. Keep the overview slab thin.
            for j in range(9):
                box((a+b)/2,front-.03-j*.19,z-.06,b-a,.082,.06,iron)
            for j in range(0,n+1,3):
                box(a+(b-a)*j/n,front-.77,z-.132,.07,1.58,.074,iron)
            if n == 24:
                for j in (6,18):
                    x = a+(b-a)*j/n
                    diamond = [(x,y,.16+z),(x+.21,y,.51+z),
                               (x,y,.89+z),(x-.21,y,.51+z)]
                    for u,v in zip(diamond,diamond[1:]+diamond[:1]):
                        m.beam(u,v,.025,iron,4)
        else:
            box((a+b)/2,front-.77,z-.085,b-a,1.58,.085,iron)
        box((a+b)/2,y,z+.86,b-a,.075,.075,iron)
        for x in (a,b):
            box(x,front-.78,z+.86,.075,1.56,.075,iron)
            box(x,front-.045,z,.065,.095,.86,iron)
        for j in range(n+1):
            x = a+(b-a)*j/n
            if m.detail:
                box(x,y+.02,z-.03,.052,.057,.9,iron)
            else:
                m.quad((x-.04,y,z),(x+.04,y,z),(x+.04,y,z+.9),(x-.04,y,z+.9),iron)
        if m.detail:
            box((a+b)/2,y+.01,z+.14,b-a,.05,.043,iron)
            for j in range(0,n,3):
                x = a+(b-a)*j/n
                m.beam((x,front,z-.57),(x,y+.33,z-.09),.044,iron,4)
    for i,z in enumerate(levels):
        landing(left,right,z,24 if m.detail else 5)
        if not i:
            continue
        lo = levels[i-1]
        mid = (lo+z)/2
        landing(outer-.98,outer+.25,mid,6 if m.detail else 2)
        for start,finish,h,k in [(right-.05,outer-.87,lo,mid),
                                 (outer-.87,right-.05,mid,z)]:
            for depth in (.37,1.23):
                m.beam((start,front-depth,h),(finish,front-depth,k),.089,iron,4)
                m.beam((start,front-depth,h+.89),(finish,front-depth,k+.89),.045,iron,4)
                for t in ((0,.5,1) if m.detail else (0,1)):
                    x,y0,z0 = start+(finish-start)*t,front-depth,h+(k-h)*t
                    m.quad((x-.03,y0,z0),(x+.03,y0,z0),
                           (x+.03,y0,z0+.9),(x-.03,y0,z0+.9),iron)
            if m.detail:
                for j in range(1,8):
                    box(start+(finish-start)*j/8,front-.8,h+(k-h)*j/8,.16,.92,.054,iron)
    for x in (center-.4,center+.14):
        box(x,front-.98,27.6,.064,.07,4.75,iron)
        box(x,front-.47,32.29,.064,1.08,.06,iron)
    for i in range(12 if m.detail else 6):
        box(center-.13,front-.98,27.85+i*(.37 if m.detail else .74),.54,.07,.045,iron)


def court(m,levels):
    # Workshop sash on rear wall and return into the narrow light well.
    for x,y,side in [(-2.76,11.274,False),(-.65,11.274,False),(1.51,11.274,False),
                     (2.706,5.19,True),(2.706,8.8,True)]:
        for z in levels:
            def panel(w,d,b,h,paint,off):
                if not m.detail:
                    def point(u,v):
                        return (x+off,y+u,v) if side else (x-u,y+off,v)
                    m.quad(point(-w/2,b),point(w/2,b),point(w/2,b+h),point(-w/2,b+h),paint)
                elif side:
                    m.box(x+off,y,b,d,w,h,paint)
                else:
                    m.box(x,y+off,b,w,d,h,paint)
            panel(1.36,.09,z+.49,2.17,sash,.025)
            panel(1.17,.065,z+.58,1.96,room_window("647985",x,y,z+.58),.09)
            if m.detail:
                panel(1.53,.24,z+.37,.12,stone,.09)
                panel(.047,.044,z+.58,1.96,iron,.14)
                for k in range(1,4):
                    panel(1.17,.04,z+.58+k*.49,.046,iron,.14)


def roof(m):
    for (x,y),(u,v) in zip(PLAN,PLAN[1:]+PLAN[:1]):
        length = hypot(u-x,v-y)
        m.box((x+u)/2-(v-y)*.095/length,(y+v)/2+(u-x)*.095/length,
              31.6,length,.19,.38,brick("954f41"),atan2(v-y,u-x),top=stone)
    # Registered 34.8 m headhouse, with a thin folded cap.
    m.box(2.78,-5.7,31.6,3.92,2.5,3.06,ashlar("b59c80"))
    m.box(2.78,-5.7,34.66,4,2.61,.14,"d6cfb9")
    m.box(-1.86,1.35,31.6,1.9,3.21,.42,zinc)
    m.box(-1.86,1.35,32.02,1.62,2.94,.12,glass("50616a"))
    if m.detail:
        for i in (-1,0,1):
            m.box(-1.86,1.35+i*.73,32.14,1.67,.06,.046,zinc)
        m.box(.79,-5.62,31.6,.08,.96,2.27,sash)
        for i in range(7):
            m.box(2.8,-4.43,33+i*.14,1.14,.07,.085,iron)
    # Small round rear roof feature interpreted as a tank on a solid curb.
    x,y = .75,9.12
    n = 16 if m.detail else 10
    m.box(x,y,31.6,2.48,2.48,.76,sash)
    m.column(x,y,32.36,1.34,2.92,"96694b",n,cap=False)
    m.cap(circle(x,y,1.34,n),32.36,sash)
    for z in ([32.36,32.79,33.4,34.12,34.76,35.19] if m.detail else [32.36,35.19]):
        m.column(x,y,z,1.39,.09,iron,n)
        m.cap(circle(x,y,1.39,n),z,iron,[circle(x,y,1.34,n)])
    m.column(x,y,35.28,1.4,.64,zinc,n,upper=.12)
    m.column(x,y,35.92,.13,.17,iron,n)
