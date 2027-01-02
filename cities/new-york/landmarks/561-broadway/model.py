"""Little Singer Building. Local east faces Broadway, local north faces Prince."""
from math import pi, sin, cos
from art import glass, metal, room_window, brick

PLAN = [(-8.0376,-11.6098), (-7.6398,-11.6098), (4.0159,-11.608),
        (22.4767,-11.6052), (22.4715,2.8337), (22.4713,3.552),
        (22.1245,3.552), (-1.1633,3.5483), (-7.7974,3.5472),
        (-7.8029,18.9054), (-18.7554,18.9037), (-18.7471,-4.1555),
        (-8.0402,-4.1538)]

PLACE = dict(name="Little Singer Building", at=[-73.99830653,40.72421491],
             angle=-33.33, group="building", view=[16,-4.5,24.5,19.49,49,-61],
             replace=[[0,0,4,4]],
             buildingCut=[[PLAN[8],(-7.797,2.80),(22.47,2.80),PLAN[5]],
                          [PLAN[11],(-18.09,-4.155),(-18.09,18.23),(-18.755,18.23)]])

IRON = metal("345652")
EDGE = metal("65857a")
CLAY = "bc6251"
SHADE = "843f38"
LEVELS = [5.1,9.5,13.65,17.45,21.25,25.05,28.85,32.65,36.45,40.25,44.15,47.3]


def elevation(m, w, broadway):
    mid = w.length/2
    span = 9.0 if broadway else 8.55
    step = span/5
    bays = [((i-2)*step,step) for i in range(5)]
    if broadway:
        bays += [(-5.99,1.81),(5.99,1.81)]

    def plate(x,z,width,height,color,d):
        w.panel(mid+x,z,width,height,color,d)

    def solid(x,z,width,height,color,d):
        w.box(mid+x,z,width,d+.025,height,color,(d-.025)/2)

    def line(x,z,y,t,d,r=.035,color=IRON):
        m.wire(w.pt(mid+x,z,d),w.pt(mid+y,t,d),r,color)

    # Continuous iron backing, flanking tile strips and relief bosses.
    plate(0,.01,w.length,47.85,IRON,.04)
    strips = [-mid+.39,mid-.39]
    if broadway:
        strips += [-4.81,4.81]
    for x in strips:
        width = .69 if abs(x)>6 else (.52 if broadway else .97)
        solid(x,0,width+.06,47.28,IRON,.25)
        plate(x,9.49,width,37.78,CLAY,.275)
        if m.detail:
            for i in range(67):
                z = 5.16+i*.625
                line(x-width/2,z,x+width/2,z,.298,.032)
                if i in range(7,14) or i>=52 or i%6==2:
                    plate(x,z+.07,width*.8,.47,SHADE,.322)
                    plate(x,z+.15,width*.53,.31,CLAY,.35)
                elif i<7:
                    plate(x,z+.08,width*.8,.43,EDGE,.29)

    # Paired doors on Prince, central retail door on Broadway.
    for i,(x,width) in enumerate(bays):
        door = (i==2 or i>=5) if broadway else i in (0,4)
        z = .12 if door else .64
        plate(x,z,width-.13,4.15-z,room_window("75695a",*w.pt(mid+x,z)),.12)
        if door:
            solid(x,z,.09,2.82,IRON,.18)
            plate(x,2.86,width-.11,.17,IRON,.19)
            if m.detail:
                for s in [-1,1]:
                    line(x+s*.11,1,x+s*.11,1.52,.21,.025,EDGE)
        if m.detail:
            plate(x,3.54,width-.12,.08,EDGE,.2)
    solid(0,4.19,w.length-.05,.83,IRON,.33)
    plate(0,4.39,span-.1,.42,EDGE,.36)
    if broadway:
        for x,width in [(0,span),(-6,2.06),(6,2.06)]:
            def shade(u,h):
                return w.pt(mid+x+u,4.64-.76*h,.32+1.51*h)
            m.quad(shade(-width/2,1),shade(width/2,1),shade(width/2,0),
                   shade(-width/2,0),glass("aec6bc"))
            line(x-width/2,3.88,x+width/2,3.88,1.83,.065)
            for j in range(round(width)+1):
                u=width*(j/round(width)-.5)
                m.wire(shade(u,0),shade(u,1),.039,IRON)
                if m.detail and j%2==0:
                    m.wire(w.pt(mid+x+u,5.04,.24),shade(u,1),.022,IRON)

    for f,(z,top) in enumerate(zip(LEVELS,LEVELS[1:]),2):
        h=top-z-.64
        for i,(x,width) in enumerate(bays):
            pane = room_window(("63828a","779397","56747f")[(i+2*f)%3],*w.pt(mid+x,z))
            plate(x,z,width-.105,h,pane,.095)
            if m.detail:
                plate(x,z,width-.12,.09,EDGE,.124)
                plate(x,z+h-.67,width-.09,.09,IRON,.136)
                plate(x,z,.077,h-.68,IRON,.145)
                if i>=5:
                    for k in (-1,0,1):
                        plate(x+k*.55,z-.53,.43,.39,SHADE,.238)
        if f>3:
            plate(0,z-.55,span,.45,CLAY,.128)
        if f<12:
            projecting = f in (4,6,8,10)
            d = .94 if projecting else .32
            solid(0,z-.15,span+.04,.15,IRON,d)
            line(-span/2,z+.87,span/2,z+.87,d,.052,EDGE)
            for j in range(6):
                x = (j-2.5)*step
                line(x,z-.06,x,z+.89,d,.052)
                if m.detail:
                    line(x,z,x,z+h,.177,.115 if f==3 else .066)
                    if projecting:
                        m.wire(w.pt(mid+x,z-.13,d),w.pt(mid+x,z-.62,.1),.057,IRON)
            if m.detail:
                line(-span/2,z+.19,span/2,z+.19,d,.03,EDGE)
                for i,(x,width) in enumerate(bays):
                    depth = d if i<5 else .31
                    if i>=5:
                        line(x-.91,z+.87,x+.91,z+.87,depth,.04)
                        for sign in [-1,1]:
                            line(x+sign*.9,z-.1,x+sign*.9,z+.87,depth,.04)
                    # Elliptic iron medallions with short lateral ties.
                    for j in range(10):
                        def point(k):
                            a = k*pi/5
                            return w.pt(mid+x+.43*cos(a),z+.51+.34*sin(a),depth)
                        m.wire(point(j),point(j+1),.028,EDGE)
                    for s in [-1,1]:
                        line(x+s*.43,z+.51,x+s*width/2,z+.51,depth,.035)
        if f in (2,11):
            rise = 2.33 if f==2 else 3.35
            base = top-.53-rise
            for j in range(20):
                def arc(k,r):
                    a = k*pi/20
                    return w.pt(mid+(span/2-r)*cos(a),base+(rise-r)*sin(a),.405)
                m.quad(arc(j,.20),arc(j,0),arc(j+1,0),arc(j+1,.20),EDGE)
                if m.detail:
                    m.wire(arc(j,0),arc(j+1,0),.052,IRON)
                    if j<6 or j>=14:
                        x=(span/2)*cos((j+.5)*pi/20)
                        m.wire(arc(j,0),w.pt(mid+x,top-.43,.405),.039,IRON)
            solid(0,top-.52,span+.08,.18,IRON,.43)

    for z,d,h,c in [(43.72,.91,.23,SHADE),(43.95,1,.16,EDGE),
                    (47.28,.47,.32,CLAY),(47.60,.59,.26,IRON),(47.86,.39,.44,CLAY)]:
        solid(0,z,w.length,h,c,d)
    if m.detail:
        for j in range(19):
            x = (j-9)*(w.length-.63)/18
            solid(x,43.39,.19,.33,IRON,.68)
            solid(x,47.03,.18,.24,SHADE,.37)


