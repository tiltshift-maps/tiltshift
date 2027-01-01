"""Franklin Street, looking south. Local positive X runs toward Church."""
from math import sin, cos, pi
from art import brick, ashlar, metal, glass, room_window

PLACE = dict(name="71–73 Franklin Street", at=[-74.00436551, 40.71764007],
             angle=149.129225, group="building", replace=[[0, 0, 3, 3]],
             view=[.4, -9.4, 14.4, 20.26, 49, 166], frame=360, detail=52)

A, B = (-7.346, -11.3156), (8.2014, -11.3156)
C, D, E = (6.7122, 9.7445), (5.0484, 9.6273), (4.884, 11.9533)
F, G, H = (-7.1302, 12.18), (-.235, 12.05), (-.26, 9.16)
iron = metal("62544c")
rail = metal("917d6e")
trim, shade, stone = "dfc6a5", "937258", ashlar("c9ac90")
sash = metal("483e39")
clay = brick("925d4c")
roof = "898986"


def opening(m, w, x, z, width, height, rise, pane):
    # Recessed elliptical head with a projecting archivolt
    r = width/2
    spring = z + height - rise
    n = 10 if m.detail else 5
    def arc(j, extra, out):
        a = j*pi/n
        return w.pt(x+(r+extra)*cos(a), spring+(rise+extra)*sin(a), out)
    w.panel(x, z, width, height-rise, pane, .085)
    for j in range(n):
        m.tri(w.pt(x, spring, .085), arc(j, 0, .085), arc(j+1, 0, .085), pane)
        for lo, hi, depth, color in [(-.025,.07,.12,sash),(.07,.19,.21,trim)]:
            m.quad(arc(j, lo, depth), arc(j, hi, depth),
                   arc(j+1, hi, depth), arc(j+1, lo, depth), color)
        if m.detail:
            for radius, near, far, color in [(.07,.12,.21,shade),(.19,.21,.04,shade)]:
                m.quad(arc(j,radius,near),arc(j,radius,far),
                       arc(j+1,radius,far),arc(j+1,radius,near),color)
    for side in (-1,1):
        w.panel(x+side*(r+.02),z,.10,height-rise,sash,.115)
        if m.detail:
            w.box(x+side*(r+.13),z,.12,.16,height-rise,trim,.13)
    w.panel(x,z+height*.47,width,.085,sash,.13)
    w.panel(x,z,.045,height,rail,.14)
    w.box(x,z-.13,width+.42,.34,.14,trim,.14)


def facade(m):
    w = m.wall(A,B)
    def course(z,h,d,color):
        w.box(w.length/2,z,w.length,d,h,color,d/2)
    w.panel(w.length/2,0,w.length,5.85,iron,.02)
    course(.05,.26,.25,shade)
    # Shop windows, high transoms and recessed door leaves
    pitch = (w.length-.55)/6
    for i in range(6):
        x = .275+pitch*(i+.5)
        door = i in (2,4)
        base = .22 if door else .64
        w.panel(x,base,pitch-.38,4.14-base,glass("29404a" if door else "405762"),.075)
        w.panel(x,4.25,pitch-.38,1.03,glass("354854"),.075)
        if door:
            w.box(x,.15,pitch-.3,.62,.13,"aaa099",.28)
            w.box(x,.26,.09,.1,3.88,iron,.12)
            w.panel(x,.3,pitch-.37,.52,iron,.105)
            if m.detail:
                for side in (-.17,.17):
                    w.box(x+side,1.34,.05,.08,.49,trim,.18)
        if m.detail:
            w.box(x,4.13,pitch,.16,.12,iron,.14)
            w.panel(x,4.25,.06,1.03,iron,.12)
    for i in range(7):
        x=.275+i*pitch
        w.box(x,.2,.36,.38,5.24,iron,.19)
        if m.detail:
            for z,h,b in [(.22,.66,.49),(.88,.12,.53),(5,.18,.45),(5.18,.24,.54)]:
                w.box(x,z,b,.48,h,rail,.24)
            w.panel(x,1,.16,4,rail,.39)
    course(5.35,.44,.39,iron)
    course(5.79,.15,.52,rail)
    w.panel(w.length/2,5.94,w.length,17.2,stone,.02)
    if m.detail:
        for i in range(10):
            w.panel(w.length/2,6.18+i*.413,w.length,.038,shade,.051)
    for z in [10.39,14.91,18.96]:
        course(z-.1,.12,.22,shade)
        course(z,.13,.34,trim)
    for level,(z,h) in enumerate([(6.23,3.49),(10.82,3.24),(15.28,2.87),(19.32,2.58)]):
        for i in range(6):
            x=1.36+i*2.565
            broad = i in (1,4)
            width = 1.54 if broad else 1.19
            rise = width/2 if not level else .21
            pane=room_window(["425768","354858","536879"][(i+level)%3],*w.pt(x,z))
            opening(m,w,x,z,width,h,rise,pane)
            if not level:
                w.box(x,z+h+.07,.26,.34,.48,trim,.24)
                if m.detail:
                    w.box(x,z+h+.46,.41,.43,.12,shade,.23)
                    for side in (-1,1):
                        w.box(x+side*(width/2+.31),z+h-rise-.1,.46,.29,.14,trim,.16)
            elif m.detail:
                # Segmental caps, wider and deeper over bays two and five
                for k in range(-3,4):
                    step=(width+.52)/7
                    w.box(x+k*step,z+h+.21-.018*k*k,step+.012,
                          .49 if broad else .35,.13,shade,.21)
                    w.box(x+k*step,z+h+.34-.018*k*k,step+.012,
                          .54 if broad else .39,.065,trim,.21)
    for z,h,d,t in [(22.61,.16,.24,trim),(22.77,.28,.29,shade),(23.05,.18,.42,trim),
                    (23.23,.59,.32,iron),(23.82,.23,.81,rail),(24.05,.15,.92,iron)]:
        course(z,h,d,t)
    for i in range(29):
        x=.32+i*.532
        w.box(x,23.35,.19,.52,.47,rail,.49)
        if m.detail:
            w.box(x,23.63,.26,.56,.17,shade,.53)
            for offset in (-.12,.12):
                w.box(x+offset,23.01,.12,.23,.14,trim,.38)


