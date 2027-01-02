"""Bradbury Building, Robert Maynicke, 1898–99."""
from art import ashlar, brick, glass, metal, room_window
from math import cos, sin, pi

W, E, S, N = -18.9731, 32.5984, -10.1427, 15.7852
X, Y = 2.0695, -1.429
PLAN = [(W,S), (E,S), (E,Y), (X,Y), (X,N), (W,N)]
PLACE = dict(name="Bradbury Building", at=[-73.99176216,40.73945572],
             angle=-29.269115, group="building", view=[8,-3,22,19.04,50,-34], frame=412,
             detail=70, replace=[[0,0,3,2]],
             buildingCut=[[(W,S),(-18.34,S),(-18.34,15.06),(W,15.06)]])

stone = ashlar("ded2be")
cream = "efe2ca"
buff = brick("ccba9c")
rear = brick("995e49")
iron = metal("393c42")
bronze = metal("57473f")
roof = "928c84"
levels = [5.4,9.65,14.1,18.25,22,25.75,29.5,33.25,37.25]


def escape(m, wall, c):
    def rail(a,b):
        m.wire(wall.pt(*a),wall.pt(*b),.039,"323337")

    for i,z in enumerate(levels):
        wall.box(c,z-.17,4.55,1.38,.17,iron,.65)
        for side in (-1,1):
            u = c+side*2.2
            rail((u,z+.94,0),(u,z+.94,1.29))
            rail((u,z-.95,0),(u,z-.14,1.29))
        rail((c-2.2,z+.94,1.29),(c+2.2,z+.94,1.29))
        count = 16 if m.detail else 4
        for j in range(count+1):
            x = c-2.2+4.4*j/count
            rail((x,z,1.29),(x,z+.94,1.29))
        if i:
            low = levels[i-1]
            for d in (.57,1.12):
                rail((c-1.65,low,d),(c+1.65,z,d))
            if m.detail:
                for j in range(1,13):
                    x = c-1.65+3.3*j/13
                    h = low+(z-low)*j/13
                    rail((x,h,.57),(x,h,1.12))


def frontage(m, wall, avenue):
    length = wall.length
    # Doubled pier between the former synagogue tract and the narrow wing.
    edges = [0,length] if avenue else [0,6.91,13.82,21.04,28.68,36.26,43.84,length]
    for z,h,d,color in [(13.38,.42,.43,stone),(13.8,.22,.58,cream),
                        (17.49,.43,.35,stone),(17.92,.19,.47,cream),
                        (36.54,.45,.44,stone),(36.99,.18,.59,cream),
                        (40.24,.31,.48,iron),(40.92,.37,1.04,iron),
                        (41.29,.13,1.12,bronze)]:
        # Butt the two runs at the avenue corner.
        l = length+(d if avenue else 0)
        wall.box(length-l/2 if avenue else length/2,z,l,d,h,color,d/2)
    if m.detail:
        for j in range(round(length/.88)):
            wall.box((j+.5)*length/round(length/.88),40.51,.31,.82,.46,iron,.45)
        for j in range(round(length/.38)):
            wall.box((j+.5)*length/round(length/.38),13.26,.2,.29,.16,cream,.23)

    for i,x in enumerate(edges):
        w = 1.06 if i in (0,len(edges)-1) else 1.31
        if i==3:
            w = 1.95
        s = w/2 if not i else length-w/2 if x==length else x
        if not m.detail:
            wall.panel(s,0,w,13.38,stone,.23)
            wall.panel(s,14.02,w,22.52,buff,.18)
            wall.panel(s,37.17,w,3.07,stone,.16)
            continue
        wall.box(s,0,w,.29,13.38,stone,.145)
        wall.box(s,14.02,w,.21,3.47,buff,.105)
        wall.box(s,18.11,w,.24,18.43,buff,.12)
        wall.box(s,37.17,w,.19,3.07,stone,.095)
        if m.detail:
            for z,h in [(12.82,.37),(17,.48),(18.14,.63),(35.85,.67),(39.87,.34)]:
                wall.box(s,z,w,.31,h,cream,.19)
                wall.box(s,z+h-.12,w+.13,.42,.12,stone,.24)
            for j in range(5):
                wall.panel(s,14.29+.55*j,w,.055,"99856b",.245)
            wall.panel(s,37.58,w*.72,1.98,"b6a389",.23)
            for sign in (-1,1):
                m.wire(wall.pt(s+sign*w*.29,39.36,.26),
                       wall.pt(s,37.81,.26),.072,cream)
            if i==3:
                wall.panel(s,18.86,.17,16.95,"978672",.29)

    for i,(a,b) in enumerate(zip(edges,edges[1:])):
        c = (a+b)/2
        span = b-a-(2.16 if avenue else 1.91 if i in (2,3) else 1.62)
        if not avenue:
            c += .18 if i in (0,3) else -.18 if i in (2,6) else 0
        pitch = span/3
        # Glazed shops and separate office and residential entries.
        if m.detail:
            wall.box(c,.12,span,.17,4.96,bronze,.085)
        else:
            wall.panel(c,.12,span,4.96,bronze,.14)
        for j in (-1,0,1):
            s = c+j*pitch
            door = (avenue and j==1) or (not avenue and i==1 and j==0)
            base = .18 if door else .51
            wall.panel(s,base,pitch-.16,4.09-base,
                       room_window("435055",*wall.pt(s,base)),.21)
            if m.detail:
                wall.panel(s,3.38,pitch-.12,.11,bronze,.26)
                if door:
                    wall.panel(s,.22,.09,3.16,bronze,.27)
        wall.box(c,4.2,span+.1,.39,.66,iron,.195)
        if not avenue and i==1:
            for u in (-1,1):
                m.column(*wall.xy(c+u*1.83,.42),0,.29,4.28,stone,8,.23)
            wall.box(c,4.13,4.65,1.14,.46,stone,.56)
        wall.panel(c,5.09,span,8.12,iron,.045)
        if m.detail:
            wall.box(c,8.86,span,.19,.64,metal("70675c"),.12)
            wall.panel(c,9.03,span-.32,.27,bronze,.25)
        for f,z in enumerate(levels):
            h = [3.29,3.37,2.9,2.73,2.73,2.73,2.73,2.74,2.64][f]
            width = pitch-(.19 if f<2 else .43)
            if m.detail:
                wall.box(c,z-.21,span,.31,.18,stone,.155)
            for j in (-1,0,1):
                s = c+j*pitch
                pane = room_window(("465462","546471","394956")[(f+j+i)%3],*wall.pt(s,z))
                shape = wall.arch if f==8 else wall.panel
                if m.detail:
                    shape(s,z-.04,width+.19,h+.16,bronze,.077)
                    if f==8:
                        for k in range(7):
                            def pt(t):
                                r = width/2+.19
                                return wall.pt(s+r*cos(t*pi/7),z+h-width/2+r*sin(t*pi/7),.13)
                            m.wire(pt(k),pt(k+1),.093,cream)
                    if f in (2,7) and j!=1:
                        wall.box(s+pitch/2,z+h-.24,.39,.32,.56,stone,.23)
                if f==8 and not m.detail:
                    wall.arch(s,z,width,h,pane,.115,4)
                else:
                    shape(s,z,width,h,pane,.115)
                if m.detail and f not in (5,7):
                    wall.panel(s,z+h*.55,width,.09,iron,.16)
        if not avenue and i in (1,4):
            escape(m,wall,c)


