"""301 Tenth Avenue. Local +X faces the avenue, +Y runs toward Port 10."""
from math import sin, cos, pi
from art import brick, glass, metal, room_window, window

PLACE = dict(name="301 Tenth Avenue", at=[-74.00246825, 40.75056186],
             angle=-28.54, group="building", view=[1, -.1, 9.6, 20.04, 68, -55],
             replace=[[0, 0, 2, 2]])

# CCW from the avenue. Allow a millimetre on the two shared north runs.
PLAN = [(13.272,-3.7906), (13.2746,3.5635), (5.7466,3.565),
        (5.7465,3.2296), (-2.0549,3.2312), (-6.1915,3.2321),
        (-6.1915,3.4002), (-13.4063,3.4017), (-13.4136,-3.8144),
        (-6.0753,-3.816), (-6.0747,-3.1822), (-5.5702,-2.7057),
        (5.1575,-2.7079), (5.8775,-3.7891)]
IRON = metal("303338")
STONE = "ebd7b5"


def escape(m, wall, center, width, rear=False):
    # A single run terminating at the pair boundary on the avenue.
    for floor in range(4):
        z = 5.02 + floor*3.37
        wall.box(center,z,width,.91,.105,IRON,.45)
        wall.box(center,z+.99,width,.065,.072,IRON,.88)
        for end in (-1,1):
            s = center+end*(width/2-.04)
            wall.box(s,z+.10,.065,.065,.89,IRON,.88)
            wall.box(s,z+.99,.065,.86,.07,IRON,.45)
            if m.detail:
                for d in (.19,.39,.59):
                    wall.box(s,z+.10,.036,.04,.89,IRON,d)
                m.beam(wall.pt(s,z-.6,.04),wall.pt(s,z,.84),.042,IRON,4)
        if m.detail:
            n = round(width/.18)
            for j in range(1,n):
                wall.box(center+width*(j/n-.5),z+.1,.035,.04,.89,IRON,.88)
            wall.box(center,z+.28,width,.045,.045,IRON,.88)
        if floor:
            a = center-width*.40
            b = center+width*.30
            for d in (.27,.69):
                m.beam(wall.pt(a,z-3.28,d),wall.pt(b,z,d),.052,IRON,4)
            if m.detail:
                for j in range(1,13):
                    wall.box(a+(b-a)*j/13,z-3.28*(1-j/13),.16,.49,.05,IRON,.48)
    if m.detail and rear:
        for s in (center-.28,center+.28):
            wall.box(s,15.2,.06,.06,4.91,IRON,.27)
        for i in range(14):
            wall.box(center,15.42+i*.35,.56,.06,.041,IRON,.27)


