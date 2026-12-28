"""Snook's three-bay front, Mercer Street. Positive Y runs into the lot."""
from art import brick, glass, metal, room_window

F = -13.184
R = 13.183
PLAN = [(-3.832,F),(3.826,F),(3.832,R),(-3.826,R)]
PLACE = dict(name="83 Mercer Street", group="building",
             at=[-74.00028495,40.72297814], angle=57.2746,
             view=[0,-7,16,19.96,40,-35], replace=[[0,0,3,4]],
             buildingCut=[[(3.04,F),(3.826,F),(3.832,R),(3.04,R)]])

ivory = "dfcaa9"
cream = "f3e3c5"
shade = "aa8769"
iron = metal("29282a")
sash = metal("505351")
roof = "aba698"


def build(m):
    b = m.box
    fine = m.detail
    m.prism(PLAN,0,24.2,brick("a96f55"),cap=roof)

    def strip(x,z,w,h,d,color):
        b(x,F-d/2,z,w,d,h,color)

    def pane(x,y,z,w,h,tint):
        a,c = x-w/2,x+w/2
        if y > 0:
            a,c = c,a
        m.quad((a,y,z),(c,y,z),(c,y,z+h),(a,y,z+h),tint)

    # Projecting shaft bases, recessed transoms and the central shop door.
    strip(0,0,7.65,24.2,.046,ivory)
    for i,x in enumerate((-2.43,0,2.43)):
        strip(x,.05,2.29,5.14,.09,sash if i==0 else cream)
        sill = .78 if i==0 else .24
        pane(x,F-.12,sill,1.99,3.83-sill,glass("43555b"))
        pane(x,F-.12,4.01,2,.96,glass("36434a"))
        if fine:
            strip(x,4.01,.065,.96,.155,ivory)
            strip(x,3.84,2.19,.12,.2,ivory)
            if i:
                strip(x,sill,.10,3.6,.16,cream)
                for s in (-1,1):
                    strip(x+s*.14,1.15,.045,.6,.21,shade)
            else:
                strip(x,.14,1.89,.48,.15,iron)
    for x in (-3.6,-1.215,1.215,3.6):
        m.column(x,F-.13,.54,.188,4.34,cream,12,upper=.153)
        for z,w,h in [(0,.43,.54),(4.88,.44,.31)]:
            strip(x,z,w,h,.38,ivory)
        if fine:
            for z in (.47,.63,4.77,4.88,5.08):
                m.column(x,F-.14,z,.222,.088,cream,12)

    floors = [(5.82,10.89),(11.04,15.39),(15.54,19.35),(19.5,22.78)]
    for k,(z,t) in enumerate(floors):
        for i,x in enumerate((-2.42,0,2.42)):
            low,high = z+.21,t-.36
            h = high-low
            strip(x,low-.1,2.09,h+.17,.10,shade)
            pane(x,F-.132,low,1.91,h,room_window(("455460","354552","53616a")[i],x,F,low))
            strip(x,low+h*.51,1.94,.085,.18,sash)
            if fine:
                strip(x,low,.062,h,.17,sash)
                strip(x,low-.125,2.12,.12,.30,cream)
                for s in (-1,1):
                    strip(x+s*.95,low,.074,h,.17,sash)
                    # Small curved spandrels at each shoulder of the iron head.
                    arc = [(.70,0),(.81,.025),(.90,.09),(.95,.18),(.97,.29)]
                    for (a,u),(c,v) in zip(arc,arc[1:]):
                        p,q = x+s*a,x+s*c
                        m.quad((p,F-.21,high-u),(q,F-.21,high-v),
                               (q,F-.21,high+.09),(p,F-.21,high+.09),ivory)
                strip(x,high+.08,2.14,.10,.225,cream)
        for x in (-3.61,-1.21,1.21,3.61):
            if abs(x)<2:
                m.column(x,F-.14,z,.156,t-z-.29,cream,10,upper=.132)
            else:
                strip(x,z,.36,t-z,.26,ivory)
            strip(x,t-.4,.43,.23,.34,cream)
            if fine:
                for y,w in [(z,.43),(z+.14,.37),(t-.53,.36),(t-.23,.43)]:
                    strip(x,y,w,.095,.37,ivory)
    for z in (5.66,10.92,15.42,19.38,22.81):
        strip(0,z-.2,7.64,.22,.37,shade)
        strip(0,z+.02,7.65,.14,.51,cream)
        if fine:
            strip(0,z-.29,7.64,.085,.31,cream)
    strip(0,5.18,7.64,.28,.31,ivory)
    strip(0,22.97,7.64,.89,.25,shade)
    for i in range(10):
        principal = i%3==0
        x = (i-4.5)*.79
        strip(x,23.0 if principal else 23.39,.237 if principal else .154,
              .86 if principal else .47,.81 if principal else .64,ivory)
        if fine:
            strip(x,23.74,.31 if principal else .21,.13,.86,cream)
            if principal:
                strip(x,23.13,.255,.25,.88,cream)
    strip(0,23.86,7.64,.32,.91,ivory)
    strip(0,24.18,7.64,.13,1.01,cream)

    # Escape balconies and successive parallel runs, with the rise to the right.
    for k,(z,t) in enumerate(floors):
        b(1.17,F-.83,z,4.61,1.23,.105,iron)
        b(1.17,F-1.41,z+1.04,4.61,.065,.07,iron)
        for j in range(25 if fine else 9):
            x = -1.10+j*4.54/(24 if fine else 8)
            b(x,F-1.41,z+.1,.038,.05,.94,iron)
        for x in (-1.1,3.44):
            b(x,F-.82,z+1.04,.053,1.18,.07,iron)
            if fine:
                m.beam((x,F-.25,z-.64),(x,F-1.35,z),.046,iron,4)
        if k<3:
            rise = floors[k+1][0]-z
            for y in (F-.53,F-1.22):
                m.beam((-.34,y,z+.1),(2.18,y,z+rise+.1),.084,iron,4)
            if fine:
                for j in range(1,16):
                    b(-.34+j*.1575,F-.875,z+.055+rise*j/16,.19,.68,.062,iron)

    # Rear loft sash. Leave exposed south masonry blind.
    for z,t in floors:
        for x in (-2.37,0,2.37):
            pane(x,R+.04,z+.54,1.48,t-z-1.21,room_window("455259",x,R,z))
            b(x,R+.09,z+.39,1.71,.20,.15,shade)
            if fine:
                b(x,R+.07,t-.67,1.74,.18,.24,ivory)
                b(x,R+.07,(t+z)/2,1.5,.09,.075,sash)
                b(x,R+.07,z+.54,.072,.09,t-z-1.21,sash)

    # CityGML faces registered to the photogrammetric perimeter.
    m.prism([(-3.827,10.13),(-2.01,10.13),(-2.01,8.85),(3.831,8.85),
             (3.832,R),(-3.826,R)],24.2,25.1,brick("a96f55"),cap="88867f")
    m.prism([(-2.34,-5.65),(3.828,-5.65),(3.831,8.85),(-2.01,8.85),
             (-2.01,10.13),(-3.827,10.13),(-3.827,8.08),(-2.34,8.08)],
            24.2,28,metal("756f65"),cap="bcb8ac")
    for x in (-1.17,.77,2.59):
        pane(x,-5.69,24.46,1.65,2.77,room_window("405660",x,-5.65,24.46))
    for y in (-1.86,3.14):
        b(.64,y,28,1.86,1.78,.16,sash)
        b(.64,y,28.16,1.63,1.54,.11,glass("556168"))
        if fine:
            b(.64,y,28.27,.055,1.54,.05,iron)
    for x in (-3.72,3.72):
        b(x,-9.41,24.2,.19,7.52,.6,ivory)
    b(0,F+.1,24.2,7.64,.2,.57,ivory)
    b(-3.72,1.22,24.2,.19,13.72,.6,ivory)
    for x,y,z in [(-2.47,-7.25,24.2),(2.52,11,25.1)]:
        b(x,y,z,1.26,1.32,1.18,"918d81")
        b(x,y,z+1.18,1.32,1.38,.09,"d0ccbd")
        m.column(x,y,z+1.27,.44,.075,iron,10)
