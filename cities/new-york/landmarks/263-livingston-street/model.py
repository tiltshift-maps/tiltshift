"""Livingston runs along local X, Hanover up the right edge."""
from art import brick, metal, glass, window

PLACE = dict(name="Cookie’s Department Store – 265 Livingston Street",
             at=[-73.98285155, 40.68879243], angle=-26.427,
             frame=320, view=[2, -5, 8, 19.79, 36, -16], group="building",
             replace=[[0, 0, 3, 3]])

buff = brick("d9c49e")
ivory = "f4e6c8"
shade = "a58b68"
blue = "244778"
red = "b73f52"
white = "eeefe9"
steel = metal("859393")


def elevation(m, wall, count, front):
    # Solid infill between the fluted piers. Two relief blocks per spandrel.
    length = wall.length
    # Keep interior piers fixed. Only the bay against each neighbor contracts.
    original = 36.09 if front else 31.40
    start = length-original if front else 0
    piers = [.26] + [start+.26+i*(original-.52)/count for i in range(1,count)] + [length-.26]
    wall.box(length/2, 9.06, length, .19, 1.04, "e7d6b3", .07)
    wall.box(length/2, 12.5, length, .34, .24, shade, .12)
    wall.box(length/2, 12.74, length, .4, .17, ivory, .16)
    wall.box(length/2, 13.22, length, .23, 1.12, ivory, .09)
    wall.box(length/2, 14.34, length, .38, .13, "c4ad8b", .14)
    for i, x in enumerate(piers):
        wall.box(x, 8.99, .5, .5, 5.51, "eadbbd", .2)
        if i == count:
            break
        step = piers[i+1]-x
        mid = x+step/2
        wall.panel(mid, 9.23, step-.65, .72, shade, .19)
        wall.panel(mid, 9.29, step-.8, .6, ivory, .22)
        for sign in [-1, 1]:
            wall.panel(mid+sign*step*.26,10.1,.17,2.4,ivory,.06)
            if m.detail:
                p = mid+sign*(step/2-1.04)
                wall.box(p,9.42,.72,.12,.3,"c8b28f",.26)
                wall.box(p,9.33,.32,.17,.5,ivory,.32)
        if m.detail:
            for j in range(12):
                s = x+.3+(step-.6)*(j+.5)/12
                wall.arch(s,13.38,.37,.79,"bda886",.24,4)
                wall.arch(s,13.38,.28,.66,"e5d5b5",.28,4)
                wall.panel(s,12.93,.31,.23,shade,.08)
                wall.panel(s,12.97,.22,.18,ivory,.12)
    # Blank framed boards with separate mounting depths on the return.
    z = 4.25 if front else 5.3
    depth = .18 if front else .43
    wall.box(length/2,z,length,depth+.04,9.05-z,red if front else white,depth/2)
    if front:
        for i, color in enumerate((white,blue,white)):
            inset = (.15,.24,.43)[i]
            wall.panel(length/2,z+inset,length-2*inset,9.05-z-2*inset,color,depth+.06+i*.045)


def shop(m, wall, divisions, doors=()):
    width = wall.length
    assert width > 1.43 and all(b-a > .27 for a,b in zip(divisions, divisions[1:]))
    assert 0 <= divisions[0] <= divisions[-1] <= width
    wall.box(width/2, 3.25, width, .36, 1, blue, .15)
    wall.panel(width/2,4.08,width,.16,red,.37)
    for i in range(round(width/2.85)):
        pitch = width/round(width/2.85)
        wall.panel((i+.5)*pitch,3.39,pitch-.12,.55,white,.37)
    for i, (a,b) in enumerate(zip(divisions,divisions[1:])):
        x, w = (a+b)/2, b-a
        wall.box(x,0,w,.2,3.25,"1f3960",.065)
        if i == 0 and len(divisions)>6:
            wall.panel(x,.05,w-.21,2.76,blue,.19)
            if m.detail:
                for j in range(10):
                    wall.panel(x,.29+j*.25,w-.27,.045,"192f4d",.23)
            continue
        sill = .09 if i in doors else .39
        # Entry, one Livingston display and the corner stay lit after hours.
        occupied = i in doors or (doors and i == 7) or len(divisions) == 2
        pane = (window if occupied else glass)(("53788a","678797","476373")[i%3])
        wall.panel(x,sill,w-.26,3.09-sill,pane,.2)
        if m.detail:
            wall.box(x,sill-.07,w-.2,.14,.07,steel,.21)
            wall.panel(x,2.76,w-.26,.065,"263747",.25)
            if i in doors:
                for k in (-1,0,1):
                    wall.box(x+k*w*.31,.08,.085,.13,2.68,steel,.25)
                for k in [-1,1]:
                    wall.box(x+k*.17,1,.06,.2,.58,ivory,.3)
            else:
                wall.panel(x,.41,.05,2.35,"223c54",.25)


