"""Collier printing house. X follows Little West 12th toward Ninth Avenue."""
from art import brick, metal, glass, room_window

PLACE = dict(name="P.F. Collier & Son Building", group="building",
             at=[-74.0071612, 40.74035105], angle=-28.877,
             view=[9, 12, 8, 19.08, 41, 185], frame=420, detail=65,
             replace=[[0, 0, 5, 5]])

# Follow installed party faces only between the street returns. The
# neighboring CityGML shoulders sit south of the footprint corners.
PLAN = [(-37.10,-27.05), (31.37,-27.04), (31.36,3.18),
        (30.395,3.18), (30.395,2.47), (24.715,2.41),
        (24.695,8.395), (24.705,26.885), (24.705,35.17),
        (24.16,35.17), (24.16,35.89), (-14.45,35.89),
        (-14.45,35.15), (-13.895,35.15), (-13.895,28.295),
        (-13.88,25.805), (-13.895,20.015), (-13.90,15.875),
        (-13.88,6.39), (-13.87,2.75), (-36.565,2.73),
        (-36.565,3.51), (-37.105,3.51)]
COURT = [(-9.73,-8.93), (17.4,-8.93), (17.4,-4.8), (9.22,-4.8),
         (9.22,12.72), (.24,12.72), (.24,-4.8), (-9.73,-4.8)]
iron = metal("344854")
steel = metal("526573")
stone = "d4c4ac"
trim = "eedcc1"
base = "92867b"
clay = brick("bd8059")
zinc = metal("8a9294")


def entrance(m, w, x):
    w.panel(x, .84, 2.16, 3.48, iron, .08)
    for d in (-.49, .49):
        w.panel(x+d, 1.04, .86, 2.55, glass("243844"), .13)
    w.panel(x, 3.75, 1.88, .46, glass("49616b"), .13)
    for i in range(5):
        w.box(x, i*.17, 3.5-i*.32, 2.75-i*.29, .17, stone, 1.37-i*.145)
    for sign in (-1, 1):
        w.box(x+sign*1.69, 0, 1.28, 1.68, .91, base, .83)
        for d in (1.34, 2.04):
            a,b = w.xy(x+sign*d, 1.26)
            m.column(a,b,.91,.238,3.51,stone,10 if m.detail else 6,upper=.20)
            if m.detail:
                for z in (.91,4.24):
                    m.column(a,b,z,.30,.18,trim,10)
    for z,h,width,depth,color in [(4.42,.18,4.7,1.73,trim),(4.6,.52,4.55,1.62,stone),
                                  (5.12,.19,4.96,1.9,trim),(5.31,.19,3.64,1.43,stone)]:
        w.box(x,z,width,depth,h,color,depth/2-.02)


def street(m, w, count, north):
    span = w.length
    pitch = (span-1.32)/count
    width = pitch-.91
    w.box(span/2,0,span,.18,1.13,base,.06)
    w.box(span/2,14.51,span,.43,.29,stone,.15)
    w.box(span/2,16.13,span,.42,.17,stone,.12)
    if m.detail:
        w.box(span/2,14.8,span,.56,.105,trim,.18)
        w.box(span/2,1.13,span,.39,.14,stone,.11)
    for j in range(count+1):
        s = .66+j*pitch
        end = j in (0,1,count-1,count)
        b = 1.07 if end else .89
        w.box(s,1.27,b,.35,13.24,stone if end else clay,.14)
        w.box(s,14.22,b+.22,.53,.29,stone,.21)
        if m.detail:
            w.box(s,14.46,b+.33,.62,.095,trim,.26)
            w.box(s,14.92,b,.23,1.18,clay,.09)
            w.box(s,16.30,b+.1,.48,.15,trim,.14)
            if end:
                for k in range(29):
                    w.panel(s,1.51+k*.44,b,.043,"99846f",.33)
    for j in range(count):
        s = .66+(j+.5)*pitch
        a = width-.19 if j in (0,count-1) else width
        door = j in ((2,6) if north else (1,4,7,10,13))
        w.panel(s,1.28,a,13.2,iron,.055)
        for i,(z,h) in enumerate(((1.35,3.89),(6.29,4.2),(11.51,2.83))):
            if north and not j and not i:
                entrance(m,w,s)
                continue
            light = room_window(("476072","536e7c","425968")[(i+j)%3],
                                *w.pt(s, z if north else z+h/2))
            w.panel(s,z,a-.16,h,light,.09)
            for sign in (-1,1):
                w.panel(s+sign*a*.263,z,.135,h,iron,.132)
            if m.detail:
                for k in range(1,4 if i==2 else 6):
                    w.panel(s,z+h*k/(4 if i==2 else 6),a-.16,.049,iron,.114)
                for d in (-.375,-.09,.09,.375):
                    w.panel(s+a*d,z,.042,h,iron,.12)
                for sign in (-1,1):
                    w.box(s+sign*a*.263,z,.066,.18,h,steel,.115)
            if door and not i:
                w.box(s,.78,1.89,.35,2.98,iron,.185)
                for sign in (-1,1):
                    w.panel(s+sign*.415,1.07,.74,2.46,light,.375)
                for k in range(5):
                    w.box(s,.16*k,2.03,1.56-.22*k,.16,base,.86-.11*k)
        for z in (5.29,10.54):
            w.box(s,z,a-.02,.19,.91,steel,.115)
            if m.detail:
                for d,f in ((-.37,.17),(0,.45),(.37,.17)):
                    w.panel(s+d*a,z+.15,a*f,.61,iron,.23)
                w.box(s,z+.91,a,.31,.065,iron,.148)


