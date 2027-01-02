"""Neville & Bagge loft, with West 26th along local -Y."""
from art import brick, glass, metal, room_window
from math import pi, sin

PLACE = dict(name="37 West 26th Street", at=[-73.99041808, 40.74462413],
             group="building", angle=-28.99, replace=[[0, 0, 3, 3]],
             view=[0, -12, 24, 18.88, 30, -21], frame=335)

X, Y = 15.121, 13.742
stone, pale, shade = "d2c1a9", "ede2cd", "a49380"
sash, iron = metal("394145"), metal("545759")
roof, zinc = "59575b", metal("b4b6b3")
stock = brick("a67d63")


def build(m):
    # The narrow west annex next door angles in at grade only.
    front = [(-X,-Y), (X,-Y), (X,Y)]
    m.prism(front + [(-14.914,Y), (-X,-5.10)], 0, 4.6, stock, cap=False)
    m.prism(front + [(-X,Y)], 4.6, 53.4, stock, cap=roof, bottom=True)
    f = m.wall((0,-Y), (1,-Y))
    f.panel(0, 0, 2*X, 53.4, stone, .025)

    def ledge(z, depth, h, paint):
        f.box(0,z,30.22,depth+.04,h,paint,(depth-.04)/2)

    # Three storeys of rustication, shaft, and double attic.
    for z,d,h,c in [(10.22,.44,.27,shade),(10.49,.62,.22,pale),
                    (14.57,.48,.38,pale),(43.13,.58,.38,pale),
                    (51.55,.54,.42,shade),(51.97,.94,.42,pale),
                    (52.39,1.06,.17,stone),(52.56,.36,1.37,stone),
                    (53.93,.44,.18,pale)]:
        ledge(z,d,h,c)
    if m.detail:
        for z,n,d in [(10.05,74,.37),(51.25,52,.51)]:
            for j in range(n):
                f.box((j+.5-n/2)*30/n,z,.21,d,.32 if z>50 else .18,pale,d/2)

    for i,x in enumerate([-14.65,-8.79,-2.93,2.93,8.79,14.65]):
        f.box(x,0,.91,.29,14.57,stone,.145)
        f.box(x,14.95,.87,.24,28.18,stone,.12)
        f.box(x,43.51,.92,.43,8.04,pale,.215)
        for z in (9.32,15,42.03,50.46):
            f.box(x,z,.94,.5,.48,pale,.25)
            f.box(x,z+.48,.94,.56,.17,shade,.28)
        if m.detail:
            for j in range(21):
                f.panel(x,.52+.67*j,.91,.066,shade,.32)
            if i in (0,1,4,5):
                for j in range(34):
                    f.panel(x,15.91+.76*j,.87,.05,shade,.27)
            for dx in (-.3,0,.3):
                f.box(x+dx,44,.12,.16,6.46,stone,.47)
                for z in (41.55,49.98):
                    f.box(x+dx,z,.17,.46,.9,pale,.37)

    for i in range(5):
        x = (i-2)*5.86
        end = i in (0,4)
        w = 3.3 if end else 4.82
        f.panel(x,0,w,5.35,sash,.065)
        for j in range(3):
            u = x+(j-1)*w/3
            f.panel(u,.21,w/3-.13,3.65,glass("354852"),.105)
            f.panel(u,4,w/3-.13,1.12,glass("52616a"),.105)
            if m.detail and j == 1:
                f.panel(u,.21,.08,3.65,iron,.14)
                f.panel(u+.15,1.04,.07,.7,pale,.15)
        if end:
            portal(m,f,x)
            # Segmental parapet crest
            for j in range(9):
                f.box(x+(j-4)*.43,54.11,.43,.31,.76*sin((j+.5)*pi/9),pale,.15)
        else:
            f.box(x,3.69,4.87,.43,.54,iron,.23)
            for j in (-1,0,1):
                f.panel(x+1.56*j,5.4,1.43,.63,shade,.07)
                if m.detail:
                    for t in (-.45,0,.45):
                        f.panel(x+1.56*j+t,5.53,.33,.35,pale,.11)

        rows = [(6.28,2.99),(10.94,3.37)] + [
            (15.18+4.04*k,2.89) for k in range(7)] + [(43.8,3.02),(47.93,3.04)]
        for k,(z,h) in enumerate(rows):
            color = room_window(("50616b","647580","435560")[(i+2*k)%3],x,-Y,z)
            f.panel(x,z,4.9,h,sash,.06)
            for j in (-1,0,1):
                u = x+1.59*j
                f.panel(u,z+.13,1.42,h-.26,color,.10)
                if m.detail:
                    f.panel(u,z+h*.62,1.42,.085,sash,.142)
                    if 2 <= k <= 8:
                        f.panel(u,z+h+.12,1.49,.76,shade,.07)
                        f.panel(u,z+h+.21,1.30,.56,stone,.11)
                        if not end:
                            a=z+h+.49
                            m.quad(f.pt(u-.32,a,.15),f.pt(u,a-.22,.15),
                                   f.pt(u+.32,a,.15),f.pt(u,a+.22,.15),pale)
            if m.detail:
                f.box(x,z-.13,4.92,.23,.13,pale,.105)
        if m.detail:
            for j in (-1,0,1):
                f.panel(x+j*1.63,52.84,1.46,.84,shade,.4)
                f.panel(x+j*1.63,52.94,1.25,.64,stone,.44)

    # Exposed lot-line windows and back workrooms.
    for face,n,start,pitch,first in [
        (m.wall((X,0),(X,1)),7,-10.2,3.36,4),
        (m.wall((-X,0),(-X,-1)),7,-10.2,3.36,0),
        (m.wall((0,Y),(-1,Y)),10,-12.6,2.8,0)]:
        for j in range(n):
            if n==7 and j==3:
                continue
            u=start+j*pitch
            for k in range(first,11):
                z = 6.61+4.11*k
                w = 1.46 if n==7 else 1.79
                face.panel(u,z,w,2.55,room_window("51636b",*face.pt(u,z)),.05)
                if m.detail:
                    face.panel(u,z+1.39,w,.10,iron,.09)
                    face.panel(u,z-.17,w+.21,.17,stone,.08)
                    face.panel(u,z+2.55,w+.21,.19,shade,.08)
    rooftop(m)


