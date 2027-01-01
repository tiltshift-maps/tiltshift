"""Wythe frontage runs from North 7th toward North 6th."""
from art import brick, glass, metal, room_window, rectangle

PLACE = dict(name="149 Wythe Avenue", at=[-73.96052768, 40.71922887],
             angle=-129.16628, group="building", replace=[[0, 0, 3, 3]],
             view=[0, -1, 8.9, 20.25, 62, 111], detail=52)

plan = [(-9.021,-5.6775), (9.0167,-5.6775), (9.02,5.6776), (-9.0177,5.6773)]
clay = brick("b47659")
iron = metal("28282a")
zinc = metal("777577")
cream = "e1d5c4"


def apartment(m, wall, c, z, wide, rear):
    # The PTAC sits below the fixed light. Only the French doors have guards.
    w = 2.63 if wide else 1.94
    door = 1.46 if wide else .82
    left = c-w/2
    joint = c+w/2-door
    dc = joint+door/2
    vent = (left+joint)/2
    pane = room_window("52636b" if rear else "435864", *wall.pt(c,z))
    wall.panel(c,z,w,2.39,iron,.012)
    wall.panel(vent,z+.56,w-door-.13,1.73,pane,.042)
    wall.panel(dc,z+.07,door-.12,2.22,pane,.042)
    wall.panel(vent,z+.05,w-door-.09,.43,zinc,.055)
    if wide:
        wall.panel(dc,z,.08,2.36,iron,.077)
    if m.detail:
        for i in range(5):
            wall.panel(vent,z+.10+i*.073,w-door-.12,.033,"373439",.079)
        wall.box(c,z+2.39,w+.08,.18,.065,iron,.075)
        wall.box(dc,z-.045,door+.09,.25,.065,"865143",.11)
        wall.box(dc,z+.91,door+.05,.068,.068,iron,.21)
        count = 10 if wide else 6
        for j in range(count+1):
            wall.panel(joint+door*j/count,z,.039,.92,iron,.21)
        for s in (joint,joint+door):
            wall.box(s,z+.91,.05,.20,.068,iron,.11)
    else:
        wall.panel(dc,z+.87,door,.095,iron,.15)
        for j in range(5):
            wall.panel(joint+door*j/4,z,.055,.88,iron,.15)


def shops(m, front):
    front.panel(9.02,.06,17.58,4.07,iron,.035)
    # Apartment vestibule, two shop entries, black kick panels and transoms.
    for i,(a,b) in enumerate(((.38,1.83),(2.15,4.52),(4.52,6.86),(6.86,8.33),
                              (8.33,10.58),(10.58,12.83),(12.83,14.24),(14.24,17.66))):
        c = (a+b)/2
        door = i in (0,3,6)
        sill = .19 if door else .69
        tint = glass("33434a") if i==0 else room_window("506673",*front.pt(c,sill))
        front.panel(c,sill,b-a-.13,2.89-sill,tint,.078)
        front.panel(c,3,b-a-.13,.56,glass("344751"),.078)
        if m.detail:
            front.box(a,.08,.085,.15,3.59,iron,.10)
            if door:
                front.box(b-.22,.89,.055,.12,.64,zinc,.14)
                front.box(c,.06,b-a,.29,.075,"87837c",.12)
            else:
                front.panel(c,.15,b-a-.21,.43,"38393a",.079)
    front.box(1.99,0,.26,.22,4.1,clay,.04)
    front.box(9.02,4.02,17.69,.31,.13,iron,.113)
    front.box(8.61,.84,.44,.19,.31,iron,.16)


def roof(m):
    for i,a in enumerate(plan):
        wall = m.wall(a,plan[(i+1)%4])
        wall.box(wall.length/2,15.24,wall.length,.21,1.03,clay,-.106)
        wall.box(wall.length/2,16.27,wall.length,.258,.075,iron,-.108)
    # Three private stairs along Wythe, shared stair returning at the south end.
    for i,(x,y) in enumerate(((-6,-3.28),(0,-3.28),(6,-3.28),(6.44,3.59))):
        w,d = (4.02,2.61) if i==3 else (2.61,4.02)
        u,v = (2.1,1.52) if i==3 else (1.52,2.1)
        m.box(x,y,15.24,w,d,2.76,cream,top=False)
        m.box(x,y,18,w+.11,d+.11,.12,iron,top="e9e1cf")
        for sign in (-1,1):
            wall=m.wall((x-sign*w/2,y-sign*d/2),(x+sign*w/2,y-sign*d/2))
            wall.panel(w/2,15.6,1.48,1.94,iron)
            wall.panel(w/2,15.69,1.31,1.75,glass("829097"),.07)
        m.box(x,y,18.12,u,v,.13,zinc)
        m.prism(rectangle(x,y,u-.13,v-.13),18.25,18.60,glass("526674"),
                roof=rectangle(x,y,u-1.31,v-1.31))
        if m.detail:
            for sign in (-1,1):
                m.box(x+sign*w/2,y,15.32,.052,1.05,2.18,iron)
                m.box(x+sign*(w/2+.04),y,15.53,.045,.88,1.86,glass("546570"))
            m.box(x,y,18.56,u-1.45,v-1.45,.04,iron)
    for x in (-3,3):
        m.box(x,-3.34,15.24,.1,4.10,1.82,iron)
        if m.detail:
            for j in range(10):
                m.box(x,-3.34,15.32+j*.17,.14,4.1,.05,"5c524d")
    for x in (-4.15,1.85):
        m.box(x,-1.29,15.24,2.32,.1,1.82,iron)
    if m.detail:
        # Alternating deck tiles, seating and the small equipment cluster.
        for j in range(6):
            for k in range(12):
                if (j+k)%2:
                    m.quad(*[(*p,15.266) for p in rectangle(-8.04+k*1.2,-.52+j*1.,1.16,.96)],"aaa39a")
        for x in (-6.8,-2.2,2.4):
            m.box(x,4.86,15.28,2.44,.68,.37,"665950")
            m.box(x,5.13,15.65,2.44,.14,.44,"746357")
            m.box(x,3.45,15.28,1.31,.72,.44,"544944")
        for x in (5.75,6.8,7.85):
            m.box(x,.58,15.24,.81,.65,.54,zinc)
            m.column(x,.58,15.78,.24,.05,iron,10)


def build(m):
    m.prism(plan,0,15.24,clay,cap="a19b95")
    front=m.wall(plan[0],plan[1])
    rear=m.wall(plan[2],plan[3])
    shops(m,front)
    for i in range(6):
        rear.panel(1.52+3*i,.25,2.18,2.93,iron)
        rear.panel(1.52+3*i,.38,2,2.65,glass("47565d"),.071)
    for back,wall in enumerate((front,rear)):
        for floor in range(3):
            for unit in range(3):
                for wide in (True,False):
                    c=unit*6.01+(1.73 if wide else 4.56)
                    apartment(m,wall,c,4.54+floor*3.45,wide,back)
        wall.box(9.02,14.96,18.02,.125,.14,brick("965b44"),.045)
        if m.detail:
            wall.box(9.02,15.16,18.02,.145,.08,clay,.05)
    roof(m)
