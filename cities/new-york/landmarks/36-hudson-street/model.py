"""Mohawk Atelier • the joined Hudson and Duane street fronts."""
from math import cos, sin, pi, sqrt
from art import brick, metal, glass, room_window

# Corners in the pack's east/north frame. H to C is Hudson, C to E Duane.
H, C, E = (-10.63, 11.59), (-12.92, -4.65), (4.05, -14.83)
N, R, S = (9.69, 8.72), (13.52, 6.42), (12.72, 5.08)
T, U, V = (14.54, 3.99), (11.61, -.90), (12.19, -1.25)
PLACE = dict(name="Mohawk Atelier", at=[-74.00881618, 40.717009], angle=0,
             group="building", view=[-5,1,13,19.65,44,92], detail=52, frame=410,
             replace=[[0,0,3,3]],
             buildingCut=[[H,(-10.78,10.47),(9.12,7.66),N],
                          [N,(9.12,7.66),(12.92,5.44),R],
                          [E,V,(11.60,-.91),(3.46,-14.47)],
                          [U,T,S,(11.01,-.55)]])

buff = brick("d99c74")
red = brick("ae5843")
stone, edge, shadow = "aa5b43", "e1ab7e", "783d34"
iron = metal("593b35")
slate = "605b5c"
sash = "af7956"


def pane(w, x, z, b, h, color="51646a", bars=1, out=.09):
    w.panel(x,z-.08,b+.17,h+.16,shadow,out-.04)
    w.panel(x,z,b,h,room_window(color,*w.pt(x,z)),out)
    if w.model.detail:
        for j in range(bars):
            w.panel(x+b*((j+1)/(bars+1)-.5),z,.057,h,sash,out+.055)
        w.panel(x,z+h*.59,b,.075,sash,out+.08)
        w.box(x,z-.12,b+.24,.22,.11,stone,out)


def arch(w, x, z, radius, rise, count):
    # A radial sandstone archivolt around separately glazed lights.
    m = w.model
    steps = 20 if m.detail else 10
    def point(i, d, depth):
        a = pi*i/steps
        return w.pt(x+(radius+d)*cos(a), z+(rise+d)*sin(a), depth)
    bands = [(.0,.13,.21,shadow),(.13,.25,.25,edge),(.25,.47,.20,stone),
             (.47,.55,.28,edge)] if m.detail and count==3 else [(0,.18,.19,stone)]
    for i in range(steps):
        for a,b,d,t in bands:
            m.quad(point(i,a,d),point(i,b,d),point(i+1,b,d),point(i+1,a,d),t)
        m.quad(point(i,0,.02),point(i,0,.19),point(i+1,0,.19),point(i+1,0,.02),shadow)
    width = 2*radius/count
    for j in range(count):
        center = x-radius+width*(j+.5)
        paint = room_window("59717a",*w.pt(center,z))
        half = width*.43
        def top(u):
            return z+rise*sqrt(max(0,1-((u-x)/radius)**2))
        n = 6 if m.detail else 3
        for k in range(n):
            a = center+half*(2*k/n-1)
            b = a+2*half/n
            m.quad(w.pt(a,z-.44,.10),w.pt(b,z-.44,.10),
                   w.pt(b,top(b),.10),w.pt(a,top(a),.10),paint)
        if m.detail:
            w.panel(center,z-.44,.055,top(center)-z+.44,sash,.16)
            w.panel(center,z+.36,2*half,.07,sash,.18)
            w.box(center,z-.54,width,.21,.12,shadow,.13)


