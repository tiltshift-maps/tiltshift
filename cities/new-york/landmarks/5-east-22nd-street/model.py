"""Madison Green. X runs along 23rd Street towards Madison Avenue."""
from art import brick, metal, glass, room_window

PLACE = dict(name="Madison Green", at=[-73.98888039, 40.74088659],
             angle=-28.92983, group="building", replace=[[0, 0, 4, 4]],
             view=[0, 0, 46, 18.04, 49, 184])

# Straight wall lines between the nine projections in BUILDING.
PLAN = [(-9.637,-27.562), (7.019,-27.562), (7.019,-16.832),
        (3.26,-16.832), (3.26,-3.082), (4.399,-3.082), (4.399,-1.315),
        (24.932,-1.315), (24.932,17.328), (-22.257,17.328)]
DECKS = {0: [(1.353,2.966,1.759)], 6: [(19.6745,3.059,2.175)],
         8: [(19.865,2.312,1.792), (5.5805,2.535,1.792), (-8.548,2.286,1.792)],
         9: [(5.174,2.676,1.893), (15.921,2.804,1.893),
             (30.183,2.804,1.893), (40.997,2.804,1.893)]}
STONE = brick("cfbca2")
LIP = "e0d4bf"
BRONZE = metal("473c38")
RAIL = "97816a"
ROOF = "706867"
STEP = (83.65-5.7)/27


def balcony(m, wall, s, width, depth, z):
    left, right = s-width/2, s+width/2
    if m.detail:
        wall.box(s, z-.19, width, depth, .19, "86766a", depth/2, "a69889")
    else:
        m.quad(wall.pt(left,z), wall.pt(right,z), wall.pt(right,z,depth),
               wall.pt(left,z,depth), "86766a")
    # Fold the rail back into the masonry and land both corners on the slab.
    path = [(left,0), (left,depth), (right,depth), (right,0)]
    for (x,y),(u,v) in zip(path,path[1:]):
        m.wire(wall.pt(x,z+.96,y),wall.pt(u,z+.96,v),.05,RAIL)
        if m.detail:
            m.wire(wall.pt(x,z+.09,y),wall.pt(u,z+.09,v),.04,RAIL)
            for i in range(1,5):
                a,b = x+(u-x)*i/5,y+(v-y)*i/5
                m.wire(wall.pt(a,z,b),wall.pt(a,z+.96,b),.026,RAIL)
    for x in (left,right):
        m.wire(wall.pt(x,z,depth),wall.pt(x,z+.96,depth),.055,RAIL)


