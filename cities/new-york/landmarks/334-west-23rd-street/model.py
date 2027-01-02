"""The Leo House. Local north faces West 23rd, east is viewer's left."""
from math import cos, sin, pi
from art import brick, ashlar, glass, metal, room_window

PLACE = dict(name="The Leo House", at=[-73.99992227, 40.74559553],
             angle=-28.31, group="building", view=[0, 9, 15, 19.66, 59, -140],
             detail=50, replace=[[0, 0, 2, 2]])

W, E, F = -7.471, 7.511, 14.901
stone, ivory, shade = "d3bdab", "ede1cf", "978579"
frame, iron = "403638", metal("383538")


def build(m):
    # Shallow U around the high wing, with a jog near the SE corner.
    base = [(W,-14.973),(7.123,-14.972),(7.123,-11.883),(E,-11.883),
            (E,F),(W,F)]
    tower = [(-6.09,-11.74),(5.33,-11.74),(5.33,4.65),(E,4.65),
             (E,F),(W,F),(W,4.91),(-6.09,4.91)]
    m.prism(base, 0, 8.7, brick("ceb69a"), "99928a")
    m.prism(tower, 8.7, 28.1, brick("d2bfa7"), "c2bab0")
    front = m.wall((E,F),(W,F))
    front.box(7.49, 0, 14.97, .14, 8.7, ashlar("d6c3b6"))
    front.box(7.49, 8.7, 14.97, .12, 19.4, brick("ebe6dc"))
    front.box(7.49, 8.48, 15, .51, .22, ivory)
    if m.detail:
        for j in range(19):
            front.box(.29+.8*j, 8.25, .17, .4, .23, shade)
        front.box(7.49, .02, 14.97, .22, .62, "ad9e95")

    # Dark sash, stone sill and occasional window air conditioner.
    def sash(wall, s, z, w, h, paired=False, ac=False):
        assert w > .32 and h > .4
        paint = room_window("425365", *wall.pt(s,z))
        wall.panel(s,z,w,h,frame,.13)
        wall.panel(s,z+.09,w-.16,h-.18,paint,.16)
        if paired:
            wall.panel(s,z,.13,h,shade,.19)
        if m.detail:
            wall.panel(s,z+h*.48,w-.1,.067,frame,.22)
            wall.box(s,z-.07,w+.12,.27,.09,stone,.08)
            if ac:
                u = s+.42
                wall.box(u,z+.02,.65,.45,.37,"b6b1a8",.2)
                wall.panel(u,z+.08,.52,.24,"696661",.45)

    bays = [1.87,5.78,9.2,13.11]
    rear = m.wall((-6.09,-11.74),(5.33,-11.74))
    east = m.wall((5.33,-11.74),(5.33,4.65))
    west = m.wall((-6.09,4.91),(-6.09,-11.74))
    for floor in range(6):
        z = 9.19+3.09*floor
        for i,s in enumerate(bays):
            sash(front,s,z,1.98,1.91,True,(floor+2*i)%5==1)
        for s in (4.05,10.93):
            sash(front,s,z+.35,.54,1.53)
        for i in range(5):
            sash(rear,1.15+i*2.27,z,1.25,1.82)
        for i in range(7):
            sash(east,1.21+i*2.31,z,1.07,1.85)
            sash(west,1.35+i*2.31,z,1.07,1.85)
    back = m.wall((W,-14.973),(7.123,-14.972))
    for z in (1.1,5.2):
        for s in (2,5.4,8.9,12.35):
            sash(back,s,z,2.25,2.2,True)

    # Shallow pointed heads and blind traceried spandrels.
    def arch(s,z,w,h,paint,out):
        assert w > 0 and h > .3
        front.panel(s,z,w,h-.29,paint,out)
        for i in range(4):
            def pt(j):
                return front.pt(s+w*(j/4-.5),z+h-.29*(j/2-1)**2,out)
            m.tri(front.pt(s,z+h-.29,out),pt(i),pt(i+1),paint)

    for i,s in enumerate(bays):
        for z in (.79,4.65):
            entry = not i and z < 1
            arch(s,z,2.74,3.26,shade,.14)
            arch(s,z,2.58,3.08,frame,.17)
            pane = room_window("384553",*front.pt(s,z))
            for side in (-1,1):
                u = s+.61*side
                door = z < 1 and (entry or (i==3 and side==1))
                arch(u,z+.11,1.08,2.85,pane,.21)
                if door:
                    front.box(u,0,1.17,.32,2.92,"234242" if i else frame,.09)
                    if entry:
                        front.panel(u,.29,.96,2.42,glass("273741"),.28)
                    if m.detail:
                        front.box(u-.41*side,.92,.05,.17,.41,"be9961",.31)
                elif m.detail:
                    front.panel(u,z+1.61,1.1,.09,iron,.24)
                    if z < 1:
                        for k in range(5):
                            front.panel(u+(k-2)*.2,z+.08,.04,2.45,iron,.27)
            if not entry:
                front.box(s,z-.08,2.66,.29,.12,stone,.07)
        if i and m.detail:
            for j in range(5):
                u = s+.49*(j-2)
                arch(u,3.84,.44,.71,shade,.18)
                arch(u,3.84,.35,.63,stone,.22)

    # Burgundy barrel canopy with end skirt and brass street posts.
    for side in (-1,1):
        front.box(1.87+1.58*side,0,.07, .07,3.12,metal("b99968"),4.31)
    fabric = "812f47"
    front.box(1.87,2.91,3.44,4.4,.24,fabric,2.19)
    for i in range(12):
        def curve(j,y):
            a = pi*j/12
            return front.pt(1.87+1.72*cos(a),3.15+1.12*sin(a),y)
        m.quad(curve(i,0),curve(i+1,0),curve(i+1,4.39),curve(i,4.39),fabric)
        m.tri(front.pt(1.87,3.15,4.39),curve(i,4.39),curve(i+1,4.39),fabric)

    # Projecting corbel table, eleven merlons and a raised central tablet.
    front.box(7.49,27.11,15,.69,.24,shade)
    front.box(7.49,27.35,15,.78,.16,ivory)
    front.box(7.49,27.51,14.98,.38,.83,stone)
    for j in range(11):
        s = 7.49+(j-5)*1.39
        h = 1.06 if j==5 else .76
        front.box(s,28.34,1.01,.43,h,stone)
        front.box(s,28.34+h,1.09,.51,.13,ivory)
        if j==5:
            front.box(s,27.73,.83,.32,1.5,ivory,.26)
        elif m.detail:
            for u in (s-.22,s+.22):
                arch(u,27.65,.32,1.35,shade,.25)
                arch(u,27.65,.22,1.16,stone,.29)
        if m.detail:
            for u in (s-.31,s+.31):
                front.box(u,26.9,.15,.53,.21,stone)
                front.box(u,27.52,.085,.16,1.19,ivory,.24)

    # Stepped service core and a timber tank beside it.
    core = [(-6.09,-2.08),(-3.78,-2.08),(-3.78,.8),(-1.43,.8),
            (-1.43,9.06),(-4.52,9.06),(-4.52,4.91),(-6.09,4.91)]
    m.prism(core,28.1,31.3,brick("b89e86"),"aba49e")
    for x,y,w,d in [(5.23,-3.5,.2,16.28),(-5.99,-6.91,.2,9.66),
                    (0,-11.64,11.38,.2),(E-.1,9.65,.2,9.99),(W+.1,9.77,.2,9.7)]:
        m.box(x,y,28.1,w,d,.36,stone,bottom=False)
    x,y = -1.6,-4.22
    for dx in (-.95,.95):
        for dy in (-.95,.95):
            m.box(x+dx,y+dy,28.1,.22,.22,1.76,iron,bottom=False)
    m.box(x,y,29.86,3.51,3.51,.21,iron)
    z0 = 30.07
    for z in ((30.17,30.61,31.2,31.91,32.6,33.14) if m.detail else ()):
        m.column(x,y,z0,1.79,z-z0,"966947",16,cap=False)
        m.lathe(x,y,[(1.79,z),(1.83,z+.02),(1.83,z+.08),(1.79,z+.1)],iron,16)
        z0 = z+.1
    m.column(x,y,z0,1.79,33.26-z0,"966947",16,cap=False)
    m.lathe(x,y,[(1.79,33.26),(1.92,33.26)],iron,16)
    m.column(x,y,33.26,1.92,.84,"aa805e",16,upper=.09)
    if m.detail:
        for z in (28.7,29.7,30.7):
            m.box(-2.93,9.06,z,1.24,.19,.49,iron)
