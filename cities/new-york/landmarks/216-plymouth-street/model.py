"""Plymouth Street mill, looking south from the cobbled street."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window

W, E, R = -3.4405, 3.8513, 1.858
F, B, S = 14.713, -16.4975, -8.272
ring = [(W,B),(R,B),(R,S),(E,S),(E,F),(W,F)]
PLACE = dict(name="216 Plymouth Street", group="building",
             at=[-73.98509197,40.70352807], angle=-2.693,
             view=[0,10,11.6,20.4,61,159], detail=52,
             replace=[[0,0,2,2]],
             buildingCut=[[-3.33,-1.7,.22,29.58],[3.826,-3.65,.05,6.08]])

red = brick("995544")
rust = brick("794238")
stone = "c0a284"
iron = metal("284942")
sash = metal("3d3733")


def build(m):
    m.prism(ring,0,20.64,red,"e8e4d8")
    front = m.wall((E,F),(W,F))
    def opening(w,x,z,width,h,arched=False):
        pane = room_window("68818a",*w.pt(x,z))
        if arched:
            w.arch(x,z-.07,width+.18,h+.16,sash,.026)
            w.arch(x,z,width,h,pane,.052)
            if m.detail:
                # A double row of radial brick headers around the fanlight.
                for i in range(12):
                    def point(j,r):
                        a = j*pi/12
                        return w.pt(x+r*cos(a),z+h-width/2+r*sin(a),.073)
                    r = width/2+.09
                    m.quad(point(i,r),point(i,r+.21),point(i+1,r+.21),
                           point(i+1,r),rust if i%3 else brick("ac6651"))
                w.panel(x,z+h-width/2-.04,width,.08,sash,.081)
        else:
            w.panel(x,z-.07,width+.18,h+.14,sash,.026)
            w.panel(x,z,width,h,pane,.053)
            w.box(x,z+h+.07,width+.41,.17,.19,stone,.036)
        w.box(x,z-.14,width+.32,.22,.12,stone,.055)
        if m.detail:
            w.panel(x,z+h*.46,width,.085,sash,.083)
            w.panel(x,z,.045,h,sash,.083)
            for d in [-1,1]:
                w.box(x+d*(width/2+.17),z+.28,.09,.16,.12,iron,.07)

    floors = [4.88,8.04,11.2,14.36,17.79]
    for i,z in enumerate(floors):
        for x in [1.01,2.935,4.355,6.28]:
            opening(front,x,z,1.025,2.04 if i<3 else 2.15,i>=3)
    for z in [16.89,20.29]:
        for dz,d,h,c in [(0,.14,.14,rust),(.14,.26,.12,red),(.26,.36,.09,rust)]:
            front.box(3.646,z+dz,7.29,d,h,c,d/2)
        if m.detail:
            for i in range(22):
                front.box(.18+i*.33,z-.16,.18,.15,.20,red,.055)
    # Raised loading floor, flanked by a separate entry and barred window.
    front.box(3.646,.79,7.29,.18,.19,"857e76",.04)
    opening(front,6.16,1.54,1.18,2.01)
    for x,w in [(1.08,1.14),(3.55,2.18)]:
        front.panel(x,.96,w+.2,2.78,"372f2e")
        front.box(x,3.74,w+.43,.21,.23,stone,.043)
        front.panel(x,.99,w,2.58,metal("50645c"),.068)
        front.panel(x,3.02,w,.54,glass("415055"),.094)
        if m.detail:
            for j in range(1,9):
                front.panel(x,1+j*.216,w,.028,iron,.09)
            front.panel(x,1,.065,2.54,iron,.116)
    if m.detail:
        for j in range(8):
            front.box(5.6+j*.16,1.45,.037,.05,2.16,iron,.15)
        for x in [5.24,6.73]:
            front.panel(x,.13,.73,.49,rust)
        for j in range(5):
            front.box(1.08,j*.18,1.37,1.9-j*.22,.18,"897d70",(1.9-j*.22)/2)
    front.box(3.05,.89,4.92,1.02,.13,"736d66",.51)
    for x in [.73,2.08,3.54,5.32]:
        front.box(x,0,.11,.13,.89,iron,.88)

    # Stacked iron balconies and a narrow stair on the west half.
    for i,z in enumerate(floors):
        y = z-.66
        front.box(4.67,y,3.91,1.05,.12,iron,.525)
        front.box(4.67,y+1.04,3.91,.075,.08,iron,1.01)
        for j in range(17 if m.detail else 5):
            front.box(2.76+3.82*j/(16 if m.detail else 4),y+.12,.04,.055,.92,iron,1.01)
        for x in [2.76,6.58]:
            front.box(x,y+1.04,.065,1,.08,iron,.52)
            if m.detail:
                m.beam(front.pt(x,y-.58),front.pt(x,y,.94),.048,iron,4)
        if i:
            rise = z-floors[i-1]
            for out in [.24,.77]:
                m.beam(front.pt(5.77,y-rise,out),front.pt(4.13,y,out),.062,iron,4)
            if m.detail:
                for j in range(1,13):
                    front.box(5.77-1.64*j/13,y-rise+rise*j/13,.18,.58,.055,iron,.505)
    for x in [5.97,6.51]:
        front.box(x,17.2,.06,.08,4.18,iron,.42)
    for i in range(12):
        front.box(6.24,17.41+i*.34,.54,.06,.045,iron,.42)

    rear = m.wall((W,B),(R,B))
    for z in floors:
        for x in [.94,2.65,4.36]:
            opening(rear,x,z,.92,1.91)
    # Low coping follows the return at the back of the mill.
    for wall in m.walls(ring):
        wall.box(wall.length/2,20.64,wall.length,.18,.32,rust,-.09)
        wall.box(wall.length/2,20.96,wall.length,.2,.08,"d1c6b4",-.1)
    for y in [8.3,4.3,-2.6,-5.39,-9.95]:
        m.box(-.46,y,20.64,1.52,2.06,.21,metal("837567"),bottom=False)
        m.box(-.46,y,20.85,1.31,1.83,.06,glass("766963"),bottom=False)
        if m.detail:
            for dy in [-.46,0,.46]:
                m.box(-.46,y+dy,20.91,1.35,.055,.05,"b3a492")
    m.box(-2.56,12.04,20.64,1.3,1.72,1.04,red,bottom=False)
    m.box(-2.56,12.04,21.68,1.41,1.84,.12,"c2bcad")
    m.column(-2.56,12.04,21.8,.36,.15,metal("544f4b"),8)
