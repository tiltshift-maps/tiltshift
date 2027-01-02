"""The angled Fulton vestibule, auditorium, fly house and Ashland service range."""
from math import sin, cos, pi, atan2
from art import brick, metal, glass, room_window, window

PLACE = dict(name="Harvey Theater at BAM Strong", at=[-73.97875286,40.68854271],
             frame=420, group="building", angle=0, view=[-19,-28.6,7.6,20.81,55,11],
             replace=[[0,0,3,3]])
# Survey vertices, omitting intermediate collinear points.
A,B,C,D,E,F,G,H,I,J,K = [
    (-25.085,-28.340),(-13.851,-34.058),(-2.787,-13.201),(.980,-13.003),
    (8.403,-12.347),(22.304,-10.846),(18.394,25.419),(-12.196,22.116),
    (-10.422,5.661),(-18.065,4.835),(-16.394,-10.661)]
iron = metal("35353c")
trim = metal("65646a")
silver = metal("c0beb4")
black = "20232b"
clay = brick("955c49")
roof = "827d78"


def build(m):
    street = m.wall(A,B)
    east = m.wall(F,G)
    north = m.wall(H,G)
    angle = north.angle
    def xy(x,y):
        return north.xy(x,y)  # southward depth from the north wall

    def unit(x,y,z,w,d,h):
        at = xy(x,y)
        m.box(*at,z,w,d,h,metal("a8a7a0"),angle,top="ceccc0",bottom=False)
        for i in (-1,1):
            m.column(*xy(x,y+i*d*.23),z+h,min(w*.34,d*.19),.07,iron,10 if m.detail else 6)
        if m.detail:
            m.box(*xy(x+w*.5,y),z+.12,.08,d*.82,h*.59,trim,angle)

    # Low entrance terrace wraps the restored headhouse.
    L = street.xy(7.7)
    R = street.xy(7.7,-6)
    # S lies precisely on the eastern party line.
    t = 6 / ((C[0]-B[0])*(-street.sn)+(C[1]-B[1])*street.cs)
    S = tuple(a+t*(b-a) for a,b in zip(B,C))
    m.prism([L,B,S,R],0,5.1,iron,cap="878783")
    # Command 61 turns back just before K. Above its low roof the
    # vestibule returns to the surveyed perimeter.
    toe = street.xy(.464)
    bend, back = (-16.360,-11.630), (-16.441,-10.769)
    m.prism([toe,L,R,S,C,K,back,bend],0,13.2,"d1cabf",cap=False)
    m.prism([A,L,R,S,C,K],13.2,15.6,"d1cabf",cap="716f70")
    m.prism([A,L,R,street.xy(.09,-6)],15.6,16.55,iron,cap=roof)
    for s in (3,6):
        m.box(*street.xy(s,-3.5),16.55,1.55,2.5,.9,silver,street.angle,bottom=False)
        for y in (3,4):
            m.column(*street.xy(s,-y),17.45,.46,.14,iron,10)
    # Keep the original bay axes. Trim concealed ends against the
    # slightly oblique face (s=.458 at street, .471 at its outer tip).
    def molding(s,z,w,d,h,color,out):
        left = max(s-w/2,.476) if z < 13.2 else s-w/2
        right = s+w/2
        if right > left:
            street.box((left+right)/2,z,right-left,d,h,color,out)

    street.panel(4.082,0,7.236,13.2,"343238",.06)
    street.panel(3.85,13.2,7.7,2.4,"343238",.06)
    for s in (.42,7.28):
        molding(s,0,.81,.23,13.2,iron,.12)
        street.box(s,13.2,.81,.23,2.38,iron,.12)
        if m.detail:
            for j in range(19):
                molding(s,4.27+j*.59,.8,.1,.535,"48464b",.259)
    # Full round fanlight with radial joints and a smaller segmental crown.
    def curve(center,z,r,thick,start,stop,proj,n):
        def pt(a,r,out):
            return street.pt(max(.476, center+r*cos(a)),z+r*sin(a),out)
        for i in range(n):
            a,b = [start+(stop-start)*j/n for j in (i,i+1)]
            m.quad(pt(a,r,proj),pt(a,r+thick,proj),pt(b,r+thick,proj),
                   pt(b,r,proj),trim if m.detail and i%2 else "525056")
            m.quad(pt(a,r,.12),pt(a,r,proj),pt(b,r,proj),pt(b,r,.12),iron)
    street.arch(3.85,5,5.84,5.04,glass("455760"),.14,20)
    curve(3.85,7.12,2.92,.6,0,pi,.38,20)
    for i in range(-3,4):
        x = i*.74
        street.box(3.85+x,5,.085,.1,2.12+(2.92**2-x*x)**.5,iron,.2)
    street.box(3.85,7.04,5.82,.14,.16,iron,.22)
    for z,w,h,d in [(4.1,7.72,.28,.45),(10.75,7.7,.34,.46),(11.26,7.76,.23,.65),
                    (14.32,7.74,.26,.54),(15.52,7.78,.21,.55),(16.45,7.75,.17,.49)]:
        molding(3.85,z,w,d,h,trim,d*.49)
    curve(3.85,13.58,2.23,.19,.54,pi-.54,.43,16)
    for s in (1.83,3.85,5.87):
        street.panel(s,11.5,1.34,2.8,black,.15)
        street.panel(s,11.62,1.06,2.58,window("44545c") if s==3.85 else glass("44545c"),.19)
        if m.detail:
            street.box(s,12.86,1.1,.12,.1,iron,.22)
            street.box(s,11.51,1.5,.4,.1,trim,.25)
    if m.detail:
        for j in range(1,24):
            street.box(.4+j*.3,11.1,.16,.23,.16,iron,.29)
        for s in (.68,7.02,3.85):
            molding(s,10.01,.46,.39,.71,trim,.27)
    for start,n,span in [(.95,5,5.8),(7.86,4,4.59)]:
        for j in range(n):
            s = start+(j+.5)*span/n
            street.panel(s,.15,span/n-.09,3.86,window("526468") if j==1 else glass("41515c"),.13)
            if m.detail:
                street.box(s,2.65,span/n-.06,.11,.1,metal("867065"),.18)
                street.box(s+.36,.82,.05,.14,.83,silver,.23)
    # Thin canopy and unlettered blade on projecting brackets.
    canopy = [street.xy(s,d) for s,d in [
        (.005,2.645),(12.575,2.645),(12.575,-.005),
        (.476,-.005),(.476,.87),(.005,.87)]]
    m.prism(canopy,4.58,4.84,trim,cap="bbb9b6",bottom=True)
    street.box(6.29,4.56,12.57,.12,.23,silver,2.65)
    for z in (6,9.5,13.5):
        molding(.55,z,.17,1.05,.16,iron,.51)
    street.box(.55,4.84,.36,2.18,10.16,black,1.97)
    street.box(.55,4.84,.37,.08,10.16,trim,3.09)
    if m.detail:
        for j in range(10):
            m.column(*street.xy(.85+j*1.2,2.13),4.51,.085,.08,window("ffe7be"),6)
    for s in [8,9.4,10.8,12.3]:
        street.box(s,5.1,.07,.08,1.02,silver,-.18)
    street.box(10.15,6.12,4.42,.09,.08,silver,-.18)
    street.box(10.15,5.24,4.42,.09,.07,trim,-.18)

    # Auditorium and stage. Keep the two low roofs along the plaza and Ashland.
    P,Q = xy(24.2,31.9),xy(24.2,0)
    T = east.xy(10.4)
    U = xy(24.2,26.075)
    V = xy(16.78,31.9)
    # Match the taller neighbor's south face up to the auditorium roof.
    notch = [(-10.360,4.676), (-17.960,3.867)]
    m.prism([K,C,D,E,V,P,Q,H,I,*notch],0,18.7,clay,cap="b9b5ad")
    m.prism([V,E,F,T,U,P],0,15.7,brick("935949"),cap=roof)
    m.prism([U,T,G,Q],0,12.6,brick("875443"),cap=roof)
    fly = [xy(0,12.4),xy(24.2,12.4),Q,H]
    m.prism(fly,18.7,25.84,brick("895642"),cap="554f50")
    for wall in m.walls(fly):
        wall.box(wall.length/2,25.84,wall.length,.19,.21,silver,-.1)
    for x,y,w,d in [(3,5.2,2,7),(17,1.6,1.52,5),(12,6,1.8,4)]:
        unit(x,y,25.84,w,d,1.04)
    for x,y,w,d in [(16,5.7,7,.81),(19.1,7.1,.8,2.2),(17,8.45,5,.64)]:
        m.box(*xy(x,y),25.84,w,d,.61,silver,angle,bottom=False)
    for x,y in [(27,33),(29,29),(27,22),(28,15)]:
        unit(x,y,15.7 if y>26 else 12.6,1.45,2.35,.94)
    unit(12,29.6,18.7,2.8,3.1,1.1)
    if m.detail:
        for j in range(8):
            m.box(*xy(12,13.6+j*2.32),18.7,23.75,.11,.06,"99958e",angle,bottom=False)
        for j in range(4):
            for i in range(3):
                east.panel(26+i*3.35,19.6+j*1.28,2.58,.42,brick("a27259"),-6.48)
    service(m,east)


