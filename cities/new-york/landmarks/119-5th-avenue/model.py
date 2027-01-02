"""Duncan's corner loft. Local x follows East 19th toward Broadway."""
from math import cos, sin, pi
from art import ashlar, brick, metal, room_window

W, E, S, N = -21.3736, 17.6172, -9.1461, 6.0483
J, R = 10.3902, 17.0446
PLACE = dict(name="119–121 Fifth Avenue", group="building",
             at=[-73.99090756, 40.73907552], angle=-28.82296,
             view=[-3, -1, 22, 19.10, 49, 74], replace=[[0, 0, 3, 3]],
             buildingCut=[[(17.5,-7.71),(E,-7.71),(E,16.75),(17.5,16.75)]])

stone = ashlar("d9cdbb")
edge, shadow, ivory = "ebdfcc", "998c7a", "f6ebd7"
iron, trim = metal("302f35"), metal("514e50")
red = brick("966858")
slate = metal("56565b")


def front(m, wall, avenue):
    L = wall.length
    mid = L/2
    p, b = wall.panel, wall.box
    n = 3 if avenue else 7
    pitch = L/n
    centers = [(i+.5)*pitch for i in range(n)]
    if avenue:
        centers = [2.37, mid, L-2.37]

    def band(z, h, d, paint):
        b(mid,z,L+d,d,h,paint,d/2)

    def pane(x,z,w,h,split=False):
        p(x,z-.09,w+.26,h+.23,iron,.107)
        p(x,z,w,h,room_window("53616b", *wall.pt(x,z)),.151)
        if m.detail:
            p(x,z+h*.62-.05,w,.105,iron,.20)
            if split:
                p(x,z,.095,h,iron,.21)
            b(x,z-.16,w+.38,.24,.13,edge,.125)

    def arch(x,z,r,rise,paint):
        count = 12 if m.detail else 6
        def arc(i,extra,out):
            t = pi*i/count
            return wall.pt(x+(r+extra)*cos(t),z+(rise+extra)*sin(t),out)
        for i in range(count):
            m.tri(wall.pt(x,z,.15),arc(i,0,.15),arc(i+1,0,.15),paint)
            m.quad(arc(i,0,.16),arc(i,.36,.16),arc(i+1,.36,.16),
                   arc(i+1,0,.16),edge if i%2 else "c5b6a1")
            if m.detail:
                m.quad(arc(i,0,.16),arc(i+1,0,.16),arc(i+1,0,.30),arc(i,0,.30),shadow)
        b(x,z+rise-.12,.49,.48,.72,ivory,.23)
        if m.detail:
            b(x,z+rise+.49,.65,.54,.16,edge,.27)

    for z,h,d,c in [(6.1,.6,.3,stone),(6.7,.22,.48,edge),
                    (12.15,.62,.3,stone),(12.77,.26,.55,edge),
                    (33.33,.33,.38,edge),(38.65,.48,.38,shadow),
                    (39.13,.68,.55,stone),(39.81,.32,1.02,edge),
                    (40.13,.17,1.13,ivory)]:
        band(z,h,d,c)
    if m.detail:
        for j in range(10,54):
            p(mid,.625*j,L,.048 if j>20 else .093,shadow,.055)
        for i in range(n*6):
            b((i+.5)*pitch/6,39.18,.36,.47,.59,edge,.73)
        for z in [6,12.1,33.2,38.5,39.72]:
            band(z,.105,.41,shadow)

    for i,x in enumerate(centers):
        shop = avenue or i<2
        width = (3.25 if avenue and i!=1 else 4.10)
        pane(x,.26,width,5.59,True)
        if shop:
            for a in [-1,1]:
                p(x+a*width*.27,.26,.12,5.59,iron,.25)
            m.quad(wall.pt(x-width/2,4.14,1.42),wall.pt(x+width/2,4.14,1.42),
                   wall.pt(x+width/2,5.92,.24),wall.pt(x-width/2,5.92,.24),iron)
            p(x,3.87,width,.28,iron,1.42)
            if avenue and i==0:
                b(x,3.46,width,.55,.25,trim,.35)
                for a in [-1,1]:
                    p(x+a*.9,.28,.15,3.18,trim,.29)
        else:
            b(x,2.74,pitch,.4,.38,edge,.21)
            for a in [-1,1]:
                p(x+a*1.07,.26,.14,5.59,iron,.22)
        u = x-pitch/2 if i else .32
        if m.detail:
            b(u,.03,.64,.34,5.92,stone,.18)
            for j in range(7):
                b(u,.28+j*.8,.79,.47,.38,edge,.24)
            b(u,5.72,.99,.54,.26,ivory,.26)

        r = width*.448
        pane(x,7.19,2*r,3.88)
        arch(x,11.07,r,.51,room_window("53616b",*wall.pt(x,7.19)))
        if m.detail:
            for a in [-1,1]:
                p(x+a*r*.49,7.2,.12,3.85,iron,.22)
            p(x,7.79,2*r,.13,iron,.24)
            for j in range(11):
                p(x+(j-5)*r*.18,7.2,.066,.6,iron,.24)

        giant = (i==1 if avenue else 2<=i<=4)
        if giant:
            r = 2.15
            p(x,13.08,4.36,14.05,iron,.092)
            for j in range(4):
                z = 13.32+4.12*j
                h = 3.22 if j<3 else 1.45
                paint = room_window("465967",*wall.pt(x,z))
                p(x,z,4.08,h,paint,.15)
                if j==3:
                    arch(x,z+h,r,2.02,paint)
                for a in [-1,1]:
                    p(x+a*1.01,z,.215,h+(1.74 if j==3 else 0),iron,.22)
                p(x,z+h*.74,4.08,.128,iron,.24)
                if m.detail:
                    b(x,z-.29,4.3,.38,.18,trim,.19)
                    c = trim if j else edge
                    p(x,z+.39,4.29,.1,c,.31)
                    for k in range(15):
                        p(x+(k-7)*.277,z,.085,.42,c,.31)
        else:
            for a in ([0] if avenue else [-1,1]):
                for j in range(4):
                    pane(x+a*1.18,13.32+j*4.12,1.74 if avenue else 1.56,3.03)
            if m.detail:
                b(x,25.05,pitch,.32,.28,edge,.16)
        for a in [-1,1] if not avenue or giant else [0]:
            pane(x+a*1.18,30.22,1.60,2.4)

    # Crown with blind upper lights, raised wreaths and iron guards.
    count = 5 if avenue else 14
    step = L/count
    for j in range(count):
        x = step*(j+.5)
        pane(x,34.01,1.44,3.12,True)
        p(x,37.68,1.18,.69,trim,.12)
        b(x,37.03,.39,.36,.49,ivory,.21)
        if m.detail:
            p(x,34.61,1.61,.105,iron,.28)
            for k in range(-3,4):
                p(x+k*.21,34.04,.065,.61,iron,.28)
            u = max(.42,x-step/2)
            p(u,34.09,.79,3.29,shadow,.10)
            p(u,34.24,.63,2.99,edge,.15)
            def wreath(i,r):
                t = pi*i/4
                return wall.pt(u+r*cos(t),35.91+r*sin(t),.245)
            for k in range(8):
                m.quad(wreath(k,.21),wreath(k,.4),wreath(k+1,.4),wreath(k+1,.21),shadow)


