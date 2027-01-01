"""520–522 Broadway. Local x follows the storefront toward Broome."""
from math import cos, sin, pi
from art import ashlar, brick, glass, metal, room_window

A, B = (-7.37646, -14.57127), (7.94651, -14.57127)
C, D, E = (7.34562, 14.72975), (-4.67518, 14.48063), (-7.97086, 14.41230)
# Rear yard under a low roof. Both long edges stay on the footprint.
F, G = (7.4057, 11.80), (-7.9102, 11.455)
PLACE = dict(name="520–522 Broadway", at=[-73.99874779, 40.72266348],
             angle=-123.08954, group="building", detail=52,
             view=[.28, -10, 27, 19.19, 54, 118],
             replace=[[0, 0, 2, 2]],
             buildingCut=[[A, (-6.55,-14.57127), (-7.15,14.42), E]])

stone, cream, shade = "d6bd9c", "f2dfc0", "aa8b72"
iron, green = metal("39434a"), metal("52857e")
roof, zinc = "99958e", metal("babcb7")


def build(m):
    m.prism([A,B,F,G], 0, 45.6, brick("997461"), roof)
    m.prism([G,F,C,D,E], 0, 3.8, brick("886f60"), "757678")
    front = m.wall(A,B)
    front.panel(7.75, 0, 15.14, 45.6, ashlar("ceb394"), .025)
    broadway(m,front)

    back = m.wall(F,G)
    side = m.wall(B,F)
    # Service elevation. Plain brick and narrow double-hung windows.
    for i,z in enumerate([6,10.8,15,18.6,22.35,26.1,29.85,33.6,37.9,42]):
        for j,s in enumerate([1.3,3.22,5.14,7.02,9.55,11.47,13.39]):
            if j==3 and i%2: continue
            back.panel(s,z,1.32,2.56,"5a463c")
            back.panel(s,z+.08,1.1,2.31,room_window("59707a",*back.pt(s,z)),.08)
            if m.detail:
                back.panel(s,z+1.28,1.12,.1,iron,.13)
                back.box(s,z-.09,1.49,.22,.14,shade,.06)
    side.panel(.47,22, .94,23.55,stone)
    for s in [4.7, 8.45, 19.7, 24.2]:
        side.box(s,22.6,.52,.16,23.18,brick("916954"),-.06)
    for wall in [side,back,m.wall(G,A)]:
        wall.box(wall.length/2,45.58,wall.length,.25,.42,shade,-.24 if wall.a == G else -.13)
    skyline(m)