def roof(m):
    # Correct the CityGML registration to the footprint before placing tiers.
    for i,j in [(0,3),(3,5),(5,8),(8,9),(9,10),(10,11),(11,12),(12,0)]:
        w=m.wall(PLAN[i],PLAN[j])
        w.box(w.length/2,47.30,w.length,.24,1.00,"99766a",-.12,top="d4c5ac")
    for x,y,w,d,h in [(-.97,-.47,10.27,3.14,52),(-17.45,9.62,2.46,12.33,50.9),
                      (7.44,-9.88,8.03,3.26,51.1),(14.48,-10.43,6.05,2.16,51.1)]:
        m.box(x,y,47.29,w,d,h-47.29,"928b81",top="f2ebdb",bottom=False)
        if m.detail:
            m.box(x,y,h-.2,w+.14,d+.14,.12,"71685f")
    # A pair of fan cowls on the yard side.
    m.box(-2.94,-8.69,47.28,5.48,3.16,2.75,metal("808b88"))
    for x in [-4.25,-1.63]:
        m.column(x,-8.69,50.03,1.18,.24,IRON,12)
        if m.detail:
            for i in range(3):
                dx,dy=1.07*cos(i*pi/3),1.07*sin(i*pi/3)
                m.wire((x-dx,-8.69-dy,50.29),(x+dx,-8.69+dy,50.29),.098,"c3c9be")
    m.box(12,1.19,47.29,4.2,2.59,.64,IRON,top=glass("688991"))
    m.box(-13.84,7.91,47.28,1.41,7.2,.68,IRON,top=glass("94b9ae"))
    if m.detail:
        for j in range(6):
            m.box(10.12+j*.75,1.19,47.91,.075,2.6,.09,EDGE)
            m.box(-13.84,4.62+j*1.3,47.94,1.42,.09,.08,EDGE)
        for x,y in [(6,.4),(8,.4),(18,1),(-10,16),(-12,16),(-9.9,1)]:
            m.box(x,y,47.29,1.43,1.19,1.13,"bab5a8")
            m.column(x,y,48.42,.48,.09,IRON,8)
    x,y=-10.86,8.85
    m.box(x,y,47.28,4.4,4.4,1.54,IRON)
    m.column(x,y,48.82,2.08,4.46,"997653",16)
    m.column(x,y,53.28,2.1,.86,"b79e78",16,upper=.14)
    if m.detail:
        for z in [48.87,49.5,50.42,51.48,52.98]:
            m.column(x,y,z,2.13,.09,IRON,16,cap=False)


def build(m):
    m.prism(PLAN,0,47.3,brick("b5886e"),cap="ddd8c9")
    elevation(m,m.wall(PLAN[3],PLAN[5]),True)
    elevation(m,m.wall(PLAN[9],PLAN[10]),False)
    for i,j,n in [(11,12,5),(12,0,3)]:
        w=m.wall(PLAN[i],PLAN[j])
        for z in LEVELS[:-1]:
            for k in range(n):
                x=w.length*(k+.5)/n
                w.panel(x,z,1.37,2.58,SHADE,.04)
                w.panel(x,z+.14,1.12,2.31,room_window("54717a",*w.pt(x,z)),.078)
                if m.detail:
                    w.box(x,z,1.49,.24,.15,"dac8a9",.096)
                    w.panel(x,z+1.33,1.14,.09,IRON,.115)
    roof(m)