def build(m):
    m.prism(PLAN,0,19.617,brick("91604e"),cap="bdb8ab")
    front = m.wall(PLAN[0],PLAN[1])
    rear = m.wall(PLAN[7],PLAN[8])
    court = m.wall(PLAN[11],PLAN[12])
    front.panel(3.67,0,7.34,19.61,brick("b36249"),.022)
    # Brick blades interrupt the pale lintel courses between the inner bays.
    for s in (.09,1.88,3.65):
        front.box(s,4.6,.15,.14,15.06,brick("984b3a"),.085)
    for i in range(4):
        z = 5.21+3.37*i
        front.box(3.67,z+2.09,7.32,.065,.135,STONE,.064)
        for wall, bays in ((front,(.99,2.77,4.60,6.38)),
                           (rear,(.94,2.68,4.48,6.21)),
                           (court,(1.1,2.67,5.49,8.21,9.68))):
            for j,s in enumerate(bays):
                face = wall is front
                w = 1.01 if face else .86
                tint = ("466074","394e60","587282","384758")[(j+3*i)%4]
                pane = room_window(tint,*wall.pt(s,z))
                wall.panel(s,z,w+.16,2.18,"402f2b",.102 if face else .032)
                wall.panel(s,z+.085,w,2.02,pane,.132 if face else .064)
                if face or m.detail:
                    wall.box(s,z-.05,w+.28,.22,.115,STONE if face else "947f70",.11)
                    wall.panel(s,z+1.05,w,.074,IRON,.161 if face else .095)
                    wall.box(s,z+2.18,w+.28,.19,.265 if face else .13,
                             STONE if face else "745043",.10)
                if face and i == 3 and j < 2:
                    for k in range(12):
                        def arc(t,r):
                            a = pi*t/12
                            return wall.pt(s+r*cos(a),z+2.42+r*sin(a),.21)
                        m.quad(arc(k,.43),arc(k,.71),arc(k+1,.71),arc(k+1,.43),STONE)
                        if m.detail:
                            m.tri(wall.pt(s,z+2.42,.19),arc(k,.43),arc(k+1,.43),"935842")
                    if m.detail:
                        for k in (3,6,9):
                            m.beam(wall.pt(s,z+2.43,.23),arc(k,.43),.045,STONE,5)
                if m.detail and (i,j) in ((0,2),(2,3),(3,0)) and wall is not court:
                    wall.box(s,z+.13,.68,.4,.38,metal("cabfad"),.29)
                    wall.panel(s,z+.19,.55,.23,"575656",.51)
    escape(m,front,1.99,3.87)
    escape(m,rear,4.38,3.65,True)

    # Separate residential entry and shop door, display windows and green hood.
    front.box(3.68,0,7.31,.19,4.49,metal("29403d"),.13)
    for j,(s,w) in enumerate(((.74,1.03),(2.12,1.23),(3.92,2.07),(6.11,2.06))):
        sill = .12 if j<2 else .59
        front.panel(s,sill,w,2.99-sill,window("718e8d") if j==1 else glass("35565c"),.26)
        if m.detail:
            front.panel(s,2.48,w,.087,"a8b3a4",.31)
            if j<2:
                front.box(s+.32,.94,.055,.11,.44,"ecce98",.34)
                front.box(s,.04,w+.05,.43,.08,"ada390",.39)
            else:
                front.panel(s,.78,w,.15,"809997",.31)
    front.box(3.65,4.46,7.3,.4,.18,"714737",.21)
    front.box(3.65,4.61,7.3,.46,.09,STONE,.24)
    green = "107158"
    front.box(4.27,2.93,5.71,.16,.33,green,1.01)
    front.box(.75,3.12,1.25,.21,.94,IRON,.29)
    m.quad(front.pt(1.415,3.26,1.09),front.pt(7.125,3.26,1.09),
           front.pt(7.125,4.27,.22),front.pt(1.415,4.27,.22),green)
    for s in (1.415,7.125):
        pts = [front.pt(s,3.26,1.09),front.pt(s,4.27,.22),front.pt(s,3.26,.22)]
        m.tri(*(pts if s<2 else pts[::-1]),green)
    if m.detail:
        front.box(4.27,2.95,5.72,.055,.055,"8ec6a5",1.11)
        for j in range(20):
            front.box(.22+j*.36,4.33,.13,.29,.14,IRON,.21)
        for i in range(3):
            rear.panel(1.35+i*2.14,.87,1.21,2.22,glass("344854"))
    # Low parapets follow each jog of the light court.
    for a,b in zip(PLAN,PLAN[1:]+PLAN[:1]):
        edge = m.wall(a,b)
        edge.box(edge.length/2,19.617,edge.length,.14,.34,brick("975749"),-.083)
        if m.detail:
            edge.box(edge.length/2,19.957,edge.length,.15,.065,"d9c8af",-.083)
    for x,y,w,d,h in ((-3.05,.58,3.12,2.66,1.7),(-3.22,-1.57,1.86,1.39,.42)):
        m.box(x,y,19.617,w,d,h,brick("946957"))
        m.box(x,y,19.617+h,w+.13,d+.13,.14,"e5dac5")
        m.box(x,y,19.757+h,w-.42,d-.42,.07,metal("5c5e5b"))
    for x,y in ((-9.05,.21),(2.45,.48),(9.58,-.85)):
        m.column(x,y,19.617,.22,.48,metal("787772"),8)
        if m.detail:
            m.column(x,y,20.097,.27,.08,"c2bfb4",8)
    for x in (-3.55,-2.91):
        m.box(x,2.79,19.617,.51,.62,1.17,brick("835348"))
        m.column(x,2.79,20.787,.19,.32,"614b40",8)
