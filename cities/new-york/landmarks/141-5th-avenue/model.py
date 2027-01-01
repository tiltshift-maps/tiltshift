"""141 Fifth Avenue. Axes along East 21st and up Fifth."""
from math import sin, cos, pi
from art import ashlar, metal, room_window, glass, circle

PLACE = dict(name="141 Fifth Avenue", at=[-73.99035702, 40.73996274],
             angle=-29.46984, group="building", replace=[[0, 0, 4, 4]],
             view=[0, 0, 32, 18.95, 50, 136])

# Origin for dimensions at the south end of the avenue wall.
def p(x, y):
    return x-12.68, y-14.77


curve = [(-1.19,24.82), (-1.05,25.44), (-.84,26.04), (-.56,26.62),
         (-.22,27.15), (.19,27.65), (.65,28.09), (1.09,28.42),
         (1.15,28.47), (1.7,28.8), (2.28,29.06)]
corner = [(10.97,29.06)] + curve[::-1] + [(-1.19,16.9)]
front = [(26.99,28.47),(10.97,28.47)] + corner + [(0,16.9),(0,0)]
ivory, trim, shadow = ashlar("dfd1b7"), "f6e8cc", "ae9679"
frame, slate = "393134", metal("51484a")
roof = "b4aaa0"


def build(m):
    fine = m.detail

    def mass(path, base, top, color, cap=roof):
        m.prism([p(*v) for v in path], base, top, color, cap)

    def box(x,y,z,w,d,h,color):
        m.box(*p(x,y),z,w,d,h,color,bottom=False)

    # Low court roof behind the southern half and recessed penthouses.
    mass(front+[(24.6,0),(24.6,14.25),(26.99,14.25)],0,21.9,ivory)
    upper = front+[(20.25,0),(20.25,12.35),(24.6,12.35),(24.6,14.25),(26.99,14.25)]
    mass(upper,21.9,44,ivory)
    mass(corner+[(0,16.9),(0,14.3),(26.99,14.3),(26.99,28.47),(10.97,28.47)],
         44,52.2,ivory,"c7b99e")
    box(10.125,7.15,44,20.25,14.3,4,ashlar("c5b69e"))
    box(10.9,6.15,48,13.2,12.3,4.1,"d6c8b0")
    box(18.875,6.15,48,2.75,12.3,.5,roof)
    box(10.9,6.15,52.1,12.8,11.9,.09,"e1cbae")
    box(10.3,8.5,52.19,4.4,3.7,.55,slate)
    box(10.3,8.5,52.74,4,3.3,.1,"a99d90")
    box(8.5,15.6,52.2,8.6,6.6,2.8,"b0a694")
    mass([(12.8,12.35),(24.6,12.35),(24.6,14.3),(26.99,14.3),
          (26.99,22.1),(15.5,22.1),(15.5,18),(12.8,18)],52.2,55.3,"ada394")
    box(17.35,15.1,55.3,9.1,5.7,.5,"857f78")
    for x in [13,21.7]:
        box(x,15.1,55.8,.4,5.7,3.1,"c3b7a6")
    for y in [12.45,17.75]:
        box(17.35,y,55.8,8.3,.4,3.1,"c3b7a6")
    for x,y,z in [(7,15,55),(10.6,16,55),(15.8,15,55.8),(19,15,55.8),(23,19.9,55.3)]:
        box(x,y,z,2.8,2.4,1.25,"908e88")
        m.column(*p(x,y),z+1.25,.89,.12,slate,10)
        if fine:
            for j in range(-2,3):
                box(x,y+j*.31,z+1.37,1.25,.09,.08,"cbc6b7")

    # Continuous projecting courses following the real rounded corner.
    def belt(path,z,d,h,color):
        rim = []
        for x,y in path:
            if (x,y) in curve:
                a = pi-.5*pi*curve.index((x,y))/(len(curve)-1)
                x,y = x+d*cos(a),y+d*sin(a)
            elif x<=0:
                x -= d
            else:
                y += d
            rim.append((x,y))
        m.prism([p(*v) for v in rim+path[::-1]],z,z+h,color,bottom=True)

    for z,d,h in [(9.7,.55,.52),(18.25,.48,.43),(22.4,.23,.26),
                  (34.25,1,.72),(43.2,.69,.8)]:
        belt(front,z,d,h,trim)
        if fine:
            belt(front,z-.24,d*.68,.24,shadow)
            belt(front,z+h,d+.12,.14,ivory)
    belt(corner,51.55,.76,.65,trim)
    balcony = [(3.1,29.06)]+curve[::-1]+[(-1.19,24)]
    belt(balcony,18,1.64,.55,ivory)
    belt(balcony,19.38,1.65,.15,trim)
    if fine:
        belt(balcony,18.55,1.57,.83,metal("897258"))

    def opening(w,s,z,width,h,shape="",out=.1):
        pane = room_window("425563",*w.pt(s,z))
        if shape=="oval":
            for r,t,offset in [(1.13,shadow,out),(1, pane,out+.06)]:
                def point(i):
                    a = i*pi/8
                    return w.pt(s+r*width*.46*cos(a),z+h*(.5+.5*r*sin(a)),offset)
                for j in range(16):
                    m.tri(w.pt(s,z+h/2,offset),point(j),point(j+1),t)
        elif shape=="arch":
            if fine:
                w.arch(s,z-.08,width+.32,h+.28,shadow,out,8)
            w.arch(s,z,width,h,pane,out+.06,8 if fine else 4)
        else:
            if fine:
                w.panel(s,z-.1,width+.22,h+.23,frame,out)
            w.panel(s,z,width,h,pane,out+.06)
        if fine:
            w.panel(s,z+.04,.105,h-.08,frame,out+.12)
            w.panel(s,z+h*.53,width,.1,frame,out+.12)

    floors = [(0.22,4.25),(5.65,3.65),(10.68,3.06),(14.68,3.08),
              (19.1,2.87),(23.05,2.99),(27.05,3.02),(31.04,2.81),
              (35.63,2.98),(39.45,3.26),(44.6,2.87),(48.48,2.66)]

    def facade(a,b,n,tall,avenue=False):
        w = m.wall(p(*a),p(*b))
        step = w.length/n
        w.panel(w.length/2,4.39,w.length,1.13,frame)
        for i in range(n):
            s = step*(i+.5)
            entry = avenue and tall and i==1
            for j,(z,h) in enumerate(floors[:12 if tall else 10]):
                if entry and j==0:
                    w.box(s,0,step,.35,5.66,ivory,.1)
                    opening(w,s,.1,2.42,4.96,"arch",.36)
                    w.panel(s,3,2.45,.22,frame,.55)
                elif entry and j==1 or j==7 and tall and i==(0 if avenue else 1):
                    opening(w,s,z,step*.72,h,"oval")
                elif j in (8,9) and (not tall or entry):
                    for side in (-1,1):
                        opening(w,s+side*step*.205,z,step*.34,h,"arch" if j==9 else "")
                else:
                    opening(w,s,z,step*(.89 if j==0 else .74),h,"arch" if j==9 else "")
                if fine and j in (2,5,6,8,10):
                    w.box(s,z+h+.27,step*.76,.24,.24,trim,.12)
                    w.panel(s,z+h+.31,.5,.17,shadow,.26)
            if fine:
                for k in range(5):
                    w.box(s+(k-2)*step/5,33.64,.33,.69,.46,ivory,.37)
        for i in range(n+1):
            s = .31+(w.length-.62)*i/n
            w.box(s,0,.53,.43,9.65,ivory,.13)
            w.box(s,10.25,.56,.45,23.5,trim,.1)
            w.box(s,35,.59,.42,8.1,trim,.11)
            if tall:
                w.box(s,44,.61,.55,7.55,trim,.19)
            if fine:
                for z in [9.15,17.67,33.55,42.59]:
                    w.box(s,z,.92,.72,.47,ivory,.21)
                if 0<i<n:
                    m.column(*w.xy(s,.32),22.77,.32,10.78,ivory,8)
                    for j in range(6):
                        w.box(s,23.4+j*1.75,.71,.43,.17,trim,.49)

    facade((-1.19,24.82),(-1.19,16.9),2,True,True)
    facade((0,16.9),(0,0),4,False,True)
    facade((10.97,29.06),(2.28,29.06),2,True)
    facade((26.99,28.47),(10.97,28.47),4,False)
    for a,b in [(10,7),(7,3),(3,0)]:
        w = m.wall(p(*curve[a]),p(*curve[b]))
        s = w.length/2
        for j,(z,h) in enumerate(floors):
            opening(w,s,z,w.length*.79,h,"arch" if j in [7,9] else "",.22)
        w.panel(s,4.47,w.length,1.12,frame,.24)
        if fine:
            w.box(.03,0,.26,.42,17.9,trim,.18)
            w.box(.03,16.5,.5,1.28,1.5,ivory,.55)
            w.box(.03,18.55,.32,.35,.98,trim,1.56)
            w.box(.03,19.53,.29,.53,14.49,trim,.18)
            w.box(.03,35,.28,.4,16.45,trim,.19)

    # Penthouse ribbons split into individual rooms, and party wall returns.
    for a,b,z,n in [((0,14.3),(0,0),44.7,4),((4.3,12),(4.3,0),48.7,4),
                    ((4.3,0),(17.5,0),48.7,4),((0,0),(20.25,0),44.7,6)]:
        w = m.wall(p(*a),p(*b))
        for i in range(n):
            opening(w,(i+.5)*w.length/n,z,w.length/n*.84,2.55)
    for a,b,n in [((0,0),(20.25,0),6),((20.25,0),(20.25,12.35),4)]:
        w = m.wall(p(*a),p(*b))
        for z in [27.3,31.3,35.7,39.7]:
            for i in range(n):
                opening(w,(i+.5)*w.length/n,z,1.42,2.4)

    # East 21st upper return and coping.
    w = m.wall(p(26.99,28.47),p(10.97,28.47))
    for i in range(5):
        for z in [44.8,48.75]:
            opening(w,1.61+3.2*i,z,2.34,2.37)
    w.box(8,51.62,16,.62,.58,trim,.2)
    if fine:
        for i in range(6):
            w.box(.32+i*3.07,44,.34,.49,7.55,ivory,.13)
        for a,b in [(10,7),(7,3),(3,0)]:
            w = m.wall(p(*curve[a]),p(*curve[b]))
            for i in range(4):
                w.box((i+.5)*w.length/4,18.55,.1,.16,.84,trim,1.64)

    # Drum and ribbed copper crown on the NW corner.
    x,y = p(4.45,23.1)
    count = 32 if fine else 16
    m.column(x,y,52.2,4.22,7.25,ivory,count)
    for z,r,h in [(52.2,4.45,.4),(56.49,4.46,.35),(59,4.44,.52)]:
        m.column(x,y,z,r,h,trim,count)
    for w in m.walls(circle(x,y,4.24,16)):
        opening(w,w.length/2,53,1.05,3.08,"",.09)
        w.arch(w.length/2,57.2,.93,1.35,glass("394454"),.12,5)
    m.dome(x,y,59.52,4.15,5.39,slate,count,8 if fine else 5)
    if fine:
        for i in range(12):
            a = i*pi/6
            def rib(j):
                r = 4.18*cos(j*pi/16)
                return x+r*cos(a),y+r*sin(a),59.52+5.42*sin(j*pi/16)
            for j in range(8):
                m.beam(rib(j),rib(j+1),.071,"80756c",4)
            if i%3==0:
                m.column(x+3.86*cos(a),y+3.86*sin(a),59.53,.71,1.99,frame,8)
    m.column(x,y,64.78,.34,.72,slate,8,upper=.08)
