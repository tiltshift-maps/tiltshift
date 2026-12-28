"""Goldcrest's former warehouse at Washington and Horatio."""
from math import sin, cos, pi
from art import brick, metal, glass, room_window

PLAN = [(-14.3499,-6.3866), (14.0296,-6.4302), (14.0494,6.4328), (-13.727,6.4753)]
PLACE = dict(name="Goldcrest Post — 799 Washington Street",
             at=[-74.00781025,40.73889028], angle=0, group="building",
             view=[-1,-1,11,19.80,50,51], detail=52, replace=[[0,0,1,1]],
             buildingCut=[[(-12.51,6.44),(-.30,6.44),(-.30,6.4547),(-12.51,6.4734)]])

red = brick("a7604b")
trim = brick("884536")
stone = "c7b29a"
sash = metal("59665c")
iron = metal("404a43")
shadow = "392e2b"


def opening(m, w, s, z, width, h, n, rise=0, base=False):
    pane = room_window("486069" if not base else "374b50", *w.pt(s,z))
    width2 = width-.18
    w.panel(s,z,width,h,shadow)
    w.panel(s,z+.07,width2,h-.07,pane,.066)
    if rise:
        # Shallow segmental relieving arches, round at the two small ends.
        def curve(i, band, depth):
            t = pi*i/12
            return w.pt(s+(width/2+band)*(-cos(t)),
                        z+h+(rise+band)*sin(t),depth)
        for i in range(12):
            m.tri(w.pt(s,z+h,.066),curve(i+1,0,.066),curve(i,0,.066),pane)
            if m.detail:
                m.quad(curve(i,0,.105),curve(i+1,0,.105),
                       curve(i+1,.18,.105),curve(i,.18,.105),trim)
        for i in (-1,0,1):
            w.box(s+i*width/2,z+h+(rise if not i else 0)-.07,
                  .22 if n>1 else .13,.16,.34,stone,.075)
    if not base:
        w.box(s,z-.105,width+.18,.24,.11,stone,.075)
    else:
        w.panel(s,z,width-.12,.68,sash,.09)
    for i in range(1,n):
        p = s+width2*(i/n-.5)
        w.panel(p,z+.04,.085,h-.04+rise*.78,sash,.115)
    if m.detail:
        for sign in (-1,1):
            w.panel(s+sign*(width2/2-.03),z,.065,h,sash,.109)
        w.panel(s,z+h*(.79 if base else .47),width2,.076,sash,.12)
        w.panel(s,z+h-.085,width2,.085,iron,.11)
        if base:
            for i in range(n):
                w.panel(s+width2*((i+.5)/n-.5),z+.09,width2/n-.14,.48,iron,.13)


