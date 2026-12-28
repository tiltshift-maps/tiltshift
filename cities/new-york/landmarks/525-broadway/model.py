"""Broadway runs along local X, Spring along Y."""
from math import sqrt
from art import brick, metal, glass, room_window

PLACE = dict(name="525 Broadway", group="building", at=[-73.99918462, 40.72305314],
             angle=56.504739, view=[2,-3,20,19.22,49,-112],
             replace=[[0,0,3,3]],
             buildingCut=[[(-7.55,14.4),(7.55,14.4),(7.55,15.16),(-7.55,15.16)]])

A, B, C, D = (-7.5795,-15.161), (7.5728,-15.161), (7.5795,15.161), (-7.5728,15.161)
clay = brick("a96249")
cream, buff, shadow = "e4d4b7", "c3ab8e", "654638"
bronze = metal("533e34")
slate = "645e59"


def portal(w, s, office):
    w.panel(s,0,2.34,3.5,bronze,.21)
    for side in (-1,1):
        w.panel(s+side*.46,.27,.72,2.37,glass("354954"),.25)
        w.box(s+side*1.2,0,.34,.42,3.4,buff,.24)
        w.box(s+side*1.2,3.22,.49,.5,.21,cream,.27)
        if w.model.detail:
            w.panel(s+side*.16,1,.06,.7,buff,.29)
            for i in (-1,0,1):
                w.panel(s+side*1.2+i*.08,.28,.035,2.8,shadow,.47)
    w.panel(s,2.8,1.86,.36,glass("36414a"),.25)
    w.box(s,3.42,2.96,.6,.55,cream,.29)
    w.box(s,3.97,3.17,.8,.16,buff,.36)
    if not office and w.model.detail:
        for i in range(7):
            w.box(s,4.13+i*.07,2.88*sqrt(1-((i+1)/8)**2),.54,.07,cream,.31)


def bank(w, centers, front):
    n=w.length
    w.box(n/2,0,n,.18,1.76,"a89e91")
    w.box(n/2,1.76,n,.3,.17,buff)
    for j,s in enumerate(centers):
        if w.model.detail:
            w.arch(s,1.86,3.96,6.64,brick("80402f"),.10)
        w.arch(s,1.93,3.56,6.35,bronze,.13)
        w.arch(s,2,3.32,6.13,glass("405761"),.16)
        for i in (range(-2,3) if w.model.detail else (-1,1)):
            x=i*.56
            w.panel(s+x,2,.088,4.47+sqrt(1.66**2-x*x),bronze,.19)
        for z in ((3.1,4.31,5.46,6.47,7.39) if w.model.detail else (4.31,6.47)):
            w.panel(s,z,3.32 if z<7 else 2.72,.09,bronze,.2)
        w.box(s,8.05,.33,.29,.56,buff,.13)
        if (front and j!=1) or (not front and j==2):
            portal(w,s,front and j==0)
    if not front:
        w.panel(n-1.57,2,1.26,5.8,bronze,.13)
        w.panel(n-1.57,2.16,1.06,5.4,glass("415866"),.16)


def pair(w,s,z,attic=False):
    paint=room_window("50616a",*w.pt(s,z+(.9 if w.length<20 else 1.4)))
    if attic:
        if w.model.detail:
            w.arch(s,z-.13,3.15,4.19,buff,.045)
            w.arch(s,z-.12,2.86,3.97,bronze,.07)
        w.arch(s,z,2.6,3.68,paint,.11)
        for side in (-1,1):
            w.box(s+side*1.68,z-.49,.68,.31,4.67,cream,.07)
            w.box(s+side*1.68,z+2.2,.82,.38,.2,buff,.1)
            w.panel(s+side*.52,z,.095,3.53,bronze,.16)
        w.panel(s,z+2.35,2.63,.11,bronze,.17)
        w.box(s,z-.4,2.85,.43,.27,buff,.14)
        if w.model.detail:
            for i in range(-4,5):
                w.panel(s+i*.28,z-.37,.105,.18,shadow,.38)
        return
    for side in (-1,1):
        x=s+.83*side
        w.panel(x,z-.09,1.46,2.53,bronze,.055)
        w.panel(x,z,1.24,2.31,paint,.10)
        if w.model.detail:
            w.panel(x,z+1.15,1.27,.105,bronze,.14)
            w.panel(x,z,.055,2.3,bronze,.15)
            w.box(x,z+2.44,1.53,.19,.15,brick("844431"),.02)
    w.box(s,z-.19,3.23,.32,.14,buff,.06)