def rooftop(m):
    for x,y,w,d,h in [(-25.73,-22.22,4.74,9.6,20.6),(-35.49,-19.81,3.16,4.5,18.8),
                      (-12.43,10.71,2.8,4.75,18.5),(22.14,28.86,3.94,4.84,19.2),
                      (2.65,28.71,23.9,5.8,19.5),(28.83,-21.46,4.94,7.4,20.1)]:
        m.box(x,y,15.34,w,d,h-15.53,"aca69a")
        m.box(x,y,h-.19,w+.08,d+.08,.19,"deddd1")
        if m.detail:
            for sign in (-1,1):
                wall = m.wall((x-sign*w/2,y-sign*d/2),(x+sign*w/2,y-sign*d/2))
                for k in range(6):
                    wall.panel(w/2,h-1.5+.15*k,w*.69,.085,zinc,.035)
    for x,y in [(-10,-16),(3,-16),(-19,-14),(2,21),(11,21),(-30,-10),(-22,-7)]:
        m.box(x,y,15.34,5,2.85,.35,zinc)
        m.box(x,y,15.69,4.76,2.6,.14,glass("96b0b4"))
        if m.detail:
            for i in range(-3,4):
                m.box(x+i*.65,y,15.83,.09,2.65,.09,"e8e3d9")
    for x,y in [(-11,17),(-11,22),(-7,14),(21,-3),(26,-3),(25,-10),(-31,-19)]:
        m.box(x,y,15.34,3.6,3.6,1.46,zinc,top="c9cbbe")
        for i in (-.83,.83):
            for j in (-.83,.83):
                m.column(x+i,y+j,16.8,.65,.16,iron,10 if m.detail else 6)
                if m.detail:
                    m.column(x+i,y+j,16.96,.21,.08,zinc,8)


def build(m):
    m.prism(PLAN,0,9.3,clay,cap=False)
    m.sides(PLAN,9.3,PLAN,16.3,clay)
    m.cap(COURT,9.3,glass("45525c"))
    m.sides(COURT[::-1],9.3,COURT[::-1],15.34,brick("98735e"))
    m.cap(PLAN,15.34,"d8d5c8",[COURT])
    for i, wall in enumerate(m.walls(PLAN)):
        inset = -.105 if i in (0, 10) else -.115
        wall.box(wall.length/2,15.34,wall.length,.22,.96,"baaa99",inset)
    for wall in m.walls(COURT[::-1]):
        wall.box(wall.length/2,15.34,wall.length,.22,.43,base,-.09)
        n = round(wall.length/2.6)
        for i in range(n):
            s = wall.length*(i+.5)/n
            wall.panel(s,11.36,1.62,2.81,room_window("425566",*wall.pt(s,11.36)),.045)
    if m.detail:
        for i in range(13):
            m.box(4.73,-4.78+i*1.45,9.30,9.02,.11,.14,iron)
        for i in range(5):
            m.box(.4+2.17*i,3.96,9.3,.11,17.53,.17,steel)
    street(m,m.wall(PLAN[10],PLAN[11]),8,True)
    street(m,m.wall(PLAN[0],PLAN[1]),15,False)
    rooftop(m)
