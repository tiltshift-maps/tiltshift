"""Former American Lithographic Company building, Manhattan."""
from art import brick, glass, metal, room_window

W, E, S, N = -33.49, 28.417, -23.235, 17.386
PLAN = [(W,-12.081), (-13.506,-12.081), (-13.506,-10.36),
        (2.301,-10.36), (2.301,S), (E,S), (E,N), (W,N)]
PLACE = dict(name="230 Park Avenue South", group="building",
             at=[-73.98874565,40.73772436], angle=-29.16,
             view=[11,2,26,18.39,57,-82], frame=402, replace=[[0,0,3,3]],
             buildingCut=[[(W,-9.87),(-32.88,-9.87),(-32.88,16.65),(W,16.65)]])

buff = brick("c4ab92")
cream, sand, umber = "eddbc1", "cfb79c", "816854"
copper, shade = metal("53847a"), "2d4949"
sash = metal("383e43")
roof, duct = "d1cbbf", metal("939da1")


def frontage(m, wall, avenue):
    # Narrow service stack at the southern party wall.
    count = 6 if avenue else 9
    pitch = (wall.length-.94)/(count-.32 if avenue else count)
    bounds = [.47+i*pitch-(.32*pitch if avenue and i else 0) for i in range(count+1)]
    mid = wall.length/2
    for z,h,d,color in [(9.03,.56,.48,sand),(13.15,.46,.42,cream),
                        (28.44,.54,.49,sand),(43.94,.48,.45,cream),
                        (51.12,.65,1.24,shade),(51.77,.77,1.39,copper)]:
        wall.box(mid,z,wall.length,d+.12,h,color,(d-.12)/2)
        if m.detail:
            wall.box(mid,z+h-.13,wall.length-.04,d+.24,.13,
                     cream if z<50 else "82aa92",d/2)
    if m.detail:
        for i in range(count*6):
            wall.box((i+.5)*wall.length/(count*6),50.73,.33,1.05,.39,copper,.47)

    for i,s in enumerate(bounds):
        width = .86 if i in (0,count) else 1.2
        wall.box(s,0,width,.49,8.86,buff,.19)
        wall.box(s,.02,width+.06,.57,1.62,sand,.22)
        wall.box(s,8.52,width+.13,.65,.49,cream,.24)
        if m.detail:
            for j in range(6):
                wall.panel(s,1.91+j*1.08,width,.14,cream,.47)
            wall.box(s,13.64,width-.17,.31,14.72,buff,.11)
            for j in range(16):
                wall.panel(s,14+j*.89,width-.17,.095,sand,.31)
            for z in (28,43.46,50.32):
                wall.box(s,z,width-.05,.55,.43,cream,.2)
            for dx in (-.21,.21):
                wall.box(s+dx,50.12,.22,1.25,.97,copper,.56)

    for i,(a,b) in enumerate(zip(bounds,bounds[1:])):
        s = (a+b)/2
        span = b-a-1.22
        n = 2 if avenue and not i else 3
        step = span/n
        door = not avenue and i==3
        wall.panel(s,.12,span,5.17,glass("293e49"),.08)
        wall.panel(s,3.05,span,.62,sash,.14)
        if m.detail:
            for k in range(1,4):
                wall.panel(s+span*(k/4-.5),.13,.11,5.14,sash,.19)
            wall.box(s,5.31,span,.42,.24,cream,.16)
        if door:
            for dx in (-1,1):
                wall.box(s+dx*(span/2-.29),0,.56,1.18,9,sand,.52)
                wall.panel(s+dx*.89,.08,1.66,4.42,glass("527181"),.26)
            wall.box(s,4.65,span-.24,2.65,.35,shade,1.26)
            wall.box(s,9.63,span+1.45,1.52,.42,cream,.69)
        for floor in range(1,13):
            z = 5.92+(floor-1)*3.85
            attic = floor==12
            h = 2.98 if attic else 2.69
            if m.detail:
                if not attic:
                    wall.panel(s,z-.08,span+.08,h+.16,umber,.04)
                    wall.panel(s,z+h+.09,span+.1,.19,sand,.09)
                wall.panel(s,z-.26,span+.16,.17,cream,.15)
                for k in range(1,n):
                    u = s+step*(k-n/2)
                    wall.panel(u,z,.29,h,cream,.16)
                    wall.panel(u,z+h-.29,.48,.29,sand,.2)
            for k in range(n):
                u = s+(k-(n-1)/2)*step
                color = room_window(("587481","648391","476675")[(i+k+floor)%3],
                                    *wall.pt(u,z))
                if attic:
                    if m.detail:
                        wall.arch(u,z-.07,step-.1,h+.23,cream,.055,7)
                    wall.arch(u,z,step-.4,h,color,.11,6 if m.detail else 3)
                else:
                    wall.panel(u,z,step-.37,h,color,.1)
                if m.detail:
                    wall.panel(u,z+.68,step-.37,.093,sash,.14)


