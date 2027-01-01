"""Christopher Street co-op. Local metres east and north, front runs east to west."""
from art import brick, metal, glass, room_window, along

# Corner behind the east shops drops two storeys at the first light court.
p = [(6.79,3.85),(2.53,13.51),(-13.13,10.34),(-9.36,1.79),
     (-6.78,2.93),(-5.70,2.94),(-2.08,-5.27),(-5.57,-6.81),
     (-2.74,-13.23),(1.77,-11.24),(3.32,-14.77),(12.55,-10.70),
     (9.43,-3.62),(7.80,-4.34),(7.17,-5.07),(6.21,-5.50),(2.86,2.11)]
a = along(p[0],p[1],.268)
b = along(p[15],p[16],1.34)
high = [a]+p[1:16]+[b]
low = [p[0],a,b,p[16]]
PLACE = dict(name="114–116 Christopher Street", at=[-74.00530913,40.73305811],
             group="building", angle=0, view=[-5.3,12,12,20.52,46,-162], frame=420, detail=52,
             replace=[[0,0,2,2]],
             buildingCut=[[(6.79,3.85),(2.9065,12.6562),(2.681,12.61),(6.5676,3.7515)]])

stone = "eddbbb"
trim = "995746"
iron = metal("ddcfaf")
sash = "493b34"


def build(m):
    # Continuous lower shell, then the narrower upper plan.
    side = brick("ab7359")
    m.prism(p,0,15.3,side,cap=False)
    m.prism(high,15.3,21.55,side,cap="884345")
    m.cap(low,15.3,"79585a")
    for ring,z,h in [(high,21.55,.85),(low,15.3,.32)]:
        for i,w in enumerate(m.walls(ring)):
            if ring is low and i==1:
                continue
            w.box(w.length/2,z,w.length,.16,h,"e6daca",-.08)
    # Corrected CityGML stair head and ridge lantern.
    head = [(-1.01,-.60),(.30,-3.54),(4.49,-1.66),(3.24,1.28)]
    m.prism(head,21.55,23.72,"bca894",cap="897870")
    m.box(1.73,-1.06,23.72,3.7,1.77,.24,"514c4b",.416)
    m.box(1.73,-1.06,23.96,3.35,1.45,.44,glass("819297"),.416)
    if m.detail:
        for t in (-1.3,-.65,0,.65,1.3):
            m.box(1.73+.915*t,-1.06+.404*t,24.33,.06,1.52,.07,iron,.416)
        for x,y in [(-7,8),(5,-9),(-1,10),(-.4,9.7)]:
            m.column(x,y,21.55,.17,.48,"594740",8)
            m.column(x,y,22.03,.23,.09,iron,8)
        for x,y in [(-8,6.9),(6,-11)]:
            m.box(x,y,21.55,.94,.75,.56,"a39787",.416)
            m.column(x,y,22.11,.27,.05,"514c4b",8)

    for i,n in [(3,1),(5,5),(6,2),(7,2),(8,3),(9,2),(10,6),(11,4),(15,5),(16,2)]:
        w = m.wall(p[i],p[(i+1)%len(p)])
        for j in range(n):
            # Blank party wall up to the shoulder of the western neighbour.
            if i==7 and j==0:
                continue
            for f in range(4 if i==16 else 6):
                s = w.length*(j+.5)/n
                z = 1.1 if not f else 5.05+(f-1)*3.35
                w.panel(s,z,.91,1.8,room_window("425561",*w.pt(s,z)),.05)
                if m.detail:
                    w.panel(s,z-.08,1.07,1.96,sash,.018)
                    w.panel(s,z+.83,.94,.075,sash,.075)
                    w.box(s,z-.12,1.12,.16,.11,"c79978",.04)

    w = m.wall(p[1],p[2])
    mid = w.length/2
    w.panel(mid,4.05,w.length,17.53,brick("dfb57e"),.023)
    shops(m,w,mid)
    for f in range(5):
        floor = 4.18+3.35*f
        for j in range(10):
            s = mid+(j-4.5)*1.57
            tall = f==0 and j in (1,3,6,8)
            z = floor+(.18 if tall else .87)
            h = floor+2.81-z
            w.panel(s,z-.07,1.04,h+.14,sash,.052)
            pane = room_window(("4a6170","394d5a","536370")[j%3],*w.pt(s,z+1))
            w.panel(s,z,.87,h,pane,.083)
            w.box(s,z-.14,1.14,.21,.12,"b6805b",.085)
            lintel = floor+2.88
            w.panel(s,lintel,1.13,.22,stone,.072)
            if m.detail:
                w.panel(s,z+h*.48,.95,.076,sash,.115)
                for sign in (-1,1):
                    t = s+sign*.46
                    w.box(t,z,.05,.09,h,sash,.093)
                    w.panel(s+sign*.36,lintel+.04,.25,.05,"b28565",.09)
                m.quad(w.pt(s-.11,lintel,.13),w.pt(s+.11,lintel,.13),
                       w.pt(s+.21,lintel+.35,.13),w.pt(s-.21,lintel+.35,.13),"f5e3c7")
                w.box(s,lintel+.10,.12,.11,.14,"b28565",.132)
                if (f,j) in [(0,9),(1,2),(2,5),(3,0),(3,7)]:
                    w.box(s,z,.76,.42,.35,"cabba4",.27)
                    for k in range(3):
                        w.panel(s,z+.07+k*.08,.56,.035,sash,.50)
        for center in (mid-3.925,mid+3.925):
            escape(m,w,center,floor,f)
    for z,d,h,c in [(20.85,.26,.13,trim),(20.98,.36,.18,"c68160"),
                    (21.16,.24,.81,trim),(21.97,.69,.16,"b56e50"),
                    (22.13,.80,.14,trim),(22.27,.87,.13,"d08c67")]:
        w.box(mid,z,w.length,d,h,c,d*.48)
    if m.detail:
        for j in range(23):
            s = .28+j*(w.length-.56)/22
            w.box(s,21.29,.21,.42,.68,"b77455",.32)
            w.box(s,21.69,.26,.51,.28,"d59872",.40)
            w.box(s,21.83,.30,.58,.11,trim,.41)
        for j in range(58):
            w.box(.16+.274*j,21.12,.14,.13,.15,"e1a27b",.33)


