"""Smith Hall. Local x follows Waverly toward Greene Street."""
from math import cos, sin, pi
from art import brick, ashlar, glass, room_window, metal

PLACE = dict(name="Rufus D. Smith Hall", at=[-73.99479935, 40.73060298],
             angle=-32.72, group="building", replace=[[0, 0, 4, 8]],
             view=[1, -2, 19, 19.04, 46, -14])

stone = ashlar("c7b5a0")
buff = brick("dbc8ae")
trim, shade, cream = "c3a787", "987e6b", "efdbbe"
iron, sash = metal("514f49"), "403e3d"
X, Y = 5.219, 15.78


def build(m):
    fine = m.detail
    front = m.wall((-X, -Y), (X, -Y))
    flank = m.wall((X, -Y), (X, Y))
    m.box(0, 0, 0, 2*X, 2*Y, 9.4, stone, top=False)
    m.box(0, 0, 9.4, 2*X, 2*Y, 27.8, buff, top="a79c92", bottom=False)

    # Continuous L-shaped courses, returning only around the street corner.
    def course(z, height, depth, color):
        m.prism([(-X, -Y-depth), (X+depth, -Y-depth), (X+depth, Y),
                 (X, Y), (X, -Y), (-X, -Y)], z, z+height, color, bottom=True)

    for z,h,d,c in [(0,.62,.16,shade),(4.87,.46,.19,shade),(9.1,.45,.32,trim),
                    (13,.52,.35,shade),(32.45,.34,.26,cream),
                    (35.92,.43,.29,shade),(36.52,.49,.68,iron)]:
        course(z,h,d,c)
    for z in (5.29,9.52,13.48,32.77,36.96):
        course(z,.12,.45 if z<36 else .75,cream)
    course(36.3,.22,.44,trim)

    def arc(w,s,z,r,t,out,color):
        count = 16
        def point(i,radius):
            a = pi*i/count
            return w.pt(s+radius*cos(a),z+radius*sin(a),out)
        for i in range(count):
            m.quad(point(i,r),point(i,r+t),point(i+1,r+t),point(i+1,r),color)

    def pane(w,s,z,b,h,arched=False):
        assert b>.32 and h>b/2+.3
        paint = room_window("526372",*w.pt(s,z))
        if arched:
            w.arch(s,z,b,h,paint,.08,10)
            arc(w,s,z+h-b/2,b/2,.14,.13,cream)
        else:
            w.panel(s,z,b,h,paint,.08)
        w.panel(s,z-.065,b+.16,h+.13 if not arched else h-b/2+.065,sash,.04)
        w.panel(s,z+h*.49,b,.08,sash,.12)
        if fine:
            w.box(s,z-.12,b+.23,.24,.12,trim,.08)
        else:
            w.panel(s,z-.12,b+.23,.12,trim,.2)

    for w,groups,singles in [
        (front,[6.65],[2.06]),
        (flank,[3.54,28.02],[7.9+2.25*j for j in range(8)])
    ]:
        # Tripartite loft windows are held between giant piers.
        for s in groups:
            for side in (-1,1):
                x = s+side*2.69
                w.box(x,13.65,.84,.29,16.15,trim,.1)
                w.box(x,29.8,1.04,.42,.5,cream,.14)
                w.box(x,14,.56,.15,15.73,buff,.29)
                w.box(x,30.3,.44,.21,1.94,trim,.08)
                if fine:
                    w.box(x,9.74,.86,.24,3.05,trim,.09)
                    for k in range(4):
                        w.box(x,10+k*.7,.48,.12,.42,cream,.23)
            for z in (17.1,20.8,24.5,28.2):
                w.box(s,z-.48,4.5,.22,.66,shade,.07)
                if fine:
                    w.box(s,z-.13,4.54,.26,.16,cream,.14)
                else:
                    w.panel(s,z-.13,4.54,.16,cream,.27)
            for dx in (-1.43,0,1.43):
                for z,h in [(5.7,3.05),(9.96,2.77),(13.94,2.53),
                            (17.64,2.53),(21.34,2.53),(25.04,2.53)]:
                    pane(w,s+dx,z,1.29,h)
                pane(w,s+dx,33.16,1.18,2.34,True)
            w.arch(s,28.66,4.16,3.44,room_window("50616b",*w.pt(s,28.66)),
                   .075,16)
            for dx in (-.7,.7):
                w.panel(s+dx,28.66,.14,3.29,trim,.14)
            arc(w,s,30.02,2.08,.24,.17,cream)
            arc(w,s,30.02,2.32,.09,.19,shade)
            w.panel(s,29.96,4.13,.1,sash,.11)
            if fine:
                w.box(s,32.01,.4,.34,.42,trim,.12)
        for s in singles:
            for z in (5.7,9.96,13.94,17.64,21.34,25.04,28.74,33.16):
                pane(w,s,z,1.39,2.34 if z>32 else 2.56,z>32)
        if fine:
            for j in range(round(w.length/.54)):
                w.box(.28+j*.54,36.08,.21,.57,.42,cream,.31)
        # Rusticated piers between the tall ground openings.
        spans = [(2.06,2.28),(6.65,4.04)] if w is front else [
            (3.54,4.14),(8.98,3.65),(13.5,3.65),(18.06,3.65),(22.58,3.65),(28.02,4.14)]
        for s,b in spans:
            door = w is front
            low = .1 if door else .88
            w.panel(s,low,b,4.72-low,sash,.19)
            for j in (-1,1):
                w.panel(s+j*b*.235,low+.13,b*.43,3.32-low,glass("394b53"),.225)
            w.panel(s,3.65,b-.28,.84,glass("697778"),.23)
            if fine:
                w.box(s,3.46,b+.06,.32,.16,iron,.16)
                if door:
                    for j in (-1,1):
                        w.box(s+j*.14,1.18,.055,.09,.69,cream,.26)
        for x in ([.46,3.96,9.7] if w is front else [.73,6.42,11.24,15.78,20.32,25.14,30.8]):
            w.box(x,.62,.78,.25,8.42,trim,.085)
            if fine:
                for j in range(11):
                    w.box(x,.69+.72*j,.81,.19,.62,stone,.2)
                w.box(x,8.69,1.01,.35,.34,cream,.18)

    # Greene fire escape with alternating flights and returned rails.
    def line(a,b,r=.03):
        m.wire(flank.pt(*a),flank.pt(*b),r,"494746")
    levels = [5.49,9.76,13.76,17.46,21.16,24.86,28.56,32.96]
    for i,z in enumerate(levels):
        flank.box(15.78,z-.14,8.32,1.29,.14,iron,.62)
        for x in (11.65,19.91):
            line((x,z,0),(x,z+.93,1.24))
            line((x,z+.93,0),(x,z+.93,1.24))
        for j in range(25 if fine else 7):
            x = 11.65+8.26*j/(24 if fine else 6)
            line((x,z,1.24),(x,z+.93,1.24))
        line((11.65,z+.93,1.24),(19.91,z+.93,1.24),.048)
        if i:
            direction = 1 if i%2 else -1
            def step(t,d):
                return (15.78+direction*(t-.5)*4.8,levels[i-1]+t*(z-levels[i-1]),d)
            for d in (.31,1):
                line(step(0,d),step(1,d),.085)
            if fine:
                for j in range(1,16):
                    line(step(j/16,.31),step(j/16,1),.06)

    # Stepped lift house and long central ventilator behind the cornice.
    m.prism([(-X,-10.72),(-2.86,-10.72),(-2.86,-8.11),(-2.38,-8.11),
             (-2.38,-3.68),(-X,-3.68)],37.2,40,brick("997563"),cap="887c71")
    m.box(.35,.08,37.2,4.85,6.5,1.45,metal("797978"))
    if fine:
        for j in range(6):
            m.box(-1.85+j*.87,.08,38.65,.08,6.48,.1,"aaa7a0")
    for x,y,b,d in [(1.4,6.5,2.6,4.3),(-2.2,6.2,2.1,3.2),(2,12,2,2.6)]:
        m.box(x,y,37.2,b,d,1.28,metal("a9a6a0"))
        if fine:
            m.column(x,y,38.48,.76,.13,iron,12)
            m.column(x,y,38.61,.28,.09,trim,8)
    # Exposed base and braced frame under the rear water tank.
    n = 16 if fine else 10
    for x in (-2.6,-.6):
        for y in (11,13):
            m.box(x,y,37.2,.23,.23,2.95,iron)
            m.wire((x,y,37.35),(-3.2-x,y,40.1),.07,"584f48")
    m.box(-1.6,12,40.15,3.26,3.26,.23,iron)
    m.column(-1.6,12,40.38,1.58,3.92,"987860",n)
    for z in (40.44,41.65,42.86,44.15):
        m.column(-1.6,12,z,1.63,.09,iron,n)
    m.column(-1.6,12,44.3,1.69,.86,"827264",n,upper=.08)
