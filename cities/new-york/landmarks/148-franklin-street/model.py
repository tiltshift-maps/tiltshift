"""Western member of the Slade warehouse pair, facing Franklin Street."""
from art import brick, metal, glass, room_window
from math import pi, sin, cos

S = -12.4257
N = 12.4265
ring = [(-6.175,S),(6.1772,S),(6.1753,N),(-6.177,N)]
PLACE = dict(name="148–150 Franklin Street", group="building",
             at=[-74.00771543,40.71941431], angle=-7.351034,
             replace=[[0,0,2,2]],
             buildingCut=[[ring[0],(-5.86,S),(-5.86,N),ring[-1]]],
             view=[0,-8,15.9,20.27,52,-4], frame=365, detail=52)

red = brick("a15142")
rust = brick("914438")
sand = "d6b79b"
iron = metal("302f31")
slate = metal("514c48")
trim = "67352f"


def build(m):
    b = m.box
    m.prism(ring,0,25.76,red,cap="d4d0bf")
    f = m.wall((-6.175,S),(6.1772,S))
    rear = m.wall((6.1753,N),(-6.177,N))

    def strip(x,z,w,h,depth,color):
        b(x,S-depth/2+.01,z,w,depth+.02,h,color)

    # The projecting stair pier has small, deep-set openings and a round portal.
    strip(-4.89,0,2.55,26.46,.21,rust)
    f.arch(1.285,.12,1.68,3.88,iron,.25)
    for j in range(13):
        def point(k,r):
            return (-4.89+r*cos(k*pi/13),S-.31,3.16+r*sin(k*pi/13))
        m.quad(point(j,.84),point(j,1.1),point(j+1,1.1),point(j+1,.84),
               "b0614b" if j%2 else "a95742")
    for x in (-5.96,-3.82):
        strip(x,.05,.38,3.07,.34,slate)
        strip(x,3.12,.44,.15,.39,iron)
        if m.detail:
            for i in range(7):
                strip(x,.34+i*.38,.4,.045,.365,iron)
    strip(-4.89,.13,1.29,2.76,.28,"48342b")
    strip(-4.89,2.88,1.73,.12,.36,slate)
    for x in (-5.2,-4.58):
        strip(x,1.08,.49,1.5,.32,glass("425359"))

    # Iron storefront, double doors, raised loading edge and stayed metal hood.
    strip(1.28,.04,9.72,.49,.85,"81766c")
    strip(1.28,.53,9.72,3.71,.09,iron)
    for i,x in enumerate((-2.26,.08,2.42,4.76)):
        for dx in (-.51,.51):
            strip(x+dx,1.02 if i<3 else 1.46,.95,2.12 if i<3 else 1.68,
                  .14,glass("52646a" if i<3 else "36474c"))
            strip(x+dx,3.29,.95,.68,.14,glass("38434a"))
            if m.detail:
                strip(x+dx,2.23,.95,.055,.17,iron)
                strip(x+dx,.61,.89,.31,.16,slate)
    for i in range(5):
        x=-3.43+2.34*i
        strip(x,.54,.28,3.6,.31,slate)
        for z in (.56,3.83):
            strip(x,z,.42,.24,.36,iron)
    strip(1.28,4.14,9.73,.24,.39,slate)
    strip(0,4.39,12.32,.14,1.42,metal("766d60"))
    for x in (-5.43,-3.27,-.95,1.35,3.74,5.91):
        m.wire((x,S,5.43),(x,S-1.36,4.52),.032,iron)
    if m.detail:
        for j in range(26):
            b(-6+j*.48,S-.71,4.53,.043,1.39,.035,slate)

    bays = [(-4.89,.65),(-2.1,1.46),(.98,3.1),(4.34,1.46)]
    for i,z in enumerate((5.05,8.8,12.39,15.81,19.14,22.37)):
        h=(2.85,2.56,2.45,2.36,2.26,2.16)[i]
        if i in (2,4):
            strip(1.28,z-.1,9.75,.14,.06,"bc896c")
        for j,(x,w) in enumerate(bays):
            d=.25 if j==0 else .09
            s=x+6.175
            f.panel(s,z,w,h,iron,d)
            pane=room_window(("506271","657983","455767")[(j+i)%3],x,S,z)
            count=2 if j==2 else 1
            for k in range(count):
                u=s+(k-.5*(count-1))*w/count
                width=w/count-.16
                f.panel(u,z+.1,width,h-.2,pane,d+.03)
                f.panel(u,z+h*.48,width,.083,iron,d+.06)
                if m.detail and (i<2 or j==3) and j:
                    for dx in (-width/6,width/6):
                        f.panel(u+dx,z+.1,.042,h-.2,iron,d+.08)
                    for a in (.28,.72):
                        f.panel(u,z+h*a,width,.043,iron,d+.07)
            strip(x,z+h,w+.24,.22,d+.045,sand if j or i==5 else "895d4d")
            strip(x,z-.12,w+.15,.12,d+.11,trim)
            if m.detail and i in (0,1,4) and j in (1,2):
                strip(x,z+h+.27,w,.31,.042,trim)
                for t in range(count*3):
                    strip(x-w/2+(t+.5)*w/(count*3),z+h+.32,.4,.21,.067,"c27a5b")
        # Unseen north elevation, simple loft sash.
        for j in range(5):
            u=1.55+j*2.31
            rear.panel(u,z,1.54,h-.24,trim)
            rear.panel(u,z+.1,1.32,h-.44,room_window("556470",6.175-u,N,z),.07)
            if m.detail:
                rear.panel(u,z+h*.45,1.32,.09,iron,.1)
                rear.box(u,z-.11,1.72,.23,.11,"bb9076")
        escape(m,z-.25,i)
    if m.detail:
        for z in (5.08,15.84,19.17):
            strip(-2.1,z,1.02,.54,.46,"999089")
            strip(-2.1,z+.06,.88,.41,.5,iron)
        for x in (-.66,2.94):
            for z in (11.96,18.76):
                m.beam((x,S,z),(x,S-.15,z),.14,slate,8)
    roof(m)


