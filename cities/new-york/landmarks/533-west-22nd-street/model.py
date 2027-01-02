"""The six-storey eastern building of Dia Chelsea."""
from art import brick, glass, metal, room_window

PLACE = dict(name="535 West 22nd Street · Dia Chelsea", group="building",
             at=[-74.00613102, 40.74790705], angle=-28.96118,
             replace=[[0, 0, 3, 3]], view=[0, -10, 12, 19.43, 42, 46],
             frame=346)

W, F, R = 11.48, -15.55, 12.0
clay = brick("985849")
base = brick("ad6852")
edge = brick("824536")
stone = "d8c5a7"
zinc = metal("9a9992")
sash = metal("3f4241")
deck = "cdc8bc"


def build(m):
    # Leave the entire front open for the deep window and entrance reveals.
    m.quad((-W,F,0), (-W,F,25.5), (-W,R,25.5), (-W,R,0), clay)
    m.quad((W,F,0), (W,R,0), (W,R,25.5), (W,F,25.5), clay)
    m.quad((W,R,0), (-W,R,0), (-W,R,25.5), (W,R,25.5), clay)
    m.cap([(-W,F),(W,F),(W,R),(-W,R)], 25.5, deck)
    m.box(0,13.775,0,2*W,3.55,5.3,edge,top="868482",bottom=False)
    front = m.wall((0,F),(1,F))

    def course(a,b,z,t,color):
        if b>a and t>z:
            front.panel((a+b)/2,z,b-a,t-z,color,0)

    def opening(x,z,w,h,paint,door=False,n=1):
        depth = .36 if z < 1 else .18
        trim = .095 if z < 1 else .065
        assert w/n > 2*trim and h > .85
        a,b = x-w/2,x+w/2
        frame = zinc if z < 1 else sash
        corners = [(a,z),(b,z),(b,z+h),(a,z+h)]
        for j,(p,q) in enumerate(zip(corners,corners[1:]+corners[:1])):
            m.quad(front.pt(*p,0),front.pt(*q,0),front.pt(*q,-depth),
                   front.pt(*p,-depth),stone if j==0 else (zinc if j==2 and z<1 else edge))
        front.panel(x,z,w,h,frame,-depth)
        front.panel(x,z+trim,w-2*trim,h-2*trim,paint,-depth+.025)
        if z < 1 or m.detail:
            for k in range(1,n):
                front.box(a+w*k/n,z+trim,.085,.09,h-2*trim,frame,-depth+.07)
            if door or (z>1 and paint != glass("c6ccca")):
                bar = z+h-(.78 if door else .64)
                front.panel(x,bar,w-2*trim,.09,frame,-depth+.13)
            if door and m.detail:
                for dx in (-.12,.12):
                    front.box(x+dx,1.04,.04,.145,.39,zinc,-depth+.09)
        if z>1:
            front.box(x,z-.105,w+.09,.235,.105,stone if z>6 else edge,.015)
        if m.detail:
            front.box(x,z+h,w+.18,.105,.19,base if z<1 else edge,.01)
            if z<1:
                for j in range(int(w/.14)):
                    front.panel(a+.06+j*.14,z+h+.012,.025,.162,"c79070",.078)

    # Separate gallery door, display glazing, lobby and service end.
    last = -W
    for x,w,n,door in [(-8.42,2.26,2,True),(-4.06,4.04,4,False),
                       (2.1,2.66,2,True),(8.16,3.68,4,False)]:
        course(last,x-w/2,0,.34,"a7a39b")
        course(last,x-w/2,.34,3.62,base)
        opening(x,0,w,3.62,glass("36454b"),door,n)
        last=x+w/2
    course(last,W,0,.34,"a7a39b")
    course(last,W,.34,3.62,base)
    course(-W,W,3.62,5.05,base)
    for z,d,h in [(4.16,.12,.08),(4.55,.16,.09),(4.88,.23,.15),
                  (13.02,.15,.1),(20.95,.15,.1),(24.62,.22,.16),(25.22,.29,.28)]:
        front.box(0,z,2*W,d,h,stone if z==24.62 else edge,d*.42)
    if m.detail:
        for k in range(62):
            front.box((k-30.5)*.36,4.73,.19,.14,.15,base,.045)

    y = 5.05
    for i,z in enumerate((5.16,9.21,13.42,17.45,21.44)):
        h = (2.57,2.35,2.54,2.48,2.62)[i]
        course(-W,W,y,z,clay)
        last=-W
        for j in range(8):
            x=(j-3.5)*2.73
            w=1.24 if j in (0,7) else 1.41
            course(last,x-w/2,z,z+h,clay)
            last=x+w/2
            paint=glass("c6ccca") if not i else room_window("52616a",x,F,z)
            opening(x,z,w,h,paint)
            if i==2 and j in (0,3,4,7):
                m.quad(*[front.pt(x+dx,12.49+dz,.045) for dx,dz in
                         [(0,-.31),(.24,0),(0,.31),(-.24,0)]],stone)
        y=z+h
        course(last,W,z,y,clay)
    course(-W,W,y,25.5,clay)

    # Party-wall openings over the lower western galleries and rear light court.
    west=m.wall((-W,0),(-W,-1))
    back=m.wall((0,R),(-1,R))
    for wall,centres,rows in [(west,[-9,-4,1.3,6.55,11.2],[9.3]),
                              (back,[(k-3.5)*2.66 for k in range(8)],
                               [5.92,9.45,13.48,17.51,21.51])]:
        for z in rows:
            for j,x in enumerate(centres):
                w=(.85 if j in (0,4) else 1.52) if wall is west else 1.39
                wall.panel(x,z,w,2.16,stone if wall is west else edge,.035)
                wall.panel(x,z+.08,w-.16,2,room_window("485b63",*wall.pt(x,z)),.067)
                if m.detail:
                    wall.box(x,z-.08,w+.1,.21,.095,stone,.05)
                    wall.panel(x,z+1.54,w-.16,.08,sash,.095)
                    if w>1.45:
                        wall.panel(x,z+.08,.085,2,sash,.12)

    # Raised galleries of the roof and the stepped east service spine.
    m.box(-9.8,-2.32,25.5,3.36,20.8,3.5,clay,top=deck,bottom=False)
    east=[(6.28,F),(W,F),(W,1.84),(7.67,1.84),(7.67,-4.81),(6.28,-4.81)]
    m.prism(east,25.5,29,clay,cap=deck)
    m.box(-2.6,F+.12,25.5,17.76,.24,.54,clay,top=stone,bottom=False)
    m.box(0,11.88,25.5,22.96,.24,.36,edge,top=stone,bottom=False)
    for x,y,d in [(-11.36,-14.015,2.59),(-11.36,9.86,3.56),(11.36,6.74,9.8)]:
        m.box(x,y,25.5,.24,d,.4,edge,top=stone,bottom=False)
    for x,y,w,d in [(-9.8,-2.32,3.36,20.8),(8.88,-10.15,5.16,10.8),
                    (9.56,-1.48,3.78,6.6)]:
        m.box(x,y,29,w,d,.18,"b8afa1",top="dfd9cb",bottom=False)

    def skylight(x,y,z,length,width):
        m.box(x,y,z,length,width,.23,zinc,bottom=False)
        ring=[(x-length/2,y-width/2),(x+length/2,y-width/2),
              (x+length/2,y+width/2),(x-length/2,y+width/2)]
        m.sides(ring,z+.23,[(u,y+.04*(v-y)) for u,v in ring],z+.66,glass("64747b"))
        m.cap([(u,y+.04*(v-y)) for u,v in ring],z+.66,zinc)
        if m.detail:
            for i in range(11):
                u=x+length*(i/10-.5)
                for sign in (-1,1):
                    m.beam((u,y+sign*width/2,z+.23),(u,y,z+.66),.046,"e9e4d8",4)
            m.box(x,y,z+.64,length,.1,.08,zinc)
    skylight(-.95,-1.07,25.5,7.4,2.25)
    for y in (-3.22,-.32):
        m.box(10.34,y,29.18,.98,2.28,.36,zinc,top=glass("6f8187"),bottom=False)
        for k in (range(6) if m.detail else (0,5)):
            m.box(10.34,y+(k-2.5)*.37,29.54,1,.06,.09,stone,bottom=False)
    for x,y,w,d,h in [(-5.95,5.4,1.7,4.3,1.68),(9,9.57,3.55,3.1,2.4),
                      (8.2,-12.51,1.8,1.56,.38)]:
        z=29.18 if y<0 else 25.5
        m.box(x,y,z,w,d,h,zinc,top="acaaa1",bottom=False)
        if m.detail:
            for i in range(6):
                m.box(x,y+(i-2.5)*d/7,z+h,w*.86,.09,.055,sash,bottom=False)
    for x in (-1.55,1.48,4.51):
        m.box(x,10,25.5,2.02,2.84,1.38,"aaa599",top="d8d4ca",bottom=False)
        for y in (9.4,10.6):
            m.column(x,y,26.88,.49,.12,sash,10)
            if m.detail:
                m.column(x,y,27,.16,.065,zinc,8)
    if m.detail:
        for a,b in [((-8.12,2),(-4,2)),((-4,2),(-1.4,5)),((-1.4,5),(7.67,5)),
                    ((7.57,5),(7.57,8.14)),((-8.12,-6.7),(-3.4,-6.7))]:
            m.beam((*a,25.59),(*b,25.59),.145,zinc,6)
