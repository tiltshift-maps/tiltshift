from art import brick, metal, glass, room_window

PLACE = dict(name="144 West 23rd Street", at=[-73.99459957, 40.74334793],
             group="building", angle=-28.98, replace=[[0, 0, 3, 3]],
             view=[0, 7, 20, 19.13, 38, -164], frame=335)

W, E = -11.313, 11.321
masonry = brick("544f53")
base = brick("444550")
roof = "68676b"
iron = metal("292e37")
rail = metal("c7c7c2")
slab = "97928a"


def build(m):
    box = m.box

    def panel(x, y, z, width, height, paint, side=1):
        assert width > 0 and height > 0
        a, b = x + side*width/2, x - side*width/2
        m.quad((a,y,z), (b,y,z), (b,y,z+height), (a,y,z+height), paint)

    # Street is local north. Preserve both offsets in the entrance court.
    plan = [(W,-14.51),(E,-14.51),(E,15.385),(2.719,15.385),
            (2.719,11.042),(-1.59,11.042),(-1.59,12.527),
            (-2.815,12.527),(-2.815,15.385),(W,15.385)]
    m.prism(plan, 0, 4.4, base, "a39f96")
    m.prism([(W,-14.51),(E,-14.51),(E,-4.9),(W,-4.9)],4.4,5,base,"918c85")
    m.prism([(W,7.84),(-7.5,7.84),(-7.5,9.96),(-2.46,9.96),
             (-2.46,11.042),(-1.59,11.042),(-1.59,12.527),
             (-2.815,12.527),(-2.815,15.385),(W,15.385)],4.4,5.2,base,roof)

    # Perimeter of the residential floors with recessed balcony doors.
    high = [(W,-3.15),(-7.68,-3.15),(-7.68,-4.9),(7.07,-4.9),
            (7.07,.18),(E,.18),(E,7.6),(7.5,7.6),(7.5,11.042),
            (5.34,11.042),(5.34,9.86),(2.6,9.86),(2.6,11.042),
            (-2.46,11.042),(-2.46,9.45),(-5.36,9.45),(-5.36,9.96),
            (-7.5,9.96),(-7.5,7.84),(W,7.84)]
    m.prism(high,4.4,39.2,masonry,roof)
    for a,b,y,h in [(W,-7.68,-3.15,35.6),(7.07,E,.18,35.9)]:
        m.prism([(a,-4.9),(b,-4.9),(b,y),(a,y)],5,h,masonry,"878485")

    box(-3.91,9.69,38.99,2.90,.54,.21,masonry,top=roof)
    box(3.97,10.45,38.99,2.74,1.18,.21,masonry,top=roof)

    # Folded parapet above the two central bays.
    for a,b,y,lo,hi in [(-7.5,-2.46,9.96,39.25,40.25),
                         (-2.46,0,11.042,40.25,40.82),
                         (0,7.5,11.042,40.82,39.25)]:
        m.quad((b,y,39.2),(a,y,39.2),(a,y,lo),(b,y,hi),masonry)
        m.quad((a,y-.22,39.2),(b,y-.22,39.2),(b,y-.22,hi),(a,y-.22,lo),masonry)
        m.quad((a,y,lo),(a,y-.22,lo),(b,y-.22,hi),(b,y,hi),slab)
    box(-2.37,10.48,39.2,.18,1.11,1.04,masonry)
    for x,y in [(-9.12,7.72),(9.4,7.48)]:
        box(x,y,39.2,3.1 if x<0 else 3.8,.24,.48,base)

    def opening(x,y,z,w,h,side=1,vent=False):
        tone = room_window("536878",x,y,z)
        if m.detail:
            panel(x,y+.023*side,z-.07,w+.14,h+.14,iron,side)
            box(x,y+.069*side,z-.09,w+.19,.16,.08,slab)
            panel(x,y+.07*side,z,.047,h,rail,side)
        panel(x,y+.045*side,z,w,h,tone,side)
        if vent:
            panel(x,y+.035,z-.57,w*.68,.36,iron)
            if m.detail:
                for k in range(3):
                    panel(x,y+.055,z-.51+k*.105,w*.62,.025,"697076")

    def balcony(x,y,z,w,reach):
        box(x,y+reach/2-.035,z-.16,w,reach+.07,.18,slab)
        front = y+reach-.06
        n = 10 if m.detail else 3
        for j in range(n+1):
            u = x+(w-.1)*(j/n-.5)
            panel(u,front,z,.045 if m.detail else .065,1,rail)
        box(x,front,z+.96,w,.078,.075,rail)
        for sign in [-1,1]:
            u=x+sign*(w/2-.05)
            box(u,(front+y)/2,z+.967,.06,front-y,.06,rail)
            if m.detail:
                for j in range(1,5):
                    v=y+(front-y)*j/5
                    m.quad((u,v,z),(u,v+.04,z),(u,v+.04,z+1),(u,v,z+1),rail)

    for i in range(12):
        z=4.65+2.88*i
        for x,y,w in [(-6.42,9.96,1.18),(-1.19,11.042,1.53),
                      (1.19,11.042,1.53),(6.42,11.042,1.18)]:
            opening(x,y,z+.75,w,1.58,vent=True)
        for x,y,w,reach in [(-9.09,7.84,3.04,1.47),(-3.91,9.45,2.86,1.36),
                            (3.97,9.86,2.7,1.48),(9.39,7.6,3.62,1.53)]:
            full = i<11 and (i or abs(x)>5)
            opening(x,y,z+.11 if full else z+.76,w-.49,2.22 if full else 1.57)
            if full:
                balcony(x,y,z+.46 if i==0 else z,w,reach)
        for x in [-9.48,-6.34,-4.12,-1.8,.47,2.85,5.53,9.13]:
            y = -4.9 if i<11 or abs(x)<7 else (-3.15 if x<0 else .18)
            opening(x,y,z+.74,1.47,1.54,-1)

    # Two separate retail fascias and a glazed entrance set into the court.
    for x,z in [(7.02,4.4),(-7.06,5.2)]:
        box(x,15.29,z,8.45,.23,.12,iron)
        box(x,15.44,3.29,7.65,.12,.98,base)
        for j in range(2):
            u=x+(j-.5)*3.99
            box(u,15.43,.06,3.56,.16,3.1,iron)
            for k in range(3):
                panel(u+(k-1)*1.135,15.53,.41,1.06,2.65,glass("49606a"))
            if m.detail:
                for sign in [-1,1]:
                    box(u+sign*1.86,15.41,0,.27,.14,.4,slab)
    box(0,12.56,3.38,5.56,.26,1.26,iron)
    box(.56,11.77,0,4.29,1.47,3.39,iron)
    box(-2.19,12.52,0,1.2,.14,3.4,iron)
    for j in range(4):
        x=-1.04+1.06*j
        panel(x,12.55,2.69,.98,.61,glass("779098"))
        for k in range(4):
            panel(x,12.56,.26+.59*k,.84,.5,glass("445a63"))
    panel(-2.19,12.62,2,.83,.5,glass("485764"))
    if m.detail:
        for x in [-3.15,3.05]:
            box(x,15.5,1.95,.14,.26,.84,iron)
            panel(x,15.64,2,.08,.71,rail)

    # Service core, elevated cistern and condenser bank.
    core=[(-3.4,-.07),(3.46,-.07),(3.46,2.6),(2.77,2.6),
          (2.77,6.25),(-2.87,6.25),(-2.87,2.77),(-3.4,2.77)]
    m.prism(core,39.2,44.6,base,"94918c")
    for x in [-1.52,1.52]:
        for y in [1.65,4.69]:
            box(x,y,44.6,.32,.86,.84,iron)
    box(0,3.17,45.44,4.51,4.51,.29,iron)
    m.column(0,3.17,45.73,2.14,3.55,metal("878789"),20,cap=False)
    m.column(0,3.17,49.28,2.23,.94,"a68a72",20,upper=.13)
    if m.detail:
        for j in range(5):
            m.column(0,3.17,45.8+j*.84,2.19,.071,iron,20)
    for x,y in [(4.6,5.1),(6.25,5.1),(-6,1.4),(-6,-.66)]:
        box(x,y,39.2,1.48,1.8,.86,slab)
        m.column(x,y,40.06,.55,.14,iron,10)
    for x in [-8,-4,3.6,7.7]:
        box(x,-9.1,5,2.05,2.3,.74,metal("858689"))
        m.column(x,-9.1,5.74,.69,.17,iron,10)
