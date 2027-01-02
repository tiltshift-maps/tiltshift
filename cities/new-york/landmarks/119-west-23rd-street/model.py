"""Through loft at Poster House. Local Y runs from 23rd to 24th."""
from math import sin, cos, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="119 West 23rd Street", group="building",
             at=[-73.99333254, 40.74359406], angle=-28.983,
             replace=[[0, 0, 4, 4]], view=[-.3, -22, 24, 19.2, 34, -5],
             frame=335)

L, R, F, B = -7.816, 7.22, -29.868, 30.125
iron = metal("333439")
sand, buff, cream = "b69672", brick("cdaa7f"), "e8d4b7"
side, deck = brick("988477"), "ada99f"


def build(m):
    # Step around the low generated west annex, returning above its roof.
    def plan(x):
        return [(L,F),(R,F),(R,B),(L,B),(L,29.43),(x,29.43),
                (x,15.27),(L,15.27),(L,10.04),(-4.95,10.04),
                (-4.95,-4.55),(L,-4.55)]

    m.prism(plan(-7.23), 0, 17.25, side, cap=False)
    ring = plan(L)
    m.prism(ring[:4]+ring[8:], 17.25, 44.4, side, cap=deck)
    m.quad((L,15.27,17.25),(L,29.43,17.25),(-7.23,29.43,17.25),
           (-7.23,15.27,17.25),side)
    m.box(-.298,-17.209,44.4,R-L,25.318,.5,side,top=deck)
    front = m.wall((L,F),(R,F))
    rear = m.wall((R,B),(L,B))
    front.panel(7.52,0,15.03,11.4,"d5c4af",.022)
    front.panel(7.52,11.4,15.03,33.5,buff,.022)
    street(m,front)
    escape(m,front)
    roof(m)
    # Service facade, recessed court and sparse party-wall lights.
    court = m.wall((-4.95,10.04),(-4.95,-4.55))
    east = m.wall((R,F),(R,B))
    west = m.wall((L,-4.55),(L,F))
    for i in range(9):
        z = 6.25+i*4.14
        for wall, bays in [(rear,[1.32,3.23,5.35,7.52,9.69,11.81,13.72]),
                           (court,[1.5,3.7,6.3,8.3,11,13]),
                           (east,[9,17,29] if i>=4 else [29]),
                           (west,[3,11] if i>=4 else [])]:
            for x in bays:
                w=1.43 if wall is rear else 1.13
                wall.panel(x,z,w,2.76,iron,.035)
                wall.panel(x,z+.12,w-.2,2.5,room_window("586871",*wall.pt(x,z)),.067)
                if m.detail:
                    wall.panel(x,z+1.48,w,.09,iron,.102)
                    wall.box(x,z-.11,w+.18,.23,.14,sand,.055)
    for x in [2.65,7.52,12.39]:
        rear.panel(x,.1,4.15,4.85,iron)
        rear.panel(x,.5,3.78,3.93,glass("46535b"),.074)
        rear.panel(x,.5,.14,4,iron,.11)
    for z in [5.32,39.25,44]:
        rear.box(7.52,z,14.94,.42,.28,sand,.14)


