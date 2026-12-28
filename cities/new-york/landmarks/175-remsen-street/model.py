"""Remsen Street offices, south curtain wall and west mechanical court."""
from art import brick, glass, metal, room_window

PLACE = dict(name="175 Remsen Street", at=[-73.99141532, 40.69348794],
             angle=-20.2, group="building", view=[0, -6, 27, 19.25, 40, 38],
             frame=420, detail=58, replace=[[0, 0, 4, 4]])

# NYC photogrammetric corners in facade axes. East edge meets 26 Court.
PLAN = [(-16.932,-13.441), (15.826,-13.448), (15.819,14.347),
        (-10.934,14.352), (-10.932,8.293), (-16.938,8.294)]
WHITE = brick("e4e0d5")
AL = metal("d1d1cb")
STEEL = metal("888381")
DARK = metal("484649")


def offices(m, front, rear, west):
    width = front.length
    mid = width/2
    bay = (width-.84)/10
    front.panel(mid,4.6,width-.84,35.1,metal("938478"),.045)
    for floor in range(11):
        z = 4.94+3.24*floor
        for i in range(10):
            s = .42+(i+.5)*bay
            tint = ("6e818e","8097a4","8da5b1","a0b8c3")[min(3,floor//3)]
            if (i*7+floor*3)%11 < 2:
                tint = "879397"
            pane = room_window(tint,*front.pt(s,z))
            front.panel(s,z,bay-.08,2.12,pane,.105)
            if m.detail:
                front.panel(s,z,.074,2.12,DARK,.165)
                front.panel(s,z+2.06,bay-.09,.06,AL,.16)
        if floor < 10:
            front.panel(mid,z+2.57,width-.85,.10,DARK,.11)
            if m.detail:
                front.panel(mid,z+2.67,width-.85,.062,AL,.12)
                front.panel(mid,z+2.12,width-.85,.09,STEEL,.12)
        # Rear ribbons stop short of the masonry returns.
        for i in range(8):
            s = 1.1+(i+.5)*3.07
            rear.panel(s,z,3.00,1.89,room_window("758993",*rear.pt(s,z)),.065)
            if m.detail:
                rear.panel(s,z,.085,1.89,AL,.13)
        if m.detail:
            rear.box(13.38,z-.11,24.78,.22,.11,STEEL,.03)
        if floor >= 2:
            s = west.length-2.83
            west.panel(s,z-.08,1.63,2.05,DARK,.065)
            west.panel(s,z,1.44,1.85,room_window("657681",*west.pt(s,z)),.125)
            if m.detail:
                west.box(s,z-.15,1.79,.28,.14,AL,.08)
                west.panel(s,z+.91,1.45,.09,AL,.18)
                for off in (-.25,.25):
                    west.panel(s+off,z,.055,1.85,AL,.19)
    for i in range(11):
        s = .42+i*bay
        if i%2 == 0:
            front.box(s,4.58,.18,.27,35.1,AL,.14)
        else:
            front.panel(s,4.62,.093,35.04,DARK,.195)
            if m.detail:
                front.panel(s,4.62,.042,35.04,AL,.25)
    front.box(mid,39.62,width-.61,.23,1.0,AL,.04)
    front.panel(mid,39.51,width-.75,.11,DARK,.16)


def street(m,w):
    w.panel(16.38,0,32.72,4.61,"b7a795",.05)
    w.box(16.38,3.22,32.69,.37,1.32,STEEL,.09)
    w.box(16.38,4.44,32.72,.46,.16,AL,.11)
    # Left lobby with metal service leaves and a double glazed entry.
    w.panel(4.1,0,7.14,3.1,DARK,.12)
    for i in range(2):
        w.panel(1.52+i*1.41,.06,1.35,2.65,metal("aaa9a4"),.19)
    for s,b in [(3.98,.64),(4.94,1.16),(6.18,1.16),(7.14,.64)]:
        w.panel(s,0,b,2.73,AL,.19)
        w.panel(s,.27,b-.16,2.29,glass("45535a"),.25)
    for s in (.48,7.78):
        w.box(s,0,.69,.63,3.16,"af9f8d",.24)
    w.box(4.1,2.89,7.98,1.77,.64,AL,.85)
    w.panel(4.1,3.04,7.97,.31,DARK,1.78)
    if m.detail:
        for s in (5.39,5.73):
            w.box(s,.9,.06,.15,.55,AL,.33)
        for s in (2,4,6):
            m.column(*w.xy(s,1.24),2.83,.12,.06,"ffe2a1",8)
    # Plate glass shop, entrance break, right service opening.
    for i in range(12):
        s = 8.18+(i+.5)*1.66
        door = i in (4,5)
        w.panel(s,0 if door else .49,1.58,2.96 if door else 2.47,glass("48595b"),.15)
        if m.detail:
            w.panel(s,2.33,1.6,.095,AL,.21)
            w.panel(s-.81,0,.084,3.15,AL,.21)
    w.panel(30.43,0,3.89,3.16,DARK,.12)
    if m.detail:
        for j in range(13):
            w.panel(30.43,.2+j*.21,3.74,.045,STEEL,.18)
    for a,b in [(8.06,15.0),(15.04,22.36),(22.4,28.22)]:
        green = "287369"
        m.quad(w.pt(a,2.68,1.57),w.pt(b,2.68,1.57),
               w.pt(b,3.56,.32),w.pt(a,3.56,.32),green)
        w.panel((a+b)/2,2.44,b-a,.24,green,1.57)


def plant(m):
    # Registered CityGML step, recessed machinery deck and tall perimeter screen.
    m.box(-13.94,-5.65,40.62,5.91,4.21,3.58,WHITE,top="908c84")
    m.box(-13.23,1.26,40.62,7.35,9.53,8.58,WHITE,top="676667")
    for x in (-16.76,-9.71):
        m.box(x,1.26,49.2,.3,9.53,2.9,STEEL)
    for y in (-3.35,5.87):
        m.box(-13.23,y,49.2,6.75,.31,2.9,WHITE)
    side = m.wall((-16.905,6.02),(-16.905,-3.5))
    for s in (1.7,4.76,7.82):
        side.panel(s,45.6,1.9,2.67,DARK,.07)
        if m.detail:
            for j in range(9):
                side.panel(s,45.7+j*.29,1.9,.075,STEEL,.14)
    m.column(-13.31,3.18,49.2,2.27,2.55,metal("ab9077"),16)
    m.column(-13.31,3.18,51.75,2.32,.33,"94735b",16,.47)
    m.box(-13.15,-1.28,49.2,5.27,3.32,2.24,AL)
    for x in (-14.42,-11.9):
        m.column(x,-1.28,51.44,1.09,.18,DARK,12)
        if m.detail:
            m.column(x,-1.28,51.62,.28,.12,AL,8)
            for a in (0,1.57):
                m.box(x,-1.28,51.63,2,.09,.05,STEEL,a)
    if m.detail:
        for x in (-15.9,-15.41,-14.92):
            m.box(x,-5.88,44.2,.25,3.38,.32,AL)
    # Dark round equipment visible north of roof centre, absent in old GML.
    m.box(-2.8,5.88,40.62,6.38,6.41,.41,STEEL)
    m.column(-2.8,5.88,41.03,2.73,4.75,metal("525861"),20)
    m.column(-2.8,5.88,45.78,2.8,.65,metal("414955"),20,.31)
    if m.detail:
        for z in (41.2,43.34,45.56):
            m.column(-2.8,5.88,z,2.8,.12,STEEL,20)
        for x,y in [(-6,-5),(11,8),(-7,2),(9,-10)]:
            m.box(x,y,40.62,.89,1.22,.5,STEEL,top=AL)


def build(m):
    m.prism(PLAN,0,40.62,WHITE,cap="c4bfb2")
    walls = list(m.walls(PLAN))
    offices(m,walls[0],walls[2],walls[5])
    street(m,walls[0])
    for wall in walls:
        wall.box(wall.length/2,40.62,wall.length,.25,.34,AL,-.125)
    plant(m)
