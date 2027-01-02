"""Washington Place at Sixth Avenue. Local survey axes in metres."""
from art import ashlar, brick, glass, metal, room_window, warm

PLACE = dict(name="88 Washington Place", group="building",
             at=[-74.00041186, 40.73196663], angle=0,
             view=[-1, 5, 10, 19.21, 57, 159], detail=55,
             replace=[[0, 0, 2, 2]])

# Start at the intersection and walk south along the avenue.
N, W = (-.1109, 22.9761), (-19.4897, -11.997)
S, E = (-.9395, -22.4326), (19.9836, 10.0165)
rear = [S, (.089, -20.807), (4.026, -14.682), (6.546, -10.8235),
        (10.8611, -4.1312), (15.902, 3.6866)]
court = [(-8.03, -18.445), (-6.094, -15.449), (-7.219, -14.825),
         (-4.344, -10.637), (-5.406, -9.887), (1.156, .551),
         (2.156, .051), (3.094, 1.488), (11.274, -3.49)]
upper = [N, W] + court + [E]
pent = [(.094, 17.301), (-16.906, -13.448)] + court + [(17.46, 6.103)]
iron = metal("393437")
stone = ashlar("e6ded0")
clay = brick("b47759")
edge = "f5e9d3"


def shop(m, wall, left, right, door):
    w = right-left
    s = (left+right)/2
    assert w > 1.6
    wall.panel(s, .04, w, 3.77, iron, .05)
    count = 2 if door else round(w/1.45)
    pitch = (w-.20)/count
    assert pitch > .14
    for i in range(count):
        x = left+.1+pitch*(i+.5)
        wall.panel(x, .16 if door else .43, pitch-.09,
                   2.31 if door else 2.04, glass("40545b" if door else "577077"), .082)
        if m.detail:
            wall.panel(x, 3.09, pitch-.09, .61, glass("83999b"), .084)
            if door:
                wall.box(s+(.16 if i else -.16), .94, .046, .15, .57, "c9b899", .069)
    wall.box(s, 3.81, w+.21, .19, .115, edge, .043)
    if m.detail:
        wall.panel(s, 2.55, w-.18, .45, "564a46", .083)
        for x in (left, right):
            wall.box(x, .09, .12, .185, 3.69, iron, .033)


def frontage(m, wall, avenue):
    length = wall.length
    bays = 11 if avenue else 6
    accents = (2, 5, 8) if avenue else (2, 3)
    openings = ([(1,7.5), (8.5,11.4), (12.4,19.9), (21,23.7),
                 (24.7,30.6), (31.6,35), (36,39.2)] if avenue else
                [(.8,5.1), (6.2,9.8), (10.9,14.1), (15.2,22.95)])
    for i, (a,b) in enumerate(openings):
        shop(m, wall, a,b, i in ((3,6) if avenue else (0,2)))
        x = a-.49
        wall.box(x, 1.93, .25, .22, .69, iron, .08)
        wall.panel(x, 2.01, .185, .53, warm("ffe1ad"), .21)
    if not avenue:
        wall.box(length-.45, 1.93, .25, .22, .69, iron, .08)
        wall.panel(length-.45, 2.01, .185, .53, warm("ffe1ad"), .21)
        wall.box(3.05, 2.86, 3.27, 3.62, .49, "173e38", 1.77)
        for z in (2.9,3.28):
            wall.box(3.05, z, 3.31, 3.66, .042, "d8bf8e", 1.77)
        for x in (1.54,4.56):
            wall.box(x, 0, .085, .085, 2.9, iron, 3.39)
    for z,h,d,col in [(4.56,.16,.34,edge),(16.71,.34,.16,stone),
                      (19.98,.43,.2,stone),(20.41,.19,.39,edge)]:
        wall.box(length/2,z,length,d,h,col)
    for i in range(bays):
        special = i in accents
        x = (i+.5)*length/bays
        if not avenue and special:
            x += .57 if i == 2 else -.57
        w = 2.53 if special else 1.81
        if special:
            wall.panel(x,4.76,w+.14,15.18,"524440",.093)
        for f in range(5):
            z = 4.85+3.04*f
            h = 2.75 if special else 2.49
            wall.panel(x,z,w,h,iron,.113)
            col = room_window(("607d89","78939e","587583")[(i+2*f)%3],*wall.pt(x,z+1.35))
            wall.panel(x,z+.33,w-.16,h-.42,col,.147)
            if m.detail:
                for dx in ((-.69,.69) if special else (0,)):
                    wall.panel(x+dx,z+.31,.067,h-.36,iron,.18)
                for dz in (.95,h-.57):
                    wall.panel(x,z+dz,w-.14,.048,iron,.192)
                wall.box(x,z-.04,w+.09,.27,.083,"715548",.062)
                for dx in (-w/2,w/2):
                    wall.box(x+dx,z,.078,.20,h,"483936",.093)
    if m.detail:
        for j in range(17):
            z = 5.07+.696*j
            x = .28 if avenue else length-.28
            wall.panel(x,z,.56,.126,"734637",.044)
            for i in accents:
                if not avenue and i==3:
                    continue
                mid = (i+.5)*length/bays if avenue else length/2
                for sign in (-1,1):
                    wall.panel(mid+sign*(1.54 if avenue else 2.98),z,.41,.1,"864b39",.053)
        for z in (7.68,10.72,13.76,17.51,18.12,18.73,19.34):
            wall.panel(length/2,z,length,.061,"975f48",.034)


