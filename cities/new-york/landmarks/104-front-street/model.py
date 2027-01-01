"""Eisenach's corner tenement, Front and Adams."""
from art import brick, glass, metal, room_window

PLACE = dict(name="104 Front Street", at=[-73.98873546, 40.70235594],
             angle=0, group="building", view=[.5, 1, 7.6, 20.58, 52, -139],
             detail=48, replace=[[0, 0, 2, 2]])

# CCW from the rear west corner. Collinear survey points omitted.
SW, SE, NE, NW = (-4.031,-7.191), (3.359,-7.529), (4.031,7.191), (-3.359,7.529)
iron = metal("363237")
bronze = "58463c"
edge = "957866"
shade = "302b2a"


def sash(m, w, x, z, i):
    pane = room_window(("60727b", "52636b", "79878b")[i % 3], *w.pt(x,z+.07))
    w.panel(x,z,1.04,1.99,shade)
    w.panel(x,z+.07,.86,1.82,pane,.065)
    w.box(x,z-.09,1.21,.19,.11,bronze,.08)
    w.panel(x,z+.94,.91,.075,iron,.094)
    if not m.detail:
        w.panel(x,z+1.98,1.2,.17,bronze)
        return
    for dx in (-.41,.41):
        w.box(x+dx,z-.21,.11,.14,.13,bronze,.055)
    w.panel(x,z-.035,1.22,.04,edge,.19)
    # Shallow segmental iron hoods with a raised crown moulding.
    for j in range(-3,3):
        def point(k,h,d):
            return w.pt(x+k*.205, z+1.925+.134*(1-(k/3)**2)+h,d)
        for lo,hi,d,c in [(0,.16,.104,bronze),(.16,.21,.15,edge)]:
            m.quad(point(j,lo,d),point(j+1,lo,d),point(j+1,hi,d),point(j,hi,d),c)
        m.quad(point(j,.21,.15),point(j+1,.21,.15),
               point(j+1,.21,0),point(j,.21,0),bronze)


def cornice(m,w,n):
    mid = w.length/2
    for z,d,h,c in [(13.93,.14,.09,bronze),(14.02,.1,.43,"755c4c"),
                    (14.45,.4,.16,bronze),(14.61,.46,.12,edge)]:
        w.box(mid,z,w.length,d,h,c,d*.5)
    if m.detail:
        step = (w.length-.34)/n
        for j in range(n+1):
            x = .17+j*step
            for dx in [-.062,.062]:
                w.box(x+dx,13.82,.09,.24,.63,bronze,.135)
                w.box(x+dx,14.26,.1,.34,.19,edge,.19)
            if j<n:
                w.panel(x+step/2,14.09,step-.43,.21,bronze,.125)
                for k in range(1,5):
                    w.box(x+k*step/5,14.32,.105,.26,.13,"a78b72",.19)


def shop(w,x,width,sill,panes):
    w.box(x,sill,width,.11,2.87-sill,iron,.045)
    step = (width-.14)/panes
    for j in range(panes):
        a = x-width/2+.07+step*(j+.5)
        w.panel(a,sill+.09,step-.07,2.65-sill,glass("405460"),.13)
        if sill < .5:
            w.panel(a,2.21,step-.07,.08,iron,.17)
            w.box(a+.31,.84,.044,.06,.44,edge,.16)
    w.box(x,sill,width+.05,.17,.08,bronze,.08)


def awning(m,w,x,width,flat=False):
    a,b = x-width/2,x+width/2
    d = .54 if flat else 1.03
    h = 3.49 if flat else 2.97
    cloth = "282931"
    m.quad(w.pt(a,h,d),w.pt(b,h,d),w.pt(b,3.56),w.pt(a,3.56),cloth)
    w.panel(x,2.66,width,h-2.66,cloth,d)
    w.box(x,2.65,width,.045,.04,"bba989",d)
    for s in (a,b):
        m.quad(w.pt(s,2.66),w.pt(s,2.66,d),w.pt(s,h,d),w.pt(s,3.56),cloth)