def portal(m,f,x):
    for dx in (-1.92,1.92):
        a=x+dx
        f.box(a,0,.8,.82,.67,shade,.41)
        m.column(a,-Y-.49,.67,.34,3.78,"b2a9a1",10,upper=.29)
        m.column(a,-Y-.49,4.45,.31,.56,pale,10,upper=.48)
        f.box(a,5.01,.97,1,.21,stone,.50)
    f.box(x,5.22,4.82,1.02,.33,stone,.51)
    f.box(x,5.55,4.9,1.16,.16,pale,.58)
    a,b,c=f.pt(x-2.44,5.71,1),f.pt(x+2.44,5.71,1),f.pt(x,6.43,1)
    m.tri(a,b,c,shade)
    for p in (a,b):
        m.quad(p,c,(c[0],-Y,c[2]),(p[0],-Y,p[2]),stone)
        if m.detail:
            m.beam(p,c,.105,pale,5)
    if m.detail:
        for j in range(-5,6):
            f.box(x+j*.4,5.37,.19,.21,.18,pale,1.08)


def rooftop(m):
    # CityGML planes registered to the lot. Split off the two mechanical wings.
    m.prism([(-X,-8.49),(-10.71,-8.49),(-10.71,2.09),(-13.15,2.09),
             (-13.15,-1.55),(-X,-1.55)],53.4,57.4,stock,cap="787577")
    m.prism([(-8.79,3.3),(11.9,3.3),(11.9,1.75),(10.34,1.75),
             (10.34,-6.75),(X,-6.75),(X,Y),(-3.86,Y),(-3.86,10.09),
             (-8.79,10.09)],53.4,57.2,stock,cap="dad6c9")
    m.prism([(-X,3.3),(-8.79,3.3),(-8.79,10.09),(-3.86,10.09),
             (-3.86,Y),(-X,Y)],53.4,61.6,stock,cap="c6c4b9")
    for x in (-14.96,14.96):
        m.box(x,-10.95,53.4,.3,4.9,.59,stone)
    for x,y,z,r in [(1,8.3,57.2,1.94),(-11.83,6.25,61.6,.94)]:
        m.box(x,y,z,2*r,2*r,.38,iron)
        m.column(x,y,z+.38,r,2*r,zinc,14)
        m.column(x,y,z+.38+2*r,r+.1,.52,metal("797e80"),14,upper=.09)
        if m.detail:
            for t in (.1,.47,.87):
                m.column(x,y,z+.38+t*2*r,r+.045,.09,iron,14)
    for x,y,z in [(-12.7,-6.8,57.4),(-12.7,-3.8,57.4),
                  (12.6,-5,57.2),(12.6,-2,57.2),(12.6,1,57.2),
                  (-5,.7,53.4),(5,.7,53.4)]:
        m.box(x,y,z,1.82,2.34,1.16,zinc)
        if m.detail:
            m.column(x,y,z+1.16,.66,.12,iron,10)
            m.column(x,y,z+1.28,.23,.08,zinc,8)
    m.box(0,0,53.4,6.6,1.14,.59,"918d87")
    if m.detail:
        for j in range(6):
            m.box(-2.5+j,0,53.99,.83,.89,.12,zinc)
