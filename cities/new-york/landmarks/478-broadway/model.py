"""The Crosby. Local Y runs from Broadway through to Crosby Street."""
from math import cos, sin, pi
from art import brick, metal, glass, room_window

L, R, K = -12.84, 9.038, 1.119
F, B, C = -23.689, 38.336, 1.32
PLACE = dict(name="The Crosby (Roosevelt Building)", group="building",
             at=[-73.99975297, 40.72132395], angle=-122.208,
             view=[-1.9, -22, 13, 20.23, 55, 118], detail=65,
             replace=[[0, 0, 3, 3]],
             buildingCut=[[(K, 7.3), (1.9, 7.3), (1.9, 22.9), (K, 22.9)]])

ivory = "f5efe1"
stone = "d8ccb7"
shadow = "90857a"
iron = metal("565453")
sash = "473f38"
zinc = metal("a5a59c")


def medal(m, w, x, z, r, depth, paint):
    def rim(i):
        return w.pt(x+r*cos(i*pi/6), z+r*sin(i*pi/6), depth)
    for i in range(12):
        m.tri(w.pt(x, z, depth), rim(i), rim(i+1), paint)


def arcade(m, w, n):
    mid = w.length/2
    span = (w.length-.82)/n
    base = ivory if n == 3 else iron
    w.box(mid, 0, w.length-.02, .18, 6.1, base)
    w.box(mid, 6.1, w.length-.02, .18, 19.4, stone)
    for z,h,d,color in [(5.9,.24,.83,base),(10.38,.87,.47,ivory),
                        (19.38,1.02,.64,ivory),(23.85,1.65,.74,ivory)]:
        w.box(mid,z,w.length,d,h,color,.22)
        if m.detail:
            w.box(mid,z+h-.13,w.length-.04,d+.24,.13,stone,.29)
    w.box(mid,25.5,w.length,1.04,.24,ivory,.31)
    for j in range(n+1):
        x = .41+j*span
        w.box(x,0,.8,.6,5.9,base,.25)
        w.box(x,6.14,.71,.55,17.71,ivory,.25)
        if 0 < j < n:
            m.column(*w.xy(x,.48),6.14,.355,10.9,ivory,12 if m.detail else 6,upper=.3)
        for z in (6.17,16.96,23.48):
            w.box(x,z,.81,.83,.32,ivory,.37)
        if m.detail:
            for z in (1.2,4.48,9.15,10.85,16.7,20.45):
                w.box(x,z,.82,.8,.15,base if z<5 else stone,.36)
            for off in (-.22,-.11,0,.11,.22):
                w.box(x+off,1.35,.05,.1,3.13,base,.55)
            medal(m,w,x,5.24,.32,.566,stone)
            medal(m,w,x,5.24,.25,.58,base)
            medal(m,w,x,18.82,.21,.55,shadow)
            for side in (-1,1):
                medal(m,w,x+side*.26,17.1,.19,.8,stone)
            if 0<j<n:
                for z,r in ((6.55,.42),(8.9,.4),(9.25,.43),(11.2,.35),(16.5,.4)):
                    m.column(*w.xy(x,.48),z,r,.18,ivory,10)
    for j in range(n):
        center = .41+(j+.5)*span
        step = (span-.74)/3
        entry = n==3 and j==1
        w.box(center,3.78,span-.82,.15,1.01,glass("768184"),.14)
        w.box(center,3.58,span-.8,.38,.2,base,.18)
        if m.detail:
            for i in range(-8,9):
                w.panel(center+i*step/6,3.78,.035,1.01,iron,.229)
            for z in (4.12,4.46):
                w.panel(center,z,span-.82,.04,iron,.239)
        if entry:
            w.box(center,3.46,span-.65,1.78,.12,glass("9cbbbc"),.94)
            for sign in (-1,1):
                x = center+sign*2.28
                m.beam(w.pt(x,5.58,.09),w.pt(x,3.56,1.79),.043,iron)
        for i in (-1,0,1):
            x=center+i*step
            door = entry or (n==1 and i==1) or (n==3 and j==0 and i==-1)
            sill = .12 if door else .48
            w.box(x,sill,step-.14,.14 if door else .26,3.58-sill,
                  room_window("47585d",*w.pt(x,sill)),.14 if door else .19)
            if m.detail:
                if not door:
                    w.box(x,.41,step-.08,.32,.12,base,.23)
                else:
                    w.box(x,.12,.095,.24,3.46,base,.2)
                    w.box(x,.12,step-.12,.29,.22,stone,.21)
            for floor,(z,h) in enumerate(((6.17,4.21),(11.25,3.68),(15.72,3.66),(20.4,3.45))):
                tint = ("526273","49596a","67747d")[(i+j+floor)%3]
                w.box(x,z,step-.15,.18,h,room_window(tint,*w.pt(x,z)),.109)
                w.panel(x,z+h*.5,step-.15,.1,sash,.214)
                if m.detail:
                    w.panel(x,z,.053,h,sash,.223)
                    w.box(x,z,step-.08,.37,.09,shadow,.22)
            if m.detail:
                w.panel(x,15.1,step-.29,.47,shadow,.104)
                w.panel(x,10.58,step-.21,.46,shadow,.469)
                w.box(x,24.03,step-.17,.19,1.2,ivory,.53)
        for sign in (-1,1):
            x=center+sign*.5*step
            for z,h in ((6.14,4.24),(11.25,8.13),(20.4,3.45)):
                m.column(*w.xy(x,.255),z,.128,h,ivory,8 if m.detail else 5)
                if m.detail:
                    for bottom in (z,z+h-.25):
                        m.column(*w.xy(x,.255),bottom,.184,.25,ivory,8)
            if m.detail:
                m.column(*w.xy(x,.255),14.82,.18,.99,ivory,8)
                w.box(x,24,.16,.46,1.5,stone,.55)
            # Shallow segmental arch, with pierced ironwork suggested by roundels.
            def curve(t, dz=0):
                return w.pt(center+sign*1.5*step*t,19.36-.98*t*t+dz,.463)
            count=9 if m.detail else 4
            for i in range(count):
                a,b=i/count,(i+1)/count
                m.quad(curve(a),curve(b),curve(b,.12),curve(a,.12),ivory)
                m.quad(curve(a,.12),curve(b,.12),
                       w.pt(center+sign*1.5*step*b,19.51,.463),
                       w.pt(center+sign*1.5*step*a,19.51,.463),shadow)
            if m.detail:
                for t,r in ((.88,.24),(.68,.11)):
                    cx=center+sign*step*1.5*t
                    medal(m,w,cx,19.31-r,r,.48,ivory)
                    medal(m,w,cx,19.31-r,r*.56,.496,shadow)


