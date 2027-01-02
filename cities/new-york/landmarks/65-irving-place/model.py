from art import brick, metal, glass, room_window

X, Y = 13.039, 3.591
PLACE = dict(name="65 Irving Place", group="building",
             at=[-73.98714363, 40.73667718], angle=-29.062,
             view=[4.3, -1, 8, 20.17, 48, -21], frame=410,
             replace=[[0, 0, 2, 2]])

# Intersections of the east face of command 98 with the two long walls.
WEST_S, WEST_N = -12.47335, -12.46429

coal = brick("494c52")
iron = metal("24252c")
lip = metal("565960")
ebony = "191d26"
deck = "95857b"


def opening(wall, s, z, width, height, cols, rows, upper=False, door=False, original=None):
    # Each light shares the occupancy of its sash.
    fine = wall.model.detail
    pane = room_window("67808c" if upper else "506873", *wall.pt(s, z))
    wall.box(s, z, width, .105, height, ebony, .04)
    if door:
        wall.panel(s, z+.08, width-.13, height-.16, "343237", .12)
        wall.panel(s, z+height-.55, width-.24, .36, pane, .15)
        wall.box(s+.29, z+.85, .045, .12, .39, "c4ab79", .16)
        return
    a, b = width-.16, height-.17
    groups = cols//3 if width > 2.6 else 1
    for i in range(groups):
        center = s+a*((i+.5)/groups-.5)
        # Retain the original occupancy where the western jamb had to move.
        seed = center
        if original:
            seed = original[0]+(original[1]-.16)*((i+.5)/groups-.5)
        light = pane if groups == 1 else room_window("506873", *wall.pt(seed, z))
        wall.panel(center, z+.085, a/groups-.016, b, light, .115)
    if fine:
        for i in range(1, cols):
            wall.panel(s+a*(i/cols-.5), z+.085, .057 if i%3==0 else .028, b, iron, .149)
        for j in range(1, rows):
            wall.panel(s, z+.085+b*j/rows-.017, a, .068 if j*2==rows else .034, iron, .163)
    elif cols > 5:
        for i in range(3, cols, 3):
            wall.panel(s+a*(i/cols-.5), z+.085, .075, b, iron, .15)
    if upper:
        wall.box(s, z-.106, width+.18, .21, .106, lip, .075)
        wall.box(s, z+height, width+.16, .19, .155, iron, .072)
        if fine:
            wall.box(s, z+height+.155, width+.29, .255, .055, lip, .097)


def railing(m, a, b, z):
    wall = m.wall(a, b)
    n = max(1, round(wall.length/1.45))
    for i in range(n+1):
        wall.box(wall.length*i/n, z, .065, .065, .89, iron)
    for h in ([.17,.31,.45,.59,.73,.89] if m.detail else [.43,.89]):
        wall.box(wall.length/2, z+h, wall.length, .06, .05 if h==.89 else .03, iron)