def service(m,w):
    # Stage access and bricked-in dressing room openings on Ashland.
    w.panel(w.length/2,0,w.length,3.15,brick("964c40"),.05)
    for a,b,h in [(0,10.4,15.7),(10.4,w.length,12.6)]:
        w.box((a+b)/2,h-.26,b-a,.31,.25,"6a4840",.06)
        w.box((a+b)/2,h,b-a,.34,.11,trim,.06)
    for s in (2,6,11,18,23,34.95):
        w.box(s,.04,1.35,.19,2.45,iron,.09)
    w.box(31.25,0,3.5,.27,6.25,black,.06)
    w.panel(31.25,.05,3.24,5.82,metal("929494"),.23)
    w.box(31.25,5.96,3.62,.45,.44,trim,.25)
    for z in (3.58,5.11):
        w.panel(34.98,z,1.9,.88,black,.1)
    if m.detail:
        for j in range(31):
            w.panel(31.25,.15+.18*j,3.24,.044,trim,.27)
        w.panel(34.95,2.68,1.38,.42,silver,.11)
        w.box(36.1,.1,.13,.15,12.35,silver,.13)
    for row in range(4):
        z=3.94+row*3.14
        for i in range(16):
            s=1.64+i*2.14
            if (row==3 and i>=5) or (row==0 and i>=13):
                continue
            sealed = i in (1,3,7,9) or (i+row*3)%7==0
            color = "c3b49b" if sealed else room_window("59636a",*w.pt(s,z))
            w.panel(s,z,1.02,1.86,color,.09)
            w.box(s,z+1.86,1.17,.2,.22,"bdab90",.07)
            if m.detail:
                w.box(s,z-.085,1.15,.24,.09,trim,.09)
                if not sealed:
                    w.panel(s,z+.89,1.06,.075,black,.14)
                    if row==2 or i%4==0:
                        w.box(s,z,.86,.55,.42,silver,.3)
                        w.panel(s,z+.08,.71,.27,iron,.61)
    # Paired external steel stair runs with intermediate landings.
    for j in range(3):
        z=3.22*j
        x=13.2 if j%2==0 else 17.7
        dx=4.5 if j%2==0 else -4.5
        for d in (.32,1.52):
            m.beam(w.pt(x,z,d),w.pt(x+dx,z+3.22,d),.13,iron)
            m.beam(w.pt(x,z+1,d),w.pt(x+dx,z+4.22,d),.06,black)
            for k in range(6):
                w.box(x+k*dx/5,z+.644*k,.055,.055,1.03,iron,d)
        for k in range(15):
            w.box(x+dx*(k+.5)/15,z+3.22*k/15,.31,1.24,.11,trim,.92)
        s=x+dx+(.69 if dx>0 else -.69)
        w.box(s,z+3.08,1.44,1.65,.14,iron,.79)
        w.box(s,z+4.19,1.44,.07,.07,iron,1.55)
        for k in range(4):
            w.box(s-.675+k*.45,z+3.22,.06,.06,1,iron,1.55)
