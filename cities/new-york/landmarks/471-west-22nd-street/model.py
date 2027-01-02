"""The joined Fitzroy Place houses. Local +Y goes into the garden."""
from math import cos, sin, pi
from art import glass, metal, room_window, brick

PLACE = dict(name="471 West 22nd Street", group="building",
             at=[-74.00377727, 40.74686784], angle=-29.05,
             replace=[[0, 0, 1.6, 1.6]],
             view=[0, -5.2, 9.3, 20.43, 62, 17])

iron = metal("313335")
wood = "995535"
sand = "d89f86"
lip = "edbda2"
slate = "494444"
F = -8.45


def build(m):
    # The footprint has slightly skewed sides, with intermediate collinear nodes.
    outline = [(-5.067,-8.449),(5.061,-8.451),(5.064,1.477),
               (5.067,8.449),(-5.062,8.452),(-5.062,7.513),(-5.064,1.533)]
    box = m.box
    m.prism(outline, 0, 17.7, "cf937e", "a59c8e")
    # Recessed closure to the displaced east survey wall. Follow its three segments.
    m.prism([(5.06,-8.32),(5.59,-8.32),(5.617,-2.822),(5.63,3.334),
             (5.636,7.69),(5.06,7.69)], 0, 17.36, brick("927066"), "90867c")
    m.prism([(-5.065,-2.08),(5.063,-2.08),(5.065,4.09),
             (0,4.09),(0,8.452),(-5.062,8.452)],17.7,20.4,
            brick("a57c69"), "dedbd1")

    def panel(x,y,z,w,h,color):
        a,b=x-w/2,x+w/2
        if y>0: a,b=b,a
        m.quad((a,y,z),(b,y,z),(b,y,z+h),(a,y,z+h),color)

    def fan(x,y,z,r,color):
        n=16 if m.detail else 8
        pts=[(x+r*cos(pi*i/n),y,z+r*sin(pi*i/n)) for i in range(n+1)]
        for a,b in zip(pts,pts[1:]):
            m.tri((x,y,z),a,b,color)

    def guard(x,z):
        box(x,F-.21,z-.09,1.42,.47,.12,slate)
        box(x,F-.403,z+.79,1.38,.065,.068,iron)
        count=10 if m.detail else 3
        for j in range(count+1):
            u=x-.65+1.30*j/count
            box(u,F-.403,z,.045,.045,.82,iron)
            if j in (0,count):
                box(u,F-.21,z+.8,.05,.38,.05,iron)
            elif m.detail and j%2:
                m.column(u,F-.403,z+.55,.054,.1,iron,6)
        if m.detail:
            box(x,F-.403,z+.14,1.33,.055,.045,iron)

    def sash(x,y,z,w,h,arched=False,balcony=False):
        s=-1 if y<0 else 1
        paint=room_window("526777",x,y,z)
        box(x,y+s*.024,z,w,.11,h,iron)
        panel(x,y+s*.102,z+.09,w-.17,h-.09,paint)
        if arched:
            fan(x,y-.08,z+h,w/2,iron)
            fan(x,y-.102,z+h,w/2-.085,paint)
        if m.detail:
            box(x,y+s*.11,z+h*.54,w-.08,.09,.068,iron)
            if arched:
                box(x,y-.112,z+h-.05,w,.085,.078,iron)
            if y==F and not arched:
                box(x,y-.075,z+h,w+.19,.19,.105,"bc836e")
        if balcony:
            guard(x,z)
        elif m.detail:
            box(x,y+s*.084,z-.09,w+.15,.24,.115,slate if y<0 else sand)

    # Raised rusticated parlor, scored blocks and radiating joints at arch heads.
    box(0,F-.006,0,10.10,.05,2.19,"ab7766")
    box(0,F-.067,2.19,10.11,.18,.16,lip)
    box(0,F-.007,2.35,10.11,.052,4.15,sand)
    box(0,F-.102,6.50,10.12,.28,.17,"b57963")
    box(0,F-.134,6.67,10.12,.32,.115,lip)
    bays=(-3.81,-1.27,1.27,3.81)
    if m.detail:
        for i in range(7):
            panel(0,F-.051,2.58+i*.446,10.08,.037,"925f51")
        for x in bays:
            for a in (-1,-.4,.4,1):
                m.beam((x+.62*a,F-.054,5.49),(x+1.13*a,F-.054,6.5),
                       .021,"966555",4)
    for j,x in enumerate(bays):
        if j!=1:
            sash(x,F,.42,1.19,1.38)
            sash(x,F,2.78,1.48,2.49,True,True)
        for z,w,h in [(7.14,1.23,2.58),(11.04,1.18,2.06),(14.39,1.13,1.65)]:
            sash(x,F,z,w,h,balcony=z==7.14)
        for z in (.43,2.82,7.14,11.04,14.39):
            sash(x,8.45,z,1.43,1.34 if z<1 else 2.35 if z<10 else 1.74)
        sash(x,-2.08,17.87,1.94,2.04)
        sash(x,8.45 if x<0 else 4.09,17.86,1.7,2.1)

    # Paired leaves beneath a recessed dark arch and semicircular transom.
    x=-1.27
    box(x,F-.054,2.32,1.76,.14,2.92,"4f3128")
    fan(x,F-.124,5.24,.88,"4f3128")
    fan(x,F-.148,5.24,.68,glass("334244"))
    for sign in (-1,1):
        u=x+.353*sign
        box(u,F-.138,2.35,.69,.085,2.77,wood)
        panel(u,F-.202,3.53,.49,1.43,glass("3b4747"))
        if m.detail:
            box(u,F-.185,2.58,.5,.055,.77,"79432c")
            box(u,F-.19,2.36,.66,.047,.136,metal("c59d5e"))
            box(x+sign*.073,F-.218,3.23,.044,.08,.29,"d2ac62")
            box(x+sign*.787,F-.16,4.98,.15,.24,.33,iron)
            panel(x+sign*.787,F-.3,5.04,.11,.2,"f1cf90")
    box(x,F-.16,5.12,1.47,.12,.105,"673925")
    box(x,F-.625,0,2.1,1.29,2.35,"bb8670")
    for i in range(12):
        box(x,F-1.42-.28*i,0,2.1,.28,2.35*(12-i)/13,sand)
    for u in (x-.989,x+.989):
        box(u,F-.65,3.21,.077,1.32,.08,iron)
        m.beam((u,F-1.28,3.25),(u,F-4.59,1.1),.058,iron,6)
        for i in range(0,12,1 if m.detail else 2):
            h=2.35*(12-i)/13
            box(u,F-1.42-.28*i,h-.02,.064,.063,1.04,iron)
        for y,z in [(-.23,2.35),(-1.28,2.35),(-4.59,.18)]:
            box(u,F+y,z-.04,.092,.09,1.03,iron)

    # Bracketed metal cornice with a lighter projecting drip edge.
    for z,d,h,c in [(16.6,.22,.12,iron),(16.72,.17,.5,"574942"),
                    (17.22,.48,.14,iron),(17.36,.58,.13,"73635a"),
                    (17.49,.63,.11,iron)]:
        box(0,F-d/2+.02,z,10.12,d,h,c)
    for i in range(16 if m.detail else 8):
        u=-4.8+9.6*i/(15 if m.detail else 7)
        box(u,F-.225,16.78,.17,.30,.44,iron)
        if m.detail: box(u,F-.32,17.045,.24,.22,.14,"78665a")

    # Two front decks and a smaller rear terrace with timber shade frame.
    box(0,-5.26,17.7,10.08,6.36,.1,"ab8165")
    box(0,-8.31,17.8,10.08,.24,.85,"ad7963",top="e4d8c5")
    for u in (-4.94,0,4.94):
        box(u,-5.12,17.8,.18,6.08,1.02,brick("a2715c"),top="dbc7b6")
    for u in (-2.5,2.5):
        box(u,-7.85,17.8,4.45,.52,.39,"786151")
        box(u,-7.85,18.19,4.39,.49,.52,"55663e")
    box(2.53,6.27,17.7,5.05,4.34,.09,"aa7653")
    box(2.53,8.32,17.79,5.03,.2,.94,"a57159")
    box(4.95,6.14,17.79,.18,4.15,.98,"b28067")
    for u in (.36,4.64):
        for y in (4.35,7.78):
            box(u,y,17.79,.125,.125,2.21,wood)
        box(u,6.07,20,.14,3.83,.16,wood)
    for i in range(11 if m.detail else 6):
        box(2.5,4.32+i*(.35 if m.detail else .7),20.16,4.61,.095,.12,"bd8860")
    for u,y in [(-2.6,.1),(2.44,1.65)]:
        box(u,y,20.4,1.38,1.53,.17,"958d81")
        box(u,y,20.57,1.14,1.29,.06,glass("63727a"))
    for u in (-4.4,4.35):
        box(u,2.85,20.4,.72,.78,.53,"ada79c",top="827b72")
