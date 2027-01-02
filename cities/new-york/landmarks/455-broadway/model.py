"""Broadway dry-goods loft, with the terrace and sixth floor behind the bow."""
from art import brick, glass, metal, room_window

PLACE = dict(name="455–457 Broadway", group="building",
             at=[-74.00110867, 40.72077698], angle=57.08843,
             replace=[[0, 0, 2, 2]], view=[0, -11, 13, 19.65, 51, -48])

sage, edge, depth = "afc0aa", "cfdbc2", "798e80"
iron, sash, crown = metal("343943"), "30383d", metal("535859")
F = -15.19


def build(m):
    fine = m.detail
    box = m.box
    outline = [(-7.330, F), (-5.343, F), (7.322, F), (7.328, 11.043),
               (7.329, 15.191), (-7.322, 15.191)]
    m.prism(outline, 0, 22.8, brick("978174"), "baafa0")

    def front(x, z, w, h, color, d):
        assert min(w, h, d) > 0
        box(x, F-d/2, z, w, d, h, color, bottom=False if z == 0 else True)

    front(0, 0, 14.59, 22.74, sage, .08)
    # Twin shopfronts with separate access to upper floors.
    for sign in (-1, 1):
        x = sign*3.51
        front(x, 0, 6.1, 5.12, sash, .135)
        for j, (offset, width) in enumerate([(-2.36, 1.22), (-.72, 1.94),
                                              (1.02, 1.4), (2.48, 1.08)]):
            # Read left to right on each side of the paired columns.
            u = x+offset
            door = (sign < 0 and j in (0, 1)) or (sign > 0 and j == 2)
            sill = .1 if door else .43
            display = room_window("526871", u, F, sill) if not door else glass("405565")
            front(u, sill, width, 2.52-sill, display, .18)
            front(u, 2.63, width, 2.34, glass("607581"), .18)
            if fine and door and j == 1:
                front(u, .08, .085, 2.45, iron, .22)
                for dx in (-.15, .15):
                    front(u+dx, .85, .044, .68, metal("c9ba96"), .25)
            if fine and not door:
                front(u, .08, width-.1, .26, crown, .21)
        x = sign*.215
        m.column(x, F-.27, 0, .2, 4.66, depth, 12 if fine else 6)
        m.column(x, F-.27, 4.66, .2, .44, sage, 10 if fine else 6, upper=.31)
        if fine:
            for dx in (-.13, -.065, 0, .065, .13):
                front(x+dx, .26, .03, 4.32, sage, .48-abs(dx)*.3)
    for z, h, d, color in [(5.06,.16,.48,edge),(5.22,.57,.36,depth),
                           (5.79,.24,.59,sage),(6.03,.1,.64,edge)]:
        front(0,z,14.62,h,color,d)
    if fine:
        for k in range(47):
            front((k-23)*.3, 4.93, .115, .13, sage, .39)
    for x in (-6.87, 6.87):
        if fine:
            for j in range(43):
                front(x, j*.51, .86, .466, sage, .34)
        else:
            front(x, 0, .85, 21.9, sage, .34)

    floors = [6.13, 10.44, 14.53, 18.25, 21.92]
    for i, (z, top) in enumerate(zip(floors, floors[1:])):
        height = top-z
        for x in (-3.22, 0, 3.22):
            front(x,z,.61,height,sage,.37)
            if fine:
                for dx in (-.25,.25):
                    front(x+dx,z+.12,.07,height-.24,edge,.425)
                m.beam((x,F-.33,z+height/2),(x,F-.55,z+height/2),.21,edge,10,.125)
        for j,x in enumerate((-4.83,-1.61,1.61,4.83)):
            h = height-.91
            pane = room_window(("455864","526674","526674","687783")[j], x, F, z+.11)
            front(x,z+.11,2.59,h+.24,depth,.17)
            front(x,z+.18,2.43,h+.11,sash,.22)
            front(x,z+.24,2.22,h,pane,.26)
            front(x,z+.22,.075 if j==3 else .14,h+.02,sash,.31)
            front(x,z+.22+h*.49,2.24,.115,sash,.33)
            if fine:
                if j != 3:
                    for f in (.245,.75):
                        front(x,z+.24+h*f,2.23,.044,sash,.30)
                front(x,top-.49,2.32,.29,depth,.145)
                front(x,top-.45,2.25,.21,sage,.18)
                front(x,z+.01,2.68,.125,edge,.44)
        if i in (1,3):
            front(0,top-.15,14.63,.15,edge,.51)

    # Dark projecting modillions, fascia and a segmental crown.
    front(0,21.92,14.6,.62,crown,.45)
    front(0,22.54,14.64,.26,iron,.84)
    for x in (-6.9,-3.22,0,3.22,6.9):
        front(x,21.93,.48,.55,crown,.79)
    if fine:
        for k in range(32):
            front((k-15.5)*.44,22.28,.15,.24,iron,.64)
        front(0,22.67,14.62,.085,depth,.89)
    count = 18 if fine else 8
    for k in range(count):
        def arc(j, dz=0):
            t = 2*j/count-1
            return 3.74*t, 23.89-1.09*t*t+dz
        a, b = arc(k), arc(k+1)
        for y in (F-.48,F+.04):
            m.quad((a[0],y,22.76),(b[0],y,22.76),(b[0],y,b[1]),(a[0],y,a[1]),crown)
        for dz, c, reach in [(0,iron,.68),(.13,depth,.72)]:
            def point(j,y):
                x,h = arc(j,dz)
                return x,F+y,h
            m.quad(point(k,-reach),point(k+1,-reach),point(k+1,.05),point(k,.05),c)
            m.quad(point(k,-reach),point(k+1,-reach),
                   (b[0],F-reach,b[1]-.14+dz),(a[0],F-reach,a[1]-.14+dz),c)

    # Four landings, the upper one shortened to the escape bay.
    for i,z in enumerate(floors[:-1]):
        left, right = -6.64, (-3.23 if i==3 else -.42)
        w, x = right-left, (left+right)/2
        box(x,F-.97,z,w,1.54,.14,iron)
        box(x,F-1.69,z+1.04,w,.075,.08,iron)
        n = int(w/.22) if fine else 5
        for j in range(n+1):
            box(left+.04+(w-.08)*j/n,F-1.69,z+.14,.055,.06,.9,iron)
        for u in (left+.04,right-.04):
            box(u,F-.98,z+1.04,.07,1.42,.08,iron)
            box(u,F-.31,z+.14,.065,.065,.9,iron)
            if fine:
                m.beam((u,F-.28,z-.77),(u,F-1.56,z+.02),.06,iron,4)
        if i:
            for y in (-.62,-1.28):
                m.beam((-1.55,F+y,floors[i-1]+.09),(-5.32,F+y,z+.06),.105,iron,4)
            if fine:
                for j in range(1,16):
                    t = j/16
                    box(-1.55-3.77*t,F-.95,floors[i-1]+(z-floors[i-1])*t,.28,.74,.072,iron)
    if fine:
        for x in (-6.57,-6.07):
            box(x,F-1.76,3.65,.055,.07,7.16,iron)
        for j in range(21):
            box(-6.32,F-1.79,3.75+j*.33,.51,.05,.04,iron)

    # Surveyed terrace levels and opposed bulkheads.
    box(0,1.48,22.8,14.65,14.4,3.1,brick("aa9685"),top="c8bba4",bottom=False)
    for x,y,w,d,h in [(-5.96,3.1,2.73,11.16,3.8),(6.36,5.49,1.93,6.38,3.7)]:
        box(x,y,25.9,w,d,h,"a69b8c",top="eee8db",bottom=False)
        if fine:
            box(x,y-d/2,26.04,w*.62,.1,2.22,"595955")
    for j in range(6):
        x = (j-2.5)*2.24
        front_wall = m.wall((0,-5.72),(1,-5.72))
        front_wall.panel(x,23.04,2.05,2.52,room_window("657580",x,-5.72,23),.06)
    for x in (-7.19,7.19):
        for y,d in [(-10.45,9.46),(11.93,6.5)]:
            box(x,y,22.8,.24,d,.67,"baaea1",bottom=False)
    box(0,15.04,22.8,14.1,.24,.59,"b8a999",bottom=False)
    for y in (-11.6,-7.85):
        for j in range(5):
            x = (j-2)*2.21
            if y == -11.6 and j in (1, 3):
                box(x,y,22.8,2.3,.68,.39,"937955",bottom=False)
                continue
            box(x,y,22.8,1.4,.74,.53,"756e60",bottom=False)
            if fine:
                box(x,y,23.33,1.29,.65,.17 if j%2 else .09,"737e53")
    for x,y,n in [(3.4,-3.5,3),(-3.2,11.1,2)]:
        for j in range(n):
            u = x+j*1.43
            box(u,y,25.9 if y<0 else 22.8,1.22,1.46,1.14,"a29f96",bottom=False)
            if fine:
                m.column(u,y,27.04 if y<0 else 23.94,.48,.1,iron,10)
    rear = m.wall((0,15.191),(-1,15.191))
    for z in floors[:-1]:
        for j in range(5):
            x = (j-2)*2.58
            rear.panel(x,z+.27,1.63,2.55,room_window("53626a",-x,15.19,z),.05)
            if fine:
                rear.box(x,z+.15,1.87,.25,.12,"bcb09f",.08)
                rear.panel(x,z+1.49,1.65,.09,sash,.09)
