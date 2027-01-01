"""Esquire shoe polish works. Local north faces South 1st."""
from art import brick, glass, metal, room_window

PLACE = dict(name="The Esquire Building", group="building",
             at=[-73.96529706, 40.71493988], angle=-18.5985,
             replace=[[0, 0, 3, 3]], view=[7, 2, 25, 18.9, 61, -121])

BUFF = brick("cfb992")
STONE = "dfcdb0"
IRON = metal("383736")
COPING = "a99376"
TAR = "514b4c"
# Counterclockwise from the return by the rear service tower
LOFT = [(-2.92,-15.71), (25.55,-15.72), (25.54,18.57), (12.56,20.53),
        (-7.13,20.53), (-7.13,13.62), (-7.18,-7.55), (-2.93,-7.56)]
WEST = [(-35.01,-8.63), (-10.38,-8.69), (-7.18,-8.94),
        LOFT[6], LOFT[5], (-34.95,13.70)]
SOUTH = [(-4.07,-23.89), (23.99,-23.89), (23.99,-15.72),
         LOFT[0], (-4.07,-15.71)]


def sash(m, wall, x, z, width, height, balcony=False):
    tint = room_window("53606b", *wall.pt(x,z))
    if m.detail:
        wall.panel(x,z-.08,width+.20,height+.19,IRON,.042)
        wall.panel(x,z-.16,width+.32,.12,COPING,.09)
    wall.panel(x,z,width,height,tint,.086)
    if m.detail:
        wall.panel(x,z,.078,height,IRON,.132)
        if height > 2:
            for f in (.33,.67):
                wall.panel(x,z+height*f,width,.094,IRON,.134)
    if balcony:
        wall.box(x,z-.25,width+.43,.76,.14,"938677",.34)
        wall.panel(x,z+.74,width+.4,.10,IRON,.71)
        # Keep both end posts and the middle upright in overview.
        for j in range(0,9,1 if m.detail else 4):
            wall.panel(x+(j-4)*(width+.35)/8,z-.12,.056,.9,IRON,.71)
        if m.detail:
            for sign in (-1,1):
                wall.box(x+sign*(width+.35)/2,z+.74,.08,.7,.09,IRON,.35)


def elevation(m, wall, groups, side):
    # Whole and split loft bays, in order walking counterclockwise.
    step = wall.length/(sum(groups)+.65*len(groups))
    cursor = 0
    for k,n in enumerate(groups):
        span = step*(n+.65)
        center = cursor+span/2
        if m.detail:
            # Raised spandrel edges, sloping shoulders at the second floor,
            # gabled pier heads under the two smooth upper stories.
            for sign in (-1,1):
                wall.panel(center+sign*(n*step/2-.08),11,.14,22.2,"b8a17e",.05)
            x = cursor+.06
            w = step*.64
            wall.box(x,10.73,w,.32,.26,COPING,.09)
            wall.box(x,11,w*.88,.22,22.37,BUFF,.044)
            wall.box(x,33.04,.14,.28,.74,COPING,.11)
            wall.box(x,33.38,w,.34,.17,STONE,.1)
            for sign in (-1,1):
                a = wall.pt(x+sign*w/2,33.55,.23)
                b = wall.pt(x,34.08,.23)
                m.beam(a,b,.13,COPING)
        for j in range(n):
            x = center+(j-(n-1)/2)*step
            split = (side=="E" and k==0) or (side=="W" and k==4)
            balcony = side=="W" and ((k,j) in ((0,2),(3,0)))
            for i in range(7):
                z = (6.86 if side=="W" and i==0 else 6.12+i*5.54)
                if split:
                    for dz in (0,2.72):
                        sash(m,wall,x,z+dz,1.12,1.47)
                else:
                    sash(m,wall,x,z-(.36 if balcony else 0),min(1.69,.71*step),
                         4.36 if balcony else 3.98,balcony)
            if side=="N" or (side=="E" and k!=2):
                wall.panel(x,.79,1.67,3.64,glass("34393a"),.07)
                if m.detail:
                    for bar in range(-3,4):
                        wall.panel(x+bar*.22,.79,.053,3.64,IRON,.13)
        cursor += span
    for z,h,color in [(0,.58,"8b8073"),(33.22,.21,COPING),(45.46,.24,STONE)]:
        wall.box(wall.length/2,z,wall.length,.22,h,color)
    # Shallow raised shoulders at the two ends of the street front.
    if side in ("N","E"):
        ends = [wall.length] if side=="E" else [0 if wall.length < 15 else wall.length]
        for end in ends:
            run = 1 if end==0 else -1
            wall.box(end+run*1.85,45.7,3.7,.39,1.02,STONE,-.12)
            for j in range(5):
                wall.box(end+run*(3.95+.5*j),45.7,.5,.39,.87-.18*j,STONE,-.12)
    if m.detail:
        for i in range(10):
            wall.panel(wall.length/2,34.7+i*1.11,wall.length,.044,"ae9a80",.025)