def build(m):
    ring = [(W,S),(E,S),(E,R),(J,R),(J,N),(W,N)]
    m.prism(ring,0,40.3,red,cap="ded7c8")
    walls = list(m.walls(ring))
    for i in (0,5):
        w = walls[i]
        w.panel(w.length/2,0,w.length,40.28,stone,.029)
        front(m,w,i==5)
    for i,positions in [(1,[3,11,20]),(2,[1.96,5.23]),(3,[3,8]),(4,[4,12,21])]:
        w = walls[i]
        for x in positions:
            for j,z in enumerate([19.1,23.25,27.42,31.56,35.72]):
                if i==1 and j<3 or i==2 and j==3:
                    continue
                w.panel(x,z,2.53,2.93,"714f45",.04)
                w.panel(x,z+.1,1.59,2.67,room_window("4b5358",*w.pt(x,z)),.09)
                if m.detail:
                    w.panel(x,z+1.44,1.59,.12,trim,.15)
                    w.panel(x,z,.12,2.77,trim,.16)
                    w.box(x,z-.11,1.9,.25,.16,"b69e87",.13)

    def roof(x,y,w,d,h,c):
        m.box(x,y,40.3,w,d,h,c,bottom=False)

    roof(14.005,8.525,7.22,4.94,4.3,"c1b8aa")
    roof(14.005,14.02,7.22,6.04,7.16,"d8d0bf")
    roof(15.85,-5.23,3.53,4.78,2,slate)
    roof(-9.41,4.575,11.12,2.94,2.6,slate)
    for x in [-12,-6.9]:
        roof(x,-2.21,4.52,8.31,.67,trim)
        m.box(x,-2.21,40.97,4.21,8,.12,metal("414852"))
        if m.detail:
            for j in range(-3,4):
                m.box(x,-2.21+j,41.09,4.25,.063,.066,slate)
    roof(2.41,-1.88,10.27,7.58,.15,"bb9c7c")
    for y in [-5.53,1.76]:
        for x in [-2,.17,2.34,4.51,6.68]:
            roof(x,y,1.62,.48,.54,"686059")
            if m.detail:
                m.box(x,y,40.84,1.42,.42,.37,"616546")
    for x,y in [(9,4),(14,1),(-18,4)]:
        roof(x,y,2.08,2.47,1.28,"aaa59a")
        if m.detail:
            m.column(x,y,41.58,.71,.14,slate,10)
    for y in [13,15]:
        m.box(14,y,47.46,4.22,.56,.14,"b0a698")
