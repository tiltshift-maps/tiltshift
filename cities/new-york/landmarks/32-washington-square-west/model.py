"""Park corner and Washington Place elevation. Local x runs toward the park."""
from math import pi, cos, sin
from art import circle, brick, ashlar, metal, room_window, warm

PLACE = dict(name="32 Washington Square West", group="building",
             at=[-73.99923899, 40.73186175], angle=-32.84,
             replace=[[0, 0, 1.4, 1.4]], view=[0, -1, 26, 19.04, 62, -24])

stone = ashlar("e2cfb5")
lip = "f2e3c9"
shadow = "a08b79"
iron = metal("303437")
red = brick("98594a")
roof = "856e62"
plan = [(-15.25,-5.90), (15.145,-5.90), (15.145,6.55), (4.734,6.55),
        (4.734,6.124), (5.707,6.124), (5.707,2.396), (-5.146,2.396),
        (-5.146,1.317), (-6.031,1.317), (-6.031,6.55), (-15.25,6.55)]
pent = [(-12.37,-2.60), (-6.94,-2.60), (-6.94,-4.49), (9.18,-4.49),
        (9.18,-2.68), (11.42,-2.68), (11.42,-1.54), (13.06,-1.54),
        (13.06,3.66), (11.42,3.66), (11.42,6.09), (6.45,6.09),
        (6.45,1.34), (3.98,1.34), (3.98,2.18), (-5.16,2.18),
        (-5.16,1.20), (-7.64,1.20), (-7.64,6.09), (-12.37,6.09)]


def sash(m, wall, x, z, width, h, offset=0, street=False):
    assert width > .3 and h > .35 and width/2 <= x <= wall.length-width/2
    pane = room_window("506069", *wall.pt(x, z))
    if m.detail or street:
        wall.panel(x,z,width,h,iron,offset+.04)
    wall.panel(x,z+.08,width-.14,h-.16,pane,offset+.075)
    if not m.detail:
        # The stone base and balcony course already carry strong light bands.
        if street and 11 < z < 41:
            wall.panel(x,z-.07,width+.15,.095,stone,offset+.155)
        return
    wall.panel(x,z+h*.49,width-.12,.085,iron,offset+.11)
    if street:
        wall.box(x,z-.07,width+.15,.19+offset,.095,stone,offset*.5+.06)
        wall.panel(x,z+h,width+.1,.16,"744437",offset+.045)
        for dx in ([-.16,.16] if width>1 else [0]):
            wall.panel(x+dx*width,z+h*.5,.043,h*.47,iron,offset+.135)
        if z<2:
            for dx in range(-2,3):
                wall.panel(x+width*dx*.17,z,.038,h,iron,offset+.17)


def gallery(m,w,x,z,size):
    w.box(x,z,size,.57,.105,iron,.25)
    w.box(x,z+.79,size,.065,.07,iron,.5)
    for j in range(3):
        w.box(x+(size-.08)*(j-1)/2,z+.10,.055,.055,.70,iron,.5)
    for sign in (-1,1):
        w.box(x+sign*(size-.08)/2,z+.79,.06,.51,.07,iron,.235)
    if m.detail:
        for j in range(1,12):
            if j!=6:
                s=x+(size-.08)*(j/12-.5)
                m.wire(w.pt(s,z+.08,.5),w.pt(s,z+.83,.5),.018,iron)


def portico(m,w):
    w.box(15.2,0,9.3,.14,7.08,stone)
    for x in (11.45,18.95):
        sash(m,w,x,1.1,.69,1.94,.09,True)
        sash(m,w,x,4.64,.69,1.85,.09,True)
    for x in (13.6,16.8):
        sash(m,w,x,4.48,1.32,2.07,.09,True)
    sash(m,w,13.6,1.08,2,2.16,.09,True)
    x=16.8
    w.box(x,0,2.32,.22,3.48,iron)
    w.panel(x,.10,2.07,2.96,warm("ba925f"),.15)
    for dx in (-.95,0,.95):
        w.panel(x+dx,.1,.084,3,iron,.19)
    for z in (.38,1.52,2.45):
        w.panel(x,z,2.1,.085,iron,.23)
    # Canvas barrel hood and brass curb poles
    green="165451"
    w.box(x,2.68,2.52,3.8,.32,green,1.88)
    for dx in (-1.18,1.18):
        m.column(*w.xy(x+dx,3.65),0,.051,2.7,metal("bf985b"),6)
    for i in range(8):
        def pt(k,d):
            return w.pt(x+1.26*cos(pi*k/8),3+.56*sin(pi*k/8),d)
        m.quad(pt(i,.04),pt(i,3.77),pt(i+1,3.77),pt(i+1,.04),green)
        m.tri(w.pt(x,3,3.77),pt(i,3.77),pt(i+1,3.77),green)
    if m.detail:
        for dx in (-1.46,1.46):
            p=w.xy(x+dx,.54)
            m.column(*p,0,.21,.55,shadow,8,upper=.31)
            m.ellipsoid(*p,.5,.33,.33,.67,"416542",8,4)


