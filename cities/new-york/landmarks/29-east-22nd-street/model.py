"""East 22nd Street. Local x runs along the storefront toward Park Avenue."""
from math import cos, sin, pi
from art import ashlar, brick, metal, glass, room_window

PLACE = dict(name="29 East 22nd Street", group="building",
             at=[-73.98781374, 40.74018170], angle=-28.93,
             view=[0, -2.4, 27.4, 19.29, 48, 22],
             replace=[[0, 0, 3, 3]])

front = -13.83
plan = [(-8.03, front), (7.88, front), (7.89, 8.82),
        (8.67, 8.81), (8.68, 13.64), (-8.03, 13.64)]
cream = ashlar("e2cfad")
edge = "f4e1bc"
bronze = metal("39635d")
shadow = "343937"
iron = "efdbb4"
roof = "777571"


def build(m):
    m.prism(plan, 0, 46.3, brick("c3b9a5"), roof)
    f = m.wall((0, front), (8, front))
    panel, trim = f.panel, f.box
    panel(-.075, 0, 15.91, 46.3, cream, .035)
    # The two stone end bays bracket a metal loft front.
    panel(0, 8.93, 9.92, 30.52, bronze, .09)
    bays = [-6.41, -4, -2.4, -.8, .8, 2.4, 4, 6.34]
    for level in range(1, 12):
        z = 5.04 + (level-1)*3.86
        for j, x in enumerate(bays):
            outer = j in (0, 7)
            w = 1.69 if outer else 1.37
            pane = room_window(["486069", "65818a", "536771"][(j+level*2)%3], x, front, z)
            draw = f.arch if level == 11 else panel
            h = 2.91 if level == 11 else 2.64
            draw(x, z-.09, w+.19, h+.19, shadow, .14)
            draw(x, z, w, h, pane, .21)
            if m.detail:
                panel(x, z+1.93, w, .075, bronze, .25)
                if outer or level >= 10:
                    trim(x, z-.21, w+.36, .31, .14, edge, .16)
                if (level*11+j*7)%17 == 1:
                    trim(x, z+.02, .77, .6, .47, "b9b6a7", .44)
                    panel(x, z+.11, .65, .3, "545656", .76)
        if level in range(2, 10):
            trim(0, z-.48, 10, .25, .12, "26443e", .21)
            if m.detail:
                for x in (-3.05, 3.05):
                    panel(x, z-.85, 3.63, .27, "294640", .19)
                    panel(x, z-.79, 3.41, .15, "52756b", .23)
                for x in (-.51, 0, .51):
                    m.quad((x-.31, front-.23,z-.67), (x,front-.25,z-.87),
                           (x+.31,front-.23,z-.67), (x,front-.25,z-.51), "779180")
    for x in (-5.09, 5.09):
        trim(x, 8.8, .37, .37, 30.48, cream, .18)
        if m.detail:
            trim(x, 38.83, .72, .6, .47, edge, .29)
    for z, h, depth, color in [(4.36,.33,.4,bronze),(8.51,.32,.48,edge),
                                (39.22,.34,.63,cream),(43.13,.17,.33,edge),
                                (47.48,.38,.59,cream),(47.85,.28,1.12,bronze),
                                (48.13,.16,1.21,edge)]:
        trim(-.075, z, 15.89 if z>5 else 10, depth, h, color, depth/2)
    if m.detail:
        for i in range(31):
            x = (i-15)*.50
            trim(x,47.49,.2,.64,.33,edge,.49)
            trim(x,38.92,.23,.36,.27,"c7b38f",.31)
            if abs(x)<4.8:
                trim(x,4.05,.18,.38,.29,bronze,.28)
        for x in [-7.62,-5.32,5.32,7.52]:
            for i in range(12):
                trim(x, .09+i*.69, .62, .21, .65, cream, .12)

    # Stainless service doors, black gallery surround, separate residential entry.
    panel(0,0,9.89,4.35,"343231",.12)
    panel(-6.42,0,1.85,3.88,metal("a7a69d"),.13)
    panel(-6.42,0,.05,3.88,shadow,.19)
    for x,w in [(-3.94,1.16),(0,4.77),(3.94,1.16),(6.34,1.69)]:
        panel(x,0,w+.17,3.79,shadow,.18)
        panel(x,.14,w,3.54,glass("43606a"),.24)
        panel(x,2.22,w,.11,shadow,.29)
        if m.detail:
            for j in range(-2,3) if x==0 else [0]:
                panel(x+j*.89,.14,.068,3.54,shadow,.32)
            trim(x,.01,w+.31,.62,.12,"c2bdb1",.35)
    if m.detail:
        for x in (-2.86,2.86):
            trim(x,0,.94,.34,4.1,"3e3938",.26)
        trim(6.34,4.25,2.25,.42,.15,edge,.22)
    escape(m)
    rear = m.wall((0,13.64),(-8,13.64))
    for i in range(12):
        z = 1.34+3.7*i
        for x in (-6.8,-4.85,-3.1,-1.23,.65,2.5,4.37,6.23):
            if m.detail:
                rear.panel(x,z-.09,1.38,2.61,shadow,.05)
                rear.box(x,z-.2,1.59,.27,.14,"dfd3bd",.15)
            rear.panel(x,z,1.16,2.38,room_window("485b62",-x,13.64,z),.12)
            if m.detail:
                rear.panel(x,z+1.7,1.16,.085,shadow,.18)
    rooftop(m)