def build(m):
    m.prism(LOFT,0,33.38,BUFF,cap=False)
    m.prism(LOFT,33.38,45.7,STONE,cap=TAR)
    m.prism(WEST,0,6.2,brick("97725c"),cap="70645b")
    m.prism(SOUTH,0,5.9,brick("96745f"),cap="83756a")
    east = m.wall(LOFT[1],LOFT[2])
    elevation(m,east,[3,1,3,3,1],"E")
    elevation(m,m.wall(LOFT[2],LOFT[3]),[2,3],"N")
    elevation(m,m.wall(LOFT[3],LOFT[4]),[3,3,2],"N")
    elevation(m,m.wall(LOFT[4],LOFT[6]),[3,2,2,1,3],"W")

    # Wythe lobby pair under a suspended glazed canopy
    for x in (13.6,17.2):
        east.panel(x,.05,1.75,4.18,IRON,.08)
        east.panel(x,.22,1.47,3.83,glass("35454b"),.14)
        east.panel(x,2.59,1.47,.14,IRON,.2)
        east.box(x-1.5,0,.84,.78,.67,"966950",.52)
        east.box(x-1.5,.67,.75,.7,.45,"657348",.52)
    east.box(15,4.59,7,1.94,.16,IRON,.94)
    if m.detail:
        for j in range(7):
            east.box(12+j,4.76,.91,1.67,.045,glass("849797"),.95)
        for x in (11.8,18.2):
            m.beam(east.pt(x,4.75,1.83),east.pt(x,6.08),.068,IRON)

    rear = m.wall(LOFT[0],LOFT[1])
    for x in (1.55,4.59,19.76,22.08,24.4,26.72):
        for i in range(7):
            sash(m,rear,x,6.67+5.54*i,1.5,4.03,x in (4.59,19.76))
    alley = m.wall(LOFT[7],LOFT[0])
    for i in range(6):
        for x in (2,5.6):
            sash(m,alley,x,11.84+i*5.54,1.42,3.73)

    # Rear shaft rises through the main deck. Its south face changes brick.
    umber = brick("79503f")
    rear.panel(9.27,5.91,11.21,39.79,umber,.025)
    m.box(9.27,-12.37,45.7,11.21,6.67,11.87,umber,top=False,bottom=False)
    m.box(9.27,-12.37,57.57,11.49,6.94,.33,"b5a087",top="79716c")
    for x in (8.38,16.45):
        for i in range(16):
            sash(m,rear,x,6.72+i*2.98,1.12,1.55)
    for x in (3.665,14.875):
        face = m.wall((x,-15.705),(x,-9.035)) if x>10 else m.wall((x,-9.035),(x,-15.705))
        for z in (47,50,53):
            sash(m,face,3.35,z,1.55,1.9)
    for x,y,w,d,h in [(15.9,7.18,7.08,13.12,48.9),(-3.56,-1.83,7.1,3.79,49.9),
                      (21.67,-3.8,6.31,3.5,50),(13.95,-3.35,6.11,5.09,53.9),
                      (-14.33,-2.68,10.54,11.94,10.1)]:
        z = 6.2 if x < -10 else 45.7
        m.box(x,y,z,w,d,h-z,"aa967e",top="696260",bottom=False)
        if m.detail:
            m.box(x,y,h-.21,w+.15,d+.15,.2,STONE,top=False)
            if x>0:
                for dx in (-1.32,1.32):
                    m.column(x+dx,y,h,.68,.48,metal("98958b"),8)
                    m.column(x+dx,y,h+.48,.49,.09,IRON,8)
    # Utility runs and skylight
    for x in (5.1,5.57,6.04):
        m.box(x,2,45.73,.21,16,.22,"975f48")
    m.box(1,-4,45.7,2.5,2.9,.42,"b8aea0",top=glass("495768"))
    # Break coping around the raised rear shaft.
    for wall in m.walls(LOFT)[1:]+[m.wall(LOFT[0],(3.665,-15.71)),
                                  m.wall((14.875,-15.72),LOFT[1])]:
        wall.box(wall.length/2,45.7,wall.length,.26,.43,STONE,-.14)
    street = m.wall(WEST[-2],WEST[-1])
    for j in range(7):
        street.panel(2.1+3.9*j,.32,3.22,4.66,metal("49484a"),.07)
    for i in range(4):
        for j in range(6):
            x,y = -33+3.25*i,-6.6+3.31*j
            m.box(x,y,6.2,2.83,2.65,.5,"aa9075",top="514238",bottom=False)
            if m.detail:
                m.box(x,y,6.7,2.41,2.25,.16,("77754c","576643","75644a")[(i+j*j)%3])
    for i in range(5):
        m.box(-1.2+i*5.54,-19.83,5.9,5.22,7.48,.23,"a89680",top="65554c")
