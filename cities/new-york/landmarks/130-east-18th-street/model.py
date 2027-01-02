"""Gramercy Plaza. Street grid axes, increasing x toward Third Avenue."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window, leaf

PLACE = dict(name="Gramercy Plaza", group="building", at=[-73.98667876, 40.73611615],
             angle=-29.106, replace=[[0, 0, 2, 2]], view=[-3, 4, 22, 18.95, 53, -178])

ivory = brick("efeae1")
rim = "d5d2cb"
iron = "38404a"
slate = "595962"


def build(m):
    # Survey plan split at the terrace and the three-storey rise. The southwest
    # corner contains open balconies inside the envelope of the lower wing.
    high = [(-26.23,-14.61),(-10.5,-14.61),(-10.5,-8.27),(1.49,-8.28),
            (1.49,11.44),(-15.54,11.43),(-15.55,13.08),(-26.97,13.08),
            (-26.96,-1.38),(-26.23,-1.37)]
    low = [(1.49,-8.28),(-2.69,-8.28),(-2.69,-12.09),(11.54,-12.09),
           (11.54,-8.68),(26.72,-8.69),(26.72,-4.48),(30.73,-4.48),
           (30.72,1.74),(31.4,1.74),(31.39,13.63),(13.61,13.62),
           (13.62,11.44),(1.49,11.44)]
    tail = [(-24.53,-18.22),(-10.5,-18.22),(-10.5,-14.61),(-24.53,-14.61)]
    # Build only exposed walls, omitting internal interfaces.
    def tier(ring, z, color, starts):
        m.cap(ring,z,color)
        for i,a in enumerate(ring):
            b = ring[(i+1)%len(ring)]
            base = starts.get(i,0)
            if base < z:
                m.quad((*a,base),(*b,base),(*b,z),(*a,z),ivory)
            w = m.wall(a,b)
            if w.length > 1 and i not in starts:
                w.box(w.length/2,z-.09,w.length-.02,.26,.22,rim,-.09)
                if m.detail:
                    m.wire(w.pt(.1,z+.43,-.14),w.pt(w.length-.1,z+.43,-.14),.036,iron)
                    n = int(w.length/1.7)+1
                    for j in range(n+1):
                        s = .1+(w.length-.2)*j/n
                        m.wire(w.pt(s,z+.11,-.14),w.pt(s,z+.43,-.14),.025,iron)

    tier(high,45.1,slate,{0:37.2,3:37.4})
    tier(low,37.4,"a29e9a",{0:37.4,13:37.4})
    tier(tail,37.2,"baafa1",{2:37.2})
    # Short returns and interfaces below the two step lines.
    m.wall((-26.23,-14.61),(-24.53,-14.61)).panel(.85,0,1.7,37.2,ivory,0)
    # Widths are grouped by apartment type. Wide lights have fixed centers
    # and operable outer sashes. Narrow ones have a single meeting rail.
    def elevation(a,b,widths,floors,first=0,street=False,skip=()):
        w = m.wall(a,b)
        gap = (w.length-sum(widths))/len(widths)
        assert gap > .25 and min(widths) > .4
        pos = 0
        for k,d in enumerate(widths):
            s = pos + (d+gap)/2
            pos += d+gap
            for f in range(first,floors):
                if not f and k in skip:
                    continue
                z = .74+2.8*f
                h = 1.76 if f else 1.94
                c = ("536571","647887","495b69","73838b")[(f*7+k*3+f*k)%4]
                paint = room_window(c,*w.pt(s,z))
                if m.detail:
                    w.panel(s,z,d,h,iron,.04)
                    w.panel(s,z+.09,d-.18,h-.18,paint,.085)
                    if street:
                        if d>2.45:
                            for sign in (-1,1):
                                w.panel(s+sign*d*.215,z+.07,.084,h-.14,iron,.13)
                                w.panel(s+sign*d*.357,z+.86,d*.26,.07,iron,.14)
                        elif d>1.7:
                            w.panel(s,z+.07,.085,h-.14,iron,.13)
                            w.panel(s,z+.87,d-.16,.07,iron,.16)
                        else:
                            w.panel(s,z+.84,d-.16,.085,iron,.13)
                        if f:
                            w.panel(s,z-.38,.38,.095,"776e65",.05)
                else:
                    w.panel(s,z,d,h,paint,.05)

    elevation(high[6],high[7],[2.65,1.05,1.05,1.42],16,street=True)
    elevation(high[7],high[8],[2.45,2.98,2.98,2.38],16,street=True)
    elevation(high[9],high[0],[1.85,2.26,3.62],16,street=True)
    elevation(high[4],high[5],[2.5,3.05,3.05,2.64],16,street=True,skip=(1,2))
    elevation(low[12],low[13],[2.7,1.07,1.07,2.98],13,street=True)
    elevation(low[10],low[11],[2.46,3,3,1.14,2.5],13,street=True)
    elevation(high[3],high[4],[2,2.7,1.1,2.7,2],16,14)
    elevation(high[1],high[2],[1.25,2.4],16)
    elevation(high[2],(-2.69,-8.28),[2.6,2.48],16)
    elevation(high[0],high[1],[2.6,2.6,1.2,2.8],16,14)
    elevation(tail[0],tail[1],[2.2,2.7,1.1,2.4],13,5)
    elevation(tail[1],tail[2],[1.6],13)
    elevation(tail[3],tail[0],[2.5],13,1)
    for i,widths in [(1,[1.1]),(2,[2.6,1.1,2.7,2.6]),(3,[1.3]),
                     (4,[2.7,2.7,1.1,2.4]),(5,[1.4]),(6,[2.2]),
                     (7,[1.2,2.3]),(9,[2.55,1.2,2.5])]:
        elevation(low[i],low[i+1],widths,13)

    def balconies(a,b,depth):
        w = m.wall(a,b)
        for f in range(1,14):
            z = f*2.8+.22
            w.box(w.length/2,z-.19,w.length,depth,.19,rim,depth/2,top="a69e96")
            if f == 13:
                continue
            for start,end in [((0,0),(0,depth)),((0,depth),(w.length,depth)),
                              ((w.length,depth),(w.length,0))]:
                def point(t,h):
                    s,o = (p+(q-p)*t for p,q in zip(start,end))
                    return w.pt(s,z+h,o)
                m.wire(point(0,1),point(1,1),.048,iron)
                count = (12 if m.detail else 3) if start[1]==end[1] else (5 if m.detail else 1)
                for j in range(count+1):
                    m.wire(point(j/count,0),point(j/count,1),.028,iron)
                if m.detail:
                    m.wire(point(0,.14),point(1,.14),.035,iron)
    balconies((13.61,11.44),(10.25,11.44),2.16)
    balconies(tail[3],tail[0],1.7)

    # Double lobby doors, dark stone cheeks and a bowed fabric marquee.
    x = -7.04
    m.box(x,11.5,0,6.45,.18,3.12,"504c4b")
    for dx in (-1.56,-.58,.58,1.56):
        m.box(x+dx,11.63,.12,.66 if abs(dx)>1 else 1.08,.11,2.76,glass("374853"))
        if m.detail:
            m.box(x+dx,11.7,.34,.6 if abs(dx)>1 else .98,.06,.09,rim)
    for dx in (-1.97,-1.14,0,1.14,1.97):
        m.box(x+dx,11.71,0,.09,.12,2.97,"c2bfb4")
    for side in (-1,1):
        m.column(x+side*1.89,16.03,0,.07,3.1,metal("ae8656"),8)
        m.box(x+side*5.04,12.36,0,5.28,1.84,.54,ivory,top=iron)
        m.box(x+side*5.04,12.36,.54,5,1.56,.49,leaf("577054"))
    m.box(x,13.84,2.95,4.12,4.84,.22,iron)
    for i in range(10):
        def arc(k,y):
            return x+(k-5)*.412,y,3.17+.92*sin(pi*k/10)
        m.quad(arc(i,11.42),arc(i+1,11.42),arc(i+1,16.26),arc(i,16.26),iron)
        m.tri((x,16.26,3.17),arc(i+1,16.26),arc(i,16.26),iron)

    # Service link and tank court. Concrete curb surrounds the tank.
    m.box(-2.04,-.18,45.1,7.06,3.29,2.4,ivory,top="827e79")
    m.box(-8.85,1.14,45.1,6.64,7.67,5.1,"b9b2a7",top=slate)
    for side in (-1,1):
        m.box(-8.85+side*3.04,1.14,50.2,.56,7.67,4.4,ivory)
        m.box(-8.85,1.14+side*3.53,50.2,5.52,.61,4.4,ivory)
    m.column(-8.85,1.14,50.2,2.53,3.48,"956c52",20,cap=False)
    m.column(-8.85,1.14,53.68,2.66,.82,"b28d70",20,upper=.14)
    if m.detail:
        for j in range(4):
            m.column(-8.85,1.14,50.55+.91*j,2.57,.09,iron,20,cap=False)
    m.box(-18.6,4.4,45.1,6.22,3.88,1.67,"8d9290",top=iron)
    for cx in (-20,-17.2):
        m.column(cx,4.4,46.77,1.26,.31,"b5b6ae",12,cap=slate)
        for angle in (.7,2.27):
            m.box(cx,4.4,47.08,2.46,.15,.09,rim,angle)
    m.prism([(2,9),(9,9),(15,5),(24,5),(24,-3),(30,-3),(30,13),
             (14,13),(14,10.9),(2,10.9)],37.4,37.51,"c8b6a3")
    for cx,cy in [(4,9.95),(8,9.95),(19,11),(28,9),(28,4),(28,0)]:
        m.box(cx,cy,37.51,1.36,.86,.47,"8a7260",top=leaf("657053"))
    if m.detail:
        for cx,cy,z in [(-22,-9,45.1),(-18,-6,45.1),(-13,-5,45.1),
                        (5,-6,37.4),(10,2,37.4),(16,-4,37.4),(22,-5,37.4)]:
            m.box(cx,cy,z,1.27,1.27,.27,rim)
            m.column(cx,cy,z+.27,.49,.47,"8a9393",8,cap=iron)
