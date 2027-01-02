"""Chelsea Seventh. Local north follows Seventh Avenue."""
from art import brick, glass, metal, room_window

PLACE = dict(name="Chelsea Seventh", group="building", at=[-73.99543056, 40.74358924],
             angle=-28.963, replace=[[0, 0, 3, 3]], view=[-8, 10, 10, 18.28, 53, 167])

CLAY = brick("995f50")
SASH = "e8e1cd"
EDGE = "443d3c"
SLAB = "ddd2ba"


def roofs(m):
    main = [(-28.24,-18.79),(-10.07,-18.79),(-10.07,7.86),(25.32,7.86),
            (25.32,25.96),(-28.24,25.96)]
    m.prism(main, 0, 20.49, CLAY, cap=False)
    m.cap([(-18.73,9.9),(-10.07,9.9),(-10.07,7.86),(25.32,7.86),
           (25.32,25.96),(-18.73,25.96)],20.49,"58555b")
    m.cap([(-28.24,-18.79),(-10.07,-18.79),(-10.07,9.9),(-18.73,9.9),
           (-18.73,25.96),(-28.24,25.96)],20.49,"aaa79e")
    for w in m.walls(main):
        w.box(w.length/2,20.45,w.length,.17,.15,EDGE,-.09)
    # Retail and service wings. Jog around the rear of the next shop.
    m.prism([(-10.07,-34.23),(1.69,-34.23),(1.69,-6.62),(6.14,-6.62),
             (6.14,-4.06),(22.87,-4.06),(22.87,5.06),(25.32,5.06),
             (25.32,7.86),(-10.07,7.86),(-10.07,-25.03),(-9.53,-25.03),
             (-9.50,-30.39),(-10.07,-30.39)],0,6.2,brick("936957"),"948b80")
    m.box(7.815,-5.34,0,3.35,2.56,7.9,EDGE,top="99958c")
    m.prism([(15.62,-15.39),(28.82,-15.39),(28.82,-4.06),(25.32,-4.06),
             (25.32,5.06),(22.87,5.06),(22.87,-4.06),(15.62,-4.06)],
            0,7.7,CLAY,"9f9587")
    m.box(22.22,-24.815,0,13.2,18.85,5.7,CLAY,top="887f79")
    m.box(-15.15,14.64,20.49,7.1,6.7,4.53,brick("734f45"))
    m.box(-15.15,14.64,25.02,7.32,6.92,.18,EDGE)
    for x,y,z in [(-21,15,20.49),(-8,10,20.49),(-3,-8,6.2),(20,-9,7.7),(23,-22,5.7)]:
        m.box(x,y,z,2.1,1.4,.81,metal("878681"),top="c2bdb2")
        if m.detail:
            for dx in (-.51,.51):
                m.column(x+dx,y,z+.81,.38,.09,EDGE,8)
    for x,y in [(-27,25),(24,25)]:
        m.box(x,y,20.49,.17,.17,2.34,EDGE)
        for dx in (-.4,0,.4):
            m.box(x+dx,y,21.3,.24,.25,1.36,"aaa6a1")
        m.box(x,y,21.84,1.14,.13,.11,EDGE)
    if m.detail:
        for x in (-3,1,12,16):
            for y in (11,15,19,23):
                m.column(x,y,20.49,.25,.45,"d3cdc1",8)
        for y in (-15,-7,0,6):
            for x in (-23,-17):
                m.column(x,y,20.49,.26,.42,"e4ded2",8)
        for y in (-17,-11,-5,1,7):
            m.box(-19.15,y,20.49,17.6,.06,.05,"89877f")


def balcony(m,w,s):
    # Chamfered platforms and split return around the brick spine.
    pts = [w.xy(s+x,d) for x,d in [(-1,-.03),(-1,.84),(-.48,1.38),
                                    (.48,1.38),(1,.84),(1,-.03)]]
    w.box(s,4.48,.55,.83,15.04,CLAY,.4)
    for i in range(6):
        z=4.43+2.98*i
        m.prism(pts,z,z+.19,SLAB,bottom=True)
        if i==5:
            break
        for a,b in zip(pts,pts[1:]):
            m.wire((*a,z+1.21),(*b,z+1.21),.041,SASH)
            n=4 if m.detail else 1
            for k in range(n):
                p=tuple(x+(y-x)*k/n for x,y in zip(a,b))
                m.wire((*p,z+.18),(*p,z+1.21),.022,SASH)


