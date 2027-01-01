"""Old Brooklyn Fire Headquarters. Local x runs down the lot from Jay."""
from math import cos, sin, pi
from art import brick, ashlar, glass, metal, room_window, shingle

PLACE = dict(name="Old Brooklyn Fire Headquarters", at=[-73.98695183, 40.69272371],
             angle=-1.898, group="building", replace=[[0, 0, 3, 3]],
             frame=320, view=[-10, 0, 20, 19.78, 34, 71], anchor=[-10, 2.8, 39.3])


def build(m):
    buff, rust, side = brick("be8964"), ashlar("8e4f40"), brick("a3715b")
    sand, light, red = "d2a178", "e1bd90", "88483b"
    shade, iron, roof = "513634", metal("484345"), shingle("b65338")
    west, north, south, back = -14.48, 5.45, -7.54, 15.96
    split, hip, step = .36, -6.73, -5.09
    front = m.wall((west, north), (west, south))

    def block(x, y, X, Y, z, Z, color, cap=False):
        m.box((x+X)/2, (y+Y)/2, z, X-x, Y-y, Z-z, color, top=cap, bottom=False)

    # Keep the little two-storey return separate from the upper light court.
    lower = [(west,south),(.18,south),(.18,step),(back,step),(back,north),(west,north)]
    upper = [(west,south),(-4.21,south),(-4.21,step),(back,step),(back,north),(west,north)]
    m.prism(lower, 0, 10.1, side, False)
    block(-4.21,south,.18,step,10.1,10.16,"aa9886","b6aa99")
    m.prism(upper, 10.1, 23.6, side, "b4aca1")
    # Upper service wing and tower. City roof polygons include the slopes.
    wing = [(hip,split),(.64,split),(.64,2.72),(4.08,2.72),(4.08,north),(hip,north)]
    m.prism(wing,23.6,28.3,brick("966554"),"aea49b")
    block(west,split,hip,north,23.6,30.72,buff)
    block(west,split,hip,north,30.72,32.25,shade)
    for x in (west,hip-.48):
        for y in (split,north-.49):
            block(x,y,x+.48,y+.49,30.72,32.25,buff)
    block(west-.26,split-.16,hip+.13,north,32.25,32.78,iron,iron)
    block(west-.19,south,hip+.12,split,23.6,24.04,iron,iron)

    def tile_hip(y,Y,eave,peak,ridge):
        a,b,c,d = [(x,t,eave) for x,t in
                   [(west-.18,y),(hip+.12,y),(hip+.12,Y),(west-.18,Y)]]
        l,r = (-10.63-ridge,(y+Y)/2,peak),(-10.63+ridge,(y+Y)/2,peak)
        m.quad(a,b,r,l,roof)
        m.tri(b,c,r,roof)
        m.quad(c,d,l,r,roof)
        m.tri(d,a,l,roof)
        if m.detail:
            for p,q in ((a,l),(b,r),(c,r),(d,l),(l,r)):
                m.beam(p,q,.075,"d48459",5)

    tile_hip(south,split,24.04,32,1.25)
    tile_hip(split,north,32.78,39.3,1.48)
    # Eyebrow vent breaking the lower eave.
    front.panel(9,24,1.66,.37,shade,.23)
    m.tri(front.pt(7.98,24,.29),front.pt(10.02,24,.29),front.pt(9,24.72,.29),roof)

    def pane(w,s,z,width,h,main=False):
        color = room_window("45525a" if main else "58636a",*w.pt(s,z))
        w.panel(s,z,width,h,color,.075)
        if m.detail or main:
            w.panel(s,z-.08,width+.16,h+.16,shade,.035)
            w.panel(s,z+h*.69,width+.07,.115,shade,.111)
            if width>1.5:
                w.panel(s,z,.11,h,shade,.115)
            w.box(s,z-.13,width+.19,.23,.12,red if main else sand,.075)
        if main and m.detail:
            for j in range(3):
                w.panel(s,z+.19+j*.14,width,.035,iron,.16)

    # Base, smaller portal and deeply layered round apparatus opening.
    front.panel(6.495,0,12.99,6.24,rust,.13)
    front.box(6.495,6.07,12.99,.5,.23,red,.24)
    front.panel(2.51,0,2.86,4.5,shade,.18)
    front.panel(2.51,0,2.32,3.82,glass("364246"),.21)
    for s in (1.26,2.51,3.76):
        front.box(s,0,.16,.22,3.95,red,.24)
    front.box(2.51,3.83,2.82,.32,.29,red,.31)
    for s in (.59,4.64,12.39):
        front.box(s,0,1.11,.56,1.28,"ccbca8",.25)
    for width,out,tint in [(7.42,.21,shade),(7.19,.25,"ac624b"),(6.84,.3,rust),
                           (5.72,.35,red),(5.14,.39,shade),(4.55,.42,"392929")]:
        front.arch(8.66,1.21,width,width*.5+1.03,tint,out,18)
    front.panel(8.66,0,4.55,2.28,"392929",.43)
    for s in (7.91,9.41):
        front.panel(s,.04,1.44,3.05,"75412c",.48)
        front.panel(s,1.24,.81,1.5,glass("394849"),.51)
    front.panel(8.66,3.18,2.81,.48,glass("455358"),.47)
    if m.detail:
        for i in range(21):
            a,b = pi*(i+.11)/21, pi*(i+.89)/21
            def voussoir(r,t):
                return front.pt(8.66+r*cos(t),2.24+r*sin(t),.53)
            m.quad(voussoir(2.41,a),voussoir(2.84,a),voussoir(2.84,b),
                   voussoir(2.41,b),"b87354" if i%2 else "a05b45")
        for s in (4.64,12.41):
            front.box(s,4.5,.35,.42,.89,iron,.69)
            front.panel(s,4.65,.23,.55,"eac391",.93)

    # Paired tower lights and two broad bays under the checker frieze.
    for j,z in enumerate((6.64,11.18,15.72,20.59)):
        for s in (1.86,3.21):
            pane(front,s,z,1.02,2.98 if j<3 else 2.45,True)
        if j==3:
            break
        for s in (7.22,10.59):
            pane(front,s,z,2.62,2.98,True)
            if j<2:
                for k in range(-3,4):
                    x = s+k*.36
                    front.panel(x, z+3.1,.35,.74 if k else 1.04,sand if k else light,.105)
    for i in range(5):
        pane(front,6.57+i*1.16,20.69,.9,1.71,True)
    front.box(8.9,19.18,7.12,.48,.54,red,.23)
    front.panel(8.9,19.72,7.12,.67,sand,.26)
    if m.detail:
        for i in range(32):
            for j in range(3):
                if (i+j)%2:
                    front.panel(5.45+.223*i,19.72+j*.22,.22,.22,shade,.31)
    front.box(8.92,22.68,7.25,.74,.94,sand,.32)
    front.box(8.92,23.62,7.25,.94,.21,light,.35)
    for s in (5.72,8.91,12.04):
        for dx in ((-.17,0,.17) if m.detail else (0,)):
            x,y = front.xy(s+dx,.27 if dx else .38)
            m.column(x,y,6.3,.149 if dx else .207,12.55,sand,8)
        front.box(s,18.78,.65,.63,.4,light,.28)

    # Recessed tower arch, small stone balcony and corbel course.
    for width,out,tint in [(4.1,.15,red),(3.76,.2,shade),(3.28,.235,sand),
                           (2.9,.27,shade),(2.52,.31,light),(2.18,.36,glass("445158"))]:
        front.arch(2.55,24.35,width,3.59+width*.5,tint,out,14)
    front.panel(2.55,24.36,.12,4.5,shade,.4)
    front.panel(2.55,27.5,2.27,.11,shade,.41)
    for z in (23.52,24.16,24.77):
        front.box(2.55,z,4,.95,.17,sand,.55)
    for i in range(9):
        front.box(.75+i*.45,23.63,.16,.19,1.16,light,.91)
    for i in range(3):
        front.box(1.37+i*1.18,30.17,.29,.61,.53,sand,.25)
    for s,h in ((.62,32.78),(5.05,32.78),(12.38,23.95)):
        x,y = front.xy(s,.18)
        m.column(x,y,1.28,.59,5.02,rust,12)
        m.column(x,y,6.3,.59,h-6.3,buff,12)
        for z in (19.82,h-.38):
            m.column(x,y,z,.61,.29,sand if z<22 else iron,12)
        m.column(x,y,h,.54,.95,buff,12)
        m.column(x,y,h+.95,.61,1.06,roof,12,upper=.04)
        if m.detail:
            for i in range(10):
                a=i*pi/5
                m.box(x+.537*cos(a),y+.537*sin(a),h+.37,.08,.11,.16,shade,a)
    if m.detail:
        for i in range(15):
            front.box(.42+i*.304,32.18,.17,.28,.24,iron,.32)

    # Exposed returns, service windows at the rear and blank party wall.
    flank = m.wall((west,south),(-4.21,south))
    court = m.wall((-4.21,step),(back,step))
    rear = m.wall((back,step),(back,north))
    for z in (2,6.64,11.18,15.72,20.42):
        for s in (1.4,3.85,6.76,9.14):
            pane(rear,s,z,1.42,2.21)
        for s in (1.82,5.24,8.39,11.62,15.68,18.28):
            if s>4.4 or z>10:
                pane(court,s,z,1.98 if s in (5.24,15.68) else 1.51,2.25)
        if z>15:
            for s in (2.18,6.37,8.34):
                pane(flank,s,z,1.27,2.34)
    tower = m.wall((west,split),(hip,split))
    for s in (2.1,5.48):
        pane(tower,s,27.96,1.29,2.16)
    for w in (court,rear):
        w.box(w.length/2,23.43,w.length,.29,.36,"b89980",-.13)
    block(-6.17,.89,-2.91,3.4,28.3,28.87,iron,"97968d")
    for x,y in ((-2,-1.7),(8,2.8),(12.7,-2.8)):
        m.box(x,y,23.61,1.56,1.11,.54,metal("95948b"),top="d2ccc0")
        m.column(x,y,24.15,.36,.12,iron,8)
    if m.detail:
        for x in (-1.34,1.42,9.66,13.96):
            m.column(x,-3.72,23.6,.14,.85,iron,8)
            m.column(x,-3.72,24.45,.22,.11,"ddd4c1",8)