def avenue(m,w,park):
    length=w.length
    mid=length/2
    # Paired six-light bays on the short front. Narrow service lights
    # interrupt the larger drawing-room openings along Washington Place.
    bays = [(1.34,1.12),(3.11,1.12),(5.38,1.13),(7.09,1.13),
            (9.34,1.12),(11.11,1.12)] if park else [
        (1.65,1.43),(4.12,.73),(6.15,1.13),(8.2,1.14),(10.31,.72),
        (12.35,1.16),(14.32,1.15),(16.08,1.15),(18.05,1.16),
        (20.09,.72),(22.20,1.14),(24.25,1.13),(26.28,.73),(28.75,1.43)]
    if not park:
        portico(m,w)
    for x,width in bays:
        if park or abs(x-mid)>4.7:
            if x==26.28:
                w.box(x,0,1,.17,3.14,"22423e")
            else:
                sash(m,w,x,1.10,width,2.02,0,True)
            sash(m,w,x,4.42,width,2.08,0,True)
        for f in range(2,15):
            z=8.22+(f-2)*3.055
            narrow=width<.8
            sash(m,w,x,z+(.31 if narrow else 0),width,1.43 if narrow else 1.92,0,True)
            if m.detail and (round(x*10)+f*7)%23==1:
                w.box(x,z+.06,.67,.47,.38,"b7b3a6",.19)
                w.panel(x,z+.12,.55,.23,"706e67",.45)
    for z,h,d,c in [(6.98,.54,.40,stone),(7.52,.19,.72,lip),
                    (10.66,.22,.35,stone),(40.97,.23,.31,stone),
                    (41.43,.13,.30,lip),(47.55,.42,.48,stone),(47.97,.23,.69,lip)]:
        w.box(mid,z,length,d,h,c)
    for x in ([.36,4.25,8.21,12.09] if park else [.4,10.69,12.19,18.21,19.71,30]):
        w.box(x,.8,.53,.42,5.97,stone)
        w.box(x,1,.69,.53,.27,lip)
        w.box(x,6.65,.71,.55,.33,lip)
        if m.detail:
            for dx in (-.2,0,.2):
                w.box(x+dx,6.48,.12,.49,.27,stone)
    for x in ([.35,12.1] if park else [.36,30.03]):
        w.panel(x,10.9,.64,30,"824938",.028)
        if m.detail:
            for j in range(65):
                w.panel(x,11+j*.46,.68,.16,"b3765c",.067)
    for x in ([mid] if park else [1.65,8.2,22.2,28.75]):
        gallery(m,w,x,44.73,3.38 if park else 1.85)
        if m.detail:
            gallery(m,w,x,14.25,3.38 if park else 1.72)
    if not park:
        for x in (11.35,19.05):
            w.box(x,41.56,.48,.41,6.73,stone)
            w.box(x,47.35,.71,.52,.22,lip)
            m.beam(w.pt(x,48.25,.08),w.pt(x+(2.32 if x<15 else -2.32),49.12,.08),.17,stone,6)
            m.column(*w.xy(x,.06),7.69,.18,.55,stone,6,upper=.26)
    if m.detail:
        for j in range(int(length/.44)):
            w.box(.24+j*.44,7.36,.21,.53,.16,lip)


def build(m):
    m.prism(plan,0,1.05,ashlar("cbbca9"),cap=False)
    m.prism(plan,1.05,48.2,red,roof)
    for i,w in enumerate(m.walls(plan)):
        if i<2:
            avenue(m,w,i==1)
        elif w.length>3:
            count=int(w.length/2.0)
            for f in range(15):
                if (i==2 and f<7) or (i==10 and f<2):
                    continue
                for j in range(count):
                    sash(m,w,(j+.5)*w.length/count,2.11+3.055*f,1.03,1.73)
            w.box(w.length/2,48.2,w.length,.14,.37,"925948")
    m.prism(pent,48.2,51.3,brick("975e50"),"c3bdb2")
    for w in m.walls(pent):
        if w.length>3:
            n=int(w.length/2.2)
            for j in range(n):
                sash(m,w,(j+.5)*w.length/n,48.67,1.16,1.79)
        if m.detail:
            w.box(w.length/2,51.02,w.length,.23,.16,stone)
    # Tank at the court end of the rear cross-wing
    x,y=-8.78,4.36
    m.box(x,y,51.3,2.10,2.10,1.01,"67584f",top=False)
    m.cap(circle(x,y,1.53,16),52.31,iron)
    m.column(x,y,52.31,1.53,3.23,"966d4c",16)
    m.column(x,y,55.54,1.62,.64,"986745",16,upper=.12)
    if m.detail:
        for z in (52.32,53,53.72,54.44,55.43):
            m.column(x,y,z,1.57,.076,iron,16)
    for x in (-10,-7,-4,-1,2,5,8):
        m.box(x,-1.68,51.3,2.27,.93,.19,"787574")
        if m.detail:
            m.box(x,-1.68,51.49,2.14,.81,.05,"948f86")
    for x,y in ((10.1,2.6),(-9.92,.82),(-2,-3.44)):
        m.box(x,y,51.3,.89,.9,.85,"ad9e90")
        m.box(x,y,52.15,1.04,1.05,.15,iron)
