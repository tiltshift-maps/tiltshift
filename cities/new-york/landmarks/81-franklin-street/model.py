"""Franklin Street looking across the iron shopfront, local +Y into the lot."""
from math import pi, sin, cos
from art import ashlar, brick, metal, glass, room_window

F = -14.366
PLACE = dict(name="81–83 Franklin Street", at=[-74.00471798, 40.71776834],
             angle=149.12935, group="building", view=[0, -12.6, 12.9, 20.28, 41, -175], frame=360,
             detail=52, replace=[[0, 0, 3, 3]],
             buildingCut=[[(6.95, -13.67), (7.609, -13.67),
                           (7.601, 14.36), (6.95, 14.36)]])

stone = "dfcbb2"
cream = "f2dec1"
shade = "ae9077"
iron = metal("33353a")
rim = metal("515258")
black = metal("24262b")
bays = [(i-2.5)*2.45 for i in range(6)]
sills = [6.27, 10.88, 15.12, 18.93]


def shop(m, w):
    w.panel(7.605, 0, 15.2, 5.52, iron)
    for z, d, h, color in [(0,.46,.43,black),(4.24,.24,.74,iron),
                           (4.98,.55,.36,iron),(5.34,.78,.16,rim)]:
        w.box(7.605,z,15.2,d,h,color,d/2)
    for i in range(7):
        x = (i-3)*2.45
        if i in (0,6):
            w.box(x+7.605,.43,.49,.51,4.55,iron,.27)
        else:
            m.column(x,F-.29,.43,.226,4.55,iron,12 if m.detail else 6,.19)
        if m.detail:
            for z,r,h in [(.43,.3,.15),(.58,.26,.09),(4.39,.235,.1),(4.83,.27,.15)]:
                m.column(x,F-.29,z,r,h,rim,10)
    for i,x in enumerate(bays):
        s = x+7.605
        door = i in (0,2,5)
        z = 1.16 if door else .65
        h = (2.88 if door else 4.15)-z
        tint = room_window("53626a",x,F,z)
        w.panel(s,z,1.75,h,tint,.09)
        if door:
            w.box(s,0,1.98,1,.16,rim,.53)
            w.box(s,.16,1.92,.73,.17,iron,.39)
            if not i:
                w.arch(s,3,1.72,.92,glass("465461"),.095)
                for j in range(1,6):
                    a = j*pi/6
                    m.beam(w.pt(s,3.06,.14),w.pt(s+.86*cos(a),3.06+.86*sin(a),.14),.04,iron)
            else:
                w.panel(s,3.06,1.74,1.09,glass("596770"),.09)
                if i == 2:
                    for sign in (-1,1):
                        m.beam(w.pt(s,3.41,.2),w.pt(s+sign*.93,3,.2),.075,rim)
            if m.detail:
                for sign in (-1,1):
                    m.beam(w.pt(s+sign*.78,.48,.13),w.pt(s-sign*.78,1.1,.13),.048,rim)
        if m.detail:
            for dx in (-.87,-.436,0,.436,.87):
                w.box(s+dx,z,.07,.08,4.16-z if i else h,iron,.14)
            for j in range(1,3 if door else 5):
                w.box(s,z+j*h/(3 if door else 5),1.76,.08,.063,rim,.14)
    if m.detail:
        for j in range(36):
            w.box(.43+j*.41,5.14,.14,.23,.15,rim,.56)