def escape(m,w):
    for j in range(3):
        z = 4.22+3.23*j
        w.box(9.01,z,4.44,.94,.10,iron,.49)
        w.box(9.01,z+.95,4.44,.05,.055,iron,.94)
        for x in (6.81,9.02,11.21):
            w.box(x,z,.05,.05,1.,iron,.94)
        if m.detail:
            for k in range(25):
                w.panel(6.91+k*.175,z+.1,.028,.85,iron,.94)
            for x in (6.81,11.21):
                w.box(x,z+.95,.05,.94,.055,iron,.48)
                m.beam(w.pt(x,z-.55),w.pt(x,z,.88),.04,iron,4)
        if j:
            for d in (.25,.84):
                m.beam(w.pt(7.22,z-3.17,d),w.pt(9.34,z,d),.064,iron,4)
            if m.detail:
                for k in range(1,15):
                    w.box(7.22+k*.142,z-3.17+k*.211,.22,.6,.045,iron,.55)
    for x in (10.42,10.94):
        w.box(x,2.5,.045,.05,1.75,iron,.96)
    if m.detail:
        for k in range(6):
            w.box(10.68,2.54+k*.28,.52,.05,.04,iron,.96)


def build(m):
    ring = [SW,SE,NE,NW]
    rear, adams, front, west = m.walls(ring)
    m.prism(ring,0,4.09,"c77d60",cap=False)
    m.prism(ring,4.09,14.36,brick("ad5742"),cap="918d86")
    for w,bays,n in [(front,[.92,2.59,4.76,6.45],4),
                     (adams,[1.23,3.59,5.99,8.24,13.39],6)]:
        w.box(w.length/2,4.04,w.length,.15,.13,bronze,.05)
        cornice(m,w,n)
        for floor in range(3):
            z = 4.55+3.23*floor
            for i,x in enumerate(bays):
                sash(m,w,x,z,i+floor)
                if m.detail and ((floor,i) == (0,1) or (w is front and (floor,i) == (1,2))):
                    w.box(x,z+.04,.62,.4,.39,"c6bfb1",.26)
                    w.panel(x,z+.09,.5,.26,"66676a",.475)
            if w is front:
                w.panel(3.57,z+.44,.28,1.09,shade)
    shop(front,.97,1.32,.03,1)
    shop(front,3.4,2.94,1.24,2)
    shop(front,5.79,1.18,.04,1)
    shop(adams,13.69,1.31,.03,1)
    shop(adams,8.47,1.17,1.17,1)
    awning(m,front,.97,1.65)
    awning(m,front,3.46,3.18,True)
    awning(m,adams,13.7,1.72)
    awning(m,adams,11.02,3.42,True)
    escape(m,m.wall(adams.xy(-1.86), NE))
    if m.detail:
        front.box(.18,3.94,.08,.87,.88,iron,.56)
        for k in range(9):
            front.box(5.07+k*.16,.04,.035,.04,1.09,iron,1.07)
        front.box(5.71,1.1,1.36,.05,.06,iron,1.07)
        for x in (5.07,6.35):
            front.box(x,1.1,.05,1.1,.06,iron,.55)
        adams.panel(1.24,.04,1.03,2.26,"604337")
    for w in (west,rear,front,adams):
        w.box(w.length/2,14.36,w.length,.17,.37,"746861",-.085)
    # Small curb and vents near the party line on the otherwise open roof.
    m.box(-2.72,-.68,14.36,1.3,2.22,.38,"686664",-.0456)
    m.box(-2.72,-.68,14.74,1.36,2.28,.09,"bdb8ae",-.0456)
    m.box(-2.72,-.68,14.83,.96,1.36,.04,"44484a",-.0456)
    for x,y in [(-2.6,-4.88),(2.84,4.66)]:
        m.column(x,y,14.36,.155,.58,iron,8)
        m.column(x,y,14.94,.21,.08,"c0bcb1",8)
