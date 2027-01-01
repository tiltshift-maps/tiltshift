"""Park elevation faces local +Y. Origin at the western end of its frontage."""
from math import sin, cos, pi
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="24 Gramercy Park South", group="building",
             at=[-73.98571264202, 40.73735507242], angle=-28.721,
             view=[7.8, -7, 23, 19.19, 63, -168],
             replace=[[7.06, -10.81, 3, 3]])

# Clockwise perimeter from the four roof polygons of tile 1_-1, building 85.
PLAN = [(0, 0), (15.608, 0), (15.576, -6.574), (15.633, -10.32),
        (12.276, -10.307), (12.267, -16.013), (12.288, -21.774),
        (12.298, -24.263), (7.878, -24.262), (7.916, -28.232),
        (2.993, -28.222), (3.014, -21.368), (3.009, -16.026),
        (2.963, -10.349), (.055, -10.375), (-.002, -6.629)]
STONE = ashlar("e0d5c3")
RED = brick("ac674d")
SIDE = brick("a77359")
IRON = metal("303536")
COPPER = metal("578578")
DECK = "555459"
C = 7.804


def balcony(m, x, z, width):
    # A bowed platform with a thin iron rim and separate upright pickets.
    n = 10 if m.detail else 5
    arc = [(x+width*(.5-i/n), .12+.63*sin(pi*i/n)) for i in range(n+1)]
    m.prism(arc+[(x-width/2, 0), (x+width/2, 0)], z-.13, z, IRON, bottom=True)
    for a,b in zip(arc, arc[1:]):
        m.quad((*a,z+.79), (*b,z+.79), (*b,z+.89), (*a,z+.89), IRON)
        if m.detail:
            m.quad((*a,z+.12), (*b,z+.12), (*b,z+.17), (*a,z+.17), IRON)
    for i,(u,v) in enumerate(arc):
        if m.detail or i in (0, 2, n):
            m.box(u,v,z,.05,.05,.89,IRON,top=False,bottom=False)


def portico(m, wall):
    m.box(C,1,.02,5.6,2,.36,"937665")
    m.box(C,2.16,0,3.1,.32,.19,STONE)
    wall.panel(C,.38,3.36,2.88,"f3e6ce",.05)
    for dx in (-1.18,0,1.18):
        wall.panel(C+dx,1.14,.46 if dx else 1.13,1.82,glass("513a30"),.1)
    for i in range(12):
        def point(j):
            return (C+1.65*cos(j*pi/12), .09, 3.26+.62*sin(j*pi/12))
        m.tri((C,.09,3.26),point(i+1),point(i),glass("774928"))
    for dx in (-2.43,-1.8,1.8,2.43):
        x=C+dx
        m.column(x,1.68,.38,.245,3.58,STONE,10,upper=.192)
        for h in (.38,3.82):
            m.box(x,1.68,h,.59,.59,.19,STONE)
            if m.detail:
                m.column(x,1.68,h+.18 if h<1 else h-.12,.278,.13,STONE,10)
    m.box(C,1,4,5.62,2,.64,STONE)
    m.box(C,1.07,4.64,5.94,2.14,.16,"f3e8d2")
    m.box(C,1.92,5.64,5.34,.09,.09,IRON)
    for s in (-1,1):
        m.box(C+s*2.62,.96,5.64,.09,1.92,.09,IRON)
        m.box(C+s*5.27,1.94,1.02,4.89,.08,.08,IRON)
    if m.detail:
        for i in range(25):
            for x,z,h in [(C-2.62+i*.218,4.8,.87),(C-7.7+i*.2,0,1.06),(C+2.9+i*.2,0,1.06)]:
                m.box(x,1.93,z,.048,.048,h,IRON)
        m.column(C,1,3.45,.15,.36,metal("caa16b"),6)
        m.column(C,1,3.81,.035,.19,IRON,6)


