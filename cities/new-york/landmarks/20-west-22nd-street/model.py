"""Taylor Building. Local north faces West 22nd."""
from math import pi, sin, cos
from art import room_window, metal, brick, glass

PLACE = dict(name="Taylor Building", group="building", at=[-73.99158917, 40.74128989],
             angle=-29.01, view=[0, 4, 37, 18.65, 39, -161], detail=52,
             replace=[[0, 0, 5, 5]])

X, Y = 15.557, 13.593
cream, limestone, shadow = "f3e7ce", "d9c7aa", "aa967d"
iron, zinc = metal("303646"), metal("727978")
bays = (-9, -3, 3, 9)
piers = (-15, -12, -6, 0, 6, 12, 15)


def build(m):
    box = m.box
    box(0, 0, 0, 2*X, 2*Y, 60.5, brick("af8973"), top="eae7dc")

    def front(x, z, w, h, color, d=.28, start=-.04):
        assert min(w, h, d) > 0
        box(x, Y+start+d/2, z, w, d, h, color)

    def pane(x, y, z, width, h, color, axis=0):
        assert min(width, h) > 0
        dx, dy = (0, width/2) if axis else (width/2, 0)
        if (axis and x < 0) or (not axis and y > 0):
            dx, dy = -dx, -dy
        m.quad((x-dx,y-dy,z), (x+dx,y+dy,z), (x+dx,y+dy,z+h), (x-dx,y-dy,z+h), color)

    def opening(x, z, w, h, tone="526679"):
        if m.detail:
            pane(x, Y+.18, z-.1, w+.22, h+.23, "473f3a")
            pane(x, Y+.25, z+h*.48, w+.06, .095, iron)
        pane(x, Y+.215, z, w, h, room_window(tone, x, Y, z))

    # Three material zones behind the projecting orders
    for z, end, color in [(0, 13, limestone), (13, 42.2, brick("e5d9c4")), (42.2, 60.5, "e7dac1")]:
        front(0, z, 31.1, end-z, color, .17)

    for x in bays:
        front(x, .02, 4.91, 8.92, iron, .22)
        front(x, 3.64, 4.94, .34, zinc, .72)
        front(x, 5.18, 4.95, .14, iron, .47)
        for i in (-1, 0, 1):
            u = x+i*1.52
            for z,h in ((.48,3.04),(5.47,3.28)):
                pane(u,Y+.265,z,1.42,h,room_window("627986",u,Y,z))
            if m.detail:
                pane(u, Y+.31, 7.53, 1.5, .14, iron)
                front(u,4.15,1.36,.65,"494f54",.31)
        if m.detail:
            front(x, .18, 4.87, .23, iron, .55)
            for i in (-1,1):
                front(x+i*.76, .43, .09, 3.12, iron, .44)
                front(x+i*.76, 5.39, .1, 3.48, iron, .4)
    # East lobby and west freight surround
    for x in (-13.54, 13.54):
        front(x,0,3.04,4.92,"786e64" if x<0 else "70665b",.26)
        front(x,0,2.08,3.92,glass("273944"),.32)
        front(x,0,.11,3.8,iron,.44)
        opening(x,5.57,1.45,2.93)
        for s in (-1,1):
            front(x+s*1.26,0,.37,4.07,cream if x<0 else zinc,.49)
        front(x,4,3,.22,cream if x<0 else iron,.6)
        # Segmented barrel awning and smaller stone pediment
        for j in range(8):
            a, b = j*pi/8, (j+1)*pi/8
            def edge(t, y):
                return (x+(1.55 if x<0 else 1.86)*cos(t), Y+y, 4.21+.61*sin(t))
            depth = .68 if x<0 else 2.38
            color = cream if x<0 else iron
            m.quad(edge(a,.08),edge(a,depth),edge(b,depth),edge(b,.08),color)
            p,q = edge(a,depth),edge(b,depth)
            m.quad(p,q,(q[0],q[1],q[2]-.16),(p[0],p[1],p[2]-.16),color)

    for x in piers:
        front(x,0,1.06,9,limestone,.39)
        if m.detail:
            for i in range(18):
                front(x,.5*i,1.09,.44,"e5d6ba",.17,.29)
        front(x,9.6,1,3.45,"e0cfb3",.38)
        front(x,13.1,1.02,29,cream,.32)
        front(x,42.2,1.11,3.19,limestone,.48)
        front(x,46,1.01,10.76,cream,.49)
        front(x,57.25,.53,3,iron,.59)
        front(x,59.16,.71,1.02,iron,1.24)
        if m.detail:
            for z in (12.4,56.02):
                front(x,z-.25,.49,.46,limestone,.65)
                front(x,z,1.21,.39,cream,.69)
                front(x,z-.13,.63,.69,"eadabe",.38,.45)
            for z in (10,42.59):
                front(x,z,.59,2.33,cream,.18,.36)
            if abs(x) in (12,15):
                for i in range(52):
                    front(x,13.1+i*.55,1.04,.485,"eddfc6",.14,.23)

    for z,h,d,c in [(9,.56,.73,cream),(12.95,.18,.52,cream),(42,.22,.46,limestone),
                    (45.36,.57,.9,cream),(56.83,.32,.69,cream),
                    (60,.39,1.63,iron),(60.39,.26,1.82,zinc),(60.65,.47,1.96,iron)]:
        front(0,z,31.1,h,c,d)
    if m.detail:
        for i in range(51):
            front((i-25)*.605,45.07,.24,.3,cream,.69)
            front((i-25)*.605,59.81,.21,.19,iron,.92)

    for f in range(3,17):
        z = 9.98+(f-3)*3.64
        h = 2.26 if f<16 else 2.14
        for x in (-13.5,*bays,13.5):
            end = abs(x)>12
            width = 1.63 if end else 4.68
            if m.detail or f in (3,12,15):
                front(x,z-.22,width,.15,cream,.45)
            if end and f==4:
                front(x,z+h+.18,2.08,.26,limestone,.62)
            for j in ([0] if end else [-1,0,1]):
                u=x+j*1.56
                opening(u,z,1.16 if end else 1.18,h,"475969" if (f+j+x)%4 else "748696")
                if m.detail and 4<=f<=11 and (f*7+x*3+j)%9==0:
                    front(u,z+1.61,.87,.51,zinc,.43)
                    pane(u,Y+.43,z+1.69,.7,.3,iron)

    # Lot-line windows only above adjoining roofs. Rear faces a narrow court.
    for f in range(2,17):
        z=9.98+(f-3)*3.64
        for i in range(12):
            x=(i-5.5)*2.45
            pane(x,-Y-.07,z,1.34,2.15,room_window("465361",x,-Y,z))
            if m.detail:
                box(x,-Y-.08,z-.18,1.56,.25,.15,"cab7a2")
        for side, low in ((-1,7),(1,13)):
            if f<low:
                continue
            for y in (-10,-7.9,-5.8,-1,1.1,3.2,7.8,9.9):
                pane(side*(X+.06),y,z,1.18,2.07,room_window("465361",side*X,y,z),1)
                if m.detail:
                    box(side*(X+.065),y,z-.2,.24,1.36,.15,"d1bda2")
    rooftop(m)


