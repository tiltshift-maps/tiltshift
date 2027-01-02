from art import brick, glass, metal, room_window

PLACE = dict(name="L’Atelier — 446 Broadway", group="building",
             at=[-74.00077381, 40.72025736], angle=-122.90703,
             replace=[[0, 0, 2, 2]], frame=375, view=[0, -14.8, 11.8, 20.17, 39, 119])

F = -16.322
IVORY, EDGE, SHADE = "eeeae0", "fffaf0", "bcb9b3"
IRON = metal("d9dbd7")
BRICK = brick("987565")
SLATE = "50535b"


def escape(m):
    levels = (6.42, 11.48, 16.13, 20.45)
    for i, z in enumerate(levels):
        left, right = (-4.88 if i == 0 else -2.64), 2.64
        mid, width = (left+right)/2, right-left
        y = F-1.55
        m.box(mid, F-.765, z-.13, width, 1.57, .13, IRON)
        for dz in (1.02, .14):
            m.box(mid, y, z+dz, width, .069, .055, EDGE)
        count = 7 if not i else 5
        for j in range(count+1):
            x = left+.03+(width-.06)*j/count
            m.wire((x,y,z), (x,y,z+1.06), .033, IRON)
            if j in (0,count):
                m.wire((x,y,z+1.04), (x,F,z+1.04), .035, IRON)
                m.wire((x,y,z-.1), (x,F,z-.93), .043, IRON)
            if m.detail and j<count:
                for h,k in ((.17,1.04),(1.04,.17)):
                    m.wire((x,y,z+h), (x+(width-.06)/count,y,z+k), .018, EDGE)
        base = levels[i-1] if i else 3.72
        start, end = (-4.35,-2.15) if not i else (-1.56,2.32)
        for off in (.49,1.25):
            a,b = (start,F-off,base),(end,F-off,z)
            m.beam(a,b,.075,IRON,4)
            m.wire((*a[:2],base+.84), (*b[:2],z+.84),.032,EDGE)
            for u in (0,.5,1):
                x,h = start+(end-start)*u, base+(z-base)*u
                m.wire((x,F-off,h),(x,F-off,h+.84),.025,IRON)
        n = 12 if not i else 21
        for j in range(1,n):
            x,h = start+(end-start)*j/n, base+(z-base)*j/n
            if m.detail:
                m.box(x,F-.87,h-.027,.205,.78,.054,IRON)
            else:
                m.wire((x,F-.49,h),(x,F-1.25,h),.04,IRON)
    for x in (-2.51,-1.9):
        m.wire((x,F-1.53,20.45),(x,F-1.53,26.33),.036,EDGE)
        m.wire((x,F-1.53,26.33),(x,F,25.36),.036,IRON)
    for j in range(17):
        h = 20.73+j*.33
        m.wire((-2.51,F-1.53,h),(-1.9,F-1.53,h),.022,IRON)


def broadway(m):
    def relief(x,z,w,h,out,paint=IVORY):
        assert min(w,h,out)>0
        if out in (.071, .108) or (not m.detail and out in (.136,.18)):
            y = F-out
            m.quad((x-w/2,y,z),(x+w/2,y,z),(x+w/2,y,z+h),(x-w/2,y,z+h),paint)
        else:
            m.box(x,F-out/2,z,w,out,h,paint)

    relief(0,0,14.97,25.04,.035,"d1ccc3")
    # Deep shop transoms and progressively shorter sash above.
    for floor,(base,head) in enumerate(((0,5.39),(6.53,10.48),(11.6,15.15),
                                        (16.26,19.54),(20.58,23.15))):
        for bay in range(6):
            x = (bay-2.5)*2.18
            door = not floor and bay in (0,1,5)
            sill = base if floor else (.12 if door else .79)
            h = head-sill
            pane = room_window(("43575e","627a86","748b93")[(floor+bay)%3],x,F,sill)
            relief(x,sill,1.75,h,.071,pane)
            cross = sill+h*.51 if floor else 3.97
            relief(x,cross,1.81,.09 if floor else .18,.136,EDGE)
            if door:
                relief(x,sill,.13,cross-sill,.177)
                relief(x,sill,1.76,.55,.15)
                if m.detail:
                    for dx in (-.105,.105):
                        relief(x+dx,1,.036,.6,.202,"5a5041")
            elif not floor:
                relief(x,0,1.85,.78,.16,SHADE)
                relief(x,.7,1.87,.095,.24)
            if m.detail:
                if floor:
                    relief(x,sill,.039,h,.108,IVORY)
                for dx in (-.906,.906):
                    relief(x+dx,sill,.062,h,.14,IVORY)
                relief(x,head,1.91,.105,.17,SHADE)
        for j in range(-3,4):
            x = 2.18*j
            foot = base if floor else 1.39
            if not floor:
                relief(x,0,.54,1.4,.33)
                relief(x,1.32,.61,.12,.38,EDGE)
            m.column(x,F-.117,foot,.235,head-foot,IVORY,8 if m.detail else 5,
                     upper=.195,cap=False)
            relief(x,head-.08,.58,.21,.39,EDGE)
            if m.detail:
                m.column(x,F-.117,head-.35,.2,.27,SHADE,8,upper=.306)
                relief(x,head-.28,.14,.23,.44,EDGE)
                for dz in ((.04,) if floor else (.04,1.18,1.31)):
                    m.column(x,F-.117,foot+dz,.258,.068,EDGE,8,cap=False)
        for x in (-7.105,7.105):
            relief(x,base,.72,head-base+.19,.27)
            if m.detail:
                n = round((head-base)/.34)
                for j in range(n):
                    relief(x,base+j*(head-base)/n,.675,(head-base)/n-.05,.338,EDGE)
        if floor < 4:
            z = (6.42,11.48,16.13,20.45)[floor]
            relief(0,head+.15,14.91,z-head-.27,.24)
            relief(0,z-.14,14.94,.14,.52,EDGE)
            if m.detail:
                relief(0,z-.29,14.9,.114,.39,SHADE)
                relief(0,z+.025,14.87,.068,.31)
    relief(0,23.32,14.9,1.39,.265,IVORY)
    relief(0,23.39,14.94,.15,.44,EDGE)
    for j in range(-3,4):
        x = j*2.18 if abs(j)<3 else j*2.35
        relief(x,23.48,.28,1.35,.56)
        relief(x,24.38,.4,.37,.74,EDGE)
        if abs(j)==3:
            relief(x,24.76,.49,.79,.68)
            m.column(x,F-.4,25.55,.23,.24,EDGE,8,upper=.09)
        if m.detail and j<3:
            relief((j+.5)*2.18,23.71,1.62,.69,.29,"dad6ce")
    for z,d,h,col in ((24.68,.62,.18,SHADE),(24.86,.87,.23,EDGE),(25.09,.74,.11,IVORY)):
        relief(0,z,14.96,h,d,col)
    escape(m)


