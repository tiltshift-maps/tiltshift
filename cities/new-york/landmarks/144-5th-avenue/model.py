"""144 Fifth Avenue. X runs uptown, Y from Fifth toward the back lot."""
from art import brick, glass, metal, room_window

W = 4.0418
D = 15.2644
PLACE = dict(name="144 Fifth Avenue", at=[-73.99156802, 40.73939993],
             angle=60.73078, group="building", frame=320, view=[0, -15, 10.9, 21.04, 57, -54],
             replace=[[0, 0, 2, 2]])

ivory = "dfceae"
sand = "b29a7d"
bronze = metal("736053")
shadow = "493f3a"
iron = metal("818683")
black = metal("25272a")
lead = metal("625e58")


def build(m):
    # Three contiguous surveyed plates. Expose only the risers between them.
    walls = brick("986f5f")
    for y, end, height, lower in [(-D, -.57, 18.2, 14.2),
                                  (-.57, 5.65, 14.2, 9.3), (5.65, D, 9.3, 0)]:
        for x in (-W, W):
            a, b = (y, end) if x > 0 else (end, y)
            m.quad((x,a,0), (x,b,0), (x,b,height), (x,a,height), walls)
        m.quad((W,end,lower), (-W,end,lower), (-W,end,height), (W,end,height), walls)
        m.quad((-W,y,height), (W,y,height), (W,end,height), (-W,end,height), "696665")
        for x in (-W+.095, W-.095):
            m.box(x,(y+end)/2,height,.19,end-y,.32,lead,bottom=False)
        m.box(0,end-.09,height,2*W-.38,.18,.24,lead,bottom=False)
        if lower:
            for x in (-2.48, 0, 2.48):
                m.box(x,end+.04,lower+.84,1.18,.08,2.18,room_window("47555c",x,end,lower+.84))
                if m.detail:
                    m.box(x,end+.105,lower+2.16,1.2,.06,.08,bronze)
                    m.box(x,end+.09,lower+.73,1.4,.18,.11,sand)

    for z, top, paint in [(0,4.2,black),(4.2,8.1,"978977"),(8.1,12.1,sand),(12.1,18.2,ivory)]:
        m.quad((-W,-D,z),(W,-D,z),(W,-D,top),(-W,-D,top),paint)

    # Projection measured from the street wall to the inner face of each piece.
    def front(x,z,w,h,color,depth=.09,out=0):
        m.box(x,-D-out-depth/2,z,w,depth,h,color)

    # Black shop, double entry between displays, separate narrow upstairs door.
    for i,(x,w) in enumerate([(-2.64,2.02),(-1,.96),(.02,.96),(1.57,1.95),(3.26,.99)]):
        z = .34 if i in (0,3) else .08
        front(x,z,w,3-z,room_window("445052" if i%2 else "576268",x,-D,z),.045)
        if m.detail:
            front(x,2.42,w,.065,black,.055,.045)
            if i in (1,2,4):
                front(x+(.34 if i==1 else -.34),.91,.05,.69,"b99b68",.11,.045)
    for x in (-3.89,-1.56,.54,2.66,3.9):
        front(x,0,.12,3.15,black,.17)
    for z in (3.15,4.02):
        front(0,z,8.04,.13,black,.21)
    if m.detail:
        for x,w in [(-.59,6.17),(3.26,1.06)]:
            front(x,3.4,w,.5,"373638",.06)
            front(x,3.46,w-.14,.38,black,.05,.06)

    # Metal shop stories below the painted brownstone.
    for x in (-3.84,-1.92,0,1.92,3.84):
        front(x,4.23,.31,3.04,bronze,.17)
        if m.detail:
            front(x,4.38,.19,2.76,sand,.045,.17)
            front(x,7.27,.38,.15,sand,.23)
    for z,h,d,c in [(7.44,.14,.22,bronze),(7.87,.19,.34,shadow),
                    (8.06,.09,.38,sand),(11.45,.18,.35,bronze),
                    (11.63,.09,.41,sand),(12.03,.14,.28,bronze),
                    (17.42,.15,.24,bronze),(17.57,.63,.19,shadow),
                    (18.2,.17,.63,bronze),(18.37,.15,.74,sand)]:
        front(0,z,2*W,h,c,d)
    m.box(0,-D+.1,18.2,2*W-.38,.2,.32,lead,bottom=False)
    for x in (-3.66,-2.44,-1.22,0,1.22,2.44,3.66):
        front(x,17.64,.23,.56,bronze,.36,.19)
        if m.detail:
            front(x,18.06,.34,.14,sand,.15,.55)
            front(x,17.77,.15,.22,sand,.08,.55)
    for level,(z,h,w,spacing) in enumerate([(4.28,2.74,1.54,1.92),(8.32,2.88,1.22,2.55),
                                             (12.23,2.32,1.15,2.55),(15.56,1.39,1.15,2.55)]):
        for idx in ([-1.5,-.5,.5,1.5] if level==0 else [-1,0,1]):
            x = idx*spacing
            front(x,z,w,h,shadow,.06)
            pane = room_window(["465158","45525e","5a6972","63737b"][level],x,-D,z)
            front(x,z+.1,w-.17,h-.2,pane,.045,.06)
            front(x,z+h*.72,w-.12,.085,black,.055,.105)
            if level==3:
                front(x,z-.17,1.57,.14,sand,.32)
                if m.detail:
                    for dx in (-.49,.49):
                        front(x+dx,z-.35,.14,.18,bronze,.2)
            if level==1:
                for sign in (-1,1):
                    front(x+sign*.75,8.2,.19,3.19,bronze,.2)
                    if m.detail:
                        front(x+sign*.75,8.25,.09,3.09,sand,.06,.2)
                front(x,11.2,1.31,.14,bronze,.17)
                if idx and m.detail:
                    front(x,10.61,.56,.37,"353637",.38,.105)
                    for j in range(5):
                        front(x-.2+j*.1,10.65,.035,.29,iron,.04,.485)
    for x in (-1.275,1.275):
        front(x,8.23,.78,3.13,"c6ab8a",.12)
        if m.detail:
            front(x,8.72,.58,2.15,sand,.06,.12)
            for z in (8.52,11.07):
                front(x,z-.1,.34,.2,bronze,.09,.12)
                front(x,z-.16,.16,.32,ivory,.06,.21)

    escape(m)
    roof(m)