def plant(m):
    # Surveyed high western roof with the return towards the tank.
    upper = [(W,-12.081),(-13.506,-12.081),(-13.506,-10.36),
             (2.301,-10.36),(2.301,-1.2),(3.47,-1.2),(3.47,8.52),
             (-16.25,8.52),(-16.25,2.55),(-21.67,2.55),(-21.67,1.46),
             (-29.06,1.46),(-29.06,5.91),(W,5.91)]
    m.prism(upper,52.4,57.3,brick("947966"),roof)
    m.box(11.23,S+1.58,52.4,17.8,3.16,3,"a28c78",top=roof,bottom=False)
    # Cooling decks, vents and the two banks of smaller condensers.
    for x,y,w,d,z,h,n in [(-10,-6,8,4.5,57.3,1.5,2),(-10,-1,8,4.4,57.3,1.5,1),
                          (12,2,12,3.4,52.4,3,7),(12,-10,15,5,52.4,3.5,4),
                          (-24,-6,12,3,57.3,1.2,5)]:
        m.box(x,y,z,w,d,h,duct,top="bec4c2",bottom=False)
        for j in range(n):
            u = x+w*((j+.5)/n-.5)
            r = min(w/n,d)*.43
            m.column(u,y,z+h,r,.16,shade,10 if m.detail else 6)
            if m.detail:
                for k in range(3):
                    m.box(u,y,z+h+.16,1.85*r,.13,.085,duct,k*1.047,bottom=False)
    m.box(-2,-6,57.3,4,4,1.2,umber,bottom=False)
    m.column(-2,-6,58.5,1.92,4.1,"997459",14,cap=False)
    m.column(-2,-6,62.6,1.92,.91,"766453",14,upper=0)
    if m.detail:
        for j in range(4):
            m.column(-2,-6,58.86+j*1.1,1.96,.092,sash,14)
        for x,y,w,d in [(23,-2,.5,31),(15,13,15,.5),(-5,12,13,1),(-23,12,8,1)]:
            m.box(x,y,52.4,w,d,.44,duct,bottom=False)


def build(m):
    m.prism(PLAN,0,52.4,buff,roof)
    frontage(m,m.wall((E,S),(E,N)),True)
    frontage(m,m.wall((E,N),(W,N)),False)
    for z,h,d,c in [(51.12,.65,1.24,shade),(51.77,.77,1.39,copper)]:
        m.box(E+d/2,N+d/2,z,d,d,h,c)
    # Court windows and the exposed upper west end above the lower neighbor.
    for a,b,count,start in [(PLAN[0],PLAN[1],7,1),(PLAN[2],PLAN[3],6,1),
                            (PLAN[3],PLAN[4],4,1),(PLAN[7],PLAN[0],10,9)]:
        wall = m.wall(a,b)
        for i in range(count):
            s = wall.length*(i+.5)/count
            for j in range(start,13):
                z = 5.92+(j-1)*3.85
                wall.panel(s,z,1.46,2.45,room_window("445560",*wall.pt(s,z)),.08)
                if m.detail:
                    wall.panel(s,z-.16,1.67,.16,sand,.11)
                    wall.panel(s,z+1.15,1.46,.09,sash,.12)
    plant(m)