def street(m,f):
    def band(z,h,d,color):
        f.box(7.52,z,14.98,d,h,color,d/2-.02)

    def arch(x,z,w,h,paint,out):
        assert h>w/2 and w>0
        f.arch(x,z,w,h,paint,out,14 if m.detail else 8)

    def stones(x,z,r,depth,n):
        for j in range(n):
            def vertex(k,d):
                a=pi*(j+k)/n
                return f.pt(x+d*cos(a),z+d*sin(a),.105)
            m.quad(vertex(.04,r),vertex(.04,r+depth),
                   vertex(.96,r+depth),vertex(.96,r),cream)

    for j,x in enumerate([2.56,7.52,12.48]):
        f.panel(x,0,3.95,4.72,iron,.055)
        for k in [-1,1]:
            door=(j==1 and k==-1) or (j==2 and k==1)
            s=x+k*.96
            f.panel(s,.13 if door else .74,1.78,2.56 if door else 2.02,
                    glass("354652" if door else "52707a"),.09)
            f.panel(s,3,1.78,1.53,glass("43515a"),.09)
            if door:
                f.box(s,2.76,1.94,1.32 if j==2 else .38,.49,iron,.6 if j==2 else .14)
                f.panel(s-.65,1,.06,.74,cream,.13)
        arch(x,5.96,3.96,4.62,iron,.055)
        arch(x,6.04,3.67,4.39,glass("52616a"),.084)
        arch(x,6.04,1.99,3.53,iron,.115)
        arch(x,6.08,1.68,3.34,room_window("405261",*f.pt(x,6)),.15)
        f.panel(x,8.35,3.72,.12,iron,.174)
        if m.detail:
            stones(x,8.60,2.02,.68,11)
            for a in [pi/4,pi/2,3*pi/4]:
                m.wire(f.pt(x+cos(a),8.6+sin(a),.14),
                       f.pt(x+1.9*cos(a),8.6+1.9*sin(a),.14),.057,iron)
            for k in range(-3,4):
                m.quad(f.pt(x+k*.48-.2,4.76,.07),f.pt(x+k*.48+.2,4.76,.07),
                       f.pt(x+k*.56+.25,5.71,.07),f.pt(x+k*.56-.25,5.71,.07),cream)
        for z in (4.74,10.44):
            f.box(x,z,.46,.36,.84,sand,.14)
    if m.detail:
        for x in [.29,5.04,10,14.75]:
            for i in range(16):
                f.panel(x,.61+i*.58,.54 if x in [.29,14.75] else .98,.057,"796550",.052)
    for z,h,d,col in [(5.72,.22,.36,cream),(11.19,.34,.44,cream),
                      (23.54,.16,.26,cream),(27.43,.21,.36,sand),
                      (27.64,.16,.48,cream),(39.54,.36,.63,"776448"),
                      (39.9,.16,.77,metal("615747")),(44.48,.28,.36,cream)]:
        band(z,h,d,col)
    for i in range(8):
        z=12.12+i*4.03
        for j,x in enumerate([1.47,3.44,6,7.52,9.04,11.6,13.57]):
            middle=2<=j<=4
            w=(1 if j!=3 else 1.35) if middle else 1.43
            h=2.74 if i==7 else 2.98
            pane=room_window(["53616b","465660","5f7079"][(i*5+j)%3],*f.pt(x,z))
            roundtop=i in (3,6) and (not middle or j==3)
            if i==3 and middle:
                if j==3:
                    arch(x,z,4.61,3.13,sand,.05)
                    arch(x,z+.04,4.24,2.98,iron,.09)
                    arch(x,z+.12,4,2.76,pane,.125)
                    for dx in [-.73,.73]:
                        f.panel(x+dx,z,.17,2.78,cream,.16)
                continue
            if roundtop:
                arch(x,z,w,h,iron,.065)
                arch(x,z+.1,w-.19,h-.21,pane,.102)
                if m.detail:
                    stones(x,z+h-w/2,w/2+.02,.27,7)
            else:
                f.panel(x,z,w,h,iron,.065)
                f.panel(x,z+.1,w-.19,h-.22,pane,.102)
            f.panel(x,z+1.53,w,.096,iron,.14)
            if m.detail:
                f.box(x,z-.11,w+.21,.225,.13,cream,.09)
                if not roundtop:
                    f.panel(x,z+h,w+.36,.21,sand,.072)
                    f.panel(x,z+h,.29,.35,cream,.114)
                if not middle or i in (0,4,5):
                    for sign in [-1,1]:
                        for k in range(5 if roundtop else 7):
                            f.panel(x+sign*(w/2+.13),z+k*.41,.24,.32,"e2c69e",.08)
                if (j,i) in [(2,0),(0,1),(5,2),(6,5),(3,6),(5,7)]:
                    f.box(x,z+1.66,w*.74,.54,.54,"b7b1a3",.23)
                    f.panel(x,z+1.73,w*.63,.38,iron,.52)
        if i in [1,2]:
            for x in [6,7.52,9.04]:
                f.panel(x,z+3.14,1.39,.61,sand,.056)
                f.panel(x,z+3.23,1.18,.43,cream,.092)
    if m.detail:
        for k in range(30):
            f.box(.36+.493*k,39.26,.18,.51,.32,sand,.22)


def escape(m,f):
    for i,z in enumerate([5.8]+[11.72+4.03*k for k in range(8)]):
        for x,w in [(2.49,4.26)]+([(7.52,4.63)] if i in (2,6) else []):
            f.box(x,z,w,1.19,.13,iron if x<3 else cream,.55)
            def wire(a,b,r=.033):
                m.wire(f.pt(*a),f.pt(*b),r,iron)
            a,b=x-w/2,x+w/2
            for s in (a,b):
                wire((s,z+1.13,0),(s,z+1.13,1.12))
                wire((s,z-.77,0),(s,z,1),.052)
            wire((a,z+1.13,1.12),(b,z+1.13,1.12),.05)
            n=18 if m.detail else 6
            for j in range(n+1):
                s=a+w*j/n
                wire((s,z+.1,1.12),(s,z+1.13,1.12))
            if x>3:
                for h in (.42,.75):
                    wire((a,z+h,1.12),(b,z+h,1.12))
        if i<8:
            rise=5.92 if i==0 else 4.03
            for d in (.38,1.02):
                wire((1,z+.11,d),(4,z+rise,d),.077)
            if m.detail:
                for j in range(1,14):
                    u=j/14
                    wire((1+3*u,z+.11+(rise-.11)*u,.38),
                         (1+3*u,z+.11+(rise-.11)*u,1.02),.053)


def roof(m):
    for x,y,w,d,base,h in [(4.57,-16.19,5.17,7,44.9,47.5),
                            (1.12,-2.125,12.06,4.85,44.4,47.8),
                            (5.14,12.58,4.02,5.49,44.4,48.1),
                            (5.47,24.52,3.37,9.03,44.4,48.3)]:
        m.box(x,y,base,w,d,h-base,"87766a",top="ccc7b9")
        if m.detail:
            for k in range(3):
                m.box(x,y+(k-1)*1.1,h,w*.63,.88,.09,metal("888d8a"))
    for y,z in [(-28.4,44.9),(17,44.4)]:
        for x in [-6,-4.3,-2.6,0,1.7]:
            m.box(x,y,z,1.36,1.21,.84,"888481",top="c5c3b9")
            if m.detail:
                m.column(x,y,z+.84,.44,.07,iron,10)
    # Tank on the transverse lift block.
    m.box(.3,-2,47.8,3.26,3.26,.74,iron)
    m.cap([(.3+1.98*cos(i*pi/8),-2+1.98*sin(i*pi/8)) for i in reversed(range(16))],48.54,"635142")
    m.column(.3,-2,48.54,1.98,3.42,"926c51",16)
    if m.detail:
        for z in [48.62,49.54,50.59,51.72]:
            m.column(.3,-2,z,2,.085,iron,16,cap=False)
    m.column(.3,-2,51.96,2.08,.65,metal("b3ada2"),16,upper=.09)