def build(m):
    body=brick("a37c69")
    # Registered command 375, from the Broadway return to its low rear roof.
    north = [(-12.1168,-23.0737),(-12.1485,-2.8542),(-12.151,-.2705),
             (-12.1415,.7697),(-12.1418,C)]
    turn = (L,-23.0779)
    m.prism([(L,F),(R,F),(R,B),(K,B),(K,C),*reversed(north),turn],
            0,25.5,body,"b3afa6")
    m.prism([north[-1],(K,C),(K,6.78),(-12.1445,6.766)],0,4.7,body,"857f76")
    arcade(m,m.wall((L,F),(R,F)),3)
    arcade(m,m.wall((R,B),(K,B)),1)

    # Court returns above the low roof.
    for w,count in ((m.wall((K,C),(L,C)),6),(m.wall((K,29.7),(K,C)),10)):
        for i in range(count):
            seed=(i+.5)*w.length/count
            x=(i+.5)*(K-north[-1][0])/count if count==6 else seed
            for z in (6.95,11.9,16.25,20.9):
                w.box(x,z,1.26,.12,2.68,room_window("46535a",*w.pt(seed,z)))
                if m.detail:
                    w.box(x,z-.1,1.47,.28,.13,stone,.045)
                    w.panel(x,z+1.35,1.26,.09,sash,.077)
    hood=[(1.65,1.54),(5.49,1.54),(5.49,.13),(R,.13),
          (R,8.39),(5.46,8.39),(5.46,9.95),(1.65,9.95)]
    m.prism(hood,25.5,28.6,brick("947766"),"cec8b9")
    inner = [(x+.26,y) for x,y in north[1:-1]]
    m.prism([(L,F),(L+.26,F),(L+.26,turn[1]-.26),
             (north[0][0]+.26,north[0][1]-.26),*inner,
             (north[-1][0]+.26,C-.26),(K,C-.26),(K,C),*reversed(north),turn],
            25.5,25.87,zinc)
    for x,y,width,depth in ((R-.13,-11.86,.26,23.96),
                            (R-.13,23.36,.26,29.94),(K+.13,19.81,.26,36.98)):
        m.box(x,y,25.5,width,depth,.37,zinc)
    for x,y,a,b in ((-2,-7,7,4.1),(5,16,3,8)):
        m.box(x,y,25.5,a,b,.4,iron)
        m.box(x,y,25.9,a-.23,b-.23,.32,glass("85999d"))
        if m.detail:
            for j in range(-2,3):
                m.box(x+j*(a-.4)/5,y,26.22,.086,b-.2,.08,zinc)
    for y in (26,28.3):
        m.box(6.8,y,25.5,1.7,1.8,.86,zinc)
        if m.detail:
            m.column(6.8,y,26.36,.57,.09,iron,10)