def build(m):
    # Registered west faces of 33 and 37, then the south faces of 47.
    # Follow the small jog and tier junctions to the nearest mesh increment.
    west = [(-18.930,14.800),(-18.920,7.085),(-18.930,2.330),(-18.905,1.715)]
    north = [(16.455,14.825),(-6.995,14.825)]
    front_left = (-18.895,-15.8)
    rear_right = (16.65,14.825)
    base = [front_left,(16.67,-15.81),(16.67,-15.22),(19.29,-12.48),
            (19.56,-1.11),(19.93,14.790),(17.155,14.825),rear_right] + north + west
    main = [front_left,base[1],rear_right] + north + west
    m.prism(base,0,4.3,buff,cap="918a81")
    m.prism(main,4.3,15,buff,cap="b6b1a6")
    front = m.wall(*main[:2])
    side = m.wall(*main[1:3])
    elevation(m,front,5,True)
    elevation(m,side,4,False)
    stops = [2.45,7.22,11.4,15.6,19.75,23.83,27.91,32]
    shop(m,front,[0]+[s-.525 for s in stops]+[front.length],(2,))
    shop(m,m.wall(base[2],base[3]),[0,3.79])
    short = m.wall(*base[3:5])
    shop(m,short,[0,2.2,6.3])
    service = m.wall(*base[4:6])
    shop(m,service,[0])
    for s in (1.6,5.4):
        service.box(s,.88,1.89,.18,2.23,"454f52",.06)
        for i in range(9 if m.detail else 3):
            service.panel(s,1+i*(1.9/(9 if m.detail else 3)),1.72,.1,steel,.2)
    service.panel(13,.02,5,3.14,"716c65",.05)
    if m.detail:
        for i in range(17):
            service.panel(13,.15+i*.17,4.9,.05,steel,.1)
    # Parapet and three CityGML upstands.
    m.box(-1.1175,-15.64,15,35.555,.32,.19,ivory)
    m.box(16.49,-.34,15,.32,30.17,.19,ivory)
    # Carry the fitted boundaries up through the room walls and their caps.
    rooms = [
        (21, [(-18.925,5.075),(-5.23,5.075),(-5.23,14.825),north[1],*west[:2]]),
        (20.2, [(-18.9,-5.95),(-15.01,-5.95),(-15.01,-1.55),(-18.905,-1.55)]),
        (18.7, [(10.86,11.18),(16.64,11.18),(16.64,14.825),(10.86,14.825)])
    ]
    for h, ring in rooms:
        m.prism(ring,15,h-.18,brick("b69b80"),cap=False)
        m.prism(ring,h-.18,h,"dbd7c9")
    for x,y,z in [(-10.7,12.8,21),(-7.45,12.8,21),(-2.6,12.6,15),(.45,12.6,15),
                  (-17.1,2.65,15)]:
        m.box(x,y,z,2.41,3.1,.32,"606969")
        m.box(x,y,z+.32,2.18,2.92,1.12,steel,top="d5d4c6")
        for offset in (-.66,.66):
            if m.detail:
                m.column(x,y+offset,z+1.44,.54,.09,"495456",10)
                m.column(x,y+offset,z+1.53,.17,.05,steel,8)
            else:
                m.column(x,y+offset,z+1.44,.54,.14,"495456",6)
    for j in range(4):
        m.box(18.28,1.2+2.65*j,4.3,1.8,2.21,1,"a4a698",top="d4d1be")
    if m.detail:
        m.box(1,6,15,1.2,9,.57,steel)
        m.box(-2.5,2,15,5.8,1,.57,steel)
        for x,y in [(10,-8),(-7,-6),(7,5)]:
            m.column(x,y,15,.41,.7,"716b63",8)
            m.column(x,y,15.7,.52,.13,steel,8)