def street(m):
    w = m.wall((-7.605,F),(7.605,F))
    w.panel(7.605,5.48,15.2,18.12,ashlar("dfcdb8"),.022)
    shop(m,w)
    for floor,(z,h) in enumerate(zip(sills,[3.24,2.91,2.55,2.09])):
        w.box(7.605,z-.13,15.2,.13,.12,shade,.08)
        for i,x in enumerate(bays):
            s = x+7.605
            tint = room_window(("637682","536773","829096")[(floor+2*i)%3],x,F,z)
            w.panel(s,z-.04,1.54,h+.13,shade,.065)
            w.panel(s,z,1.32,h,tint,.105)
            w.panel(s,z+h*.47,1.37,.08,"473f3a",.145)
            w.box(s,z-.14,2.02,.4,.14,cream,.19)
            w.box(s,z+h+.08,1.93,.31,.22,stone,.16)
            w.box(s,z+h+.3,2.15,.45,.12,cream,.23)
            if m.detail:
                for side in (-1,1):
                    w.box(s+side*.824,z,.18,.23,h+.08,stone,.13)
                    w.box(s+side*.744,z,.055,.3,h+.08,cream,.16)
                    w.box(s+side*.8,z-.31,.21,.25,.17,shade,.135)
                w.box(s,z+h-.025,1.53,.26,.1,cream,.14)
                if floor == 0:
                    w.panel(s,5.55,1.7,.55,"806954",.075)
                    for k in range(-3,4):
                        u = x+k*.232
                        m.column(u,F-.17,5.55,.099,.26,stone,6,.052)
                        m.column(u,F-.17,5.81,.052,.32,cream,6,.102)
    for z,d,h,c in [(21.63,.26,.18,shade),(21.81,.43,.17,cream),
                    (22.03,.25,.57,stone),(22.6,.79,.19,shade),
                    (22.79,.94,.2,cream),(22.99,.68,.35,stone),(23.34,.81,.26,cream)]:
        w.box(7.605,z,15.2,d,h,c,d/2)
    for x in [-7.32,-4.9,-2.45,-.29,.29,2.45,4.9,7.32]:
        w.box(7.605+x,21.91,.36,.7,.91,stone,.39)
        w.box(7.605+x,22.43,.45,.81,.31,cream,.44)
        w.box(7.605+x,23.15,.41,.78,.51,cream,.46)
    if m.detail:
        for j in range(30):
            w.box(.51+.49*j,22.31,.19,.49,.29,cream,.32)

    # Grated platforms, narrow drop ladder and raking flights.
    for i,z in enumerate(sills):
        m.box(0,F-.83,z-.11,5.18,1.35,.11,black)
        for dz in (0,.96):
            m.box(0,F-1.47,z+dz,5.18,.071,.072,iron)
        for j in range(-10,11,1 if m.detail else 5):
            m.box(j*.255,F-1.47,z,.041,.055,1,black)
        for side in (-1,1):
            m.box(side*2.55,F-.84,z+.96,.063,1.3,.07,black)
            m.box(side*2.55,F-.24,z,.07,.07,1,black)
            if m.detail:
                m.beam((side*2.39,F-.19,z-.9),(side*2.39,F-1.39,z-.1),.044,iron)
        if i:
            for offset in (.47,1.15):
                m.beam((-1.32,F-offset,sills[i-1]),(.19,F-offset,z),.074,black)
            if m.detail:
                for k in range(12):
                    m.box(-1.32+1.51*k/12,F-.81,sills[i-1]+(z-sills[i-1])*k/12,
                          .21,.73,.048,iron)
    for x in (.16,.69):
        m.box(x,F-1.54,4.53,.049,.05,11.6,iron)
    if m.detail:
        for k in range(36):
            m.box(.425,F-1.54,4.55+.32*k,.56,.05,.04,iron)


def build(m):
    def span(a,b):
        def edge(y):
            return -.004*(y/14.366)
        return [(edge(a)-7.605,a),(edge(a)+7.605,a),
                (edge(b)+7.605,b),(edge(b)-7.605,b)]

    # Registered CityGML strips from street to rear court.
    for a,b,h,c in [(F,-12.48,23.6,"84796d"),(-12.48,6.21,26.6,"bcae96"),
                    (6.21,11.91,22.7,"c9b99f"),(11.91,14.366,9.9,"868281")]:
        m.prism(span(a,b),0,h,brick("ac7761"),c)
    street(m)
    # Rear loft windows, then the terrace doors of the set-back sixth floor.
    for y,zs,direction in [(14.366,[1,6.27],1),(11.91,sills[1:],1),
                            (6.21,[23.24],1),(-12.48,[23.73],-1)]:
        w = m.wall((7.605*direction,y),(-7.605*direction,y))
        for z in zs:
            for x in bays:
                s = x+7.605
                h = 2.38 if z>20 else 2.65
                w.panel(s,z-.08,1.94,h+.16,iron)
                w.panel(s,z,1.73,h,room_window("586973",*w.pt(s,z)),.08)
                if m.detail:
                    w.panel(s,z+h*.53,1.76,.083,iron,.12)
                    w.box(s,z-.16,2,.24,.15,"baa493",.13)
    for x in (-7.49,7.49):
        m.box(x,-3.135,26.6,.19,18.69,.31,shade,top=cream)
        m.box(x,9.06,22.7,.19,5.7,.73,stone)
    for y,z in [(-12.37,26.6),(6.1,26.6),(11.79,22.7)]:
        m.box(0,y,z,15,.16,.32,stone)
    m.box(-4.47,-1.59,26.6,6.22,2.11,2.2,"988876")
    m.box(-4.47,-1.59,28.8,6.25,2.2,.1,"ded1b9")
    m.box(3.41,-1.53,26.6,3.15,2.44,1.58,"978774",top="c6b99f")
    # Paired banks of condensers and gridded skylight above the front rooms.
    for x in (-5.36,-3.61,2.49,4.24):
        for y in (1.24,2.92,4.6):
            m.box(x,y,26.6,1.22,1.24,.85,metal("a3a29b"))
            m.column(x,y,27.45,.48,.07,iron,10 if m.detail else 6)
            if m.detail:
                m.column(x,y,27.52,.14,.06,rim,8)
    m.box(-4.8,-10,26.6,4.06,3.85,.28,iron,top=glass("708c94"))
    if m.detail:
        for k in range(-2,3):
            m.box(-4.8+k,-10,26.88,.07,3.87,.09,"c9cbc1")
            m.box(-4.8,-10+k*.94,26.88,4.06,.07,.09,"c9cbc1")
        for j in range(5):
            m.box(0,-10.97+j*1.41,26.604,14.8,.038,.018,"ad9e87")