def broadway(m,w):
    mid=w.length/2
    bays=[mid-4.46,mid,mid+4.46]
    def ledge(z,h,d,color=cream,width=15.3):
        w.box(mid+.085,z,width-.17,d,h,color,d/2)
    def arc(s,z,r,rise,band,color,out):
        for j in range(12):
            def p(k,b):
                a=k*pi/12
                return w.pt(s+(r+b)*cos(a),z+(rise+b)*sin(a),out)
            m.quad(p(j,0),p(j,band),p(j+1,band),p(j+1,0),color)
    def sash(s,z,b,h,day,arched=False):
        tint=room_window(day,*w.pt(s,z))
        if arched:
            w.arch(s,z,b,h,tint,.105,12)
        else:
            w.panel(s,z,b,h,tint,.105)
        if m.detail:
            w.panel(s,z,b,.09,iron,.135)
            w.panel(s,z+.68*(h-b/2 if arched else h),b,.09,iron,.135)
            w.panel(s,z,.092,h,iron,.16)
    # Paired fanlight entrances around a three-part shop.
    for sign in [-1,1]:
        s=mid+sign*5.36
        w.arch(s,0,1.92,4.94,iron,.10)
        w.arch(s,.24,1.64,4.53,glass("59666c"),.14)
        arc(s,3.98,.97,.97,.21,cream,.26)
        w.box(s,3.8,2.06,.24,.16,shade,.18)
        w.box(s,4.76,.36,.32,.48,cream,.22)
        w.panel(s,0,.13,3.8,iron,.22)
        w.panel(s,2.68,1.84,.17,iron,.22)
    for s,b in [(mid-2.58,3.04),(mid,2.02),(mid+2.58,3.04)]:
        sash(s,.13,b,4.94,"7798a0")
    for s in [mid-4.18,mid-1.06,mid+1.06,mid+4.18]:
        w.box(s,0,.15,.21,5.14,zinc,.14)
    ledge(5.31,.24,.42)
    for s in bays:
        sash(s,5.65,3.84,3.4,"77939c")
    for s in [mid-2.23,mid+2.23]:
        w.box(s,5.54,.54,.32,3.64,cream,.18)
        w.box(s,8.68,.74,.5,.39,stone,.28)
    for s in [.79,14.68]:
        w.box(s,0,1.21,.31,2.5,shade,.17)
        if m.detail:
            for j in range(12):
                w.box(s,2.5+.56*j,1.17,.32,.51,stone,.18)
    ledge(9.18,.46,.39,shade)
    ledge(9.65,.29,.76)
    ledge(9.94,.16,.88,stone)
    # Segmental third floor, cantilevered stone balustrade and short paired lights.
    for s in bays:
        sash(s,10.31,3.04,2.8,"536873")
        arc(s,12.65,1.53,.48,.23,cream,.22)
        w.box(s,12.85,.42,.4,.61,stone,.23)
        for sign in [-1,1]:
            x=s+sign*1.59
            w.box(x,13.09,.44,.7,.76,shade,.4)
            w.box(x,13.56,.6,.91,.31,cream,.46)
            sash(s+sign*.72,14.33,1.27,2.4,"485f6b")
        w.box(s,16.74,3.32,.47,.27,cream,.26)
        # Keep five load-bearing posts per bay even at overview scale.
        for j in range(-4,5,1 if m.detail else 2):
            w.box(s+j*.37,14.10,.16 if m.detail else .23,.21,.68,cream,.8)
    ledge(13.86,.26,1.03)
    ledge(14.75,.15,.34,cream)
    w.box(mid,14.74,13.56,.31,.2,stone,.81)
    # Three colossal arcades. Five separate iron balconies per arch.
    for s in bays:
        w.arch(s,17.38,3.57,19.41,iron,.065,12)
        for j in range(5):
            z=17.64+3.75*j
            sash(s,z,3.12,4.02 if j==4 else 3.12,"557489",j==4)
            w.box(s,z-.2,3.55,.44,.18,iron,.23)
            w.panel(s,z+.72,3.48,.09,green,.42)
            if not m.detail:
                for dx in (-1.56,0,1.56):
                    w.panel(s+dx,z-.03,.09,.78,iron,.41)
            else:
                for k in range(13):
                    x=s+(k-6)*.268
                    w.panel(x,z-.03,.048,.77,iron,.41)
                    if k%2:
                        arc(x,z+.3,.19,.21,.047,green,.44)
                for dx in [-1.12,1.12]:
                    w.panel(s+dx,z,.084,3.02,iron,.18)
        arc(s,35.005,1.79,1.79,.31,cream,.31)
        w.box(s,36.51,.49,.46,.8,stone,.33)
        for dx in [-.76,.76]:
            sash(s+dx,37.69,1.32,2.13,"586b76")
        w.box(s,37.38,3.24,.41,.27,cream,.23)
        sash(s,42.01,2.12,2.55,"485b65")
        for dx in [-1.4,1.4]:
            w.box(s+dx,41.59,.44,.52,3.36,stone,.25)
            w.box(s+dx,44.22,.65,.7,.54,cream,.35)
        w.box(s,44.83,3.68,.69,.29,cream,.36)
        m.tri(w.pt(s-1.84,45.12,.51),w.pt(s+1.84,45.12,.51),w.pt(s,45.79,.51),stone)
        for sign in [-1,1]:
            m.beam(w.pt(s,45.8,.53),w.pt(s+sign*1.84,45.13,.53),.13,cream,6)
    for dx in [-6.69,-2.23,2.23,6.69]:
        s=mid+dx
        w.box(s,17.1,.79,.48,17.67,stone,.25)
        w.box(s,17.21,.55,.14,17.21,cream,.51)
        for z,b,d,h in [(17,1.05,.68,.46),(34.39,1.04,.74,.37),
                         (34.76,1.31,.85,.32),(39.54,.71,.85,.75)]:
            w.box(s,z,b,d,h,cream,d/2)
        if m.detail:
            for a in [-.34,.34]:
                w.box(s+a,34.02,.28,.41,.46,shade,.45)
                w.box(s+a,39.81,.29,1.14,.53,stone,.6)
    ledge(40.29,.28,.77,shade)
    ledge(40.58,.27,1.28)
    ledge(40.86,.15,1.39,green)
    ledge(41.02,.55,.52,green)
    ledge(41.58,.16,.62)
    ledge(44.79,.21,.4,shade)
    if m.detail:
        for j in range(35):
            s=.35+j*.43
            for z,d in [(9.4,.56),(40.12,.88)]:
                w.box(s,z,.22,.34,.25,cream,d)
            w.box(s,41.07,.13,.16,.46,metal("84a59a"),.56)


def skyline(m):
    # Survey roof faces registered to the Broadway corners.
    m.prism([(-7.34,-10.36),(-3.39,-10.32),(-3.41,-7.42),(-4.22,-7.43),
             (-4.29,-2.85),(-7.48,-2.93)],45.6,49.4,"88847b",zinc)
    m.prism([(4.71,-10.26),(7.85,-10.16),(7.78,-6.93),(4.62,-7.04)],
            45.6,48.4,"847b73",zinc)
    m.prism([(-1.95,-13.56),(1.9,-13.51),(1.63,10.26),(-2.45,10.21)],
            45.6,49.7,metal("666965"),"a5aaa6")
    if m.detail:
        for j in range(23):
            m.box(-.03-.016*j,-13.34+j*1.05,49.7,3.88,.065,.065,"747a77",.013)
        for x,y in [(-5.33,-8.8),(-5.9,-4.65)]:
            m.box(x,y,49.4,1.9,1.85,.16,iron)
            m.box(x,y,49.56,1.61,1.56,.07,glass("738388"))
    for x in [-6.6,-4.91]:
        for y in [-1.3,.38,2.06]:
            m.box(x,y,45.6,1.36,1.36,1.17,zinc)
            m.column(x,y,46.77,.49,.09,iron,8)
    x,y=-5.52,8.67
    m.column(x,y,45.6,1.34,1.27,iron,8)
    m.column(x,y,46.87,1.77,3.77,"a68062",14)
    m.column(x,y,50.64,1.89,.8,"8e7563",14,.13)
    if m.detail:
        for z in [47.1,48.26,49.44,50.48]:
            m.column(x,y,z,1.81,.075,iron,14)