def escape(m):
    # South two bays. Narrower bottom landing and three rising flights.
    for i,z in enumerate((4.18,8.17,12.18,15.43)):
        left, right = -3.6, .2 if not i else 1.04
        mid = (left+right)/2
        m.box(mid,-D-.78,z-.11,right-left,1.16,.11,iron)
        m.box(mid,-D-1.33,z+.81,right-left,.075,.07,iron)
        count = 20 if m.detail else 6
        for j in range(count+1):
            x = left+.04+(right-left-.08)*j/count
            m.box(x,-D-1.33,z,.044 if m.detail else .065,.055,.81,iron)
        for x in (left+.04,right-.04):
            m.box(x,-D-.67,z+.81,.07,1.34,.07,iron)
            m.box(x,-D-.25,z,.06,.06,.81,iron)
        for x in (left+.19,mid,right-.19):
            m.box(x,-D-.64,z-.21,.08,1.28,.1,lead)
            if m.detail:
                m.beam((x,-D,z-.73),(x,-D-1.12,z-.19),.046,lead,4)
        if i==3:
            continue
        rise = (3.99,4.01,3.25)[i]
        for y in (-D-.4,-D-1.09):
            m.beam((-2.28,y,z),(.01,y,z+rise),.092,iron,4)
            if m.detail:
                m.beam((-2.28,y,z+.73),(.01,y,z+rise+.73),.028,iron,4)
                for t in (0,.5,1):
                    m.box(-2.28+2.29*t,y,z+t*rise,.05,.05,.75,iron)
        for j in range(1,16 if m.detail else 8):
            t = j/(16 if m.detail else 8)
            m.box(-2.28+2.29*t,-D-.745,z+rise*t-.03,.19,.69,.06,lead)


def roof(m):
    # Low service fittings in the shadow of the taller buildings.
    for x,y,z in [(-2,-4.5,18.2),(-.55,-4.5,18.2),(2,2,14.2),(-1,11,9.3)]:
        m.box(x,y,z,1.27,1.57,.17,lead,bottom=False)
        m.box(x,y,z+.17,1.09,1.4,.52,"aaa89e",bottom=False)
        m.column(x,y,z+.69,.41,.065,shadow,10 if m.detail else 6)
        m.column(x,y,z+.755,.13,.05,iron,8 if m.detail else 4)
        if m.detail:
            for i in range(3):
                m.box(x,y-.73,z+.28+.11*i,.79,.06,.048,lead)
    for x,y,z in [(1.6,-9,18.2),(-1.6,2.7,14.2),(1.55,8.6,9.3)]:
        m.box(x,y,z,1.7,2.26,.26,lead,bottom=False)
        m.box(x,y,z+.26,1.48,2.04,.11,glass("738088"),bottom=False)
        if m.detail:
            m.box(x,y,z+.37,.06,2.04,.06,iron)
