"""The Evelyn, looking up the former Broztell's four-bay street front."""
from math import cos, sin, pi
from art import brick, metal, glass, room_window, warm, ashlar

PLACE = dict(name="The Evelyn Hotel", group="building",
             at=[-73.98698138, 40.7439751], angle=-29.412,
             frame=320, view=[0, -13, 31, 19.4, 29, 51], replace=[[0, 0, 5, 5]])

F, SHOULDER, BACK = -12.747, -5.347, 15.44
LEFT, RIGHT = -8.795, 8.725
W, E = -5.57, 5.61
IRON = metal("344046")
EDGE = metal("526065")
STONE = "e4ceaf"
IVORY = "f5e3c6"
TERRA = "c7aa8e"
ROOF = "696665"
RED = brick("984f40")
COURT = brick("9b705b")
BAYS = (-6.62, -2.36, 2.36, 6.62)


def build(m):
    # The spine carries the higher roof, except for an L-shaped service walk.
    ring = [(LEFT,F),(RIGHT,F),(RIGHT,SHOULDER),(E,SHOULDER),
            (E,BACK),(W,BACK),(W,SHOULDER),(LEFT,SHOULDER)]
    # Leave the front open for stone and brick courses at the wall line.
    for a,b in zip(ring[1:],ring[2:]+ring[:1]):
        m.quad((*a,0),(*b,0),(*b,43),(*a,43),COURT)
    m.cap(ring,43,ROOF)
    m.prism(ring[:3]+[(LEFT,SHOULDER)], 43, 43.5, RED, cap=ROOF)
    m.prism([(W,SHOULDER),(E,SHOULDER),(E,-.56),(4.53,-.56),
             (4.53,14.54),(W,14.54)], 43, 45.5, COURT, cap=ROOF)
    w = m.wall((0,F),(1,F))
    w.panel(-.035, 0, 17.52, 8.55, ashlar("dbc7af"), 0)
    w.panel(-.035, 8.55, 17.52, 34.45, RED, 0)
    entrance(m,w)
    facade(m,w)
    courts(m)
    plant(m)


def sash(m,w,x,z,b,h,paint,out=.065):
    w.panel(x,z,b,h,paint,out)
    if m.detail:
        w.panel(x,z+.61*h,b,.075,IRON,out+.035)
        w.panel(x,z+.61*h,.052,.39*h,IRON,out+.04)
        w.box(x,z-.115,b+.24,.23,.125,TERRA,.08)


def entrance(m,w):
    for i in range(1,12):
        z = i*.705
        for a,b in zip((-8.78,)+tuple(x+1.36 for x in BAYS),
                       tuple(x-1.36 for x in BAYS)+(8.7,)):
            w.panel((a+b)/2,z,b-a,.055,"815c4d",.05)
    for x in BAYS:
        inner = abs(x)<4
        w.arch(x,.04,2.72,4.53,IRON,.085)
        w.arch(x,.13,2.37,4.22,warm("dca566") if inner else glass("46575b"),.12)
        w.panel(x,3.04,2.45,.17,IRON,.155)
        w.panel(x,.12,.13,2.92,IRON,.155)
        if m.detail:
            for a in (pi/4,pi/2,3*pi/4):
                m.beam(w.pt(x,3.11,.16),w.pt(x+1.2*cos(a),3.11+1.2*sin(a),.16),.044,IRON,5)
            for s in (-1,1):
                w.panel(x+s*.98,.12,.085,2.92,IRON,.16)
                w.box(x+s*1.13,4.96,.32,.48,.44,TERRA,.17)
        w.box(x,4.42,.52,.56,.94,STONE,.19)
        width = 3.45 if inner else 2.39
        w.box(x,5.36,width,.86,.22,IVORY,.38)
        for dx in ((-.77,.77) if inner else (0,)):
            sash(m,w,x+dx,5.6,1.34 if inner else 1.65,2.48,
                 room_window("415156",x,F,5.6))
        # Balcony rails cross the tops of the two end standards.
        n = 8 if m.detail else 3
        for j in range(n+1):
            w.box(x+(width-.22)*(j/n-.5),5.57,.065,.08,.66,IRON,.68)
        w.box(x,6.2,width-.1,.1,.08,IRON,.68)
        for dx in ((-1.48,1.48) if inner else (0,)):
            sash(m,w,x+dx*.51,8.94,1.33 if inner else 1.57,2.39,
                 room_window("53646a",x,F,8.94))
    for x in (-4.49,0,4.49):
        w.box(x,6.38,.32,.58,1.98,IRON,.26)
        m.beam(w.pt(x,7,.44),w.pt(x,8.29,1.02),.14,EDGE,6)
    w.box(0,8.22,9.68,1.23,.36,IRON,.57)
    # Pitched glass marquee offset to the western middle door.
    x = -2.36
    w.box(x,3.32,5.1,3.84,.21,IRON,1.87)
    m.tri(w.pt(x-2.49,3.53,3.78),w.pt(x+2.49,3.53,3.78),
          w.pt(x,4.27,3.78), "dcd6b9")
    for s in (-1,1):
        a,b = sorted((x,x+s*2.51))
        za,zb = (4.27,3.53) if s>0 else (3.53,4.27)
        m.quad(w.pt(a,za,3.8),w.pt(b,zb,3.8),w.pt(b,zb),w.pt(a,za),EDGE)
        m.beam(w.pt(a,za,3.8),w.pt(b,zb,3.8),.09,IRON,5)
        m.beam(w.pt(x+s*2.28,3.5,3.35),w.pt(x+s*2.28,6.2),.038,IRON,4)
        for i in range(9):
            w.box(x+s*2.41,3.11,.16,.21,.22,warm("ffce83"),.41+i*.39)