def escape(m):
    # Split landings, continuous handrails and open metal stringers
    for j,z in enumerate([6.01,10.61,15.07,19.11]):
        for x,width in [(-.886,1.65),(4.144,3.69)]:
            m.box(x,-12.11,z,width,1.51,.11,iron)
            for h in (.19,1.12):
                m.box(x,-12.85,z+h,width,.065,.067,rail)
            for k in range(round(width*4)+1 if m.detail else 2):
                s=x+width*(k/(round(width*4) if m.detail else 1)-.5)
                m.box(s,-12.85,z+.1,.043,.048,1.06,rail)
            side=x+(-1 if x<1 else 1)*width/2
            m.box(side,-12.11,z+1.12,.055,1.5,.067,rail)
            if m.detail:
                for k in range(1,6):
                    m.box(side,-12.85+k*.25,z+.1,.045,.045,1,rail)
                for dx in [-width*.36,width*.36]:
                    m.beam((x+dx,-11.45,z-.83),(x+dx,-12.75,z),.046,iron,4)
        m.box(1.124,-11.72,z,2.39,.71,.11,iron)
        if j:
            low=[6.01,10.61,15.07][j-1]
            for y in [-12.86,-12.09]:
                for h,r in [(0,.105),(1.11,.051)]:
                    m.beam((-.076,y,z+h),(3.694,y,low+h),r,rail,4)
            if m.detail:
                for k in range(1,20):
                    x=-.076+3.77*k/20
                    t=z+(low-z)*k/20
                    m.box(x,-12.48,t,.21,.8,.051,iron)
                    m.box(x,-12.86,t,.042,.05,1.12,rail)


def build(m):
    # Full-width street block, with the shorter western half above the ell
    m.prism([A,B,C,H,G,F],0,23.68,clay,roof)
    m.prism([H,C,D,E,G],0,6.3,clay,"777574")
    facade(m)
    escape(m)
    for a,b,count in [(G,F,3),(C,H,3)]:
        w=m.wall(a,b)
        for z in [6.98,11.23,15.62,19.53]:
            for i in range(count):
                x=w.length*(i+.5)/count
                w.panel(x,z,1.18,2.35,room_window("394e59",*w.pt(x,z)),.065)
                if m.detail:
                    w.panel(x,z+1.2,1.18,.09,sash,.095)
                    w.box(x,z-.12,1.4,.19,.12,shade,.09)
    for a,b in [(B,C),(C,H),(H,G),(G,F),(F,A)]:
        w=m.wall(a,b)
        w.box(w.length/2,23.68,w.length,.19,.46,clay,-.1)
        w.box(w.length/2,24.14,w.length,.21,.06,"bab2a6",-.11)
    # Two long shallow pitches with a dividing curb and roof lights
    m.box(-.24,-.98,23.68,.18,20.57,.39,"635e59")
    for x in [-3.69,3.39]:
        for side in [-1,1]:
            edge=x+3.1*side
            p=[(x,-10.92,23.96),(edge,-10.92,23.7),(edge,9,23.7),(x,9,23.96)]
            m.quad(p[3],p[2],(edge,9,23.68),(x,9,23.68),"827f7a")
            m.quad(*(p if side==1 else p[::-1]),"999997" if side==1 else "908f8e")
        m.box(x,-.45,23.7,1.52,2.43,.49,iron)
        m.box(x,-.45,24.19,1.36,2.26,.08,glass("45535b"))
        if m.detail:
            for y in [-1.1,-.45,.2]:
                m.box(x,y,24.27,1.42,.046,.05,rail)
    m.box(-.68,-9.12,23.68,3.22,2.65,2.37,brick("886957"))
    m.box(-.68,-9.12,26.05,3.46,2.86,.17,"b8b3a9")
    m.box(.11,-7.77,23.95,.94,.08,1.89,iron)
    for x in [-2.86,1.74]:
        m.box(x,-9.65,23.72,.78,.93,1.02,"817a71")
        m.box(x,-9.65,24.74,.91,1.06,.12,rail)
