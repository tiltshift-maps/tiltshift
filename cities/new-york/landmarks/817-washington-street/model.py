from art import brick, metal, glass, room_window

SW, SE, NE, NW = (-13.27,-11.87), (12.58,-11.70), (12.43,12.13), (-11.73,11.97)
PLACE = dict(name="817–821 Washington Street", at=[-74.00775555,40.73960304],
             group="building", angle=0, frame=385, view=[-2,-1,5.7,20.05,52,76],
             replace=[[0,0,3,3]],
             buildingCut=[[(-11.79,11.0),(12.435,11.16),NE,NW]])

iron = metal("333438")
bronze = metal("584438")
red = brick("ac5842")
stone = "946452"


def build(m):
    # Lower service roof wraps the east edge of the main block.
    foot = [SW, SE, NE, NW]
    main = [SW,(11.32,-11.708),(11.25,-1.91),(7.25,-1.97),(7.19,12.095),NW]
    m.prism(foot,0,7.5,red,cap="827976")
    m.prism(main,7.5,11.2,red,cap="c3bbb0")
    for w in m.walls(main):
        w.box(w.length/2,11.2,w.length,.22,.84,brick("894738"),-.11)
        w.box(w.length/2,12.04,w.length,.25,.12,iron,-.11)
    for w in (m.wall(NW,SW),m.wall(SW,main[1])):
        facade(m,w,w.a==NW)
    # Return at the low end of Gansevoort.
    tail = m.wall(main[1],SE)
    tail.panel(.61,.08,1.08,2.6,iron)
    tail.box(.62,7.5,1.23,.25,.15,stone)
    plant(m)


def facade(m,w,west):
    L = w.length
    for z,d,h,c in [(4.02,.27,.21,bronze),(4.24,.34,.1,stone),
                    (7.64,.16,.12,stone),(11.34,.23,.18,iron),
                    (11.52,.29,.5,metal("404043")),(12.02,.49,.14,iron)]:
        w.box(L/2,z,L+.12,d,h,c,d/2)
    # Three former flats, paired outer lights and broad central lintels.
    for i in range(3):
        a,b = L*i/3,L*(i+1)/3
        span = b-a
        for s in [a+.18,b-.18]:
            w.box(s,4.35,.29,.12,6.98,red,.05)
        for k,f in enumerate((.134,.35,.65,.866)):
            s=a+span*f
            if not west and i==2 and k==3:
                continue
            for j,z in enumerate((4.56,7.88)):
                wide = west and j and i==1 and k in (1,2)
                width = 1.32 if wide else 1.06
                tint = room_window(("354854","455761","34434c")[(i+j+k)%3],*w.pt(s,z))
                w.panel(s,z,width+.17,2.35,"432e2a",.045)
                w.panel(s,z+.09,width,2.16,tint,.082)
                w.box(s,z-.04,width+.28,.24,.12,stone,.1)
                w.box(s,z+2.35,width+.2,.15,.23,"a78673" if wide else stone,.07)
                if m.detail:
                    w.panel(s,z+1.15,width,.084,iron,.12)
                    for side in (-1,1):
                        w.panel(s+side*(width/2-.025),z+.08,.055,2.18,iron,.115)
                    if j and not wide:
                        for h in (10.56,10.81,11.06):
                            w.box(s,h,1.23,.115,.09,"c07154",.085)
        if m.detail:
            for h in (5.25,6.94,8.58,10.48):
                w.panel(a+.18,h,.34,.13,"c59778",.135)
    # Cast iron shops and the more solid service end.
    bays = 9 if west else 3
    step = L/9
    for i in range(bays):
        shop(m,w,(i+.5)*step,step,i in (1,4,7))
    for i in range(bays+1):
        s = .13+(step*bays-.26)*i/bays
        w.box(s,0,.23,.27,4,bronze,.145)
        if m.detail:
            for z,h in ((0,.77),(.78,.16),(3.61,.17),(3.8,.2)):
                w.box(s,z,.32,.36,h,bronze,.17)
            for u in (-.062,.062):
                w.panel(s+u,.97,.026,2.6,"a58a67",.3)
    if west:
        w.box(L/2,3.96,L,3.12,.15,metal("637073"),1.56)
        w.box(L/2,3.8,L,.14,.36,iron,3.08)
        for i in range(10):
            s=.19+(L-.38)*i/9
            m.beam(w.pt(s,7.33,.1),w.pt(s,4.1,3.03),.045,iron)
            if m.detail:
                w.box(s,3.76,.11,3,.2,iron,1.5)
                w.box(s,7.14,.22,.24,.35,iron,.13)
    else:
        for i in range(3,9):
            s=(i+.5)*step
            if i in (5,8):
                shop(m,w,s,2.15,True)
            else:
                w.panel(s,1.32,1.58,1.95,iron)
                w.panel(s,1.45,1.32,1.68,glass("455763"),.08)
                w.box(s,1.22,1.79,.23,.13,stone,.1)
                if m.detail:
                    w.panel(s,1.45,.07,1.68,iron,.12)
        for i in range(3):
            a=i*step*3+.1
            b=a+step*3-.2
            m.quad(w.pt(a,3.12,1.62),w.pt(b,3.12,1.62),
                   w.pt(b,4,.14),w.pt(a,4,.14),"92b99c")
            w.box((a+b)/2,2.94,b-a,.08,.2,"769a81",1.62)
            if m.detail:
                for s in (a,b):
                    m.beam(w.pt(s,2.86,.1),w.pt(s,3.1,1.6),.037,iron)


