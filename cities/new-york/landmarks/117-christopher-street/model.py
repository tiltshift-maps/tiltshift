"""117 Christopher Street. Local X follows the shopfront toward Bleecker."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window

F = -12.483
R = 12.475
PLAN = [(-4.031,F), (4.076,F), (4.076,-5.665), (3.033,-4.217),
        (3.034,4.176), (4.076,5.506), (4.077,R), (-4.030,R),
        (-4.030,5.506), (-3.124,4.176), (-3.124,-4.217), (-4.031,-5.665)]
PLACE = dict(name="117 Christopher Street", group="building",
             at=[-74.00552382,40.7333905], angle=12.113962,
             replace=[[0,0,1,1]],
             buildingCut=[[(3.94,F),(4.076,F),(4.076,-5.665),(3.94,-5.665)],
                          [(3.94,5.506),(4.076,5.506),(4.076,R),(3.94,R)]],
             frame=320, view=[0,-12.4,11.7,20.78,45,6], anchor=[0,-8,20.4])

trim = "68554b"
stone = "b29980"
bronze = "314e45"
iron = "52674c"
pine = "154c48"
edge = "357066"
sills = [4.6,7.78,10.88,13.98,17.31]


def shop(m,w):
    w.box(0,0,8.09,.16,3.58,pine,.06)
    for sign in (-1,1):
        x = sign*2.83
        w.panel(x,.57,1.86,2.54,glass("59797a"),.19)
        w.panel(sign*1.435,.13,.91,2.94,glass("344648"),.17)
        w.box(x,.49,2,.23,.095,edge,.2)
        w.box(sign*2.385,2.58,2.8,.17,.085,edge,.21)
        for pos in (.83,1.90,3.86):
            w.box(sign*pos,0,.16,.27,3.21,edge,.16)
        if m.detail:
            w.panel(x,.1,1.69,.28,"103635",.18)
            w.box(sign*1.75,.89,.036,.08,.47,"cfb580",.23)
            for i in range(3):
                w.box(sign*(.77+i*.06),.26,.028,.1,2.66,bronze,.312)
            w.box(sign*.57,0,.14,.28,3.17,bronze,.21)
            for z in (.06,.24,2.94,3.08):
                w.box(sign*.57,z,.205,.32,.08,edge,.22)
            w.panel(sign*.22,.22,.34,.97,"0d3436",.21)
            w.box(sign*.21,.2,.38,.05,.04,edge,.21)
    w.panel(0,.045,1.03,3.1,"102d30",.154)
    w.panel(0,.08,.88,2.26,"194444",.19)
    w.panel(0,1.38,.74,.81,glass("415458"),.23)
    w.arch(0,2.42,.89,.56,glass("977357"),.21)
    if m.detail:
        for i in (-1,1):
            w.panel(.126*i,1.38,.04,.81,pine,.26)
            w.panel(0,1.79+.135*i,.74,.04,pine,.26)
            m.wire(w.pt(0,2.42,.25),w.pt(i*.31,2.82,.25),.022,pine)
        w.box(-.35,.88,.05,.06,.24,"c59c64",.24)
    for z,d,h,c in [(3.12,.39,.1,edge),(3.22,.33,.47,pine),(3.69,.48,.09,edge),
                    (3.78,.44,.09,bronze),(3.87,.56,.09,edge)]:
        w.box(0,z,8.09,d,h,c,d/2)
        w.box(0,z,1.94,.15,h,c,d+.065)
    m.light(0,F-.55,2.84,2.25,"ffca89")


def arch_band(m,w,x,z,r,t,c):
    def p(i,rad):
        a = pi*(.14+.72*i/12)
        return w.pt(x+cos(a)*rad,z+sin(a)*rad,.137)
    for i in range(12):
        m.quad(p(i,r),p(i,r+t),p(i+1,r+t),p(i+1,r),c)


def facade(m,w):
    shop(m,w)
    for z,h,d,c in [(3.97,.09,.17,trim),(7.16,.11,.13,stone),(7.31,.18,.21,trim),
                    (15.53,.12,.13,stone),(16.87,.12,.12,trim),(17.04,.12,.18,stone),
                    (19.05,.15,.14,trim),(19.2,1.42,.12,"cfa89c"),(20.62,.08,.18,trim)]:
        w.box(.02,z,8.10,d,h,c,d/2)
    if m.detail:
        for i in range(45):
            w.box(-3.92+i*.179,7.07,.087,.15,.12,trim,.08)
        for k in range(4):
            w.panel(0,4.68+.47*k,8.07,.057,trim,.018)
    for i,x in enumerate((-2.96,-.94,.98,3.00)):
        for j,z in enumerate(sills):
            h = (2.05,1.94,1.94,1.97,1.57)[j]
            pane = room_window(("536874","435764","647580")[(i+2*j)%3],*w.pt(x,z))
            w.panel(x,z-.055,1.17,h+.16,"372f30",.043)
            if j==3:
                w.arch(x,z,1.01,h+.17,pane,.078)
                arch_band(m,w,x,z+1.18,.91,.17,trim)
                if m.detail:
                    arch_band(m,w,x,z+1.18,1.095,.056,stone)
                    arch_band(m,w,x,z+1.35,.645,.09,stone)
            else:
                w.panel(x,z,1.01,h,pane,.078)
            w.box(x,z-.13,1.31,.22,.12,stone,.095)
            if not j:
                arch_band(m,w,x,z+1.37,.76,.15,trim)
                w.box(x,z+2.11,.22,.17,.35,stone,.092)
            if m.detail:
                w.panel(x,z+h*.5,1.06,.064,bronze,.108)
                for s in (-1,1):
                    w.panel(x+s*.525,z,.05,h,bronze,.112)
                    if j in (1,2,3):
                        w.box(x+s*.635,z-.09,.083,.102,2.84,trim,.045)
                if j in (1,2):
                    w.box(x,z+h+.06,1.29,.17,.1,trim,.077)
                    w.panel(x,z+h+.28,.95,.39,stone,.052)
                    w.panel(x,z+h+.33,.85,.29,trim,.081)
                if j==4:
                    for s in (-1,1):
                        for k in range(6):
                            w.box(x+s*.755,z+k*.265,.19,.145,.155,stone,.07)


def escape(m,w):
    for i,z in enumerate(sills):
        a=z-.22
        w.box(.02,a,3.43,.098,.115,iron,1.08)
        for side in (-1,1):
            x=.02+side*1.68
            w.box(x,a,.077,1.08,.12,iron,.54)
            w.box(x,a,.056,.06,1.02,iron,1.09)
            w.box(x,a+.96,.054,1.1,.059,iron,.55)
            if m.detail:
                m.beam(w.pt(x,a-.56),w.pt(x,a,1.04),.036,iron,4)
                for k in range(1,6):
                    m.wire(w.pt(x,a,k*.18),w.pt(x,a+.96,k*.18),.015,iron)
        w.box(.02,a+.96,3.43,.067,.065,iron,1.09)
        if m.detail:
            for k in range(-10,11):
                x=k*.155
                m.wire(w.pt(x,a,1.09),w.pt(x,a+.96,1.09),.018,iron)
                w.box(x,a+.025,.045,1,.055,bronze,.53)
        else:
            w.box(.02,a+.035,3.29,1,.05,bronze,.52)
        top = sills[i+1]-.22 if i<4 else 20.84
        for d in (.28,.84):
            m.beam(w.pt(-.86,a,d),w.pt(.88,top,d),.067,iron,4)
        if m.detail:
            for k in range(1,13):
                w.box(-.86+k*1.74/13,a+k*(top-a)/13,.175,.6,.045,iron,.56)
    for x in (1.055,1.575):
        w.box(x,2.86,.045,.05,2.48,iron,1.18)
    for i in range(9):
        w.box(1.315,2.92+i*.284,.52,.05,.035,iron,1.18)


def build(m):
    m.prism(PLAN,0,20.39,brick("997969"),cap="d7d3c7")
    front=m.wall((0,F),(4,F))
    facade(m,front)
    escape(m,front)
    for i in (3,6,9):
        w=m.wall(PLAN[i],PLAN[i+1])
        rear=i==6
        for j,z in enumerate([.79]+sills):
            for k in range(4):
                x=w.length/2+(k-1.5)*(1.95 if rear else 1.84)
                w.panel(x,z,.96,1.73,room_window("455c67",*w.pt(x,z)),.045)
                if m.detail:
                    w.box(x,z-.087,1.15,.15,.09,"c2aa92",.055)
                    w.panel(x,z+.81,.97,.055,bronze,.086)
                    w.panel(x,z+1.74,1.09,.105,trim,.055)
    for i,p in enumerate(PLAN):
        if i:
            w=m.wall(p,PLAN[(i+1)%len(PLAN)])
            w.box(w.length/2,20.38,w.length,.16,.29,"ad9c8d",-.081)
    # A white curb around a dark square opening and a lower service roof.
    m.box(1.27,.38,20.39,2.55,2.76,1.51,"b8ad9d",top="f1eee1")
    m.box(1.27,.38,21.90,1.56,1.42,.17,glass("4c5557"))
    m.box(-1.19,.35,20.39,2.1,2.64,.57,"948980",top="b5ada0")
    for y in (-9.4,-5.82,7.45):
        m.column(-.36,y,20.39,.145,.62,metal("847f74"),8)
        if m.detail:
            m.column(-.36,y,21.01,.205,.095,metal("625e56"),8)
    if m.detail:
        for y in (-.35,1.11):
            m.box(1.27,y,21.9,1.76,.08,.17,"ede8d9")
        for x in (.44,2.10):
            m.box(x,.38,21.9,.08,1.37,.17,"ede8d9")
        for i in range(4):
            m.box(.09,5.42+i*1.54,20.39,7.41,.048,.028,"c4bfb2")