def build(m):
    # Step back twice towards the west. Keep the two shop levels continuous.
    base = [(WEST_S,-Y),(X,-Y),(X,Y),(WEST_N,Y)]
    m.prism(base,0,3.35,coal,cap=False)
    m.prism(base,3.35,6.7,iron,cap=deck)
    for left, low, high, finish in [(-7,6.7,9.7,coal),(-1.8,9.7,15.55,coal)]:
        m.box((X+left)/2, 0, low, X-left, 2*Y, high-low, finish,
              top=deck, bottom=False)
    side = m.wall((0,-Y),(X,-Y))
    front = m.wall((X,0),(X,Y))
    # Narrow doorway on Irving, wider pier beside the second entry on 18th.
    shops = [(side,[(-10.88,2.92),(-7.26,3.78),(-4.22,1.18),
                   (-1.24,3.98),(3.55,4.88),(8.44,4.38),(11.64,1.62)]),
             (front,[(-2.12,2.02),(.31,2.26),(2.48,1.22)])]
    for wall, bays in shops:
        start = WEST_S if wall is side else -Y
        end = X if wall is side else Y
        mid = (start+end)/2
        span = end-start
        for z, depth, h, paint in [(3.17,.25,.18,iron),(6.43,.29,.16,ebony),
                                    (6.59,.42,.11,lip)]:
            wall.box(mid,z,span,depth,h,paint,depth*.42)
        for index, (s, width) in enumerate(bays):
            original = (-11.04,3.24) if wall is side and index == 0 else None
            door = width < 1.3
            opening(wall,s,.04 if door else .5,width,2.94 if door else 2.48,
                    3*round(width/.8),5,door=door,original=original)
            opening(wall,s,3.66,width,2.26,3*round(width/.8),5,original=original)
            if m.detail:
                wall.box(s,3.57,width+.07,.21,.09,lip,.086)
                wall.box(s,5.92,width+.07,.21,.075,lip,.086)
                for i in range(round(width/1.25)):
                    n = round(width/1.25)
                    wall.panel(s+width*((i+.5)/n-.5),6.025,width/n-.08,.33,"35373c",.06)
                if not door:
                    wall.box(s,.39,width+.06,.2,.11,iron,.075)
        for (s,w),(t,v) in zip(bays,bays[1:]):
            wall.box((s+w/2+t-v/2)/2,3.35,.19,.18,3.08,ebony,.071)
    for wall, centers in [(side,[-1.0,3.42,6.72,11.22]),(front,[-2.24,0,2.24])]:
        for i,(sill,h) in enumerate([(6.84,2.32),(10.15,1.92),(13.22,1.25)]):
            for s in centers:
                opening(wall,s,sill,1.39 if wall is front else 1.22,h,4,6-2*i,True)
    opening(side,-5.98,6.84,1.17,2.32,4,6,True)
    for x,z in [(-1.8,10.08),(-1.8,13.16),(-7,6.93)]:
        back = m.wall((x,0),(x,-Y))
        for s in (-1.43,1.43):
            opening(back,s,z,2.2,2.1 if z<13 else 1.86,6,4)
    # Box cornice on Irving only, with projecting modillions.
    for z,d,h,p in [(14.5,.21,.53,iron),(15.03,.68,.32,ebony),(15.35,.86,.2,lip)]:
        front.box(0,z,7.18,d,h,p,d*.44)
    for i in range(13):
        front.box((i-6)*.54,14.78,.17,.46,.25,iron,.27)

    for left,right,z in [(-12.34,-7.05,6.7),(-6.83,-1.86,9.7),(-1.63,12.89,15.55)]:
        railing(m,(left,-3.42),(right,-3.42),z)
        if z>7:
            railing(m,(left,3.42),(left,-3.42),z)
        if z>10:
            railing(m,(right,-3.42),(right,3.42),z)
            m.box(6.5,-3.433,z,6.28,.316,1.13,coal)
            m.box(6.5,-3.433,z+1.13,6.37,.37,.08,lip)

    # Glazed stair enclosure with dark grid on the main terrace.
    m.box(2.05,.36,15.55,5.28,4.44,2.1,glass("63757c"),top=False,bottom=False)
    m.box(2.05,.36,17.65,5.5,4.64,.13,iron)
    for i in range(7):
        for y in (-1.86,2.58):
            m.box(-.59+i*.88,y,15.55,.077,.133,2.1,iron)
        for j in range(5):
            m.box(-.59+i*.88,.36+(j-2)*.868,17.78,.785,.775,.035,glass("91aab0"))
    for x in (-.59,4.69):
        for i in range(-1,2):
            m.box(x,.36+i*1.11,15.55,.133,.077,2.1,iron)
    for x,y,z in [(8.72,2.74,15.55),(-10,2.6,6.7)]:
        m.box(x,y,z,1.48,1.14,.8,"787979")
        m.column(x,y,z+.8,.42,.085,iron,12)
        if m.detail:
            for i in range(5):
                m.box(x,y-.581,z+.13+i*.123,1.31,.06,.05,lip)
