"""Greenwich Towers, the linked Charles and Perry warehouses."""
from math import cos, sin, pi
from art import brick, metal, room_window

PLACE = dict(name="Greenwich Towers · 720 Greenwich Street",
             at=[-74.00734286, 40.73463178], group="building",
             view=[2, 0, 17, 18.52, 49, -117],
             replace=[[0, 0, 3, 3]],
             buildingCut=[[(-17.70, -5.10), (-11.20, -6.16),
                           (-11.37, -5.225), (-17.88, -4.16)]])

CHARLES = [(-12.36, -34.37), (7.10, -30.81), (11.53, -8.94),
           (-5.17, -6.23), (-17.88, -4.16)]
PERRY = [CHARLES[3], CHARLES[2], (18.44, 27.38), (14.59, 30.76),
         (-16.87, 25.01), (-13.73, 7.82), (-2.62, 9.85)]
iron = metal("344145")
stone = "aa9482"
shade = "512f2b"
ledge = "874332"
roof = "d7d2c5"


def crown(w, x, z, width, rise, color, depth, n):
    # Elliptical head above the spring line
    def point(i):
        return w.pt(x + width*.5*cos(i*pi/n), z + rise*sin(i*pi/n), depth)
    for i in range(n):
        w.model.tri(w.pt(x, z, depth), point(i), point(i+1), color)


def arcade(w, count, high, entrance):
    pitch = w.length / count
    width = min(4.15, pitch*.62)
    for i in range(count):
        x = pitch*(i+.5)
        door = i == entrance
        z = .12 if door else 1.3
        radius = width/2
        spring = 7.35-radius
        for pad, depth, color in [(.24,.035,ledge), (0,.075,iron)]:
            w.arch(x, z, width+pad*2, 7.35+pad-z, color, depth,
                   12 if w.model.detail else 7)
        w.panel(x,z+.12,width-.32,3.92-z,room_window("486066",*w.pt(x,z)),.11)
        upper = room_window("49616a",*w.pt(x,4.9))
        w.panel(x,4.86,width-.32,spring-4.86,upper,.11)
        crown(w,x,spring,width-.32,radius-.16,upper,.11,10 if w.model.detail else 5)
        w.panel(x,4.21,width-.12,.45,metal("4c5654"),.13)
        if w.model.detail:
            for j in range(-2,3):
                u = j*(width-.32)/6
                w.panel(x+u,z+.09,.092 if j%2==0 else .05,4.05-z,iron,.15)
                w.panel(x+u,4.83,.08,spring-4.83+((radius-.16)**2-u*u)**.5,iron,.15)
            for h in (2.95,3.5,5.65,6.25):
                w.panel(x,h,width-(.2 if h<6 else .74),.07,iron,.16)
            for h in (4.12,4.72):
                w.box(x,h,width,.18,.09,iron,.12)
            if high:
                w.box(x,7.13,.43,.21,.61,stone,.09)
            if not door:
                w.box(x,z-.13,width+.08,.29,.15,ledge,.10)
        if door:
            w.box(x,3.27,width+.3,2.65,.42,metal("24505a"),1.28)
            for side in (-1,1):
                w.box(x+side*(radius-.1),0,.084,.084,3.27,iron,2.46)
                w.panel(x+side*.85,.15,.14,3.1,iron,.18)
                if w.model.detail:
                    w.box(x+side*.16,1.05,.05,.12,.68,"c4a678",.20)


def sash(w,x,z,width,h,rise,index,street):
    pane = room_window(("475964","52636a","394b55")[index%3],*w.pt(x,z))
    fine = w.model.detail
    if fine or street:
        w.panel(x,z-.085,width+.21,h+.085,shade,.035)
    w.panel(x,z,width,h,pane,.075)
    if rise:
        if fine:
            crown(w,x,z+h,width+.21,rise+.12,shade,.04,6)
        crown(w,x,z+h,width,rise,pane,.075,5 if fine else 3)
    if fine:
        w.panel(x,z+h*.52,width,.079,iron,.108)
        w.panel(x,z+h-.19,width,.055,iron,.108)
        if width>1.36:
            w.panel(x,z,.064,h,iron,.11)
        if street:
            w.box(x,z-.16,width+.37,.24,.15,stone,.065)
            if not rise:
                w.panel(x,z+h,width+.22,.17,ledge,.05)
    elif street:
        w.panel(x,z-.17,width+.33,.14,stone,.07)


