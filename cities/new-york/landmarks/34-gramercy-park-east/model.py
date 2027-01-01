from math import pi
from art import ashlar, brick, circle, glass, metal, room_window, shingle, warm

PLACE = dict(name="The Gramercy", at=[-73.98494538, 40.73737481], angle=-28.97,
             group="building", replace=[[0, 0, 3, 3]], view=[-6, -3, 20, 19.17, 49, 94])

# Clockwise from the north wall, with the neighbours' registered party lines.
PLAN = [(-9.48,5.41), (-7.09,4.68), (3.25,4.68), (3.25,19.18),
        (8.32,19.18), (8.31,12.75), (10.97,12.75), (10.97,19.18),
        (16.56,19.18), (16.56,14.74), (16.59,8.11), (16.58,-.90),
        (16.55,-4.2), (16.59,-12.42), (10.99,-12.42), (10.99,-7.76),
        (10.28,-6.45), (10.27,-1.5), (11.14,-.32), (8.37,-.33),
        (8.76,-1.5), (8.77,-6.45), (8.29,-7.75), (8.29,-11.97),
        (-21.35,-11.97), (-21.36,-5.80), (-16.85,-5.81), (-15.89,-4.54),
        (-15.24,-4.55), (-15.25,-1.67), (-15.89,-1.67), (-16.84,-.77),
        (-21.36,-.77), (-21.36,5.42), (-12.64,5.42), (-9.48,6.15)]
RED = brick("ab5640")
STONE = ashlar("a5725e")
RIM, CLAY, SHADE = "ce9273", "99503e", "683832"
SLATE, COPPER = shingle("44515d"), metal("84b1a1")
IRON = metal("373338")
FLOORS = [0, 4.8, 8.9, 12.6, 16.2, 19.8, 23.4, 27.0, 30.7, 34.2]


