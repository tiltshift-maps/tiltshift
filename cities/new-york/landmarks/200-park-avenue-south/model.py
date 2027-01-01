"""Everett Building. Local X follows East 17th, local Y follows Park."""
from math import cos, sin, pi
from art import ashlar, brick, metal, room_window

W, E, S, N = -22.885, 16.945, -18.929, 25.046
X, Y = -5.355, 4.026
plan = [(W,S),(E,S),(E,N),(X,N),(X,Y),(W,Y)]
PLACE = dict(name="Everett Building", group="building",
             at=[-73.98917418,40.73691712], angle=-29.019144,
             view=[-2,1,37,18.30,65,-5], replace=[[0,0,3,3]],
             buildingCut=[[(W,S),(-22.2,S),(-22.2,Y),(W,Y)],
                          [(X,24.1),(16.4,24.1),(16.4,N),(X,N)]])

cream = ashlar("e4d6be")
buff = brick("c4a98b")
sand = ashlar("c5ab8d")
frame = "74665b"
iron = metal("423d3a")
clay = "bd6547"
jade = "51786a"
roof = "dfdcd1"
floors = [(6.35,3.58),(11.7,3.06)] + [(16+i*3.94,2.87) for i in range(11)] + [(59.66,3.19),(63.78,3.2)]


