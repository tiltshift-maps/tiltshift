from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="140–142 West Broadway", at=[-74.00831123, 40.71712141],
             group="building", angle=-31, replace=[[0, 0, 2, 2]],
             frame=320, view=[3, 4, 12.8, 20.22, 48, 268])

# West edge follows the built face of 84 Thomas to its rear corner.
plan = [(-8.877,-18.039), (-3.593,-18.037), (-3.609,-5.003),
        (11.677,-4.988), (11.668,10.114), (-9.088,10.101),
        (-8.76,-16.56)]
iron = metal("333639")
slate = metal("545657")
cream = "ebd9be"
stone = ashlar("d9bea0")
shade = "ac9076"
floors = [(5.6,4.65), (10.25,4.25), (14.5,4.05), (18.55,3.72)]


def sash(m, w, x, base, height, blind):
    z = base + .36
    spring = base + height - 1.07
    pane = room_window("43515a", *w.pt(x,z)) if not blind else "c7aa8c"
    # Small rise segmental head. The curved top and lower sash share a room.
    w.panel(x,z,1.63,spring-z,iron,.05)
    w.panel(x,z+.09,1.43,spring-z-.09,pane,.095)
    n = 4 if m.detail else 2
    def point(i, radius, rise, offset):
        t = 2*i/n-1
        return w.pt(x+t*radius,spring+rise+.26*(1-t*t),offset)
    for j in range(n):
        m.quad(w.pt(x+.715*(2*j/n-1),spring-.04,.10),
               w.pt(x+.715*(2*(j+1)/n-1),spring-.04,.10),
               point(j+1,.715,.035,.10),point(j,.715,.035,.10),pane)
        if m.detail:
            for low,high,tint,out in [(.03,.15,iron,.12),(.15,.34,shade,.13)]:
                m.quad(point(j,.82,low,out),point(j+1,.82,low,out),
                       point(j+1,.82,high,out),point(j,.82,high,out),tint)
    w.panel(x,z+(spring-z)*.5,1.5,.1,iron,.15)
    if m.detail:
        w.panel(x,z,.055,spring-z+.26,iron,.14)
        for d in [-.81,.81]:
            w.box(x+d,z,.13,.18,spring-z+.16,shade,.06)
            w.box(x+d,spring-.03,.28,.25,.17,cream,.1)
        w.box(x,spring+.39,.32,.28,.31,cream,.12)
        w.box(x,z-.09,1.92,.31,.13,cream,.1)


def shop(m,w,side):
    L = w.length
    count = 6 if side else 5
    pitch = (L-.68)/count
    w.panel(L/2,0,L,5.47,iron,.04)
    for i in range(count):
        x = .34+pitch*(i+.5)
        raised = side and i>=2
        door = i == (4 if side else 2)
        z = (1 if raised else .08) + (0 if door else .46)
        w.panel(x,z,pitch-.39,3.85-z,room_window("53646a",*w.pt(x,z)),.1)
        w.panel(x,4,pitch-.39,1.02,glass("39444a"),.1)
        if door or (side and i==5):
            w.box(x,z,.12,.16,3.85-z,iron,.16)
            w.box(x,z+.35,pitch-.34,.16,.14,slate,.16)
            if m.detail:
                for a in [-.18,.18]:
                    w.box(x+a,z+.85,.05,.09,.48,cream,.25)
        if i:
            u = x-pitch/2
            m.column(*w.xy(u,.14),0,.22,5.16,slate,10 if m.detail else 5)
            if m.detail:
                for b,r,h in [(0,.33,.66),(.66,.26,.15),(4.62,.27,.19),(4.81,.37,.3)]:
                    m.column(*w.xy(u,.14),b,r,h,iron,8)
    w.box(L/2,5.13,L,.45,.34,iron,.16)
    if side:
        w.box(L-6.92,-.22,13.72,1.35,1.2,slate,.7)
        for i in range(5):
            w.box(L-14.95+i*.26,0,.26,1.31,.19*(i+1),iron,.7)


