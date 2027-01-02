"""The Mill Building. X follows North Third from Wythe towards Berry."""
from art import brick, glass, metal, room_window

PLACE = dict(name="The Mill Building", at=[-73.96225789,40.71721258],
             group="building", angle=-39.246, replace=[[0,0,2,2]],
             view=[-3,-6,12,18.6,42,58], frame=385)

iron = metal("393338")
cap = metal("bd5844")
sand = "b8a18a"
clay = brick("ac6045")
shade = "612f28"


def build(m):
    left, right, depth = -34.135, 34.80, 18.505
    front = m.wall((left,-depth),(right,-depth))
    west = m.wall((left,depth),(left,-depth))
    back = m.wall((right,depth),(left,depth))
    m.box((left+right)/2,0,0,right-left,2*depth,23.5,clay,top="a58472")

    def opening(w,s,z,b,h,paint,offset,rise):
        assert b > 0 and h > rise > 0
        w.panel(s,z,b,h-rise,paint,offset)
        p = lambda x,y: w.pt(s+x*b,z+h-y*rise,offset)
        m.quad(p(-.5,1),p(.5,1),p(.24,.16),p(-.24,.16),paint)

    for side,w,n in [(0,front,24),(1,west,15),(2,back,24)]:
        step=(w.length-1.4)/n
        w.box(w.length/2,23.18,w.length,.34,.32,shade)
        w.box(w.length/2,23.5,w.length,.38,.21,cap)
        if side==0:
            for k in range(8,25,2):
                w.box(min(w.length-.25,.7+k*step),4.3,.4,.22,18.8,brick("9b503d"))
            for z,d in [(22.53,.32),(22.92,.47)]:
                w.box(45.9,z,45.6,d,.2,brick("904634"))
        for i in range(n):
            s=.7+(i+.5)*step
            if side==0 and i>=8:
                s+=.21 if i%2==0 else -.21
            for j in range(5):
                z=5.04+j*3.72
                tint=room_window(("42505a","57616a","66747a")[(i*7+j*4+i*j)%3],*w.pt(s,z))
                if m.detail:
                    opening(w,s,z-.08,1.48,2.71,shade,.06,.22)
                    opening(w,s,z,1.23,2.39,tint,.12,.13)
                    w.panel(s,z+1.21,1.26,.095,iron,.17)
                    w.box(s,z-.13,1.58,.32,.14,sand,.10)
                    if side==0 and i>=8:
                        for sign in [-1,1]:
                            m.wire(w.pt(s,z+2.7,.13),w.pt(s+.83*sign,z+2.49,.13),.056,"804133")
                else:
                    w.panel(s,z,1.4,2.43,tint,.09)
        if side:
            for i in range(n):
                s=.7+(i+.5)*step
                z=0.12 if i==1 else 1.16
                if side==1 and i>=6:
                    w.panel(s,0,step,4.36,"57523a",.055)
                    w.box(s,3.46,1.73,.87,.16,"49452f",.43)
                opening(w,s,z,1.49,4.02-z,glass("303b40"),.14,.22)
                if m.detail:
                    w.panel(s,3.05,1.5,.1,iron,.19)
                    w.panel(s,.15,1.34,.62,iron,.11)
    # Corner shop, two canopies, paired arched retail doors and painted east bays.
    for i in range(14):
        s=(i+.5)*front.length/14
        b=3.28 if i>=4 else 2.78
        base="535037" if i<4 else "ede1cb" if i>=11 else "5a3a32"
        front.panel(s,0,front.length/14,4.39 if i<4 or i>=11 else 1.34,base,.045)
        frame="e7dfcf" if i in (8,9) else iron
        opening(front,s,.04,b+.29,4.16,shade,.11,.73)
        opening(front,s,.12,b,3.86,glass("34434a"),.18,.64)
        front.panel(s,3.21,b,.12,frame,.24)
        for k in (-1,1):
            front.panel(s+k*b*.245,.1,.11,3.1,frame,.24)
            if m.detail:
                front.panel(s+k*b*.49,.1,.105,3.12,frame,.24)
                front.box(s+k*(b/2+.38),3.62,.19,.26,.45,iron,.18)
        if i<4:
            front.box(s,3.45,b,.94,.18,"4c4931",.46)
        if i in (4,5,6,10):
            d=2.5 if i in (4,10) else 1.45
            front.box(s,3.32,b+.64,d,.2,"343637" if i!=6 else "803843",d/2)
            for sign in (-1,1):
                u=s+sign*1.35
                m.wire(front.pt(u,4.52),front.pt(u,3.48,d-.2),.047,"362e29")
    # Bracketed iron escape with alternating flights.
    for j in range(5):
        z=4.76+3.72*j
        front.box(60,z,5,1.35,.15,iron,.67)
        for u in (57.6,62.4):
            m.wire(front.pt(u,z-.94),front.pt(u,z,1.25),.07,"392f2a")
            m.wire(front.pt(u,z+1.12),front.pt(u,z+1.12,1.32),.045,"392f2a")
        m.wire(front.pt(57.6,z+1.12,1.32),front.pt(62.4,z+1.12,1.32),.06,"392f2a")
        for k in range(17 if m.detail else 5):
            s=57.6+4.8*k/(16 if m.detail else 4)
            m.wire(front.pt(s,z,1.32),front.pt(s,z+1.12,1.32),.035,"392f2a")
        for d in (.32,1):
            m.wire(front.pt(58.4,z+.1,d),front.pt(61.6,z+3.72,d),.07,"392f2a")
        if m.detail:
            for k in range(1,11):
                front.box(58.4+k*.29,z+.1+k*.328,.28,.72,.07,iron,.65)

    # Setback wings around the lower mechanical well.
    def pavilion(x,y,a,b,h,color="995344",floor=23.5):
        assert a>x and b>y and h>floor
        m.box((x+a)/2,(y+b)/2,floor,a-x,b-y,h-floor,color,top="d46b50")

    pavilion(-23.75,-18.48,-12,-4.5,29.5,"dbc9af")
    pavilion(-18.25,-4.5,-12,7.85,29.5)
    pavilion(-18.2,-9.4,-12.05,-4,33.28,"e4d9c7",29.5)
    pavilion(-27,-4,-25.6,18.45,28.9)
    pavilion(-12,-9.4,18,-6.6,26.8)
    pavilion(-11.5,9.15,34.1,11.55,25.9)
    for x in (-12,-2.1,7.7):
        pavilion(x,-6.6,x+5.65,-4.55,26.8)
        pavilion(x+.7,7,x+6.1,9.15,25.9)
    pavilion(18.94,-1.35,22.04,4.25,29.7)
    pavilion(29.95,-13.85,34.13,-9.85,27)
    pavilion(26.7,3.35,28.85,9.15,25.9)
    for a,b,y,z,h,n in [(-23.75,-12,-depth,23.9,4.92,7),
                          (-12,18,-9.4,23.75,2.67,16),
                          (34.1,-11.5,11.55,23.72,1.93,24)]:
        wall=m.wall((a,y),(b,y))
        for i in range(n):
            s=wall.length*(i+.5)/n
            wall.panel(s,z,wall.length/n-.19,h,room_window("56626a",*wall.pt(s,z)),.09)
            if m.detail:
                wall.panel(s,z+h*.72,wall.length/n-.16,.09,iron,.15)
        wall.box(wall.length/2,z+h+.06,wall.length,.42,.15,sand)
    # Roof coping, terrace guards and pale service cap.
    for w in (front,west,back):
        w.box(w.length/2,23.71,w.length,.18,.46,brick("984930"))
        w.box(w.length/2,24.17,w.length,.26,.11,cap)
        m.wire(w.pt(.1,24.66),w.pt(w.length-.1,24.66),.045,"44393a")
        for k in range(21):
            u=.1+(w.length-.2)*k/20
            m.wire(w.pt(u,24.27),w.pt(u,24.66),.04,"44393a")
    m.box(-15.125,-6.7,33.28,6.36,5.6,.12,"eee9d7")
    m.box(3,1,23.5,30,10,.08,"49494a")
    for x in (-9,-1,7,15):
        m.box(x,-7.7,26.8,1.22,1.5,.19,metal("735951"),top=glass("6d7177"))
        m.box(x,9.9,25.9,1.15,1.21,.17,metal("71594c"),top=glass("626776"))
    for y in (-2,3.85):
        m.box(3,y,23.58,27,.55,.56,metal("aaaca7"))
    for x in (-8,-4,0,4,8,12,16):
        m.box(x,1,23.58,2.7,3.6,.8,"737272",top="a6a7a1")
        if m.detail:
            for y in (.25,1.75):
                m.column(x,y,24.38,.56,.14,metal("535b5e"),8)
    for x in (-21,-7,0,6,13,20,26,32):
        y=1 if x==-21 else 14.8
        m.box(x,y,23.5,.16,6.85,1.63,"704a39")
    for x in (-9,-2,5,12):
        m.box(x,-14,23.5,.16,8.9,1.57,"74513f")
    for y in (-8,0,7,13):
        m.box(-30.5,y,23.5,6.74,.17,1.33,"734532")
    for x,y in [(-31,-13),(-31,10),(-21,15),(10,16),(16,-15),(-31,3),(-21,11),(-4,-15),(3,15),(22,-15),(29,16)]:
        m.box(x,y,23.5,3.5,.93,.63,"805c42",top="59603a")
        if m.detail:
            for i in (-1,0,1):
                m.column(x+i,y,24.13,.48,.58,"687046",7)
