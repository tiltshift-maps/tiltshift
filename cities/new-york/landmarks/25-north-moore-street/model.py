"""Merchants' cold store, converted to The Atalanta."""
from art import glass, metal, room_window

PLACE = dict(name="The Atalanta", group="building", at=[-74.00714058, 40.72001127],
             angle=-7.47413, replace=[[0, 0, 3, 3]], view=[1, -2, 29, 18.83, 58, -24])

X, Y = 16.652, 11.425
stone, trim, shadow = "d6cbb8", "eee4cf", "ad9d87"
steel, bronze = metal("454948"), metal("8d8569")


def loft(w, s, z, width, floor, bay):
    m = w.model
    arch = floor == 14
    h = 1.64 if arch else 2.06
    color = ("526978", "405866", "61717a")[(bay + floor * 2 + floor//4) % 3]
    pane = room_window(color, *w.pt(s, z))
    w.panel(s, z, width, h, pane, .065)
    if arch:
        # Segmental head under a matching pale archivolt.
        count = 8 if m.detail else 4
        for i in range(count):
            def point(j, up):
                t = 2*j/count - 1
                return w.pt(s + width*t/2, z+h+.54*(1-t*t)+up, .065 if not up else .1)
            a, b = point(i, 0), point(i+1, 0)
            m.tri(w.pt(s, z+h, .065), b, a, pane)
            m.quad(a, b, point(i+1, .18), point(i, .18), trim)
    if m.detail:
        w.panel(s, z-.09, width+.16, .09, steel, .1)
        w.panel(s, z+h*.47, width, .075, steel, .12)
        for sign in (-1, 1):
            w.panel(s+sign*(width/2+.05), z, .1, h, shadow, .105)
            w.panel(s+sign*width/6, z, .15, h+(.45 if arch else 0), "938e7d", .16)
            w.panel(s+sign*width/6-.03, z, .05, h, trim, .19)


def canopy(w, s, span, entry):
    m = w.model
    w.box(s, 4.08, span, 2.52, .11, glass("9faeaa"), 1.24)
    w.box(s, 4.04, span+.05, .12, .21, bronze, 2.51)
    for side in (-1, 1):
        x = s+side*(span/2-.14)
        m.beam(w.pt(x, 6.47, 0), w.pt(x, 4.16, 2.35), .036, steel, 4)
        if m.detail:
            w.box(x, 4, .1, 2.48, .08, steel, 1.24)
    if m.detail:
        for k in range(-2, 3):
            w.box(s+k*span/6, 4.01, .07, 2.45, .07, bronze, 1.225)
        for d in (.8, 1.6):
            w.box(s, 3.98, span, .07, .08, steel, d)
    if entry:
        for sign in (-1, 1):
            w.box(s+sign*.87, .02, .12, .26, 2.85, bronze, .13)
            w.box(s+sign*2.66, 0, .58, .68, .79, steel, .4)
            w.box(s+sign*2.66, .79, .66, .75, .53, "546138", .4)
        w.box(s, 2.87, 4.55, .26, .13, bronze, .13)
    else:
        w.box(s, 0, span-.85, .85, .85, stone, .42)
        w.box(s, 1.78, span-.95, .09, .1, steel, .78)
        for i in (-1, 0, 1):
            w.box(s+i*(span-.99)/2, .85, .08, .08, .93, steel, .78)


def street(w, s, step, front, bay):
    width = step-.98
    entry = front and bay == 2
    if front:
        canopy(w, s, step-.32, entry)
    sill = .05 if entry else (.92 if front else 1.22)
    w.panel(s, sill, width-.3, 3.64-sill, glass("374646"), .07)
    if not front and bay == 3:
        w.box(s, 0, 2.18, .28, 3.46, trim, .12)
        w.panel(s, .05, 1.49, 2.92, bronze, .29)
        w.model.tri(w.pt(s-1.24, 3.46, .25), w.pt(s+1.24, 3.46, .25),
                    w.pt(s, 4.24, .25), trim)
    w.panel(s, 6.4, width, .99, "958d78", .055)
    for z in (4.18, 7.39):
        w.panel(s, z, width, 2.22, room_window("53666b", *w.pt(s, z)), .085)
        for j in (-1, 1):
            w.panel(s+j*width/6, z, .13, 2.22, steel, .13)
        if w.model.detail:
            for j in range(1, 12):
                if j%4:
                    w.panel(s+width*(j/12-.5), z, .055, 2.22, bronze, .14)
            for j in range(1, 4):
                w.panel(s, z+j*.54, width, .065, steel, .175)
    if w.model.detail:
        for k in range(-2, 3):
            w.panel(s+k*(width-.3)/6, sill, .085, 3.64-sill, bronze, .14)
        for z in (6.4, 7.27):
            w.panel(s, z, width, .12, bronze, .12)


def crown(m):
    # Three upper CityGML planes rounded to common edges after registration.
    ledge = [(-14.86,2.79),(-3.91,2.79),(-3.91,.54),(1.76,.54),
             (1.76,3.48),(4.41,3.48),(4.41,4.35),(9.2,4.35),
             (9.2,-5.13),(X,-5.13),(X,Y),(-14.86,Y)]
    core = [(-8.67,2.79),(-3.91,2.79),(-3.91,.54),(1.76,.54),
            (1.76,3.48),(4.41,3.48),(4.41,4.35),(10.66,4.35),
            (10.66,9.08),(4.49,9.08),(4.49,7.94),(-.97,7.94),
            (-.97,6.04),(-3.24,6.04),(-3.24,9.77),(-8.67,9.77)]
    m.prism(ledge, 57.2, 61.1, stone, cap="dddacf")
    m.prism(core, 61.1, 64.3, "c8bfac", cap="ebe6da")
    m.prism([(1.76,.54),(3.84,.54),(3.84,2),(7.55,2),(7.55,4.35),
             (4.41,4.35),(4.41,3.48),(1.76,3.48)],57.2,60.1,shadow,cap="d6d3c7")
    for a, b, n in [((X,-5.13),(X,Y),4), ((X,Y),(-14.86,Y),8),
                    ((9.2,-5.13),(X,-5.13),2),((-14.86,2.79),(-3.91,2.79),3),
                    ((-3.91,.54),(1.76,.54),2),((4.41,4.35),(9.2,4.35),1)]:
        w = m.wall(a,b)
        for i in range(n):
            s = w.length*(i+.5)/n
            w.panel(s,57.81,w.length/n-.49,2.55,room_window("435665",*w.pt(s,57.81)),.06)
            if m.detail:
                w.panel(s,57.81,.1,2.55,steel,.11)
    # Deck, planting and open pergola in the south court
    m.box(0,-11.25,57.2,33.3,.35,1.02,stone)
    m.box(0,-6,57.2,8,6.5,.28,"a68a70")
    for x in (-3.33,3.33):
        for y in (-8.72,-3.28):
            m.box(x,y,57.48,.19,.19,2.85,steel)
        m.box(x,-6,60.33,.23,5.96,.18,steel)
    for y in (-8.72,-3.28):
        m.box(0,y,60.33,6.43,.21,.18,steel)
    for i in range(-5,6):
        m.box(.68*i,-6,60.51,.23,6.12,.17,steel)
    for x,y,w,d in [(-5,-6,1,7),(5,-6,1,7),(0,-10.17,9,.71)]:
        m.box(x,y,57.2,w,d,.57,"88563b")
        m.box(x,y,57.77,w-.08,d-.08,.54,"626c3d")
    for x,y,w,d in [(-12.14,-6,6,7.6),(-11.93,.26,5.8,4.36),(12.71,-7.76,6.16,4.25)]:
        m.box(x,y,57.2,w,d,.73,"b8ada1",top="eeeada")
    # Recessed service grilles and skylight framing, kept below the survey peak.
    service = m.wall((-3.91,.54),(1.76,.54))
    for i in range(3):
        s = 1.2+i*1.58
        service.panel(s,61.68,1.23,1.83,steel,.05)
        if m.detail:
            for j in range(6):
                service.panel(s,61.82+j*.28,1.22,.07,bronze,.09)
    if m.detail:
        for x in (-12.14,12.71):
            for k in range(3):
                m.box(x+1.58*(k-1),-7.53,57.93,1.42,2.34,.13,"b5b9b3",top=glass("879492"))
        for i in range(5):
            for j in range(2):
                m.box(13+j*1.16,2+i*1.48,61.1,.92,1.21,.22,"888983")


def build(m):
    ring = [(-X,-Y),(X,-Y),(X,Y),(-X,Y)]
    m.prism(ring,0,57.2,"c7bba8",cap="92887f")
    for side,w in enumerate(m.walls(ring)):
        n = (5,4,5,4)[side]
        step = (w.length-.92)/n
        low = (0,0,18.2,50.2)[side]
        for i in range(n):
            s = .46+step*(i+.5)
            if side < 2:
                street(w,s,step,side==0,i)
            for floor in range(4,17):
                z = 11.15+(floor-4)*3.46
                if z > low:
                    loft(w,s,z,step-2.04 if n==5 else step-1.59,floor,i)
        for i in range(n+1):
            s = .46+step*i
            if side<2:
                w.box(s,0,.89,.22,10.16,stone,.1)
            if low<48:
                w.box(s,max(low,10.16),.91,.32,48.76-max(low,10.16),stone,.15)
            w.box(s,max(49.1,low),.78,.25,56.7-max(49.1,low),stone,.12)
            if m.detail and low<48:
                for z in (13.53,48.44):
                    if z>low:
                        w.box(s,z,.91,.39,.23,trim,.18)
        for z,h,d in [(9.98,.38,.48),(13.66,.24,.41),(48.79,.35,.48),(56.43,.47,.53)]:
            if z>low:
                w.box(w.length/2,z,w.length,d,h,trim,d/2)
                if m.detail:
                    w.box(w.length/2,z-.13,w.length,d*.79,.13,shadow,d*.395)
    crown(m)