def street(m,w,side):
    L = w.length
    shop(m,w,side)
    bays = [1.48,3.87,6.72,9.15,11.6,14.03,16.88,19.27] if side else [1.55+2.4*i for i in range(6)]
    for z,h in floors:
        w.box(L/2,z-.13,L,.36,.22,cream,.12)
        for i,x in enumerate(bays):
            sash(m,w,x,z,h,side and i in (3,4))
    for x in ([.29,5.28,15.45,L-.29] if side else [.29,L-.29]):
        w.box(x,0,.59,.36,22.28,stone,.05)
        if m.detail:
            for i in range(38):
                w.panel(x,.51+i*.575,.61,.045,shade,.25)
    for z,h,d,t in [(22.22,.2,.42,shade),(22.42,.64,.56,iron),
                    (23.06,.22,1.05,slate),(23.28,.22,1.24,iron)]:
        w.box((L+d-.08)/2 if not side else L/2,z,L+d-.08 if not side else L,d,h,t,d/2-.08)
    if m.detail:
        for x in [b-1 for b in bays]+[L-.46]:
            w.box(x,22.34,.23,.68,.72,slate,.43)
            w.box(x,22.84,.34,.87,.22,iron,.45)


def escape(m,w):
    for k,(z,h) in enumerate(floors):
        z += .19
        w.box(7.55,z,5.48,1.12,.13,iron,.81)
        w.box(7.55,z+1.12,5.48,.08,.085,iron,1.34)
        for i in range(25 if m.detail else 5):
            w.box(4.85+5.4*i/(24 if m.detail else 4),z+.12,.045,.05,1,iron,1.34)
        for x in [4.85,10.25]:
            w.box(x,z+1.1,.07,1.17,.09,iron,.79)
        if k<3:
            for out in [.48,1.15]:
                for rise in [.12,1.02]:
                    m.beam(w.pt(8.96,z+rise,out),w.pt(6.14,z+h+rise,out),.068,iron,4)
            if m.detail:
                for i in range(1,17):
                    w.box(8.96-2.82*i/17,z+h*i/17,.22,.73,.075,slate,.82)
    for x in [6.9,7.56]:
        w.box(x,3,.07,.08,3,iron,1.4)
    if m.detail:
        for i in range(9):
            w.box(7.23,3.1+i*.32,.68,.09,.06,iron,1.4)


def build(m):
    m.prism(plan,-.45,22.93,brick("a77862"),cap="c6bfb0")
    walls = list(m.walls(plan))
    for i in (3,4):
        w = walls[i]
        w.panel(w.length/2,0,w.length,22.39,stone,.018)
        street(m,w,i==4)
    escape(m,walls[3])
    for i in (0,1):
        w = walls[i]
        for z,h in floors:
            for x in ([1.25,3.92] if not i else [1.6,4.4,7.4,10.6]):
                w.panel(x,z+.6,1.24,h-1.48,room_window("465257",*w.pt(x,z)),.06)
                if m.detail:
                    w.panel(x,z+h/2,1.3,.1,iron,.12)
                    w.box(x,z+.48,1.54,.23,.14,shade,.07)
    for w in walls:
        w.box(w.length/2,22.93,w.length,.22,.57,shade,-.12)
    # Surveyed elbow around the roof deck
    m.prism([(-8.86,-4.82),(-7.88,-4.82),(-7.9,2.73),(-5.76,2.73),
             (-5.74,5.93),(-8.99,5.93)],22.93,25.6,brick("886457"),cap="ded9c9")
    m.box(-4.4,-1.1,22.93,6.7,7.1,.18,"917362")
    m.box(-4.98,-.6,23.11,2.4,3.5,1.4,slate)
    m.box(-4.98,-.6,24.51,2.48,3.6,.12,"aba69b")
    m.box(6.44,3,22.93,3.1,2.6,.48,slate)
    m.prism([(4.89,1.7),(7.99,1.7),(7.99,4.3),(4.89,4.3)],23.41,24.47,
            metal("685958"),roof=[(5.2,2.91),(7.68,2.91),(7.68,3.09),(5.2,3.09)])
    if m.detail:
        for i in range(3):
            m.box(-7.8+i*1.19,7.74,22.93,1.05,1.42,.94,slate)
            m.column(-7.8+i*1.19,7.74,23.87,.4,.08,iron,10)
        for i in range(16):
            m.box(-7.43+i*.41,-1.1,23.11,.034,7,.025,"725344")