def shop(m,w,s,span,door):
    w.panel(s,0,span-.08,4,iron)
    sill=.11 if door else .34
    for i in (-1,1):
        c=s+i*span*.22
        w.panel(c,sill,span*.41,2.92-sill,room_window("486069",*w.pt(c,sill)),.085)
        w.panel(c,3.04,span*.41,.75,glass("64786f"),.085)
        if door and m.detail:
            w.box(s+i*.14,1,.045,.1,.52,"c4a373",.15)
    if m.detail:
        w.box(s,2.92,span-.18,.14,.1,bronze,.11)


def plant(m):
    # Weathered roofing north of the headhouse.
    m.box(-2.65,6.5,11.21,17.4,10,.035,"a5a099",bottom=False)
    if m.detail:
        for i in range(16):
            m.box(-10.85+i*1.08,6.5,11.245,.07,10,.04,"908c87",bottom=False)
        m.box(1.04,-4,14.4,4.6,4.9,.04,"908880")
        for x in (-.85,1.04,2.93):
            m.box(x,-4,14.44,.08,4.8,.06,iron)
        m.box(-1.36,-4.8,11.2,.1,1.1,2.25,iron)
        for i in range(6):
            m.box(1,-6.62,12.5+i*.14,1.4,.1,.08,iron)
    m.box(1.04,-4,11.2,4.76,5.16,3.1,brick("786560"),top="9a9993")
    m.box(1.04,-4,14.30,4.96,5.35,.10,metal("726e69"))
    if not m.detail:
        m.box(1.04,-4,14.4,4.6,4.9,.1,"908880")
    m.box(-8.4,-2.2,11.2,2.8,1.55,.46,iron)
    m.box(-8.4,-2.2,11.66,2.53,1.34,.08,glass("687984"))
    for x,y,z,n in [(5.45,10,11.2,6),(4.9,-8.45,11.2,2),(10.5,10,7.5,6)]:
        for i in range(n):
            v=y-i*1.88
            m.box(x,v,z,1.34,1.55,.88,metal("b6b4a6"))
            m.column(x,v,z+.88,.46,.1,iron,8)
            if m.detail:
                m.column(x,v,z+.98,.16,.05,metal("89877c"),8)
                for h in (.23,.42,.61):
                    m.box(x,v-.78,z+h,1.08,.05,.08,iron)
    m.box(8.64,-7.75,11.2,3,3.6,1.52,metal("807e78"))
    for a,b in [((9,-9.5,12),(9,-10.3,12)),((9,-10.3,12),(6,-10.3,12)),
                ((6,-10.3,12),(6,-8,12))]:
        m.beam(a,b,.39,"90584a",8)
    if m.detail:
        for i in range(4):
            m.box(-9.36+.64*i,-2.2,11.74,.06,1.36,.06,iron)