def front(w, duane):
    m, L = w.model, w.length
    # The narrow eastern pier pair holds twin round heads in place of a second fan.
    split = L*(.64 if duane else .5)
    bays = [(1.02,split-.85,3),(split+.85,L-.99,2 if duane else 3)]
    for a,b,n in bays:
        middle = (a+b)/2
        step = (b-a)/n
        w.box(middle,.05,b-a+.12,.16,4.21,iron,.045)
        w.box(middle,3.94,b-a+.2,.33,.51,shadow,.1)
        for i in range(n):
            x = a+step*(i+.5)
            door = (n==2 or i==1)
            w.panel(x,.24,step-.15,3.53,"bf8b68",.17)
            pane(w,x,.49 if door else .86,step-.49,2.03 if door else 1.66,
                 "384d50",1,.24)
            w.panel(x,2.86,step-.43,.78,glass("39464a"),.24)
            if m.detail:
                w.box(x,.09,step-.09,.39,.15,"948781",.18)
                w.panel(x,2.75,step-.12,.075,iron,.28)
            for row,z in enumerate((4.76,8.45,11.88,15.31)):
                pane(w,x,z,step*(.67 if not row else .76),2.41 if not row else 2.12,
                     ("526671","475761","61737a")[(i+row)%3])
        for z in (7.99,11.42,14.85,18.28):
            w.box(middle,z,b-a+.22,.28,.29,stone,.08)
            if m.detail:
                w.box(middle,z+.26,b-a+.23,.34,.095,edge,.1)
        if n==3:
            arch(w,middle,19.15,(b-a)/2,2.42,3)
        else:
            for s in (-1,1):
                arch(w,middle+s*step/2,20.60,step*.4,.94,1)
                w.panel(middle+s*step/2,18.68,step*.68,1.55,
                        room_window("59717a",*w.pt(middle+s*step/2,20.60)),.1)
        for j in range(n+1 if n==3 else 2):
            pitch=(b-a)/(4 if n==3 else 2)
            pane(w,a+(j+.5)*pitch,22.28,pitch*.71,1.61,bars=0)
        # Open parapet, with short curved heads hinted by stepped imposts.
        holes = 8 if n==3 else 3
        pitch=(b-a)/holes
        for j in range(holes+1):
            x=a+j*pitch
            w.box(x,24.92,pitch*.35,.30,1.30,buff,-.16)
            if m.detail:
                w.box(x,25.90,pitch*.60,.33,.23,stone,-.16)
        w.box(middle,26.10,b-a+.2,.37,.22,stone,-.16)
    for x,b in ((.48,.96),(split,1.65),(L-.47,.94)):
        w.box(x,0,b,.31,.68,"92847a",.08)
        w.box(x,.68,b,.24,6.81,buff,.07)
        for i in range(9):
            w.box(x,.78+i*.76,b,.37,.14,stone,.09)
        w.box(x,7.91,b,.33,10.55,buff,.065)
        for z in (8.01,18.24,21.89):
            w.box(x,z,b,.46,.32,stone,.12)
        w.box(x,24.93,b,.37,1.52,buff,-.17)
        w.box(x,26.43,b,.43,.15,stone,-.17)
    for z,h,d,t in ((7.43,.26,.46,shadow),(7.69,.28,.37,edge),
                    (21.89,.20,.28,stone),(24.04,.24,.43,shadow),
                    (24.3,.48,.52,stone),(24.78,.22,.82,shadow)):
        w.box(L/2,z,L,d,h,t,.09)
    if m.detail:
        for j in range(32):
            w.box(L*(j+.5)/32,24.27,.21,.35,.49,edge,.31)


def dwelling(w):
    m,L=w.model,w.length
    green = metal("354c41")
    for i in range(4):
        x=L*(i+.5)/4
        w.box(x,.04,L/4-.15,.18,3.48,green,.04)
        if i:
            pane(w,x,.52,1.52,2.55,"42595b",3,.18)
        for z,h in ((4.16,2.23),(7.49,2.05),(10.52,1.44)):
            pane(w,x,z,1.14,h,"495962",2)
            if m.detail:
                w.box(x,z+h,1.38,.18,.16,"895447",.065)
                w.panel(x,z+h*.29,1.14,.048,sash,.15)
    w.panel(L/2,9.76,L,.56,"483635",.08)
    w.box(L/2,12.47,L,.38,.52,iron,.13)
    w.box(L/2,12.97,L,.69,.17,"755448",.16)
    if m.detail:
        for i in range(11):
            w.box(L*(i+.5)/11,12.36,.18,.37,.44,"986853",.24)