def build(m):
    def openings(w, positions, street=True, first=0, width=1.16, pointed=False):
        for i in range(first,9):
            z = FLOORS[i] + (1.13 if i == 0 else .68)
            h = (2.83,2.64,2.28,2.21,2.19,2.19,2.19,2.26,2.22)[i]
            for s in positions:
                pane = room_window("38505b" if street else "4a5960", *w.pt(s,z))
                if m.detail and street:
                    w.panel(s,z-.10,width+.24,h+.24,SHADE,.04)
                    w.panel(s,z-.18,width+.43,.16,RIM,.08)
                    w.panel(s,z+h+.12,width+.33,.16,RIM if i<3 else CLAY,.07)
                    w.panel(s,z+h*.59,width,.082,IRON,.14)
                if m.detail and not street:
                    w.panel(s,z-.12,width+.28,.14,"c39174",.09)
                    w.panel(s,z+h*.60,width,.068,IRON,.14)
                if pointed and i==1:
                    w.panel(s,z,width,h-.42,pane,.105)
                    m.tri(w.pt(s-width/2,z+h-.42,.105),w.pt(s+width/2,z+h-.42,.105),
                          w.pt(s,z+h+.05,.105),pane)
                    if m.detail:
                        for sign in (-1,1):
                            m.beam(w.pt(s+sign*.83,z+h-.38,.16),w.pt(s,z+h+.4,.16),.085,RIM,4)
                else:
                    w.panel(s,z,width,h,pane,.105)

    def belts(w, out=0):
        for z in (4.8,8.9,16.2,27,34.2):
            w.box(w.length/2,z-.28,w.length+.04,.34,.28,RIM if z!=16.2 else CLAY,out)
            if m.detail:
                w.panel(w.length/2,z-.56,w.length,.27,SHADE if z==16.2 else CLAY,.075+out)
                w.box(w.length/2,z,w.length+.08,.44,.085,CLAY,out)
        if m.detail:
            for z in (12.6,19.8,23.4,30.7):
                w.panel(w.length/2,z-.21,w.length,.23,RIM,.035+out)
            for k in range(int(w.length/.53)):
                w.box(.26+k*.53,33.34,.18,.31,.56,RIM,.075+out)

    ring = PLAN[::-1]
    m.prism(ring,0,8.9,STONE,False)
    m.prism(ring,8.9,34.2,RED,False)
    # Street mansards recede to a flat service roof. Lower the entrance return.
    upper = list(PLAN)
    for k in (24,25,32,33):
        upper[k] = (-20.48,upper[k][1])
    for k in (13,14,23,24):
        upper[k] = (upper[k][0],upper[k][1]+.83)
    upper[28:30] = [(-11.45,-4.55),(-11.45,-1.67)]
    for k in range(len(PLAN)):
        a,b = PLAN[(k+1)%len(PLAN)],PLAN[k]
        c,d = upper[k],upper[(k+1)%len(PLAN)]
        if k==28:
            m.quad((*a,34.2),(*b,34.2),(*c,34.2),(*d,34.2),"837970")
            a,b=d,c
        m.quad((*a,34.2),(*b,34.2),(*c,37.3),(*d,37.3),
               SLATE if k in (13,23,24,32) else RED)
    m.cap(upper[::-1],37.3,"918982")

    # Rear fork, party wall above the lower roofs and both light wells.
    for k,n,start in [(1,4,0),(2,5,0),(3,2,0),(4,2,0),(6,2,0),(7,2,0),
                      (8,2,0),(9,2,3),(10,3,0),(11,1,3),(12,3,4),
                      (16,2,0),(20,2,0),(25,2,2),(31,2,2),(28,1,2)]:
        w=m.wall(PLAN[k+1],PLAN[k])
        openings(w,[w.length*(j+.5)/n for j in range(n)],False,start,.98)
        if k in (2,3,7,8,9,10,11,12):
            for j in range(n):
                s=w.length*(j+.5)/n
                w.panel(s,34.97,.84,1.53,room_window("454854",*w.pt(s,34.97)),.09)
            if m.detail:
                w.box(w.length/2,33.91,w.length,.23,.21,CLAY)
        if m.detail and k not in (25,31,28):
            w.box(w.length/2,37.3,w.length,.19,.34,"ac8771",-.1)

    def dormer(w,s):
        w.box(s,34.31,1.58,.88,2.41,CLAY,-.37)
        w.panel(s,34.58,1.04,1.82,room_window("38434b",*w.pt(s,34.58)),.12)
        w.box(s,36.63,1.84,1.05,.19,RIM,-.36)

    # Tenth storey and three paired projecting pavilions on East 20th.
    for k,slots in [(23,[2.56,11.15,13.14,20.66]),(13,[2.75])]:
        w=m.wall(PLAN[k+1],PLAN[k])
        openings(w,slots)
        belts(w)
        for s in ([2.56,12.2,20.66] if k==23 else [2.75]):
            dormer(w,s)
    for x in (-14.68,-4.47,4.28):
        m.box(x,-12.36,0,4.62,.94,8.9,STONE,top=False)
        m.box(x,-12.36,8.9,4.62,.94,26.47,RED)
        w=m.wall((x-2.31,-12.83),(x+2.31,-12.83))
        openings(w,[1.44,3.18])
        belts(w)
        for j in (-1,1):
            if m.detail:
                w.box(2.31+j*2.1,8.9,.35,.15,25,brick("bc6344"),.04)
            m.beam((x+j*2.63,-13.07,35.26),(x,-13.07,37.63),.16,RIM,4)
        for y in (-13.02,-11.44):
            m.tri((x-2.46,y,35.21),(x+2.46,y,35.21),(x,y,37.58),CLAY)
        for j in (-1,1):
            m.quad((x+j*2.46,-13.02,35.21),(x+j*2.46,-11.44,35.21),
                   (x,-11.44,37.58),(x,-13.02,37.58),SLATE)
        m.box(x,-12.32,35.1,5.15,1.63,.24,RIM)
        m.quad((x,-13.08,35.6),(x+.39,-13.08,36.04),
               (x,-13.08,36.48),(x-.39,-13.08,36.04),COPPER)

    # Park front. The north oriel continues another storey above the eaves.
    for k,s,y,high in [(32,2.38,.44,True),(24,4.25,-6.96,False)]:
        w=m.wall(PLAN[k+1],PLAN[k])
        openings(w,[s],width=1.64)
        belts(w)
        dormer(w,s)
        w.box(s,30.45,3.95,.72,.18,SHADE,.23)
        cx=-21.05
        shape=circle(cx,y,1.77,8,pi/8)
        m.prism(shape,0,8.9,STONE,False)
        m.prism(shape,8.9,34.2,RED,False)
        for j in (2,3,4):
            face=m.wall(shape[j],shape[j+1])
            if j==3 or (j==2)==high:
                openings(face,[face.length/2],first=0 if j==3 else 2,width=.88,pointed=True)
            belts(face)
        z=37.83 if high else 34.2
        if high:
            m.prism(shape,34.2,z,RED,False)
            for j in (2,3,4):
                face=m.wall(shape[j],shape[j+1])
                face.panel(face.length/2,34.87,.58,1.69,glass("313946"),.07)
        for dz,r,h,color in [(-.77,1.85,.37,CLAY),(-.4,1.96,.28,RIM),(-.12,2.06,.19,SHADE)]:
            m.column(cx,y,z+dz,r,h,color,8,phase=pi/8)
        apex=z+(4.54 if high else 3.31)
        m.column(cx,y,z+.07,2.02,apex-z-.07,SLATE,8,upper=.05,phase=pi/8)
        for a,b in circle(cx,y,2.03,8,pi/8):
            m.beam((a,b,z+.08),(cx,y,apex),.078,COPPER,4)
        m.column(cx,y,apex-.12,.16,.57,COPPER,6,upper=.018)

    # Portico bridges the recessed court only at the base.
    m.box(-18.37,-3.29,0,6.35,5.03,8.68,STONE)
    door=m.wall((-21.545,-.775),(-21.545,-5.805))
    door.arch(2.515,1,2.71,3.83,SHADE,.07)
    door.arch(2.515,1,2.29,3.57,glass("30292a"),.12)
    for s in (1.84,3.19):
        door.panel(s,6.09,1.02,1.92,glass("373239"),.07)
    for i in range(6):
        m.box(-23.89+i*.33,-3.29,0,.35,2.83,(i+1)*.17,"b69682")
    m.box(-21.88,-3.29,0,.74,3,1.02,STONE)
    for side in (-1,1):
        for x,dist in [(-23,1.65),(-23,2.37),(-21.99,1.96)]:
            y=-3.29+side*dist
            m.box(x,y,0,.71,.71,1.31,STONE)
            m.column(x,y,1.31,.263,3.27,"d09270",8)
            m.column(x,y,4.58,.32,.39,RIM,8,upper=.48)
        if m.detail:
            y=-3.29+side*1.58
            m.beam((-24,y,.98),(-22.1,y,2.02),.052,IRON)
            m.column(-24,y,0,.085,2.31,IRON,6)
            m.column(-24,y,2.31,.18,.34,warm("ffd198"),6,upper=.26)
    m.box(-22.61,-3.29,4.94,2.48,5.68,1.06,STONE)
    m.box(-22.61,-3.29,6,2.77,5.99,.26,RIM)
    m.box(-23.48,-3.29,6.26,.44,4.98,.58,STONE)
    if m.detail:
        for i in range(16):
            m.box(-23.89,-5.92+i*.35,5.77,.18,.16,.23,RIM)

    # Surveyed mechanical houses and the tank in the lee of the north wing.
    for x,y,w,d,h in [(-3.71,-4.47,3.52,5.59,43.2),(2.08,-3.44,3.58,7.42,43),
                      (9.99,9.49,4.27,5.01,40.4)]:
        m.box(x,y,37.3,w,d,h-37.48,brick("916452"),top=False)
        m.box(x,y,h-.18,w+.23,d+.23,.18,"a49e95")
        if m.detail:
            m.box(x,y-d/2,h-1.98,w*.59,.14,1.17,IRON)
            for i in range(5):
                m.box(x,y-d/2-.08,h-1.94+.21*i,w*.57,.09,.07,"928985")
    m.column(5.68,2.58,37.3,1.19,1.47,IRON,10)
    m.column(5.68,2.58,38.77,1.51,3.14,"956b4c",12)
    m.column(5.68,2.58,41.91,1.62,.84,"735341",12,upper=.12)
    if m.detail:
        for z in (38.98,39.84,40.71,41.69):
            m.column(5.68,2.58,z,1.54,.083,IRON,12)
        for x,y in [(-17,3),(-17,-9),(-9,-8),(5.8,12),(13.5,13)]:
            m.box(x,y,37.3,2.09,3.28,.38,"756960")
            m.box(x,y,37.68,1.91,3.1,.09,glass("778e92"))
            for j in (-1,0,1):
                m.box(x,y+j*.8,37.77,2,.08,.08,"bdb3a5")
    for x in (-11.35,-1.26,6.85):
        m.box(x,-10.11,37.3,.98,1.45,1.64,RED)
        m.box(x,-10.11,38.94,1.15,1.64,.22,CLAY)