def front(m, wall, avenue):
    L = wall.length
    counts = [3]*6 + ([2,3] if avenue else [])
    unit = (L-.96)/sum(counts)
    wall.panel(L/2,0,L,11.1,sand,.04)
    wall.panel(L/2,11.1,L,4.34,"b8a58e",.04)
    wall.panel(L/2,15.44,L,52.1,cream,.04)
    wall.panel(L/2,67.54,L,1.86,frame,.04)
    # The base, transition course, attic sill and deep projecting cornice.
    for z,d,h,c in [(5.42,.31,.23,cream),(10.68,.56,.42,cream),
                    (15.08,.46,.38,cream),(59,.5,.43,cream),
                    (67.2,.4,.28,cream),(67.96,.54,.21,cream),
                    (68.8,1.12,.35,"8b7964"),(69.15,1.31,.25,cream)]:
        wall.box(L/2,z,L,d,h,c,d*.4)
    if m.detail:
        for i in range(18):
            wall.panel(L/2,.59+i*.562,L,.065,"9e876f",.075)
        for i in range(11):
            wall.box(L/2,15.73+i*3.94,L,.26,.17,"af9980",.13)
        n = round(L/.83)
        for j in range(n):
            s = L*(j+.5)/n
            wall.box(s,68.23,.36,.68,.57,cream,.4)
            wall.box(s,69.39,.21,.25,.39,frame,.82)
            wall.panel(s,67.57,.58,.32,clay if j%3 else jade,.11)
    left = .48
    for i,count in enumerate(counts+[0]):
        # Tall pilasters with inset orange fields and green roundels.
        wall.box(left,0,.94,.32,10.64,sand,.115)
        wall.box(left,15.46,.84,.25,43.53,cream,.093)
        wall.box(left,59.43,.94,.33,7.77,cream,.12)
        wall.panel(left,59.64,.62,7.29,clay,.31)
        if m.detail:
            for j in range(10):
                wall.box(left,.48+j*.539,.97,.125,.46,"d4b99a",.287)
            wall.box(left,0,.96,.48,.48,"987468",.15)
            wall.panel(left,11.78,.64,2.8,sand,.18)
            wall.panel(left,12.14,.35,2.1,cream,.21)
            for k in range(10):
                def rim(a):
                    return wall.pt(left+.33*cos(a),63.32+.33*sin(a),.35)
                m.tri(wall.pt(left,63.32,.35),rim(k*pi/5),rim((k+1)*pi/5),jade)
        if not count:
            break
        span = unit*count
        mid = left+span/2
        opening = span-.92
        door = not avenue and i==3
        wall.panel(mid,.12,opening,5.21,iron,.13)
        wall.panel(mid,.27,opening-.32,4.78,room_window("374d54",*wall.pt(mid,.27)),.17)
        wall.panel(mid,3.32,opening,.23,iron,.23)
        for j in range(1,4):
            wall.panel(mid+opening*(j/4-.5),.24,.11,4.94,iron,.24)
        if door:
            for sign in (-1,1):
                wall.box(mid+sign*(opening/2-.32),0,.46,.64,5.28,cream,.26)
                wall.box(mid+sign*1.15,0,.13,.36,3.34,"b39b6b",.2)
            wall.box(mid,3.35,opening-.7,.81,.37,iron,.44)
        elif i!=len(counts)-1:
            fabric = "893b38" if (i<3 if avenue else i>3) else "393738"
            a,b = mid-opening/2,mid+opening/2
            m.quad(wall.pt(a,4.02,1.14),wall.pt(b,4.02,1.14),
                   wall.pt(b,4.84,.21),wall.pt(a,4.84,.21),fabric)
            wall.panel(mid,3.77,opening,.26,fabric,1.14)
        pitch = opening/count
        for j in range(count):
            s = mid+pitch*(j-(count-1)/2)
            wall.panel(s,63.03,pitch-.23,.55,clay,.16)
            if m.detail:
                wall.panel(s,5.77,pitch-.22,.38,"ae9174",.18)
                wall.panel(s,15.55,pitch,43.43,"d4c2aa",.062)
                for f in range(10):
                    wall.panel(s,19.04+f*3.94,pitch-.09,.58,"eddec5",.095)
            for k,(z,h) in enumerate(floors):
                tint = ["89989f","a0acb1","748793"][(i*5+j+3*k+k//3)%3]
                paint = room_window(tint,*wall.pt(s,z))
                w = pitch-(.24 if avenue else .31)
                if m.detail:
                    wall.panel(s,z-.11,pitch-.035,h+.23,iron if k==0 else frame,.142)
                    wall.panel(s,z+h*.5,w,.096,iron,.225)
                wall.panel(s,z,w,h,paint,.188)
        left += span


def roofscape(m):
    # Recessed seventeenth floor, stair return and lift house.
    upper = [(W,-12.5),(8.9,-12.5),(8.9,17.78),(15.74,17.78),
             (15.74,N),(X,N),(X,Y),(W,Y)]
    m.prism(upper,69.4,72.7,buff,cap=roof)
    m.prism([(-10.42,-.48),(2.28,-.48),(2.28,10.39),(X,10.39),
             (X,Y),(-10.42,Y)],72.7,76.4,"ae9883",cap="bdb7ac")
    m.box(-2.96,-3.74,72.7,10.48,6.52,6.8,buff,top=roof)
    for y in (13.1,19.85):
        m.box(.73,y,72.7,11.6,3.45,.43,"827568")
        m.prism([(-5.07,y-1.71),(6.53,y-1.71),(6.53,y+1.71),(-5.07,y+1.71)],
                73.13,74.22,"a87761",roof=[(-4.85,y-.16),(6.31,y-.16),
                                          (6.31,y+.16),(-4.85,y+.16)])
    m.box(12.6,21.2,72.7,4.7,6.35,.57,"ae8672")
    m.box(13.04,9.21,69.4,4.55,14.4,1.26,"a79d8a")
    m.box(-20,-4,72.7,2.82,5.68,.56,"897e70")
    if m.detail:
        for j in range(6):
            m.box(-20,-6.43+j*.92,73.26,2.64,.17,.18,iron)
        for j in range(4):
            m.box(-8.2+j*2.4,-.97,79.5,.19,1,.24,frame)
    x,y = -1.4,4.67
    for dx in (-1.53,1.53):
        for dy in (-1.53,1.53):
            m.box(x+dx,y+dy,76.4,.33,.33,1.65,iron)
    m.column(x,y,78,2.52,5.52,"9d7050",16)
    m.column(x,y,83.52,2.75,1.3,"ae7951",16,upper=.12)
    if m.detail:
        for j in range(5):
            m.column(x,y,78.26+j*1.21,2.56,.109,iron,16,cap=False)


def build(m):
    m.prism(plan,0,69.4,buff,cap="c9c4b8")
    front(m,m.wall(plan[0],plan[1]),False)
    front(m,m.wall(plan[1],plan[2]),True)
    for i,n in enumerate((8,7,6,7),2):
        wall = m.wall(plan[i],plan[(i+1)%6])
        for k,(z,h) in enumerate(floors):
            if i in (2,5) and k<7:
                continue
            if m.detail:
                wall.panel(wall.length/2,z-.4,wall.length,.22,sand,.06)
            for j in range(n):
                s = (j+.5)*wall.length/n
                wall.panel(s,z,1.22,h*.91,room_window("51636b",*wall.pt(s,z)),.12)
                if m.detail:
                    wall.panel(s,z+h*.45,1.25,.12,frame,.17)
        if i == 5:
            # Above the lower rear portion of the Century Building.
            for j in range(3):
                s = (j+.5)*wall.length/n
                wall.panel(s,31.76,1.22,2.61,room_window("51636b",*wall.pt(s,31.76)),.12)
        if i in (2,5):
            wall.box(wall.length/2,59,wall.length,.32,.38,cream)
            wall.box(wall.length/2,68.85,wall.length,.46,.55,sand)
    roofscape(m)
    for a,b,n in [((15.74,N),(X,N),7),((W,Y),(W,-12.5),2),
                  ((8.9,-12.5),(8.9,17.78),10),((W,-12.5),(8.9,-12.5),11)]:
        wall = m.wall(a,b)
        for j in range(n):
            s = (j+.5)*wall.length/n
            wall.panel(s,70,1.34,2,room_window("4a606d",*wall.pt(s,70)),.08)