def windows(m,w,pairs,narrow=(),stacks=(),rear=False):
    for s in stacks:
        balcony(m,w,s)
    for floor in range(5):
        z=5.38+2.98*floor
        # High sill at the junction with the retail roof.
        h=1.61
        if rear and floor==0:
            z,h=6.52,.94
        for s in (*pairs,*narrow):
            width=.44 if s in narrow else (1 if s<10 and w.a==(-28.24,25.96) else 1.66)
            paint=room_window("52616a",*w.pt(s,z))
            w.panel(s,z-.08,width+.16,h+.16,SASH,.04)
            w.panel(s,z,width,h,paint,.085)
            if m.detail:
                if width>1:
                    w.panel(s,z,.078,h,SASH,.125)
                w.panel(s,z+h*.51,width,.055,SASH,.14)
                if width>1 and not rear:
                    u=s+(.4 if int(s)%2 else -.4)
                    w.box(u,z-.55,.74,.27,.45,"c9beac",.11)
                    w.panel(u,z-.49,.61,.33,EDGE,.27)
                    for t in (.12,.21,.30):
                        w.panel(u,z-.55+t,.58,.025,"9a938b",.30)
        for s in stacks:
            for d in (-.64,.64):
                w.panel(s+d,z-.78,.63,2.33,glass("403739"),.06)


def shops(m,w,ends,colors):
    for a,b,color in zip(ends,ends[1:],colors):
        s=(a+b)/2
        size=b-a
        lobby=color is None
        w.panel(s,0,size,4.34,"373638",.055)
        count=2 if lobby else round(size/1.58)
        step=(size-.38)/count
        assert step>1
        for j in range(count):
            u=a+.19+(j+.5)*step
            sill=.84 if lobby and j else .12
            w.panel(u,sill,step-.13,3.26-sill,room_window("395360",*w.pt(u,1)),.10)
            if m.detail:
                w.panel(u,2.59,step-.13,.085,"26272a",.15)
                if j==0 or lobby:
                    w.panel(u,sill,.08,2.59-sill,EDGE,.17)
        if lobby:
            for d in (-1,1):
                w.box(s+d*(size/2-.21),0,.42,.54,3.6,"494549",.25)
            w.box(s,3.54,size,2.47,.34,"302f32",1.2)
            w.box(s,3.45,size-.14,2.36,.09,"ccc4ad",1.18)
        else:
            w.box(s,3.29,size-.04,.54,.98,color,.25)
            if m.detail:
                w.box(s,3.24,size-.08,.68,.07,"282529",.32)


def build(m):
    roofs(m)
    north=m.wall((25.32,25.96),(-28.24,25.96))
    west=m.wall((-28.24,25.96),(-28.24,-18.79))
    windows(m,north,[1.7,4.9,8,13,16,19,24,29,34,39,42,45,49.8,52],
            [26,27], [10.5,21.5,31.5,47.4])
    windows(m,west,[4,6.55,9,12,15,20,25,30,35,40,43],
            [22,23,32,33],[17.5,27.5,37.5])
    windows(m,m.wall((-10.07,7.86),(25.32,7.86)),[2+3.1*i for i in range(11)],rear=True)
    windows(m,m.wall((-10.07,-18.79),(-10.07,7.86)),[2+3.15*i for i in range(8)],rear=True)
    shops(m,north,[0,6,15,22,29,34,38,42,46,53.55],
          ["353638","694840","313945","a34245",None,"773b43","b14b66","3e3532","362f2b"])
    shops(m,west,[0,8,16,27,36,44.74],["362f2b","333438","35483f","83383b","b63e38"])
    for a,b in [(-10.07,1.69),(15.62,28.82)]:
        w=m.wall((a,-34.23),(b,-34.23))
        for u in (3,8.6):
            w.panel(u,0,4.65,3.95,"494546",.08)
            w.box(u,3.96,4.85,.35,.23,"beb19e",.13)
            if m.detail:
                for k in range(10):
                    w.panel(u,.21+.37*k,4.54,.045,"736f6a",.12)