def build(m):
    # Registered breaks from the six roof surfaces, omitting collinear points.
    J, K, P = (-2.98,-10.615), (-1.85,-8.86), (5.15,-13.05)
    B, D, F = (1.15,-3.73), (5.40,2.89), (9.78,.20)
    G, Q = (7.09,1.83), (8.09,8.95)
    main = [H,C,J,B,D,G,F,S,R,N]
    m.prism(main,0,25,buff,slate)
    m.prism([Q,G,F,S,R,N],25,25.2,buff,slate)
    m.prism([J,E,P,K],0,13.1,red,slate)
    m.prism([K,P,V,U,T,S,F,D,B],0,15.5,red,slate)
    loft = [B,(2.78,-4.73),(4.53,-1.80),(6.72,-3.17),(8.22,-2.36),F,D]
    m.prism(loft,15.5,19.3,brick("96604d"),slate)
    pent = [(-7.41,11.14),(-9.41,-2.8),(-4.60,-5.55),(-3.66,1.27),
            (-.10,.77),(-.97,-1.05),(1.65,-2.98),D,G,Q]
    m.prism(pent,25,27.7,metal("716562"),"514e51")
    front(m.wall(H,C),False)
    front(m.wall(C,J),True)
    dwelling(m.wall(J,E))
    # Round angle shaft, collar and finial.
    for z,h,r,t,col in [(8,10.3,.26,.26,stone),(18.3,.5,.38,.23,shadow),
                        (18.8,3.1,.21,.21,stone),(21.9,.44,.33,.48,shadow),
                        (22.34,2,.45,.45,buff),(24.34,.65,.44,.67,stone),
                        (24.99,1.5,.51,.51,buff),(26.49,.29,.60,.60,shadow),
                        (26.78,.65,.56,.09,metal("843e32")),(27.43,1.22,.053,.03,iron)]:
        m.column(*C,z,r,h,col,12,t)
    for a,b,n in [(J,B,3),(B,D,3),(D,G,1),(G,F,1)]:
        w=m.wall(a,b)
        for i in range(n):
            for z in (16.45,19.94,22.73):
                if a==B and z<19: continue
                pane(w,w.length*(i+.5)/n,z,1.12,1.55,bars=0)
    for a,b in zip(pent,pent[1:]):
        w=m.wall(a,b)
        n=max(1,round(w.length/1.6))
        for i in range(n):
            pane(w,w.length*(i+.5)/n,25.29,w.length/n-.28,1.94,"4d6872",0)
    # Terrace paving, paired rows of fans, glazed roof lantern and smaller vents.
    m.box(-7.98,-5.34,25.02,3.48,2.35,.07,"b2987d",-.54)
    for i in range(2):
        for j in range(4):
            x,y=-5.02+1.03*i+.74*j,-7.44-.62*i+1.23*j
            m.box(x,y,25.02,1.11,1.36,.56,metal("888988"),-.54)
            if m.detail:
                m.column(x,y,25.58,.42,.07,"363e42",8)
    m.box(.1,5.53,27.7,7.46,2.6,.36,metal("aaaa9d"),-.14)
    w=m.wall((-3.48,6.04),(3.68,5.03))
    for i in range(6):
        w.box((i+.5)*w.length/6,28.06,1.11,2.34,.31,glass("63828a"))
    for x,y in [(-5,8),(-3.2,8),(-1.4,7.75),(4.7,6.9),(5.4,3.5),
                (6.1,-.26),(7.06,-.8),(8.02,-1.34)]:
        z=19.3 if y<0 else 27.7
        m.box(x,y,z,.82,.85,.64,metal("aaa599"),-.14)
        if m.detail:
            m.column(x,y,z+.64,.28,.07,"474341",8)