def escape(m,z,i):
    # Stop at the vertical seam between the mirrored stair flights.
    y=S-1.12
    m.box(4.54,S-.56,z,3.24,1.16,.105,iron)
    for a,c in (((2.95,y),(6.16,y)),((2.95,S),(2.95,y))):
        for h in (.94,1.08):
            m.wire((*a,z+h),(*c,z+h),.033,iron)
        n=(19 if m.detail else 6) if a[1]==y else (7 if m.detail else 2)
        for k in range(n+1):
            x=a[0]+(c[0]-a[0])*k/n
            v=a[1]+(c[1]-a[1])*k/n
            m.wire((x,v,z+.05),(x,v,z+1.08),.022,iron)
    for x in (3.22,5.74):
        m.beam((x,S,z-.63),(x,y,z+.04),.046,iron,4)
    if i<5:
        for v in (S-.26,S-.94):
            m.beam((5.04,v,z+.06),(6.16,v,z+1.72),.069,slate,4)
        if not m.detail:
            m.quad((5.04,S-.95,z+.06),(6.16,S-.95,z+1.72),
                   (6.16,S-.25,z+1.72),(5.04,S-.25,z+.06),slate)
            return
        for k in range(1,8):
            m.box(5.04+.14*k,S-.6,z+.21*k,.18,.73,.05,iron)


def roof(m):
    b=m.box
    b(0,S+.12,25.76,12.35,.24,.49,rust)
    b(0,S+.12,26.25,12.35,.33,.11,slate)
    for x in (-6.06,6.06):
        b(x,0,25.76,.2,24.35,.45,"af998a")
    b(0,N-.12,25.76,12.34,.24,.45,"af998a")
    if m.detail:
        for j in range(21):
            b(-3.32+j*.46,S-.03,25.89,.28,.09,.19,"bc7964")
    for x,y,w,d,h in ((-4.49,-10.58,2.87,3,27.8),(4.56,1.84,2.76,3.36,28.7)):
        b(x,y,25.76,w,d,h-25.91,"9c897c")
        b(x,y,h-.15,w+.15,d+.15,.15,metal("83827b"))
        if m.detail:
            b(x,y-d/2,h-2,.94,.08,1.79,slate)
    for y in (-4.05,7.14):
        b(1.85,y,25.76,2.28,1.92,.26,slate)
        m.prism([(.78,y-.9),(2.92,y-.9),(2.92,y+.9),(.78,y+.9)],26.02,26.49,
                glass("71868a"),roof=[(1.1,y-.42),(2.6,y-.42),(2.6,y+.42),(1.1,y+.42)])
    for x,y in ((-4.35,-1.4),(2.38,2.4),(5,6.47)):
        b(x,y,25.76,1.42,1.93,.63,"aaa697")
        m.column(x,y,26.39,.53,.11,iron,10)
        if m.detail:
            m.column(x,y,26.5,.39,.06,slate,10)
