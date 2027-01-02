"""4 Union Square South. Local +Y faces 14th Street."""
from art import ashlar, metal, glass, room_window, circle

PLACE = dict(name="4 Union Square South", group="building",
             at=[-73.99152592, 40.73465599], angle=-29.78,
             replace=[[0, 0, 3, 3]], view=[0, 7, 15, 18.65, 59, -165])

stone = ashlar("ceba99")
ivory = "ebe3d4"
frame = metal("c1cbd0")
steel = metal("76848c")
dark = "353c44"
roof = "938f89"
service = ashlar("b5a68f")


def build(m):
    lot = [(-12.15,-32.28),(24.96,-32.28),(24.95,30.13),(-23.98,30.13),
           (-23.98,-.25),(-34.75,-.25),(-34.75,-15.99),(-12.15,-15.99)]
    m.prism(lot, 0, 26.1, stone, roof)
    # Close the two displaced generated east party faces, leaving the court.
    m.prism([(24.96,-32.28),(25.53,-32.28),(25.50,-20.72),(25.54,-6.58),
             (24.96,-6.58)],0,27.8,service,roof)
    m.box(25.245,22.69,0,.58,13.46,26.1,stone,top=roof)
    high = [(-7.61,-17.73),(-6.96,-17.73),(-6.96,-23.4),(12.3,-23.4),
            (12.3,-32.28),(24.96,-32.28),(24.96,21.43),(-7.61,21.43)]
    m.prism(high,26.1,32.3,service,roof)
    m.box(25.245,18.695,26.1,.58,5.47,6.2,service,top=roof)
    m.prism([(15.95,-25.79),(18.67,-25.79),(18.67,-32.28),(22,-32.28),
             (22,-24.1),(15.95,-24.1)],32.3,35.2,service,roof)
    for x,y,w,d,z,h in [(-20.18,22.65,7.6,14.96,26.1,31.7),
                        (-19.18,-13.19,5.78,5.6,26.1,29.9),
                        (-5.49,-26,2.94,5.2,26.1,30.5),
                        (22.99,-8.46,3.94,6.74,32.3,35.1)]:
        m.box(x,y,z,w,d,h-z,stone,top=roof)
    m.prism([(-12.15,-24.66),(-6.96,-24.66),(-6.96,-17.73),
             (-7.61,-17.73),(-7.61,-13.7),(-12.15,-13.7)],26.1,36.2,service,roof)

    def glazing(w,s,z,width,h,n,tone,lit=True):
        assert width > .5 and h > .5 and width/n > .35
        w.panel(s,z,width,h,room_window(tone,*w.pt(s,z)) if lit else glass(tone),.065)
        w.box(s,z-.13,width+.24,.26,.14,frame,.1)
        for sign in (-1,1):
            w.box(s+sign*(width/2+.07),z,.14,.24,h,ivory,.095)
        if m.detail:
            for j in range(1,n):
                w.panel(s-width/2+j*width/n,z,.072,h,steel,.125)
            for y in (.16,.85):
                w.panel(s,z+h*y,width,.065,frame,.14)
            w.box(s,z+h,width+.23,.25,.13,ivory,.09)
        else:
            w.panel(s,z,.1,h,steel,.12)

    front = m.wall(lot[2],lot[3])
    # Five retail bays and separate lift hall. S increases towards University.
    bays = [(3.72,5.35),(12.04,6.95),(20.23,7.08),(28.42,6.95),(36.75,5.35)]
    for i,(s,width) in enumerate(bays):
        for j,z in enumerate([5.68,10.58,14.38,18.18,21.98]):
            glazing(front,s,z,width,2.62 if not j else 2.97,3 if i in (0,4) else 4,
                    ('486477','517186','54768a','486575','56788d')[j])
            if j and i in (0,4):
                front.panel(s,z,1.55,2.97,('878589','876c61','836578','637382')[j-1],.16)
        # Metal spandrels between display floors
        for z in (13.61,17.41,21.21):
            front.box(s,z,width+.43,.29,.56,frame,.12)
        glazing(front,s,.19,width,3.85,4,'395265',False)
        if i<3:
            front.box(s,4.13,width+.36,.35,1.22,frame,.15)
            front.box(s,4.95,width+.3,.44,.18,metal("38655c"),.2)
        if m.detail:
            for sign in (-1,1):
                front.box(s+sign*1.27,.12,.1,.31,2.59,frame,.16)
                front.box(s+sign*.14,.96,.07,.36,.69,frame,.16)
            front.box(s,2.71,2.64,.33,.15,frame,.16)
    front.box(20.51,9.58,40.96,.42,.3,ivory,.19)
    front.box(20.51,9.91,40.96,.29,.12,steel,.13)
    for s in (16.13,24.34):
        front.box(s,10.03,.76,.48,15.56,ivory,.21)
    front.box(32.55,4.1,15.12,.53,1.38,"28252a",.24)
    for s,width in ((25.29,.72),(32.55,2.48),(39.77,.65)):
        front.box(s,.05,width,.46,4.04,"29292c",.21)
        for j in range(8):
            front.panel(s,.24+j*.48,width,.27,ivory,.46)

    for j in range(6):
        glazing(front,44.98,.21 if not j else 5.42+(j-1)*3.76,
                5.35,4.98 if not j else 3.04,4,'456373',j>0)
    glazing(front,44.98,24.09,6.25,6.69,6,'428c99',False)
    front.box(44.98,4.44,5.76,1.6,1.53,dark,.74)
    for j,tint in enumerate(("7f3838","394864","774437")):
        front.panel(43.12+j*1.86,4.56,1.78,1.29,tint,1.56)
    for s in (42.01,47.95):
        front.box(s,.04,.24,.4,23.83,frame,.19)
    for z in (26.55,29.78):
        front.box(44.98,z,6.34,.29,.13,frame,.13)

    # Outrigger sun screen along the lower parapet
    for i in range(10):
        m.box(-11.9+3.93*i,29.18,26.1,.14,3.15,1.12,steel)
    for j in range(4):
        m.box(5.78,27.74+.96*j,27.22,35.68,.15,.15,frame)
    west=m.wall(lot[5],lot[6])
    for s in (4.02,11.72):
        glazing(west,s,.22,6.16,3.68,4,'436276',False)
        west.box(s,3.95,6.43,.38,1.93,frame,.16)
        for j in range(5):
            glazing(west,s,6.13+j*3.82,6.16,2.67,4,'536d7c')
    # Blind service elevations, loading shutters and ventilation
    back=m.wall(lot[0],lot[1])
    for s in (4.4,11.62,18.84,28.1):
        back.box(s,.06,5.91,.36,4.92,dark,.16)
        back.panel(s,.12,5.45,4.52,steel,.36)
        if m.detail:
            for j in range(14):
                back.panel(s,.34+j*.3,5.45,.045,frame,.41)
    back.box(34,.05,1.98,.28,3.12,dark,.12)
    for w in (back,m.wall(lot[3],lot[4]),m.wall(lot[4],lot[5])):
        # 38 East 14th fills both sides of the notch up to 8.71 m.
        rib_base = 5.45 if w is back else 8.75
        for z in ((5.2,10,25.6) if w is back else (10,25.6)):
            w.box(w.length/2,z,w.length-.14,.22,.23,ivory,.09)
        n=int(w.length/6)
        for i in range(n):
            s=(i+.5)*w.length/n
            w.panel(s,21.3,2.74,1.67,dark,.06)
            if m.detail:
                for j in range(6):
                    w.panel(s,21.42+j*.27,2.74,.11,steel,.12)
                w.panel(s,rib_base,.07,25.45-rib_base,"928474",.05)
    # Raised coping on exposed roof edges
    for a,b in [(high[5],high[6]),(high[6],high[7]),(high[7],high[0]),
                (high[2],high[3]),(lot[5],lot[6]),(lot[6],lot[7]),
                (lot[3],lot[4]),(lot[4],lot[5]),(lot[0],(12.3,-32.28))]:
        w=m.wall(a,b)
        w.box(w.length/2,32.3 if a in high else 26.1,w.length,.24,.41,ivory,-.12)

    def tank(x,y,r,legs,h):
        n=20 if m.detail else 10
        for u in (-1,1):
            for v in (-1,1):
                m.box(x+u*r*.7,y+v*r*.7,32.3,.27,.27,legs,dark)
            if m.detail:
                for v in (-1,1):
                    m.beam((x+u*r*.7,y+v*r*.7,32.33),
                           (x-u*r*.7,y+v*r*.7,32.3+legs),.06,steel,4)
        z=32.3+legs
        m.box(x,y,z,2*r+.22,2*r+.22,.29,steel)
        z+=.29
        m.column(x,y,z,r,h,metal("999793"),n)
        m.column(x,y,z+h,r+.12,.62,frame,n,upper=.12)
        if m.detail:
            for i in range(6):
                m.column(x,y,z+.13+i*(h-.29)/5,r+.045,.078,dark,n,cap=False)
            for a,b in zip(circle(x,y,r,20),circle(x,y,r,20)[1:]):
                m.wire((*a,z),(*a,z+h),.023,steel)
    tank(3.55,17.65,2.34,3.6,4.26)
    tank(4.35,-19.17,2.28,2.8,4.28)
    tank(14.85,-3.38,1.86,1.9,3.48)

    def fanbank(x,y,z,nx,ny,w,h):
        m.box(x,y,z,w*nx,w*ny,h,steel)
        for i in range(nx):
            for j in range(ny):
                a=x+w*(i-(nx-1)/2)
                b=y+w*(j-(ny-1)/2)
                m.column(a,b,z+h,w*.425,.24,frame,12,cap=dark)
                if m.detail:
                    m.column(a,b,z+h+.24,.24,.18,steel)
                    for k in range(3):
                        m.box(a,b,z+h+.25,w*.76,.115,.05,steel,k*1.047)
    fanbank(8.1,-2.3,32.3,1,2,4.7,3.28)
    fanbank(8.1,-10.62,32.3,4,1,3.48,1.77)
    fanbank(-13.5,-7,26.1,1,2,2.24,1.29)
    for x,y,h in [(-3,6,4.6),(-2,-3,1.78),(21,1,1.22),(15,-19,1.46)]:
        m.column(x,y,32.3,.55,h,steel,10)
        m.column(x,y,32.3+h,.69,.2,dark,10)
    if m.detail:
        for x,y,z in [(-20,18,31.7),(-20,26,31.7),(-9,-20,36.2),(20,-28,35.2)]:
            m.box(x,y,z,1.62,2.21,.48,steel,top=frame)
        for i in range(6):
            m.box(17+i, -16,32.3,.72,4.28,.96,frame)