def escape(m,w,s,z,f):
    width = 4.3 if f==0 else 3.55
    w.box(s,z,width,.94,.11,iron,.49)
    w.box(s,z+.99,width,.07,.065,iron,.92)
    for sign in (-1,1):
        t = s+sign*(width/2-.035)
        w.box(t,z+.11,.065,.065,.88,iron,.92)
        w.box(t,z+.99,.06,.88,.065,iron,.48)
    if f<4:
        for out in (.32,.79):
            m.beam(w.pt(s-.94,z+.1,out),w.pt(s+.94,z+3.35,out),.066,iron,4)
        if m.detail:
            for j in range(1,14):
                w.box(s-.94+1.88*j/14,z+.04+3.25*j/14,.17,.51,.052,iron,.55)
    if m.detail:
        for j in range(1,20):
            w.panel(s+width*(j/20-.5),z+.1,.037,.9,iron,.925)
        for j in range(1,6):
            for sign in (-1,1):
                w.box(s+sign*(width/2-.035),z+.11,.032,.032,.88,iron,.16*j)
        if f==0:
            for x in (-.26,.26):
                w.box(s+x,3.32,.056,.06,1.87,iron,1)
            for j in range(6):
                w.box(s,3.42+j*.3,.51,.052,.045,iron,1)


def shops(m,w,c):
    wood = "44332c"
    w.panel(c,0,w.length,4.1,wood,.034)
    for z,d,h,color in [(3.43,.32,.53,wood),(3.96,.45,.13,"825442"),(4.09,.55,.09,sash)]:
        w.box(c,z,w.length,d,h,color,d/2)
    # Narrow apartment entry next to the wider centre shop.
    for i,(left,right,door) in enumerate([(.12,4.24,3.51),(4.28,6.04,5.16),
                                          (6.08,11.82,11.06),(11.86,15.86,12.57)]):
        s = (left+right)/2
        width = right-left
        color = ("53433a","302825","403934","724630")[i]
        w.panel(s,.1,width,3.3,color,.065)
        w.panel(door,.28,1.09,2.94,"241e1d",.11)
        w.panel(door,.63,.85,1.78,glass("38474b"),.145)
        w.panel(door,2.62,.89,.46,glass("685949"),.145)
        if i!=1:
            x = (left+door-.68)/2 if door>s else (right+door+.68)/2
            span = width-1.58
            w.panel(x,.69,span,2.45,glass("49606a"),.127)
            w.box(x,.55,span+.14,.24,.14,color,.18)
            w.panel(x,2.61,span,.11,color,.17)
            for k in range(1,3 if i==2 else 2):
                w.box(x+span*(k/(3 if i==2 else 2)-.5),.68,.085,.13,2.46,color,.18)
        w.box(left,.08,.16,.27,3.35,color,.15)
        w.box(s,3.28,width,.47,.16,color,.27)
        if m.detail:
            w.box(door-.34,1.12,.05,.082,.38,metal("d5a865"),.2)
            w.box(left,3.04,.29,.35,.17,"88604b",.17)
            w.box(left,.05,.24,.32,.45,"64514a",.18)
            for t in (-.31,.31):
                w.box(s+t*width,3.76,.11,.53,.075,"292825",.48)
                w.box(s+t*width,3.61,.25,.25,.16,metal("463832"),.69)
    for j in range(3):
        w.box(5.16,j*.091,1.52,1.01-.28*j,.091,"998274",.54-.14*j)