def frontage(w, high, count, east=False):
    arcade(w,count,high,0 if east and not high else -1)
    bays = [w.length*(i+.5)/(count*2) for i in range(count*2)]
    if high and east:
        bays = [w.length*f for f in (.177,.494,.656,.82)]
    step = 3.56 if high else 3.61
    for level in range(8 if high else 5):
        attic = level == (7 if high else 4)
        for j,x in enumerate(bays):
            r = (.52 if (j%2==0 or j==len(bays)-1) else 0) if attic and high else (0 if high else .18)
            sash(w,x,8.9+step*level+(.26 if attic else 0),
                 1.29 if high else 1.10, (1.69-r if high else 1.92) if attic else 2.13,
                 r,j+level,True)
    shelf = 33.05 if high else 22.93
    for z,h,d,c in [(7.91,.30,.26,stone if high else ledge),
                    (shelf,.26,.43 if high else .29,ledge),
                    (36.58 if high else 26.08,.27,.21,ledge)]:
        w.box(w.length/2,z,w.length,d,h,c,d*.4)
    if w.model.detail:
        for z,h,c in [(5.63,.32,stone if high else ledge),(8.25,.11,shade),
                      (shelf-.18,.16,shade),(shelf+.27,.09,stone)]:
            if z<6:
                pitch = w.length/count
                for j in range(count+1):
                    span = (pitch-min(4.15,pitch*.62)-.48)
                    a,b = max(0,j*pitch-span/2),min(w.length,j*pitch+span/2)
                    w.panel((a+b)/2,z,b-a,h,c,.041)
            else:
                w.panel(w.length/2,z,w.length,h,c,.055)
        n = round(w.length/.78)
        for i in range(n):
            x = (i+.5)*w.length/n
            w.box(x,32.55 if high else 25.54,.27,.24,.47 if high else .57,ledge,.095)
            if not high:
                crown(w,x,25.56,.49,.31,shade,.045,4)
        if not high:
            for x in (.31,w.length-.31):
                w.box(x,8.3,.44,.16,17.81,ledge,.055)
            w.panel(w.length/2,15.37,w.length,.15,ledge,.047)


def build(m):
    for high,ring,height,paint in [(True,CHARLES,36.9,brick("ad6047")),
                                   (False,PERRY,26.4,brick("984b3d"))]:
        m.prism(ring,0,height,paint,roof)
        walls = m.walls(ring)
        if high:
            frontage(walls[0],True,3)
            frontage(walls[1],True,3,True)
            rear = [(3,4,0),(4,8,4)]
        else:
            frontage(walls[1],False,5,True)
            frontage(walls[2],False,1)
            frontage(walls[3],False,5)
            rear = [(5,3,0),(6,4,0)]
        for edge,n,first in rear:
            w = walls[edge]
            for i in range(first,10 if high else 7):
                for j in range(n):
                    sash(w,w.length*(j+.5)/n,1.08+i*3.62,1.23,2.06,0,i+j,False)
        for i,w in enumerate(walls):
            if not high and i==0:
                continue
            w.box(w.length/2,height,w.length,.23,.33,stone,-.12)

    # Surveyed rooftop enclosures and simplified equipment clusters
    for z,top,ring in [
        (36.9,40.7,[(-4.29,-25.99),(1.02,-26.93),(1.71,-23.37),(-3.42,-22.12)]),
        (26.4,29.8,[(-3.67,19.63),(2.14,20.69),(1.39,24.63),(-4.42,23.57)])]:
        m.prism(ring,z,top,brick("936052"),roof)
        w = m.wall(*ring[:2])
        for x in (1.48, w.length-1.48):
            w.panel(x,z+.55,1.04,1.75,iron)
            if m.detail:
                for j in range(6):
                    w.panel(x,z+.68+j*.26,1.02,.08,"808582",.073)
    for x,y,z,angle in [(-9,-13,36.9,.18),(-10,-18,36.9,.18),
                        (5,13,26.4,.18),(6,8,26.4,-.19),(4,3,26.4,-.19)]:
        m.box(x,y,z,2.25,1.28,.79,metal("94958c"),angle)
        if m.detail:
            for dx in (-.52,.52):
                m.column(x+dx,y+dx*angle,z+.79,.4,.13,iron,8)
    if m.detail:
        for x,y,z in [(-8,-8,36.9),(-5,-10,36.9),(2,-16,36.9),
                      (-9,16,26.4),(8,21,26.4),(7,-3,26.4)]:
            m.column(x,y,z,.23,.94,metal("81796c"),8)
            m.column(x,y,z+.94,.32,.12,iron,8)
