"""Herter Brothers corner flats. Dimensions in the city's east/north frame."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="49 Grove Street (317–321 Bleecker Street)",
             at=[-74.00381395, 40.73315146], group="building", angle=0,
             view=[-4,-5,10,19.53,57,22], replace=[[0,0,2,2]])

# Clockwise field order. The short bevel fits the low rear neighbor.
plan = [(-18.941,5.629),(-13.541,7.869),(-12.384,7.275),(-10.225,8.17),
        (-10.605,9.087),(-7.206,10.496),(-6.349,8.428),(-2.492,10.028),
        (-3.35,12.096),(1.36,14.049),(2.893,14.374),(4.19,7.275),
        (3.113,6.829),(3.469,5.969),(13.744,10.231),(16.371,3.895),
        (19.052,5.007),(21.812,-1.649),(-9.908,-14.805)]
courts = [
    [(11.761,2.731),(-6.727,-5.015),(-7.161,-6),(-6.168,-6.433),
     (-3.691,-5.396),(-3.073,-4.82),(7.232,-.503),(8.192,-.706),
     (12.279,1.006),(13.079,2.382)],
    [(-4.954,5.525),(-2.978,.807),(.566,2.291),(-1.409,7.009)],
    [(-10.421,.892),(-9.501,.433),(-7.119,1.353),(-7.766,3.029),(-10.214,2.084)]]
buff, common = brick("dba770"), brick("99624d")
stone, trim, shade = "a27b60", "eac799", "714f43"
iron = metal("337565")
sills = [4.54,7.62,10.7,13.78,16.86]


def relief(m,w,x,z,r,rise):
    def arc(i,k):
        a = pi*i/8
        return w.pt(x+(r+k)*cos(a),z+(rise+k)*sin(a),.081)
    for j in range(8):
        m.quad(arc(j,0),arc(j,.11),arc(j+1,.11),arc(j+1,0),
               trim if j in (3,4) else stone)


def elevation(m,w,bays):
    L = w.length
    w.panel(L/2,3.75,L,16.65,buff,.012)
    for z in (7.39,10.48,13.56,16.64,19.98):
        w.box(L/2,z,L,.21,.13,stone,.065)
        if m.detail:
            w.panel(L/2,z-.12,L,.08,trim,.035)
    w.box(L/2,20.35,L,.38,.18,shade,-.08)
    for i,z in enumerate(sills):
        if m.detail:
            for dz in (.52,1.51):
                w.panel(L/2,z+dz,L,.064,stone,.031)
        for j,x in enumerate(bays):
            pane = room_window(("436072","557182","425566")[(i+2*j)%3],*w.pt(x,z))
            w.panel(x,z-.045,1.17,2.09,trim,.054)
            w.panel(x,z,.97,1.91,pane,.088)
            if not m.detail:
                w.panel(x,z+1.99,1.42,.16,shade,.077)
                continue
            w.panel(x,z+.95,1,.065,"eee0c3",.119)
            for side in (-.583,.583):
                w.box(x+side,z,.102,.154,2,stone,.056)
            w.box(x,z-.127,1.39,.34,.12,shade,.124)
            if i in (1,4):
                relief(m,w,x,z+2,.62,.47 if i==4 else .24)
                if i==4:
                    w.arch(x,z+1.998,.85,.44,stone,.065)
                    w.panel(x,z+2.03,.14,.29,trim,.099)
            else:
                w.box(x,z+2,1.41,.27,.14,shade,.103)
                for side in (-.57,.57):
                    w.panel(x+side,z+1.75,.18,.245,trim,.153)
            if i==2:
                w.panel(x,z-.36,.63,.21,stone,.061)
            if (j*7+i*3)%19==2:
                w.box(x,z+.03,.65,.43,.38,"c1b8a2",.211)
                w.panel(x,z+.09,.52,.23,"645e56",.441)


def escapes(m,w,x):
    for i,z in enumerate(sills):
        h=z-.29
        w.box(x,h-.12,4.16,1.23,.12,iron,.58)
        def rail(a,b,r=.032):
            m.wire(w.pt(*a),w.pt(*b),r,iron)
        rail((x-2,h+.89,1.15),(x+2,h+.89,1.15),.05)
        n=16 if m.detail else 4
        for j in range(n+1):
            t=x-2+4*j/n
            rail((t,h,1.15),(t,h+.89,1.15))
        for t in (x-2,x+2):
            rail((t,h+.89,0),(t,h+.89,1.15),.04)
            rail((t,h-.75,0),(t,h-.1,1.14),.045)
        if i:
            for d in (.39,.99):
                rail((x-1,h,d),(x+1,h-3.08,d),.07)
                if m.detail:
                    rail((x-1,h+.82,d),(x+1,h-2.26,d))
                    for s in (-1,0,1):
                        rail((x+s,h-1.54*(s+1),d),(x+s,h-1.54*(s+1)+.82,d))
            if m.detail:
                for k in range(1,12):
                    w.box(x-1+k/6,h-3.08*k/12,.22,.64,.058,iron,.69)


def shops(m,w,sections):
    for a,b,n,color in sections:
        x=(a+b)/2
        w.panel(x,0,b-a,3.76,color,.04)
        w.box(x,3.58,b-a,.34,.22,shade,.14)
        if n==0:
            w.arch(x,.04,2.48,3.48,trim,.072)
            w.arch(x,.06,2.08,3.24,"493833",.1)
            for d in (-.43,.43):
                w.panel(x+d,.61,.74,1.84,glass("35434a"),.13)
            if m.detail:
                for k in range(3):
                    w.box(x,.105*k,2.21,.94-.26*k,.105,stone,.41-.13*k)
            continue
        width=(b-a-.38)/n
        assert width>.25
        for j in range(n):
            t=a+.19+width*(j+.5)
            door=j==n//2
            bottom=.11 if door else .49
            tint = ("385766","58717b","466475")[j%3]
            w.panel(t,bottom,width-.13,2.89-bottom,room_window(tint,*w.pt(t,.4)),.072)
            if m.detail:
                w.panel(t,2.39,width-.12,.085,color,.103)
                if door:
                    w.box(t+width*.24,.97,.052,.16,.57,"cda475",.139)
                else:
                    w.panel(t,.12,width-.24,.24,"716051",.083)
        if m.detail:
            for side in (a+.1,b-.1):
                w.box(side,0,.19,.27,3.57,color,.122)
                w.box(side,3.28,.32,.32,.24,stone,.15)


def build(m):
    shell=plan[::-1]
    holes=[r[::-1] for r in courts]
    m.cap(shell,19.66,"746e6b",holes)
    for ring in [shell]+holes:
        m.sides(ring,0,ring,19.66,common)
        for w in m.walls(ring):
            w.box(w.length/2,19.65,w.length,.2,.75,common,-.11,top="b28a73")
    grove=m.wall(plan[-1],plan[-2])
    west=m.wall(plan[0],plan[-1])
    step=west.length/12
    elevation(m,west,[(j+.5)*step for j in range(12)])
    elevation(m,grove,[1.1,3.57,5.98,8.43,10.06,11.97,13.61,16.24,
                       17.87,20.42,22.08,24.17,25.83,27.52,30.01,32.98])
    for j in (2,6,10):
        escapes(m,west,j*step)
    dark="293635"
    shops(m,west,[(0,6,3,dark),(6,11.6,3,"564a40"),(11.6,west.length,5,dark)])
    shops(m,grove,[(0,4.2,2,dark),(4.2,9.7,3,"82644f"),(9.7,14.3,3,dark),
                   (14.3,17.6,0,stone),(17.6,22,3,dark),(22,29.8,6,"3f4943"),
                   (29.8,grove.length,3,"57483f")])
    for k in (5,6,7,8,10,13,14,16):
        w=m.wall(plan[k+1],plan[k])
        n=int(w.length/1.81)
        for i,z in enumerate(sills):
            for j in range(n):
                t=(j+.5)*w.length/n
                if k==8 and j==0 and i<2: continue
                w.panel(t,z,.91,1.73,room_window("415259",*w.pt(t,z)),.04)
                if m.detail:
                    w.box(t,z-.1,1.12,.2,.11,stone,.056)
                    w.panel(t,z+.85,.93,.064,trim,.07)
    # Inboard roof structures in axes parallel to Grove.
    def roof(x,y,z,b,d,h,c):
        m.box(*grove.xy(x,-y),z,b,d,h,c,grove.angle)
    for x,y,b,d,h in [(14.3,9.8,3.2,3,1.97),(10.39,15,2.46,3.6,1.24),
                      (30.7,3.4,4.82,4.5,.68),(2.98,16.1,4.34,3.9,.36)]:
        roof(x,y,19.65,b,d,h,common)
        roof(x,y,19.65+h,b+.14,d+.14,.15,"514f50")
        roof(x,y,19.8+h,b-.39,d-.39,.06,"d6d3c9" if h>1.5 else "87817a")
    for x,y in [(6,4),(8,4),(16,4),(19,4),(22,4),(24,4),(25,10),(15,18.6)]:
        roof(x,y,19.65,1.26,1.49,.35,"514947")
        roof(x,y,20,1.1,1.34,.13,"b2b3a9")
        if m.detail:
            for s in (-.33,0,.33):
                roof(x+s,y,20.13,.26,1.22,.04,glass("75868b"))
