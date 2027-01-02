"""North Third at Wythe. Local X runs down the cross street toward Wythe."""
from art import glass, metal, room_window

PLACE = dict(name="240 Wythe Avenue", at=[-73.96304968, 40.71764933],
             angle=-39.179, group="building", view=[1,-2,9.8,19.29,55,-7],
             replace=[[0,0,4,4]])

PLAN = [(-27.970,-13.601),(29.760,-13.601),(29.752,13.489),
        (-30.541,13.489),(-30.539,6.092),(-27.520,6.092),
        (-27.519,3.072),(-29.364,3.072),(-29.363,1.847),
        (-30.670,1.847),(-30.667,-8.630),(-27.971,-8.630)]
CREAM = "dbd5c9"
STONE = "c1bbae"
STEEL = metal("393c40")
SILL = "eee8db"


def factory(m, wall, count, side):
    step = wall.length/count
    width = step-.85
    back = side == 2
    for i in range(count):
        s = (i+.5)*step
        for f,z in enumerate((5.38,9.56,13.74)):
            tone = ("63808b","516a76","72909a","536876")[(i*3+side+f)%4]
            pane = room_window(tone,*wall.pt(s,z))
            wall.panel(s,z-.09,width+.18,2.98,STEEL,.048)
            wall.panel(s,z,width,2.8,pane,.098)
            for k in range(1,5):
                if m.detail or k in (2,3):
                    wall.panel(s+width*(k/5-.5),z,.083,2.8,STEEL,.146)
            wall.panel(s,z+.73,width,.08,STEEL,.15)
            if m.detail:
                wall.box(s,z-.22,width+.32,.32,.13,SILL,.13)
                wall.panel(s,z+2.9,width+.2,.09,STONE,.06)
                for k in (1,4):
                    wall.panel(s+width*(k/5-.5),z+2.18,width/5,.065,STEEL,.154)
                if (i+3*f+side)%4 in (0,1):
                    end = 1 if (i+f)%2 else -1
                    u = s+end*.4*width
                    wall.box(u,z+.04,.78,.61,.48,"bab9af",.27)
                    wall.panel(u,z+.10,.63,.32,metal("676963"),.61)
        if not back:
            wall.panel(s,4.38,width+.2,.11,STONE,.055)
            wall.panel(s,17.18,width+.2,.12,SILL,.054)
        if i:
            # The loft frame is proud of the infill between windows.
            start = 4.24 if back and i >= 7 else 0
            wall.box(i*step,start,.54,.23,18.74-start,CREAM,.10)
            if m.detail:
                wall.box(i*step,4.24,.30,.16,14.5,SILL,.20)
        if back:
            if i >= 6:
                continue
            wall.panel(s,2.1,width-.54,1.42,glass("465960"),.06)
        else:
            shop(m,wall,s,width,i,side)
    if not back:
        wall.box(wall.length/2,4.58,wall.length,.34,.14,SILL,.15)
        wall.box(wall.length/2,17.76,wall.length,.36,.16,STONE,.16)


def shop(m,w,s,b,i,side):
    lobby = side == 0 and i == 0
    corner = i >= 8 if side == 0 else i == 0
    frame = metal("302e2c" if corner else "414345")
    w.panel(s,.08,b+.21,4.07,frame,.06)
    w.panel(s,.1,b,3.92,room_window("42545b",*w.pt(s,.1)),.11)
    door = 2 if lobby else (1 if side or i%2 else 3)
    for k in range(5):
        u = s+b*(k-2)/5
        if k != door:
            w.panel(u,.08,b/5,.88,STONE if lobby else CREAM,.16)
            if m.detail:
                w.box(u,.96,b/5,.24,.10,SILL,.145)
        if k:
            w.panel(u-b/10,.09,.12,3.98,frame,.21)
    w.panel(s,2.68,b,.14,frame,.22)
    if m.detail:
        w.box(s+b*(door-2)/5+.3,.93,.06,.14,.58,"b3a489",.22)
    if corner or lobby or (side and i==4):
        depth = 1.48 if corner else 1.03
        cloth = "25262a" if corner else "4a5550"
        w.box(s,3.83,b+.31,.32,.31,frame,.15)
        def edge(x,d):
            return w.pt(s+x*(b+.26),4.03-d*.39,d)
        w.model.quad(edge(-.5,depth),edge(.5,depth),edge(.5,.19),edge(-.5,.19),cloth)
        w.box(s,3.81-depth*.39,b+.26,.11,.24,cloth,depth)
    elif m.detail:
        w.box(s,4.01,b+.25,.43,.16,"8c887e",.2)
    if corner and side and m.detail:
        w.box(s-b*.5,3.55,.16,1.22,.54,STEEL,.59)


def roof(m):
    # Terrace, central screen and membrane to the avenue.
    m.box(-13.84,-.06,17.95,27.36,26.45,.12,"ad9986")
    # Stop parapets at the two bulkheads that rise from perimeter walls.
    edges = [(PLAN[i], PLAN[(i+1) % len(PLAN)]) for i in (0,1,3,4,5,6,7,11)]
    edges.extend([(PLAN[2],(3.30,13.489)), ((-.04,13.489),PLAN[3])])
    for a,b in edges:
        w = m.wall(a,b)
        w.box(w.length/2,17.95,w.length,.25,.95,CREAM,-.125)
        if m.detail:
            w.box(w.length/2,18.9,w.length,.30,.09,SILL,-.15)
    m.box(1.63,11.10,17.95,3.34,4.778,4.65,STONE,top="666465")
    lift = [(-30.667,-8.63),(-27.78,-8.63),(-27.78,-1.75),
            (-26.65,-1.75),(-26.65,1.847),(-30.67,1.847)]
    m.prism(lift,17.95,22.6,STONE,cap="676665")
    for x,y in ((1.63,8.711),(-28.85,-8.63)):
        m.box(x,y,18.02,1.22,.16,2.34,STEEL)
        if m.detail:
            m.box(x,y,20.44,1.6,.54,.13,SILL)
    for i in range(13):
        m.box(-.52,-12+i*2,18.07,.11,.11,2.06,STEEL)
    for z in (18.38,20.02):
        m.box(-.52,0,z,.09,24.08,.09,STEEL)
    for x,y in ((-13,0),(-15,0),(-14,1.6),(6,8),(18,-7)):
        m.box(x,y,18.07 if x<0 else 17.95,1.38,1.38,.63,metal("898680"))
        m.column(x,y,18.70 if x<0 else 18.58,.49,.18,STEEL,8)
    if m.detail:
        for i in range(1,24):
            m.box(-.52,i-12,18.07,.045,.05,2,STEEL)
        for i in range(12):
            m.box(1.1+i*2.4,-2,17.95,.05,22,.026,"605f61")
        for x in (-21,-11,-4):
            for y in (-12.62,12.51):
                m.box(x,y,18.07,4.45,.65,.44,"776b5e")
                m.box(x,y,18.51,4.32,.56,.39,"64734e")


def build(m):
    m.prism(PLAN,0,17.95,CREAM,cap="515155")
    for j,n in enumerate((10,5,10)):
        factory(m,m.wall(PLAN[j],PLAN[j+1]),n,j)
    roof(m)