def front(m):
    w=m.wall(PLAN[1],PLAN[0])
    w.panel(C,0,15.6,8.55,STONE,.028)
    for z in (8.51,40.75):
        m.box(C,.093,z,15.61,.24,.15,"ceb496")
    for x in (1.32,3.43,12.18,14.29):
        w.panel(x,.13,1.22,1.38,glass("343439"),.07)
    portico(m,w)
    for f in range(1,13):
        for dx in (-4.27,0,4.27):
            if not dx and f==1:
                continue
            x=C+dx
            rail = f in (7,8,12) or (dx and f in (3,5,10))
            width = 3.57 if dx else 1.68
            z = (2.05 if f==1 else 5.95) if f<3 else 8.82+(f-3)*3.56
            h=2.62 if rail else 2.08
            if not rail and f>2:
                z+=.36
            if not dx and f in (6,9,10):
                h=1.52
                z+=.55
            paint=room_window("526975",x,0,z)
            if f==6 and not dx:
                w.panel(x,z,width,h,brick("975a43"),.06)
            else:
                w.panel(x,z-.06,width+.14,h+.12,IRON,.064)
                w.panel(x,z,width,h,paint,.098)
                if m.detail:
                    bars=6 if dx else 4
                    for j in range(1,bars):
                        w.panel(x+width*(j/bars-.5),z,.085 if j%2==0 else .037,h,IRON,.133)
                    for part in (.33,.69,.85):
                        w.panel(x,z+h*part,width,.067 if part==.69 else .038,IRON,.134)
            if rail:
                balcony(m,x,z,width+.44)
            elif m.detail:
                w.box(x,z-.14,width+.24,.21,.12,"cfb596",.09)
            if f>=3 and (not dx or rail or f==11):
                y=z+h+.07
                for j in range(5 if m.detail else 1):
                    k=5 if m.detail else 1
                    a,b=j/k-.5,(j+1)/k-.5
                    m.quad((x+a*width,.08,y),(x+a*(width+.46),.08,y+.37),
                           (x+b*(width+.46),.08,y+.37),(x+b*width,.08,y),
                           "d6b591" if j%2==0 else "c29e79")
    for z,d,h in [(44.08,.24,.15),(44.31,.46,.21),(44.94,.88,.28),(45.24,1.04,.12)]:
        m.box(C,d/2,z,15.6,d,h,COPPER)
    if m.detail:
        for j in range(19):
            m.box(.43+.82*j,.35,44.5,.26,.73,.46,metal("446d62"))


def roof(m):
    # Changes of height share the same cut edges as the tile.
    p=PLAN
    a,b=(9.14,-21.361),(9.155,-21.78)
    m.prism([p[0],p[15],p[2],p[1]],44.2,45.8,SIDE,cap=DECK)
    m.prism([p[12],p[11],a,b,p[6],p[5]],44.2,47.7,SIDE,cap=DECK)
    m.prism([p[11],p[10],p[9],p[8],p[7],p[6],b,a],44.2,44.6,SIDE,cap=DECK)
    for x,y,w,d,z in [(3.49,-2.21,5.3,2.7,45.8),(11.6,-2.32,3.14,2.56,45.8),
                      (2.67,-8.51,2.76,1.45,44.2),(7.82,-18.62,1.79,4.09,47.7)]:
        m.box(x,y,z,w,d,.23,metal("a6a49c"))
        if m.detail:
            for i in range(4):
                m.box(x,y+d*(i-1.5)/4,z+.23,w-.2,.067,.07,"e0dacb")
    for i in range(len(p)):
        z=45.8 if i in (0,1,15) else 47.7 if i in (5,11) else 44.6 if 6<=i<=10 else 44.2
        w=m.wall(p[(i+1)%len(p)],p[i])
        w.box(w.length/2,z,w.length,.19,.32,"c0ae99",-.09)
    x,y=5.36,-24.24
    m.box(x,y,44.6,2.52,2.52,1.95,IRON)
    m.column(x,y,46.55,1.59,3.55,"946950",16)
    m.column(x,y,50.1,1.69,.78,metal("ab9273"),16,upper=.06)
    if m.detail:
        for i in range(5):
            m.column(x,y,46.7+i*.79,1.63,.075,IRON,16)


def build(m):
    m.prism(PLAN[::-1],0,44.2,SIDE,cap=False)
    m.cap([PLAN[i] for i in (15,14,13,12,5,4,3,2)],44.2,DECK)
    m.wall(PLAN[1],PLAN[0]).panel(C,8.54,15.6,35.65,RED,.026)
    front(m)
    roof(m)
    # First exposed storey varies at the party walls. The light courts run
    # down alongside the narrow rear stem.
    for i,first,count in [(1,11,1),(3,4,1),(4,2,2),(5,2,2),(6,2,1),
                          (7,1,2),(9,1,2),(10,2,3),(11,2,2),(12,2,2),
                          (13,3,1),(14,7,2),(15,7,3)]:
        w=m.wall(PLAN[(i+1)%len(PLAN)],PLAN[i])
        for f in range(first,13):
            for j in range(count):
                s=w.length*(j+.5)/count
                z=2.04+(f-1)*3.56
                width=1.06 if i not in (7,9) else 1.38
                w.panel(s,z,width,1.93,room_window("4a6069",*w.pt(s,z)),.055)
                if m.detail:
                    w.panel(s,z+.98,width,.085,IRON,.096)
                    w.panel(s,z-.12,width+.22,.13,"d3bda5",.09)
