"""Livingston at Hoyt. Local +Y faces the bus lane, +X goes toward 228."""
from art import brick, glass, metal, room_window

F = 9.39265
R = -9.39174
A, B = -3.16, -6.14
J = -1.065

def west(y):
    return -3.35811 + (F-y)*.000606

def east(y):
    return west(y)+6.70459

PLACE = dict(name="226 Livingston Street", group="building",
             at=[-73.98515317, 40.68918828], angle=-26.74831,
             view=[0,8.1,7.95,20.93,64,-148], detail=48,
             replace=[[0,0,1.4,1.4]],
             buildingCut=[[(west(y)+d,y) for y,d in
                           [(R+.01,.001),(R+.01,.05),(F-.01,.05),(F-.01,.001)]]])

def build(m):
    brown = "aa7d69"
    trim = "c19579"
    light = "d7ad8e"
    iron = metal("363940")
    slate = metal("454c51")
    sash = "302d31"
    common = brick("916253")
    box = m.box
    footprint = [(west(R),R),(east(R),R),(east(F),F),(west(F),F)]
    tower = [(west(A),A),(J,A),(J,B),(east(B),B),(east(F),F),(west(F),F)]
    apron = footprint[:2]+[(east(B),B),(J,B),(J,A),(west(A),A)]
    m.prism(footprint,0,5.2,common,cap=False)
    m.cap(apron,5.2,"797575")
    m.prism(tower,5.2,14.14,common,cap="a09b94")

    # Projecting stones around the upper sashes, plain remodeled base.
    def front(x,z,w,h,paint,depth=.06,start=0):
        box(x,F+start+depth/2,z,w,depth,h,paint)

    front(-.006,0,6.703,13.83,brown,.025)
    front(-.006,0,6.703,4.42,"926955",.018,.025)
    front(2.31,.02,1.17,2.85,"52392f",.05,.043)
    front(2.31,.06,1.01,2.19,"745348",.042,.093)
    front(2.31,1.38,.36,.36,iron,.035,.135)
    front(2.31,1.43,.27,.26,glass("577380"),.03,.17)
    front(1.94,.79,.07,.22,metal("cbac78"),.05,.14)
    aluminum = metal("b5baba")
    front(-.67,.04,4.46,2.8,aluminum,.055,.043)
    for x,w in [(-2.34,.94),(-1.01,1.56),(.67,1.63)]:
        front(x,.13,w,2.62,room_window("80a1ac",x,F,.13),.03,.098)
    front(-1.97,.97,.035,.52,iron,.07,.13)
    front(.67,.79,1.63,1.04,glass("a6b7b4"),.025,.128)
    front(.02,2.85,5.93,1.56,"293848",.1,.043)
    front(.02,2.94,5.73,1.38,"80635a",.04,.143)
    front(.02,3.11,5.15,1.05,metal("203b55"),.21,.183)
    if m.detail:
        front(2.97,2.98,.16,.17,"9b3730",.17,.143)
        front(-.67,.025,4.44,.06,slate,.24,.098)

    def cooler(x,z):
        front(x,z,.71,.41,"d6cbbb",.41,.11)
        front(x,z+.055,.61,.3,slate,.02,.52)
        if m.detail:
            for n in range(5):
                front(x,z+.08+.058*n,.61,.024,aluminum,.025,.54)

    # Wide second floor opening with low guards and a central through-window AC.
    front(0,4.94,5.04,2.32,sash,.055,.025)
    for i in range(6):
        x = (i-2.5)*.825
        front(x,5.02,.755,2.16,room_window("597687",x,F,5.02),.03,.08)
        if m.detail:
            front(x,5.99,.76,.071,sash,.04,.11)
            for z in (5.11,5.28):
                front(x,z,.75,.029,iron,.033,.15)
            for dx in (-.34,.34):
                front(x+dx,5.02,.031,.35,iron,.081,.102)
    cooler(.41,5.03)

    if m.detail:
        # Thin course joints across the brownstone piers.
        for i in range(14):
            z = 7.62+i*.45
            for x,w in [(-3.115,.44),(-1.05,.52),(1.05,.52),(3.115,.44)]:
                front(x,z,w,.019,"936956",.018,.025)

    for row,(z,h) in enumerate([(8.14,2.05),(11.38,1.78)]):
        for x in (-2.1,0,2.1):
            front(x,z-.06,1.54,h+.39,trim,.105,.025)
            front(x,z,1.13,h,sash,.035,.13)
            front(x,z+.08,1.01,h-.16,room_window("506b7c",x,F,z),.024,.165)
            front(x,z+h*.48,1.06,.07,sash,.03,.19)
            front(x,z-.13,1.65,.16,light,.28,.025)
            front(x,z+h+.31,1.72,.115,light,.295,.025)
            if m.detail:
                for side in (-1,1):
                    for dx in (.6,.72):
                        front(x+side*dx,z+.04,.046,h+.19,light,.049,.13)
                    front(x+side*.59,z-.25,.13,.12,trim,.16,.025)
                for i in range(11):
                    front(x+(i-5)*.098,z+h+.03,.069,.085,light,.043,.13)
                # Central boss and two smaller corner studs.
                for dx in (-.655,0,.655):
                    r = .063 if dx else .095
                    m.beam((x+dx,F+.13,z+h+.212),(x+dx,F+.19,z+h+.212),r,"906551",8)
                    m.beam((x+dx,F+.19,z+h+.212),(x+dx,F+.214,z+h+.212),r*.6,light,8)
            if x==0:
                cooler(x,z+.065)

    front(0,13.81,6.69,.64,slate,.15)
    for z,d,h in [(13.77,.22,.09),(14.25,.39,.12),(14.37,.51,.13)]:
        front(0,z,6.69,h,iron,d)
    for i in range(14):
        x = (i-6.5)*.475
        front(x,13.89,.16,.36,iron,.14,.15)
        if m.detail:
            front(x,14.09,.19,.16,slate,.105,.29)

    # Two uncovered rear elevations above the low return.
    for y,xs in [(A,[-2.2]),(B,[.05,2.21])]:
        for z in (5.88,8.85,11.81):
            for x in xs:
                box(x,y-.03,z,1.05,.06,1.66,sash)
                box(x,y-.08,z+.075,.91,.04,1.51,room_window("627984",x,y,z+.83))
                box(x,y-.1,z-.08,1.2,.2,.12,"bea68c")
                if m.detail:
                    box(x,y-.12,z+.8,.94,.04,.06,sash)
    for ring,z in [(tower,14.14),(apron,5.2)]:
        for i,wall in enumerate(m.walls(ring)):
            if ring is apron and i in (2,3,4):
                continue
            wall.box(wall.length/2,z,wall.length,.14,.27,slate,out=-.07)
    # Modest service fittings on the otherwise clear membrane.
    box(2.12,-4.48,14.14,1.42,1.69,.16,slate)
    box(2.12,-4.48,14.3,1.26,1.53,.07,"bdc2bd")
    for x,y in [(-2.73,-2.24),(2.81,2.62)]:
        m.column(x,y,14.14,.13,.31,iron,8)
        m.column(x,y,14.45,.19,.05,aluminum,8)
    if m.detail:
        for y in (-2.8,-.55,1.7,3.95,6.2,8.45):
            box(0,y,14.14,6.36,.046,.02,"878683")