def escape(m):
    # Paired semicircular balconies connected by crossed flights.
    for i in range(11):
        z = 4.71+i*3.86
        for x in (-6.21,-3.18):
            arc = [(x-.81*cos(pi*j/8),front-.93-.81*sin(pi*j/8)) for j in range(9)]
            m.prism([(x-.81,front)]+arc+[(x+.81,front)], z-.15,z,iron,"ac9779",bottom=True)
            if m.detail:
                line = [(x-.81,front)]+arc+[(x+.81,front)]
                line = line[:-1] if x < -5 else line[1:]
                for a,b in zip(line,line[1:]):
                    m.beam((*a,z+.94),(*b,z+.94),.055,iron,4)
                    m.beam((*a,z),(*a,z+.95),.032,iron,4)
                m.beam((*line[-1],z),(*line[-1],z+.95),.032,iron,4)
                m.beam((x,front,z-.95),(x,front-1.38,z),.069,"907d65",4)
            else:
                line = [arc[j] for j in (0, 3, 5, 8)]
                m.rail([(*a,z+.94) for a in line], .07, iron, 3)
                for a in line:
                    m.beam((*a,z), (*a,z+.94), .055, iron, 3)
        if i==10:
            continue
        for k in (-1,1):
            x = -4.695+k*1.51
            y = front-1.13+k*.38
            for h in (0,.89):
                m.beam((x,y,z+h),(x-k*3.02,y,z+h+3.86),.095 if not h else .052,iron,4)
            if not m.detail:
                for t in (.15, .85):
                    a = x-k*3.02*t
                    m.beam((a,y,z+t*3.86), (a,y,z+t*3.86+.89), .055, iron, 3)
            if m.detail:
                for j in range(1,12):
                    t = j/12
                    s = x-k*3.02*t
                    m.beam((s,y,z+t*3.86),(s,y,z+t*3.86+.89),.031,iron,4)
                    m.box(s,y+.25,z+t*3.86,.28,.53,.067,"aa9173")


def rooftop(m):
    # Registered survey terraces and services, keeping the rear east jog.
    m.prism([(-8.03,front),(7.88,front),(7.88,-.19),(4.83,-.19),
             (4.83,-7.5),(-8.03,-7.5)],46.3,48.5,cream,"c6baa5")
    m.box(-6.03,-5.38,46.3,4,4.24,3.8,"93897b",top=roof)
    m.prism([(3.13,-.19),(7.88,-.19),(7.88,8.82),(8.67,8.82),
             (8.67,10.6),(3.13,10.6),(3.13,7.95),(-4.63,7.95),
             (-4.63,6.38),(-7.26,6.38),(-7.26,4.04),(-4.63,4.04),
             (-4.63,3.34),(-3.08,3.34),(-3.08,2.26),(3.13,2.26)],
            46.3,50.5,"a7a090","d5d1c1")
    for x,y,z,w,d in [(0,-13.68,48.5,15.77,.24),(-7.86,-10.6,48.5,.25,6.2),
                      (7.73,-6.93,48.5,.24,13.3),(.3,13.47,46.3,16.5,.23),
                      (-7.88,5.1,46.3,.22,16.6)]:
        m.box(x,y,z,w,d,.55,"b3a795")
    for x,y,z in [(-5.95,-1.03,46.3),(-5.38,10.55,46.3)]:
        # Outward steps in the profile wind downward at the barrel and lid.
        m.lathe(x,y,[(1.37,z), (1.37,z+1.43), (1.86,z+1.43)], metal("484541"),16)
        m.lathe(x,y,[(1.86,z+1.43), (1.86,z+5.38), (2.01,z+5.38)], "936e52",16)
        m.column(x,y,z+5.38,2.01,.83,"b59271",16,upper=.14)
        if m.detail:
            for h in (1.65,2.6,3.65,4.65,5.24):
                m.lathe(x,y,[(1.86,z+h), (1.91,z+h), (1.91,z+h+.085),
                             (1.86,z+h+.085)], "473d37",16)
    for i in range(4):
        y=1.36+2.47*i
        m.box(6.17,y,50.5,2.38,1.83,.83,"9d9b91",top="d6d4c8")
        if m.detail:
            for x in (5.65,6.69):
                m.column(x,y,51.33,.46,.09,"494c48",8)
    if m.detail:
        for i in range(7):
            for j in range(15):
                if (i+j)%2:
                    m.box(j-7,-13+i*.78,48.5,1,.78,.04,"ded4bf",bottom=False)
        for x in (-2.7,-1,.7,2.4):
            m.box(x,5.18,50.5,.12,5.15,.23,"837c6d")
        m.box(.42,-3.64,46.3,4.68,5.9,.44,"514f49",top="666563")
        m.box(.42,-3.64,46.74,2.81,3.5,.23,"383b3b",top=glass("627376"))