def elevation(m,w,long):
    length = w.length
    mid = length/2
    bays = [(2.32,1.18,1), (6.54,3.38,3), (11.67,3.38,3),
            (16.81,3.38,3), (21.94,3.38,3), (26.12,1.18,1)] if long else [
            (3.54,3.64,3),(9.42,3.64,3)]
    for floor,z in enumerate((5.67,8.99,12.31,15.63)):
        for s,width,n in bays:
            arch = floor==3
            opening(m,w,s,z,width,1.89 if arch else 2.17,n,
                    (.56 if n==1 else .42) if arch else 0)
    attic = [(s+i*.98,1.03,1) for s,_,n in bays for i in ((-1,1) if n==3 else (0,))] if long else bays
    for s,width,n in attic:
        opening(m,w,s,18.92,width,1.84,n)
        if m.detail:
            w.panel(s,20.81,width,.29,trim,.055)
            for i in range(-n,n+1):
                w.box(s+i*width/(2*n+1),20.84,width/(2*n+1)*.55,.15,.22,red,.08)
    for z in (4.83,18.39):
        w.box(mid,z,length,.24,.18,stone,.10)
        if m.detail:
            for i in range(4):
                w.box(mid,z-.30+.075*i,length,.065+.038*i,.075,red,.025)
    # Pressed metal crown on deep brackets, with a separate dentil course.
    for z,d,h,c in [(21.19,.26,.17,iron),(21.36,.34,.49,metal("675e52")),
                    (21.85,.84,.23,iron),(22.08,1.04,.16,metal("887e6c")),
                    (22.24,1.15,.16,metal("514d46"))]:
        w.box(mid,z,length+d*.42,d,h,c,d*.39)
    if m.detail:
        count = 25 if long else 12
        for i in range(count):
            p = (i+.5)*length/count
            w.box(p,21.42,.23,.56,.42,iron,.36)
            w.box(p,21.77,.32,.68,.10,"968570",.38)
            for j in (-1,0,1):
                w.box(p+j*.34,21.06,.14,.2,.14,trim,.09)
    if long:
        for s,width,n in bays[:4]:
            opening(m,w,s,1.05,2 if n==1 else width,3.24,n,base=True)
        opening(m,w,22.9,.84,4.28,3.42,3,base=True)
        green = "246254"
        w.box(22.9,.8,4.35,1.93,2.74,green,.97)
        w.panel(22.9,.87,3.88,2.55,glass("203733"),1.97)
        for p in (21.55,22.9,24.25):
            w.panel(p,.87,.09,2.55,sash,2)
        m.quad(w.pt(20.68,3.54,2),w.pt(25.12,3.54,2),
               w.pt(25.12,4.27,.02),w.pt(20.68,4.27,.02),green)
        for p in (20.72,25.08):
            m.tri(w.pt(p,3.54,0),w.pt(p,3.54,2),w.pt(p,4.27,0),green)
        w.box(8.41,0,14.2,1.66,1.03,red,.83)
        w.box(8.41,1.03,14.3,1.77,.1,stone,.87)
        w.box(22.99,0,4.56,2,.84,red,1)
        def ramp(p,d):
            return w.pt(p,.1+.74*(p-15.52)/5.19,d)
        m.quad(ramp(15.52,1.58),ramp(20.71,1.58),ramp(20.71,0),ramp(15.52,0),"b9aa96")
        m.quad(w.pt(15.52,0,1.58),w.pt(20.71,0,1.58),
               ramp(20.71,1.58),ramp(15.52,1.58),"998472")
        for a,b,z1,z2 in [(1.35,15.55,1.13,1.13),(15.52,20.71,.1,.84)]:
            for dz in (.43,.94):
                m.beam(w.pt(a,z1+dz,1.62),w.pt(b,z2+dz,1.62),.045,iron)
            for i in range(9):
                w.box(a+(b-a)*i/8,z1+(z2-z1)*i/8,.065,.07,1,iron,1.62)
        if m.detail:
            for p in (1,4.09,9.07,14.2,19.48,25.81):
                w.box(p,2.94,.24,.26,.4,iron,.14)
                w.panel(p,3.02,.16,.21,"efd7a4",.29)
    else:
        opening(m,w,3.54,.29,3.7,3.82,3,base=True)
        w.box(3.54,.1,3.72,.16,1.35,metal("7e8176"),.08)
        opening(m,w,9.42,.08,3.38,4.08,2,base=True)
        for i in range(3):
            w.box(9.42,0,3.6,1.36-.4*i,.16*(i+1),"998976",.68-.2*i)
        w.box(9.42,3.59,4.01,1.88,.45,metal("b6b39b"),.94)
        w.box(9.42,4.04,4.12,1.96,.08,iron,.98)


def build(m):
    m.prism(PLAN,0,22.1,red,cap="c5bfb1")
    south,east,north,west = m.walls(PLAN)
    elevation(m,south,True)
    elevation(m,west,False)
    for wall in (east,north,south,west):
        wall.box(wall.length/2,22.1,wall.length,.26,.30,"918576",-.13)
    # Registered T-shaped bulkhead and eastern enclosure.
    t = [(-2.8,.68),(-.68,.68),(-.62,-3.01),(3.51,-2.95),
         (3.45,.74),(5.57,.74),(5.57,3.18),(-2.8,3.11)]
    m.prism(t,22.1,25.85,metal("a19a87"),cap=False)
    m.prism(t,25.85,26,metal("606b68"),cap="85908b")
    m.box(12.65,.52,22.1,2.66,8.06,2.5,metal("aaa797"),top="909990")
    m.box(-7.73,.03,22.1,10.61,9.46,.13,"957b62")
    m.box(-7.96,.1,22.23,4.7,7.12,.065,"737c4e")
    for i in range(2):
        for j in range(4):
            x,y=6.62+1.48*i,.62+j*1.42
            m.box(x,y,22.1,1.33,1.28,1.16,metal("bcb6a4"))
            m.column(x,y,23.26,.49,.065,iron,10)
            if m.detail:
                m.column(x,y,23.33,.16,.05,"999487",8)
    if m.detail:
        for j in range(6):
            m.box(-11.95,-3.85+j*1.55,22.23,1,1.34,.51,"635c4d")
            m.box(-11.95,-3.85+j*1.55,22.74,.88,1.23,.29,"475438")
        for i in range(4):
            m.box(.8+i*.55,-3.05,22.34,.48,.13,2.53,glass("4a6064"))
        for j in range(7):
            m.box(12.65,.52,22.62+.21*j,2.38,8.14,.095,iron)