def rooftop(m):
    box=m.box
    for s in (-1,1):
        box(s*15.42,0,60.5,.26,27.18,.55,"baa791")
    box(0,-13.42,60.5,30.58,.29,.55,"baa791")
    # Registered survey tiers
    for x,y,w,d,h in [(-14.51,4.94,2.05,10.06,4.3),(-11.45,6.74,4.09,4.58,4.3),
                      (13.5,6.67,4.09,4.56,4.2),(14.27,2.7,2.55,3.38,4.2),
                      (-.6,3.34,4,10.38,4)]:
        box(x,y,60.5,w,d,h,"bda995",top="d5d2c9")
    for x,y in [(11,-10),(9,-6),(10,1),(-14,-8),(-14,-3),(14,2.5)]:
        z=64.7 if x==14 else 60.5
        box(x,y,z,1.53,1.78,1.22,"ada69a",top="cacbc7")
        if m.detail:
            m.column(x,y,z+1.22,.53,.1,iron)
    for y,r,z,h in [(1.57,1.94,64.5,4.45),(-5,1.53,60.5,6.89)]:
        deck=z+h
        for i in (-1,1):
            for j in (-1,1):
                box(-.6+i*1.48,y+j*1.48,z,.22,.22,h,iron)
            if m.detail:
                for j in (-1,1):
                    m.beam((-.6+i*1.48,y+j*1.48,z),(-.6+i*1.48,y-j*1.48,deck),.08,zinc,4)
        box(-.6,y,deck,4.02,4.02,.28,iron)
        n=16 if m.detail else 10
        m.column(-.6,y,deck+.28,r,3.92,"996749",n)
        if m.detail:
            for b in (.42,1.5,2.62,3.95):
                m.column(-.6,y,deck+b,r+.04,.083,iron,n)
        m.column(-.6,y,deck+4.2,r+.08,.84,"b98c69",n,.12)