def build(m):
    m.prism(PLAN,0,83.65,STONE,False)
    m.prism(PLAN,83.65,84.4,LIP,ROOF)
    for side,w in enumerate(m.walls(PLAN)):
        decks = DECKS.get(side,[])
        if side in (0,6,8):
            decks = [((x-w.a[0])*w.cs,b,d) for x,b,d in decks]
        # Fill the masonry between balcony doors with grouped picture windows.
        bays = []
        start = 0
        for s,b,d in decks+[(w.length,0,0)]:
            gap = s-b/2-start
            count = round(gap/3.65)
            if side == 0 and start == 0:
                count = 3
            if side == 7:
                count, start, gap = 3, 10.2, w.length-10.2
            for i in range(count):
                bays.append((start+(i+.5)*gap/count, gap/count-.86, False))
            if b:
                bays.append((s,b-.25,True))
                w.box(s,83.65,b,d,.75,LIP,d/2,ROOF)
            start = s+b/2
        if side == 7:
            bays = [(s,1.36,k) for s,_,k in bays]
        for j,(s,b,door) in enumerate(bays):
            if side in (0,8,9,6):
                lobby = side == 0 and door
                w.panel(s,.12,b,3.64,glass("40545a"),.07)
                if m.detail:
                    w.box(s,3.76,b,.36,.38,BRONZE,.15)
                else:
                    w.panel(s,3.76,b,.38,BRONZE,.09)
                w.panel(s,4.34,b,.75,BRONZE,.06)
                if m.detail:
                    for h in (4.49,4.70,4.91):
                        w.panel(s,h,b,.04,"8b7869",.12)
                    for x in (-.24,0,.24):
                        w.panel(s+x*b,.12,.075,3.64,BRONZE,.135)
                    w.panel(s,2.82,b,.12,BRONZE,.135)
                if lobby:
                    w.box(s,3.27,4.6,1.72,.30,metal("927959"),.85)
                    for x in (-2,2):
                        w.box(s+x,0,.12,.12,3.27,BRONZE,1.45)
            first = 9 if side == 7 else 0
            w.panel(s,5.7+first*STEP,b+.09,(27-first)*STEP,BRONZE,.054)
            for f in range(first,27):
                z = 5.7+f*STEP
                sill = z+(.15 if door and f else .59)
                color = ("637784","718997","526978","80939a")[(j*3+side+f//3)%4]
                paint = room_window(color,*w.pt(s,sill))
                w.panel(s,sill,b,z+2.55-sill,paint,.11)
                if m.detail:
                    for x in ((0,) if b<2.1 else (-b/6,b/6)):
                        w.panel(s+x,sill,.078,z+2.55-sill,BRONZE,.165)
        for f in range(1,27):
            z = 5.7+f*STEP
            for s,b,d in decks:
                balcony(m,w,s,b,d,z)
            if m.detail:
                w.panel(w.length/2,z-.05,w.length,.075,"9f8974",.024)

    # Registered upper floor, roof plant and southern stair head.
    upper = [(-19.69,15.11),(-14.79,-2.04),(-15.37,-2.15),(-10.33,-20.71),
             (-9.58,-20.51),(-8.08,-25.82),(-1.89,-26.04),(-1.87,-25.17),
             (4.99,-25.17),(5.02,-17.73),(1.30,-17.71),(1.30,-10.22),
             (.82,-10.26),(.83,-4.33),(2.34,-4.36),(2.32,-.30),(4.89,-.31),
             (4.86,1.04),(10.20,1.06),(10.18,.33),(22.18,.32),(22.16,5.02),
             (22.74,4.99),(22.80,10.44),(22.07,10.47),(22.08,14.97)]
    m.prism(upper,84.4,87.8,STONE,ROOF)
    for w in m.walls(upper):
        if m.detail:
            w.box(w.length/2,87.8,w.length,.21,.19,LIP,-.11)
        if w.length>5:
            w.row(round(w.length/3),84.92,2.1,2.16,glass("536573"))
    m.prism([(-7.46,-17.63),(-3.8,-17.67),(-5.02,-13.13),(-7.45,-13.12)],
            87.8,90.1,LIP,"94837a")
    core = [(-10.83,9.15),(-8.81,1.48),(.73,1.54),(.75,9.12)]
    m.prism(core,87.8,94.8,STONE,"514d4b")
    m.prism([(.73,3.10),(3.91,3.15),(3.83,9.11),(.75,9.12)],87.8,93.1,LIP)
    # High screen around the recessed circular tank.
    m.prism(core,94.8,99.8,"b8aa98",False)
    well = [(-9.70,7.63),(-8.49,3.23),(-7.01,2.11),(-1.05,2.05),
            (.11,3.05),(.08,7.25),(-1.04,8.49),(-8.84,8.53)]
    m.sides(well[::-1],94.8,well[::-1],99.8,"766963")
    m.cap(core,99.8,LIP,[well])
    m.column(-4.65,5.25,94.8,2.94,3.6,"785e4b",16,cap=False)
    m.column(-4.65,5.25,98.4,2.94,1.4,"af9173",16,upper=.16)
    if m.detail:
        for x,y in [(-12,7),(-6,-8),(-9,-11),(6,5),(12,8),(17,4),(18,12)]:
            m.box(x,y,87.8,1.36,1.8,.85,"b3aba2",top=LIP)
            m.column(x,y,88.65,.47,.16,BRONZE,8)
        for x in (-15,1,14):
            m.box(x,14,87.8,.72,.84,1.7,STONE,top=BRONZE)