def oriel(m,wall,x,z0,count,width,depth):
    pts = [wall.xy(x+u*width,d*depth) for u,d in
           ((-.5,0),(-.32,1),(.32,1),(.5,0))]
    m.prism(pts,z0,z0+count*3.4,IRON,bottom=True)
    for i in range(count):
        z = z0+i*3.4
        paint = room_window("526366",*wall.pt(x,z+.49))
        for j,(a,b) in enumerate(zip(pts,pts[1:])):
            face = m.wall(a,b)
            c = face.length/2
            face.panel(c,z+.48,face.length-.17,2.38,paint)
            if m.detail:
                face.panel(c,z+1.99,face.length-.16,.09,IRON,.07)
                face.panel(c,z+.11,face.length-.1,.16,EDGE)
                if j==1:
                    for k in (-1,0,1):
                        face.panel(c+k*.48,z+1.99,.05,.87,IRON,.075)
                    face.box(c,z+2.93,face.length+.1,.25,.14,EDGE,.045)


def facade(m,w):
    for z,d,h,c in ((8.48,.46,.24,STONE),(11.6,.66,.37,STONE),
                    (12.02,.91,.24,IVORY),(35.74,.42,.62,STONE),
                    (42.65,.58,.32,IVORY)):
        w.box(-.035,z,17.49,d,h,c,d*.46)
    for x in (-4.69,4.69):
        for i in range(8):
            w.panel(x,8.84+i*.34,1.99 if i%2 else 1.47,.23,STONE,.07)
    for x in (-8.29,-4.76,4.76,8.23):
        for i in range(39):
            w.panel(x,12.32+i*.596,.69 if i%2 else .91,.38,STONE,.065)
    for x in (-2.36,2.36):
        oriel(m,w,x,12.26,7,3.51,.89)
        w.box(x,35.59,3.8,1.22,.24,EDGE,.57)
        if m.detail:
            for i in range(7):
                w.box(x+(i-3)*.48,11.27,.23,.5,.38,TERRA,.24)
    for i in range(9):
        z = 12.26+i*3.4
        for x in BAYS:
            inner = abs(x)<4
            if inner and i<7:
                continue
            for dx in ((-.81,.81) if inner else (0,)):
                u = x+dx
                b = 1.26 if inner else 1.57
                sash(m,w,u,z+.5,b,2.32,room_window("485b62",u,F,z+.5))
                w.box(u,z+2.84,b+.23,.22,.26,STONE,.075)
                if m.detail:
                    w.box(u,z+2.8,.33,.3,.43,IVORY,.13)
    # Shallow rising parapet above the paired upper windows.
    for i in range(-8,9):
        h = .48+1.24*cos(i*pi/16)**2
        w.box(i,43,1,.43,h,STONE,-.15)
        if m.detail:
            w.box(i,43+h,.999,.55,.105,IVORY,-.15)
            w.panel(i,43.08,.65,h*.65,TERRA,.085)


def courts(m):
    west = m.wall((W,BACK),(W,SHOULDER))
    east = m.wall((E,SHOULDER),(E,BACK))
    rear = m.wall((E,BACK),(W,BACK))
    for side in (west,east):
        oriel(m,side,10.4,8.86,10,2.88,.6)
    for wall,positions in ((west,(1.9,4.6,7.45,13.35,16.1,18.9)),
                           (east,(1.9,4.6,7.45,13.35,16.1,18.9)),
                           (rear,(1.65,4.1,7.1,9.55))):
        for i in range(11):
            z = 5.97+i*3.4
            for x in positions:
                sash(m,wall,x,z,1.2,2.03,room_window("46565a",*wall.pt(x,z)))
    m.box(.02,15.29,43,11.18,.30,.52,TERRA)
    m.box(5.46,7.29,43,.30,15.4,.52,TERRA)
    m.box(-5.42,4.6,45.5,.29,19.83,.37,TERRA)


def plant(m):
    # Tank on a short service house with a flared base and shallow cone.
    x,y = 3.21,-8.71
    m.box(x,y,43.5,4.36,4.2,2.23,COURT,top=EDGE)
    m.column(x,y,45.73,1.98,.33,IRON,16)
    m.column(x,y,46.06,1.79,3.67,"926346",16)
    if m.detail:
        for j in range(6):
            m.column(x,y,46.21+j*.65,1.835,.084,IRON,16)
    m.column(x,y,49.73,1.92,.14,IRON,16)
    m.column(x,y,49.87,1.93,.89,"bd8962",16,upper=.115)
    m.box(-3.43,-8.42,43.5,3.53,4.43,1.24,COURT,top=ROOF)
    for i in range(3):
        m.box(-3.43,-9.83+i*1.36,44.74,2.8,.88,.27,EDGE)
    m.box(-1.57,7,45.5,3.04,5.5,1.16,EDGE,top="98938c")
    m.box(1.47,5.93,45.5,2.43,2.92,1.63,"cbc2ae")
    for j in range(2):
        m.column(1.47,5.23+j*1.38,47.13,.52,.12,IRON,10)
    m.box(-.38,13.38,45.5,4.53,1.28,1.03,metal("628d87"))
    for x,n in ((-4.26,12),(3.54,8)):
        for j in range(n):
            y = -.36+1.12*j
            m.box(x,y,45.5,.97,.91,.66,"bcb8ac")
            if m.detail:
                m.column(x,y,46.16,.33,.08,EDGE,8)
