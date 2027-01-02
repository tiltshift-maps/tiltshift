"""The original Wolff plant, west of its later annex."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="Wolff Bindery — 526 West 26th Street",
             at=[-74.00429434, 40.75000721], angle=-28.91, group="building",
             view=[0, 6, 24, 18.82, 48, -145], detail=52, replace=[[0, 0, 3, 3]])

buff = brick("cbb398")
light = brick("ddc9ae")
limestone = ashlar("eadcc5")
red = brick("995f4b")
iron = metal("413e3b")
tin = metal("878681")
roof = "e3dfd4"
front = 13.025
west, east = -34.073, 34.795
rear = -12.958


def build(m):
    # The tenth floor recedes between three projecting stacks of bays.
    ring = [(west, -15.123), (-32.073, -15.123), (-32.073, rear),
            (34.8, rear), (east, 2.08), (34.802, 12.29), (34.23, 12.29),
            (34.23, front), (23, front), (23, 12.02), (2.95, 12.02),
            (2.95, front), (-2.75, front), (-2.75, 12.02), (-22.45, 12.02),
            (-22.45, front), (west, front)]
    m.prism(ring, 0, 42, buff, cap=roof)
    for a,b,h in [(-22.45,-2.75,38.8),(2.95,23,38.1)]:
        m.box((a+b)/2, 12.5225, 0, b-a, 1.005, h, buff, bottom=False)
    m.box(.1, 11.09, 42, 5.7, 3.87, 3.3, buff)
    street(m)
    back = m.wall((-32.073,rear),(34.8,rear))
    back.panel(33.435, 0, 66.87, 41.9, red)
    for i in range(12):
        s = (i+.5)*5.57
        for j in range(10):
            z = 1.55 if not j else 6.5+3.99*(j-1)
            paint = room_window("516166", *back.pt(s,z))
            back.panel(s,z,4.35,2.6,paint,.09)
            if m.detail:
                back.panel(s,z-.13,4.55,.13,"bd9577",.11)
                for d in (-.72,.72):
                    back.panel(s+d,z,.11,2.6,iron,.13)
    # Buff return and red party wall, largely hidden by 536 today.
    side = m.wall((west,front),(west,-15.123))
    side.panel(15,0,26.2,41.93,red,.006)
    equipment(m)


def street(m):
    wall = m.wall((0,front),(-1,front))
    def belt(x,w,z,d,h,tint):
        wall.box(-x,z,w,d,h,tint,d/2-.025)

    edges = [west,-28.26] + [-22.45+4.925*i for i in range(5)] + [
        2.95+5.0125*i for i in range(5)] + [28.62,34.23]
    for k,x in enumerate(edges):
        x += .39 if k==0 else -.39 if k==13 else 0
        strong = k in (0,2,6,7,11,13)
        w = .78 if strong else .61
        depth = .42 if strong else .27
        top = 44.6 if k in (6,7) else 41.6 if k<=2 or k>=11 else 37.5
        belt(x,w,.02,depth,top-.02,light)
        belt(x,w+.26,4.86,depth+.15,.34,limestone)
        if m.detail:
            for j in range(24):
                z = .48+j*.59
                if 4.8<z<6: continue
                wall.panel(-x,z,w,.047,"917861",depth+.015)
        if strong:
            belt(x,.64,top,depth+.11,.85,limestone)
            belt(x,.42,top+.85,depth,.33,light)
    for z,d,h in [(5.25,.49,.5),(14.52,.57,.34)]:
        belt(.08,68.29,z,d,h,limestone)
        if m.detail:
            belt(.08,68.29,z-.14,d+.06,.14,"917f6e")
            belt(.08,68.29,z+h,d+.18,.13,limestone)
    if m.detail:
        for i in range(98):
            wall.panel(-33.6+i*.69,14.55,.32,.21,"ac997e",.59)
    for a,b,z in [(west,-22.45,41.55),(-22.45,-2.75,37.46),
                  (-2.75,2.95,44.61),(2.95,23,37.46),(23,34.23,41.55)]:
        belt((a+b)/2,b-a,z,.76,.32,limestone)
        if m.detail:
            belt((a+b)/2,b-a,z-.18,.58,.18,"9e8a70")
            belt((a+b)/2,b-a,z+.32,.88,.11,limestone)
    for i,(a,b) in enumerate(zip(edges,edges[1:])):
        x = (a+b)/2
        tower = i in (0,1,11,12)
        count = 2 if tower else 3
        span = b-a-(1.68 if tower else 1.04)
        pitch = span/count
        width = pitch-(.46 if tower else .17)
        assert width > .8
        for j in range(1,11 if i==6 else 10):
            recess = 1.005 if j==9 and not tower and i!=6 else 0
            z = 6.28 if j==1 else 11.16+(j-2)*3.87
            h = 3.73 if j==1 else 2.55
            if j==10:
                z,h = 42.31,1.9
            out = .11-recess
            pane = room_window("485b60" if (i+j)%3 else "64757a",x,front,z)
            wall.panel(-x,z-.16,span+.14,.16,limestone,out+.04)
            for p in range(count):
                s = -x+(p-(count-1)/2)*pitch
                wall.panel(s,z,width,h,pane,out)
                if m.detail:
                    for f in (-1/6,1/6):
                        m.wire(wall.pt(s+width*f,z,out+.038),
                               wall.pt(s+width*f,z+h,out+.038),.022,"292c2c")
                    for r in ((.25,.5,.75) if j==1 else (.33,.67)):
                        wall.panel(s,z+h*r,width,.064,iron,out+.055)
            if m.detail:
                wall.panel(-x,z+h,span+.1,.1,"8d725b",out+.03)
                if j in (3,5,7) and i%2:
                    wall.box(-x,z-.57,.48,.32,.32,tin,.14)
        if i==6:
            wall.panel(-x,.15,span,4.64,glass("467576"),.12)
            wall.box(-x,3.69,span+.18,1.65,.105,metal("699492"),.8)
            for dx in (-1.8,0,1.8):
                m.wire(wall.pt(dx,3.76,1.58),wall.pt(dx,5.18,.13),.029,"54585b")
            for dx in (-.54,.63):
                wall.panel(dx,.15,.075,4.64,tin,.19)
            belt(x,span+.04,0,.54,.15,limestone)
        elif i in (3,4,8,9):
            wall.panel(-x,.72,span,4.02,metal("666361"),.08)
            belt(x,span+.18,0,.86,.72,"958473")
            if m.detail:
                for k in range(11):
                    wall.panel(-x,1+k*.32,span,.042,iron,.14)
        else:
            door = i in (0,5,12)
            z = .8 if door else 1.04
            wall.panel(-x,z,span,4.73-z,glass("435459"),.09)
            for k in (-1,0,1):
                wall.panel(-x+k*span/4,z,.09,4.73-z,iron,.155)
            if door:
                for k in range(4):
                    belt(x,2.08,k*.2,1.36-.31*k,.2,"ac9f8d")
                for dx in (-.96,.96):
                    for y,t in [(.1,.78),(1.26,.19)]:
                        m.wire(wall.pt(dx-x,t,y),wall.pt(dx-x,t+1,y),.045,"707475")
                    m.wire(wall.pt(dx-x,1.78,.1),wall.pt(dx-x,1.19,1.26),.05,"707475")
            else:
                belt(x,span+.1,.84,.24,.2,limestone)


def equipment(m):
    for x,y,w,d,h in [(-31.75,.54,4.64,4.5,4.4),(32.44,.69,4.63,4.28,4.3),
                      (.22,-4.66,6.25,10.41,3.3)]:
        m.box(x,y,42,w,d,h,light,top=False)
        m.box(x,y,42+h-.16,w+.13,d+.13,.16,roof)
    for x,y in [(-16,-1),(-6,-1),(6,-1),(16,-1),(25,2),(25,-6)]:
        m.box(x,y,42,2.5,1.55,.36,tin)
        m.box(x,y,42.36,2.29,1.35,.09,glass("65767c"))
    for x,y in [(-20,8),(-10,8),(10,-10)]:
        m.box(x,y,42,2,2,.62,"bcb7ac")
        m.column(x,y,42.62,.61,.29,iron,8)
    for x,y,z,r,h in [(.22,-6.45,45.3,2.61,4.6),(-31.6,-9,42,1.58,3.6),
                      (-28.2,-9,42,1.54,3.6)]:
        n = 16 if m.detail else 10
        m.column(x,y,z,r,.42,iron,n,cap=False)
        m.column(x,y,z+.42,r,h-.42,"99795d",n,cap=False)
        m.column(x,y,z+h,r,1.02,tin,n,upper=.09)
        if m.detail:
            for k in range(4):
                m.column(x,y,z+.73+k*(h-1)/4,r+.045,.075,iron,n)
    # Stack at the small rear return.
    m.column(-33.07,-14,42,.81,11.8,"a16e53",12,upper=.64)
    m.column(-33.07,-14,53.8,.71,.28,iron,12)