def street(w,front):
    n=w.length
    centers=[2.55+5.02*i for i in range(3)] if front else [2.82+5.28*i for i in range(5)]
    bank(w,centers,front)
    for z,h,d,c in [(9,.23,.38,buff),(9.23,.38,.26,cream),(9.61,.13,.36,buff),
                    (12.85,.46,.31,cream),(13.31,.2,.55,shadow),(13.51,.14,.63,buff),
                    (33.6,.21,.35,buff),(33.81,.39,.55,cream),(34.2,.19,.74,buff),
                    (38.59,.25,.36,buff),(38.84,.35,.63,cream),(39.19,.16,.82,shadow)]:
        w.box(n/2,z,n,d,h,c)
    # Brick cartouches framed by the continuous second-floor stone belt.
    w.panel(n/2,9.74,n,3.11,cream,.025)
    for j,s in enumerate(centers):
        if j:
            x=(s+centers[j-1])/2
            w.panel(x,10,1.45,2.62,clay,.068)
            w.panel(x,10.36,1.76,1.9,clay,.073)
        for z in (10.16,14.56,18.61,22.66,26.71,30.76):
            pair(w,s,z)
        pair(w,s,34.86,True)
    if not front:
        x=n-1.57
        for z in (10.16,14.56,18.61,22.66,26.71,30.76,34.86):
            h=3.35 if z>34 else 2.31
            w.panel(x,z-.11,1.53,h+.22,bronze,.068)
            w.panel(x,z,1.29,h,room_window("415864",*w.pt(x,z+1.4)),.11)
            w.panel(x,z+h*.5,1.3,.09,bronze,.15)
            w.box(x,z-.24,1.62,.34,.14,buff,.05)
    if w.model.detail:
        for i in range(round(n/.44)):
            w.box(.22+i*.44,33.58,.22,.36,.25,cream,.1)


def roof(m):
    # The three raised planes have different heights and doglegs.
    m.prism([(-7.578,-11.66),(-1.96,-11.66),(-1.96,-7.3),(-3.34,-7.3),
             (-3.34,-4.2),(-7.577,-4.2)],39.9,42.6,brick("8e5141"),"dfd9cb")
    m.box(-4.81,.99,39.9,5.53,10.38,5.1,brick("835047"),top="b8b3aa",bottom=False)
    m.prism([(-.83,10.31),(1.5,10.31),(1.5,11.26),(5.67,11.26),
             (5.67,15.16),(-.83,15.16)],39.9,43.2,"bcb4a9","e9e4d7")
    m.box(1.1,13,43.2,2.16,1.53,.22,slate)
    m.box(-4.9,-.2,45,3.7,5.88,.24,slate)
    for y in ((-2,0,2) if m.detail else ()):
        m.box(-4.9,y,45.24,3.4,1.36,.28,"ada69b")
    # Small round rooftop vessel at the court end.
    m.column(-5.6,4.32,45,1.48,.45,slate)
    m.column(-5.6,4.32,45.45,1.36,1.16,"967253")
    m.column(-5.6,4.32,46.61,1.47,.52,"77624e",upper=.12)
    for y in (-7.52,1.65):
        m.box(1.42,y,39.9,2.36,4.28,.39,slate)
        m.box(1.42,y,40.29,2.12,4.05,.14,glass("50616a"))
        if m.detail:
            for i in range(-3,4):
                m.box(1.42,y+i*.56,40.43,2.19,.067,.09,"cec8b9")
    for y in (-6.6,-4.7,-2.8,-.9,1):
        m.box(4.45,y,39.9,1.58,1.63,.94,"ada69e",top="cec6b6")
        if m.detail:
            m.column(4.45,y,40.84,.54,.09,slate,8)
    m.box(5.66,-2.5,39.9,.52,12,.52,"c0bcb6")
    m.box(0,-15,39.9,15.14,.31,.42,clay,top=buff)
    m.box(7.41,.16,39.9,.31,30,.42,clay,top=buff)


def build(m):
    e,f,g=(-2.36,15.161),(-2.36,6.16),(-7.575,6.16)
    m.prism([A,B,C,D],0,14,clay,cap=False)
    m.cap([g,f,e,D],14,slate)
    m.prism([A,B,C,e,f,g],14,39.9,clay,"ded9cc")
    street(m.wall(A,B),True)
    street(m.wall(B,C),False)
    for w in (m.wall(e,f),m.wall(f,g)):
        for z in (15,19,23,27,31,35):
            for i in range(int(w.length/2)):
                x=(i+.5)*w.length/int(w.length/2)
                w.panel(x,z,1.13,2.1,room_window("48545a",*w.pt(x,z)),.075)
                if m.detail:
                    w.panel(x,z+1.05,1.15,.1,bronze,.12)
    roof(m)