def tank(m,x,y,z,r):
    n = 12 if m.detail else 8
    m.box(x,y,z,1.55*r,1.55*r,1.03,iron)
    ring = [(x+r*cos(i*2*pi/n),y+r*sin(i*2*pi/n)) for i in range(n)]
    m.prism(ring,z+1,z+1+2*r,"936949",bottom=True)
    top = z+1+2*r
    m.column(x,y,top,r+.08,.52,metal("725b4b"),n,.09)
    if m.detail:
        for dz in (.15,r,2*r-.16):
            m.column(x,y,z+1+dz,r+.044,.085,iron,n)


def build(m):
    m.prism(PLAN,0,41.2,rear,cap=roof)
    for i in range(2):
        wall = m.wall(PLAN[i],PLAN[i+1])
        # Warm brick backing between the pilasters.
        wall.panel(wall.length/2,0,wall.length,40.23,buff,.018)
        frontage(m,wall,i==1)
    # Service elevations around the two low adjoining lofts.
    for k,count,first in [(2,13,4),(3,7,6),(4,9,0)]:
        wall = m.wall(PLAN[k],PLAN[k+1])
        for i in range(count):
            s = (i+.5)*wall.length/count
            for z in levels[first:]:
                wall.panel(s,z,1.23,2.47,room_window("434d53",*wall.pt(s,z)),.055)
                if m.detail:
                    wall.panel(s,z-.16,1.49,.16,"caab89",.09)
                    wall.panel(s,z+1.28,1.23,.095,bronze,.12)
    for k in range(2,6):
        wall = m.wall(PLAN[k],PLAN[(k+1)%6])
        wall.box(wall.length/2,41.2,wall.length-.24,.24,.47,stone,-.12)

    # Roof houses, corrected to the photogrammetric parcel.
    m.box(19.12,-5.8,41.2,26.35,8.03,.9,"b7afa1")
    m.box(.21,1.42,41.2,3.43,10.17,3.7,"8c8179")
    m.prism([(2.28,-8.57),(15.93,-8.57),(15.93,-5.12),(14.58,-3.66),
             (11.63,-3.66),(11.63,-1.75),(2.28,-1.75)],41.2,44.9,"988d83",cap="c6bdae")
    m.box(-17,-1.42,41.2,3.32,7.58,2.4,"a19384")
    m.box(23.66,-3.27,42.1,7.22,3,1.9,"847969")
    tank(m,-1.28,12.21,41.2,2.04)
    tank(m,-17.14,6.49,41.2,1.23)
    tank(m,21.31,-3.23,44,1.17)
    if m.detail:
        for j in range(4):
            m.box(-11.94,3.6+j*1.11,41.2,1.13,.89,.68,"c2b9a8")
            m.column(-11.94,3.6+j*1.11,41.88,.32,.12,iron,8)
        m.box(-13.13,3.9,41.2,.42,7.26,.43,"737377")
        for x,y in [(26,-3.2),(28.5,-2.65),(25,-6.2),(-4.5,-2.8),(-6.1,-4)]:
            m.column(x,y,42.1 if x>0 else 41.2,.29,.93,metal("a39d8f"),8)
    for x,y,z in [(-8,10,41.2),(-6,2,41.2),(28,-6,42.1)]:
        m.box(x,y,z,3.1,2.6,.52,iron)
        m.box(x,y,z+.52,2.78,2.29,.29,glass("728187"))
        if m.detail:
            for dx in (-.65,0,.65):
                m.box(x+dx,y,z+.81,.09,2.35,.09,bronze)
    for x,y,z in [(-12,1,41.2),(-10,-2,41.2),(24,-7,42.1),(30,-4,42.1)]:
        m.box(x,y,z,1.87,1.54,1.14,"cec6b9")
        if m.detail:
            m.column(x,y,z+1.14,.58,.1,iron,10)
            m.column(x,y,z+1.24,.19,.08,stone,8)