def build(m):
    footprint = [N,W]+rear+[E]
    m.prism(footprint, 0,.61,"554f4c",cap=False)
    m.prism(footprint, .61,4.65,stone,cap=False)
    m.prism(footprint, 4.65,10.8,clay,cap=False)
    m.cap(rear[:-1]+court[::-1],10.8,"b8997d")
    m.prism(upper,10.8,20.6,clay,cap=False)
    m.cap([N,W,pent[1],pent[0],pent[-1],E],20.6,"736c65")
    m.prism(pent,20.6,23.7,brick("977361"),cap="b7aba0")
    # Low return walls and planters inside the lower terrace.
    for a,b in zip(rear, rear[1:-1]):
        side = m.wall(a,b)
        side.box(side.length/2,10.8,side.length-.08,.22,.76,"aa826c",-.15)
        side.box(side.length/2,11.56,side.length-.06,.27,.09,stone,-.15)
    deck = m.wall(rear[2],rear[3])
    for x in (-2,1,4,7,10):
        deck.box(x,10.8,2.35,.68,.47,"735344",-1)
        deck.box(x,11.27,2.23,.59,.41,"627347",-1)
    if m.detail:
        for j in range(12):
            deck.box(4,10.8,14,.048,.023,"94705d",-1.7-.43*j)
    frontage(m,m.wall(N,W),True)
    frontage(m,m.wall(E,N),False)

    for a,b in [(court[4],court[5]),(court[7],court[8]),(W,court[0])]:
        wall = m.wall(a,b)
        n = int(wall.length/3)
        for j in range(n):
            x = (j+.5)*wall.length/n
            for z in (11.36,14.4,17.44):
                wall.panel(x,z,1.62,2.19,iron,.05)
                wall.panel(x,z+.14,1.45,1.94,room_window("65808b",*wall.pt(x,z+1.35)),.088)
                if m.detail:
                    wall.panel(x,z,.063,2.14,iron,.114)
    for a,b,n in [(pent[0],pent[1],10),(pent[-1],pent[0],6)]:
        wall = m.wall(a,b)
        for i in range(n):
            x = wall.length*(i+.5)/n
            wall.panel(x,20.84,2.19,2.47,iron,.041)
            wall.panel(x,20.94,1.99,2.24,room_window("536a73",*wall.pt(x,20.94)),.08)
            if m.detail:
                wall.panel(x,20.88,.073,2.36,iron,.119)
            wall.box(x,23.7,wall.length/n,.24,.23,stone,-.13)
    for a,b,n in [(N,W,11),(E,N,6)]:
        wall = m.wall(a,b)
        wall.box(wall.length/2,20.6,wall.length-.34,.28,.46,"988778",-.19)
        for i in range(n):
            x = wall.length*(i+.5)/n
            wall.box(x,20.6,2.66,.78,.59,"665446",-.92)
            wall.box(x,21.19,2.58,.7,.38+.13*(i%3),"566433",-.92)
            if m.detail and i%3==1:
                m.ellipsoid(*wall.xy(x,-.9),21.83,.52,.53,.88,"728042",8,5)
    roof = m.wall(pent[0],pent[1])
    for s,d,w,t in [(17,-2.1,10,.54),(15,-4.7,7,.68),(28,-2,5,.47),
                    (12,-3.4,.62,3),(25.8,-3.8,.58,3.2),(5,-8,.43,6)]:
        roof.box(s,23.7,w,t,.36,"857e76",d)
        if m.detail:
            roof.box(s,24.06,w-.05,t-.05,.06,"b9b4aa",d)
    for s,d in [(10,-6),(21,-5.1),(30,-4.2),(6,-11)]:
        roof.box(s,23.7,1.62,1.19,.65,"756e65",d)
        m.column(*roof.xy(s,d),24.35,.46,.22,"494847",10)
        m.column(*roof.xy(s,d),24.57,.16,.05,"bbb7a9",8)
