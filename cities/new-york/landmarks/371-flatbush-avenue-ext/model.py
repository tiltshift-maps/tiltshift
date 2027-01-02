"""Flatbush is the local west edge. Metres above grade."""
from math import cos, sin, radians
from art import brick, metal, room_window, glass, lit

PLACE = dict(name="Brooklyn Paramount & LIU Metcalfe Building",
             at=[-73.98092834, 40.69030932], angle=6.706, group="building",
             replace=[[0, 0, 5, 5]],
             frame=410, view=[-13, -5, 21, 18.74, 60, 77])

buff = brick("a78b76")
pier = brick("bba08a")
stone = "d1ba9f"
iron = metal("403c39")
zinc = metal("97948c")
felt = "645f5c"
cream = "e6dfcf"
nw, sw, bevel = (-31.068,32.701), (-31.078,-26.105), (-29.326,-27.91)
split = (-10.402,-31.254)
se = (29.573,-37.227)


def academic(m, wall, n, groups=(), start=0, end=None, low=1, seed_wall=None):
    pitch = ((end or wall.length)-start)/n
    w = min(1.74, pitch*.63)
    for j in range(n):
        station = start+(j+.5)*pitch
        # Keep the original occupancy and all other stations. Only the end
        # bay needs clearance for its sill at the shortened north return.
        x = 2.04 if wall.a == nw and j == 0 else station
        if j and j not in groups:
            wall.box(x-pitch/2, max(9,low*3.7+5), .74,.33,
                     42.94-max(9,low*3.7+5),pier,.07)
            if m.detail:
                wall.box(x-pitch/2,42.59,.8,.43,.39,stone,.09)
        for level in range(low,10):
            z = 9.35+(level-1)*3.66
            shade = ("364854","465961","40515a","52636b")[(level*5+j*3+j//3)%4]
            pane = room_window(shade,*(seed_wall or wall).pt(station,z))
            if m.detail:
                wall.panel(x,z-.06,w+.14,2.35,iron,.035)
                wall.panel(x,z+1.21,w,.075,iron,.14)
                wall.box(x,z-.13,w+.22,.32,.12,stone,.1)
                if level>1 and (j*5+level*7+j*level)%13<5:
                    wall.box(x+.28,z,.67,.62,.43,zinc,.22)
                    wall.panel(x+.28,z+.06,.55,.31,iron,.55)
            wall.panel(x,z,w,2.22,pane,.084)


def entrance(m):
    west = m.wall(nw,sw)
    south = m.wall(bevel,split)
    for w,centers in [(west,[40,45.8,52.4]),(south,[3.2])]:
        for x in centers:
            w.panel(x,0,5.45,4.5,iron,.05)
            for j in range(4):
                s=x+(j-1.5)*1.27
                w.panel(s,.2,1.16,2.86,glass("393f41"),.12)
                if m.detail:
                    w.panel(s,3.19,1.16,.78,glass("525658"),.13)
                    w.panel(s+.39,1,.08,.78,stone,.18)
    for x in (8,12,16):
        south.box(x,.75,1.44,.2,2.51,iron,.06)
        south.panel(x,.89,1.18,2.23,glass("436183"),.2)
    for j in range(6):
        x=3.2+5.53*j
        west.panel(x,.42,4.38,7.92,iron,.05)
        for k in (-1,0,1):
            for z,h in ((.65,3.4),(5.43,2.69)):
                west.panel(x+k*1.39,z,1.28,h,room_window("526269",*west.pt(x+k*1.39,z)),.12)
    # Swept marquee with a raised, scalloped brass silhouette.
    arc=[(-26+8*cos(radians(180+8*i)),-23.5+8*sin(radians(180+8*i))) for i in range(11)]
    front=[(-34,-6)]+arc+[(-11,-34.27)]
    path=front+[(-10.95,-30.9),(-29,-27.45),(-30.7,-25.9),(-30.7,-6)]
    m.prism(path,4.58,5.99,iron,cap="545052",bottom=True)
    gold=lit("ffd492")
    for i,(a,b) in enumerate(zip(front,front[1:])):
        wall=m.wall(a,b)
        mid=wall.length/2
        for z in (4.63,5.82):
            wall.panel(mid,z,wall.length,.12,gold,.06)
        if i in (0,11):
            wall.panel(mid,4.84,wall.length-1.65,.89,lit("4865be"),.05)
            if m.detail:
                for j in range(1,int(wall.length*2)):
                    m.column(*wall.xy(j*.5,-.27),4.48,.075,.12,gold,5)
        else:
            h=.43+1.45*sin((i-.5)*.314159)
            wall.box(mid,5.98,wall.length,.22,h,metal("aa773e"),-.09)
            if m.detail:
                for j in range(3):
                    for k in range(1,int(h*4)+1):
                        wall.panel(mid+(j-1)*.33,5.94+k*.23,.115,.115,gold,.075)
            else:
                wall.panel(mid,5.78+h,.94,.13,gold,.07)


def build(m):
    # Survey tiers share edges, including the low service slot behind the offices.
    # Installed 105 and 106 south faces, in local coordinates. Keep the
    # Flatbush baseline for bay positions and trim only its north end.
    west_end = (-31.0682,31.7832)
    joint = (-7.62,31.7758)
    east_joint = (22.89,31.7821)
    office=[sw,bevel,split,(-10.4,-14.8),(-15.78,-14.8),(-15.78,20.25),
            (-10.24,20.25),(-10.24,30.39),(-7.62,30.39),joint,west_end]
    m.prism(office,0,42.5,buff,cap=felt)
    m.prism([(-15.78,-14.8),(-10.4,-14.8),(-10.4,20.25),(-15.78,20.25)],
            0,22.3,buff,cap=felt)
    hall=[split,se,(29.608,-28.473),(29.575,-25.538),(29.584,26.28),
          (22.89,26.28),(22.89,22.89),(-10.24,22.89),(-10.24,20.25),(-10.4,20.25)]
    m.prism(hall,0,32.4,brick("ab8e77"),cap=cream)
    m.prism([(-10.24,22.89),(22.89,22.89),east_joint,
             (21.3709,31.7867),(-.8472,31.756),(-2.6071,31.7742),joint,
             (-7.62,30.39),(-10.24,30.39)],0,25.4,buff,cap=felt)
    m.prism([(22.89,26.28),(29.584,26.28),(29.585,31.7618),east_joint],
            0,36.6,buff,cap=felt)
    academic(m,m.wall(nw,sw),21,(1,5,9,12,15,20))
    academic(m,m.wall(sw,bevel),1)
    academic(m,m.wall(bevel,split),7,(1,6))
    academic(m,m.wall((-15.78,-14.8),(-15.78,20.25)),12,(4,8),low=5)
    academic(m,m.wall(joint,west_end),8,(4,),low=4,seed_wall=m.wall((-7.62,32.701),nw))
    for a,b in [(west_end,sw),(sw,bevel),(bevel,split)]:
        wall=m.wall(a,b)
        wall.box(wall.length/2,42.41,wall.length,.4,.23,stone,-.08)
    entrance(m)
    # Mostly blind auditorium envelope and lower exit doors.
    # The low LIU connector occupies east bay 2. Keep the wall continuous there.
    for wall,n,exits in [(m.wall(split,se),10,(1,2,6,7,9)),
                         (m.wall(se,(29.584,26.28)),15,(1,6,7,14))]:
        pitch=wall.length/n
        wall.box(wall.length/2,32.32,wall.length,.33,.57,stone,-.12)
        for j in range(n):
            s=pitch*(j+.5)
            if j in exits:
                wall.panel(s,.05,2.38,3.47,iron,.11)
                if m.detail:
                    wall.box(s,3.57,2.83,.82,.18,zinc,.34)
                    wall.panel(s,.11,.07,3.26,zinc,.17)
            if m.detail:
                wall.panel(s,27,.94,1.23,metal("887565"),.075)
                wall.panel(s,5,pitch-.37,20,brick("a88c76"),.05)
    # T-shaped service loft and roof plant.
    loft=[(-25.97,-9.12),(-15.78,-9.12),(-15.78,8.95),(-17.42,8.95),
          (-17.42,14.8),(-23.9,14.8),(-23.9,8.95),(-25.97,8.95)]
    m.prism(loft,42.5,49.1,buff,cap=cream)
    academic_top=m.wall(loft[-1],loft[0])
    for j in range(6):
        x=1.53+3*j
        academic_top.panel(x,44.2,1.77,2.74,iron,.08)
        if m.detail:
            academic_top.box(x-1.23,42.51,.6,.32,6.59,pier,.08)
    m.box(-20.3,-16,42.5,7.9,10,3.25,buff,top=cream)
    m.box(-20,-23,42.5,6,3,1.9,zinc)
    m.box(-18,20,42.5,8,8,.14,cream)
    m.box(9.21,10.1,32.4,4.85,4.72,3.6,zinc)
    m.box(6,18,32.4,19,9.6,4.5,metal("888580"),top=felt)
    for y in (25.9,30):
        m.box(6,y,25.4,15,2.87,5.96,zinc,top=cream)
    for x,y in [(-3,10),(5,6),(15,10)]:
        m.box(x,y,32.4,6.46,4.98,2.17,zinc)
        m.column(x,y,34.57,2.29,.14,iron,12)
        if m.detail:
            for j in range(3):
                m.box(x,y,34.71,4.51,.22,.13,cream,j*1.0472)
            m.column(x,y,34.84,.49,.17,zinc,8)
    for x in (-1,15):
        for y in (-21,-14):
            m.box(x,y,32.4,1.72,1.72,.45,zinc)
            m.column(x,y,32.85,.72,1.13,iron,8,cap=zinc)
    for y in (15,18,21):
        m.column(10,y,36.9,.58,1.4,zinc,8)
    if m.detail:
        for j in range(4):
            m.box(20,-16+j*1.55,32.4,3.15,1.32,1.26,zinc,top=iron)