def roof(m):
    z = 25.04
    for x in (-7.33,7.33):
        m.box(x,0,z,.24,32.63,.42,"bbb4a8")
    m.box(0,16.18,z,14.4,.24,.42,"bbb4a8")
    # Terrace and three pyramidal lights along the opposite side.
    m.box(-2.93,-4.3,z,4.74,14.1,.16,"bc9778")
    m.box(-4.17,-.62,z+.16,2.06,4.2,2.34,"89837e",top=SLATE)
    for y in (-7.9,-1.45,5.1):
        m.box(3.04,y,z,2.54,2.54,.28,"343f49")
        m.column(3.04,y,z+.28,1.6,.82,glass("517989"),4,upper=0,phase=.785398)
        if m.detail:
            for dx in (-1.13,1.13):
                for dy in (-1.13,1.13):
                    m.wire((3.04+dx,y+dy,z+.28),(3.04,y,z+1.1),.04,SLATE)
    m.box(-3.6,10.81,z,4,3.75,2.84,"948d85",top="c3c1b7")
    m.box(-3.6,10.81,z+2.84,4.16,3.91,.13,SLATE)
    for x,y,n in ((-4.4,6.75,2),(-.22,9,3),(4.6,10.1,2)):
        for j in range(n):
            b = y+j*1.54
            m.box(x,b,z,1.58,1.32,.94,"919497",top="cecdc5")
            if m.detail:
                m.column(x,b,z+.94,.5,.09,"39424a",10)
                m.column(x,b,z+1.03,.13,.05,"939595",8)
    if m.detail:
        for j in range(23):
            m.wire((-5.28,-11+j*.59,z+.17),(-.6,-11+j*.59,z+.17),.013,"91745b")
        for x in (-3.9,-2.3):
            for y in (-8,-5.7):
                m.column(x,y,z+.16,.08,.73,IRON,6)
                m.column(x,y,z+.89,.47,.07,"e6d4b6",8)


def build(m):
    m.prism([(-7.503,F),(7.485,F),(7.494,16.322),(-7.507,16.322)],
            0,25.04,BRICK,cap=SLATE)
    # Close only the void up to the offset city's lower south wall.
    m.prism([(7.486,-14.60),(8.192,-14.60),(8.178,16.31),(7.494,16.31)],
            0,21.89,BRICK,cap="827870")
    broadway(m)
    for z in (1.1,6.84,11.9,16.54,20.85):
        for j in range(6):
            x = (j-2.5)*2.25
            h = min(3.13,23.58-z)
            m.quad((x+.66,16.36,z),(x-.66,16.36,z),(x-.66,16.36,z+h),
                   (x+.66,16.36,z+h),room_window("506671",x,16.32,z))
            if m.detail:
                m.box(x,16.37,z+h*.54,1.34,.058,.095,SLATE)
                m.box(x,16.414,z-.14,1.58,.19,.14,"c1ac94")
                m.box(x,16.39,z+h,1.53,.15,.21,"865848")
    roof(m)
