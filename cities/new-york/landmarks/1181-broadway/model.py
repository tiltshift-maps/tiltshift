"""Baudouine Building. Street edges run from Broadway around to West 28th."""
from art import brick, ashlar, metal, room_window, glass

A = (10.1673, -7.1763)
B = (11.4186, -.4943)
C = (10.6168, .9006)
D = (-5.247, 9.6882)
E = (-11.3268, -1.2852)
F = (-9.4602, -2.3192)
G = (-10.5659, -4.3149)
bend = [B, (11.4274,-.367), (11.397,-.083), (11.3301,.1278),
        (11.2321,.3217), (11.1053,.5003), (10.8925,.7139), C]
plan = [A, *bend, D, E, F, G]
PLACE = dict(name="Baudouine Building", at=[-73.98900662,40.74525583],
             group="building", angle=0, view=[3,1,29,19.17,54,-155], frame=320,
             replace=[[0,0,2,2]],
             buildingCut=[[(-10.939,-.588),(-10.456,-.871),(-5.144,8.755),(-5.618,9.017)]])

cream = "dac7a6"
stone = "b59d81"
shade = "89725e"
ledge = "ebd9b9"
iron = metal("584f49")
bronze = metal("77614c")
roof = "a29b90"
common = brick("9e6950")


def build(m):
    broad, cross = m.wall(A,B), m.wall(C,D)
    street = (broad, cross)
    m.prism(plan, 0, 44.8, common, cap=roof)
    # Continuous street skin and mouldings with a rounded return.
    def course(z,h,d,paint):
        inset = .045 + d * .45
        outer = [broad.xy(inset,d)]
        for x,y in bend:
            dx,dy = x-10.12, y+.26
            r = (dx*dx+dy*dy)**.5
            outer.append((x+d*dx/r,y+d*dy/r))
        outer.append(cross.xy(cross.length-inset,d))
        m.prism(outer+[cross.xy(cross.length-inset,-inset),cross.xy(0,-inset),
                       broad.xy(broad.length,-inset),broad.xy(inset,-inset)],
                z,z+h,paint,bottom=True)

    course(0,4.7,.06,iron)
    course(4.94,12.51,.07,ashlar("b19a80"))
    course(18.52,21.31,.065,brick("d6c3a5"))
    course(40.87,3.23,.08,ashlar("cab595"))
    for z,h,d,p in [(4.7,.24,.32,bronze),(17.45,.76,.29,shade),
                    (18.21,.31,.58,cream),(39.83,.85,.24,shade),
                    (40.68,.19,.35,ledge),(44.1,.48,.28,shade),
                    (44.58,.32,.55,cream)]:
        course(z,h,d,p)

    def lights(w,s,z,width,h,n):
        w.box(s,z-.08,width+.16,.21,h+.16,iron,.08)
        step = width/n
        for j in range(n):
            u = s+(j-(n-1)/2)*step
            color = room_window("455765",*w.pt(u,z))
            w.panel(u,z,step-.08,h,color,.20)
            if m.detail:
                w.panel(u,z+h*.51,step-.07,.085,iron,.23)
        if m.detail:
            w.box(s,z-.17,width+.32,.37,.13,stone,.14)
            w.box(s,z+h+.07,width+.25,.31,.12,shade,.12)

    for w in street:
        front = w is broad
        L = w.length
        count = 1 if front else 4
        pitch = L/count
        for j in range(count):
            s = (j+.5)*pitch
            # Dark fascia over shuttered display openings, narrow entry at west.
            w.box(s,3.18,pitch-.09,.24,1.36,bronze,.09)
            w.panel(s,3.31,pitch-.28,1.05,"403e3a",.23)
            door = not front and j==3
            parts = 3 if front else 2
            for k in range(parts):
                width = (pitch-.41)/parts
                u = s+(k-(parts-1)/2)*width
                w.box(u,.09,width-.09,.2,3.02,glass("36474a") if door else metal("787772"),.065)
                if m.detail:
                    if door:
                        w.box(u,1.05,.075,.19,.76,cream,.2)
                    else:
                        for t in range(11):
                            w.panel(u,.24+t*.25,width-.12,.048,"565655",.19)
            width = pitch-1.29
            for z in (5.23,9.38,13.53):
                lights(w,s,z,width,3.18,3 if front else 2)
                if z<13:
                    w.box(s,z+3.39,width+.08,.25,.53,bronze,.09)
                    if m.detail:
                        w.panel(s,z+3.47,width-.37,.36,stone,.24)
        for j in range(count+1):
            s = min(L-.29,max(.29,pitch*j))
            width = .57 if j in (0,count) else 1.05
            w.box(s,4.97,width,.26,12.45,stone,.105)
            if m.detail:
                for k in range(24):
                    w.box(s,5.02+k*.515,width-.025,.15,.45,cream,.24)
        centers = [1.22,3.4,5.58] if front else [1.05,2.96,5.18,7.31,9.65,11.66,14.03,16.42]
        for i,s in enumerate(centers):
            ornate = front or i<2
            width = 1.21 if ornate else (1.06 if i in (2,7) else 1.31)
            for floor in range(6):
                z = 18.86+4.47*floor if floor<5 else 41.14
                h = 2.77 if floor<5 else 2.46
                lights(w,s,z,width,h,1)
                if m.detail and ornate:
                    y = z+h+.2
                    if floor<5:
                        w.box(s,y,.34,.31,.44,shade,.16)
                        for a in (-1,1):
                            m.tri(w.pt(s,y+.77,.35),w.pt(s+a*.32,y+.17,.31),
                                  w.pt(s,y,.44),cream)
                    else:
                        for k in range(-2,3):
                            w.box(s+k*.32,y,.28,.22,.31,cream,.12)
        for s in ([.21,L-.21] if front else [.2,4.16]):
            w.box(s,18.56,.38,.24,21.22,stone,.09)
            if m.detail:
                for j in range(36):
                    w.box(s,18.64+j*.585,.39+.18*(j%2),.13,.53,cream,.22)
        if m.detail:
            for j in range(round(L/.55)):
                s = (j+.5)*L/round(L/.55)
                for z in (17.84,44.22):
                    w.box(s,z,.23,.43,.32,stone,.24)
                w.panel(s,40.07,.27,.31,cream,.26)

    cross.box(10.64,30.91,9.64,.42,.79,shade,.15)
    cross.box(10.64,31.7,9.93,.54,.16,cream,.18)

    def gable(w,s,z,width,rise):
        left,right = s-width/2,s+width/2
        w.box(s,z-.24,width+.22,.68,.27,ledge,.24)
        for depth,paint in ((-.11,stone),(.42,shade)):
            m.tri(w.pt(left,z,depth),w.pt(right,z,depth),w.pt(s,z+rise,depth),paint)
        for end in (left,right):
            m.quad(w.pt(end,z,-.11),w.pt(end,z,.42),
                   w.pt(s,z+rise,.42),w.pt(s,z+rise,-.11),cream)
            m.beam(w.pt(end,z,.43),w.pt(s,z+rise,.43),.125,ledge,6)
        if m.detail:
            for j in range(-2,3):
                u = s+j*width*.119
                w.box(u,z+.15,.41,.16,(rise-.5)*(.71-.21*abs(j)),stone,.45)
            m.column(*w.xy(s,.26),z+rise-.14,.17,.4,bronze,8,upper=.09)

    gable(cross,10.58,44.99,9.55,2.14)
    # Roof levels follow the city planes, registered back to the lot lines.
    pavilion = [A,*bend,cross.xy(5.72),(2.36,-2.50),(4.68,-2.82),(4.19,-6.35)]
    m.prism(pavilion,44.8,50.44,brick("bda98a"),cap=cream)
    m.prism(pavilion,50.44,51.4,cream,
            roof=[(7+.25*(x-7),-2+.25*(y+2)) for x,y in pavilion])
    # Low balustrade across the three Broadway lights.
    for i in range(10):
        broad.box(.61+i*.62,45.36,.075,.08,.53,bronze,.36)
    broad.box(3.4,45.85,5.72,.11,.09,cream,.36)
    if m.detail:
        for i in range(9):
            for side in (-1,1):
                m.beam(broad.pt(.92+i*.62-side*.31,45.38,.36),
                       broad.pt(.92+i*.62+side*.31,45.86,.36),.024,bronze,4)
    for w,n,L in [(broad,3,broad.length),(cross,1,5.65)]:
        w.box(L/2,44.9,L,.67,.48,stone,.21)
        w.box(L/2,49.85,L,.7,.58,stone,.19)
        for j in range(n):
            s = L/2+(j-(n-1)/2)*1.89
            lights(w,s,45.61,1.68 if n==3 else 2.13,3.41,1)
        for sign in (-1,1):
            w.box(L/2+sign*(L/2-.34),45.38,.65,.62,4.47,cream,.21)
        for off in ([-2.76,-.94,.94,2.76] if n==3 else [-1.39,1.39]):
            x,y = w.xy(L/2+off,.37)
            m.column(x,y,45.35,.31,.32,stone,10)
            m.column(x,y,45.67,.24,3.88,ledge,12,upper=.21)
            m.column(x,y,49.55,.35,.31,cream,10)
            if m.detail:
                for t in range(-2,3):
                    w.panel(L/2+off+t*.063,45.74,.025,3.72,stone,.605-.023*abs(t))
        gable(w,L/2,50.48,L,1.65)
    m.prism([(-9.45,-2.3),(-7.9,-3.2),(-6.5,-.5),(-7.9,1.4),
             (-4,7.6),(-5.32,8.35),(-10.56,-1.15)],44.8,47.9,common,cap=roof)
    m.prism([(-3.28,-5.31),(4.19,-6.35),(4.68,-2.82),(-1.25,-1.26)],
            44.8,50.3,common,cap=roof)
    m.prism([(.5,-5.83),(4.19,-6.35),(4.68,-2.82),(.94,-2.32)],
            50.3,53.9,brick("896051"),cap="837772")
    m.prism([(-5.93,-4.95),(-3.28,-5.31),(-1.25,-1.26),(-5.46,-.68)],
            44.8,52.5,cream,cap="cec6b8")
    m.box(-5.62,7.39,47.9,.92,.86,4,stone,-.506)
    # Steel table and timber tank beside the high service house.
    x,y = -7.35,-2.64
    for dx in (-.73,.73):
        for dy in (-.73,.73):
            m.box(x+dx,y+dy,44.8,.17,.17,4.5,iron)
    m.box(x,y,49.3,2.52,2.52,.28,iron)
    m.column(x,y,49.58,1.24,3.65,"997456",16)
    m.column(x,y,53.23,1.24,.61,"896450",16,upper=.07)
    for i in range(5 if m.detail else 2):
        m.column(x,y,49.8+i*(.8 if m.detail else 3.2),1.265,.07,iron,16)
    deck = [(-7.9,1.4),(-6.5,-.5),(-1.25,-1.26),(2.36,-2.5),(5.11,2.49),
            (-.63,5.62),(-2.88,1.56),(-6.32,3.5),(-4,7.6)]
    m.prism(deck,44.8,47.9,brick("91705d"),cap="bdb6a8")
    for a,b in [(deck[4],deck[5]),(deck[5],deck[6])]:
        w = m.wall(a,b)
        lights(w,w.length/2,45.2,w.length-.78,2.1,3)
        count = 6 if m.detail else 3
        for i in range(count+1):
            w.box(i*w.length/count,47.87,.07,.08,1,iron,-.09)
        for z in ([48.4,48.84] if m.detail else [48.84]):
            w.box(w.length/2,z,w.length,.075,.065,iron,-.09)
