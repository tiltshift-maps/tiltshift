"""Hudson and Vestry, looking southeast across the intersection."""
from math import sqrt
from art import brick, metal, room_window

PLACE = dict(name="174 Hudson Street", at=[-74.00779342, 40.7224126],
             angle=-7.318255, group="building", replace=[[0, 0, 4, 4]],
             view=[-2, 2, 12, 19.42, 58, 131], frame=370, detail=52)

buff = brick("c79e79")
stone = "e7d5b9"
shade = "86604c"
iron = metal("302f36")
trim = "cbb69a"
slate = metal("696768")
X, Y = 17.635, 11.462


def escape(m, w, s):
    # Open rails on shallow iron balconies, flights parallel to the wall.
    for i in range(5):
        z = 4.88+i*3.5
        w.box(s, z, 4.85, 1.22, .12, iron, .77)
        w.panel(s, z+.96, 4.85, .08, iron, 1.38)
        for j in range(13 if m.detail else 5):
            u = s-2.4+j*(.4 if m.detail else 1.2)
            w.panel(u, z+.1, .055, .9, iron, 1.38)
        if m.detail:
            for side in (-2.38, 2.38):
                w.box(s+side, z+.96, .07, 1.23, .08, iron, .77)
                m.beam(w.pt(s+side,z-.71,.16), w.pt(s+side,z,1.29), .055, iron, 4)
        if i:
            for d in ([.55, 1.18] if m.detail else [1.18]):
                m.beam(w.pt(s+1,z-3.45,d), w.pt(s-1,z,d), .09, iron, 4)
            if m.detail:
                for j in range(1,12):
                    w.box(s+1-j/6, z-3.5+j*3.5/12, .21, .68, .055, iron, .86)
    if m.detail:
        for a in (-.34,.34):
            w.panel(s+a, 2.2, .07, 2.7, iron, 1.3)
        for j in range(9):
            w.panel(s, 2.2+.3*j, .68, .05, iron, 1.3)


def frontage(m, w, n):
    pitch = (w.length-.5)/n
    # The Vestry canopy stops short of the eastern loading door.
    vestry = n == 6
    for z,h,depth,c in [(0,.45,.36,slate),(4,.85,.44,trim),(4.83,.2,.62,stone),
                        (18.76,.16,.44,trim),(22,.22,.48,stone),
                        (22.22,1.35,.43,trim),(23.5,.35,1.54,stone),(23.85,.15,1.68,trim)]:
        w.box(w.length/2,z,w.length,depth,h,c)
    for i in range(n+1):
        s = .25+pitch*i
        width = .50 if i in (0,n) else 1.16
        w.box(s, .25, width, .55, 3.8, trim)
        w.box(s, 5, width, .39, 10.62, buff)
        w.box(s, 15.43, width, .58, .48, stone)
        if m.detail:
            for j in range(7):
                w.panel(s, 5.2+j*.51, width, .105, trim, .22)
            for j in range(5):
                w.box(s, .49+j*.68, width, .63, .61, stone)
    for i in range(n):
        s = .25+pitch*(i+.5)
        b = pitch-1.2
        door = vestry and i in (0,2)
        w.panel(s,.18,b,3.83,iron,.04)
        w.panel(s,.28 if door else .78,b-.26,3.62 if door else 3.12,
                room_window("41505a", *w.pt(s,1)),.08)
        for j in (-1,0,1):
            w.panel(s+j*b/4,.2,.10 if door else .18,3.8,trim,.12)
        w.panel(s,3,b,.13,stone,.15)
        if door:
            w.box(s,.05,b,.91,.23,slate,.42)
            w.box(s,3.9,b,.77,.2,iron,.42)
        # Four lights per opening beneath a common Romanesque arch.
        for floor in range(4):
            z = 5.14+3.5*floor
            pane = room_window("566675",*w.pt(s,z))
            if floor==3:
                w.arch(s,z,b+.25,(b+.25)/2+.34,shade,.045,n=12)
                w.arch(s,z,b,b/2+.23,pane,.085,n=12)
            else:
                w.panel(s,z,b,2.31,pane,.07)
                if m.detail:
                    w.box(s,z-.14,b+.17,.46,.15,stone)
                    for j in range(3):
                        u = s+(j-1)*b/3
                        w.panel(u,z+2.59,b/3-.14,.59,shade,.04)
                        w.panel(u,z+2.67,b/3-.3,.44,buff,.075)
            for j in (-1,0,1):
                h = .22+sqrt((b/2)**2-(j*b/4)**2) if floor==3 else 2.32
                u = s+j*b/4
                w.panel(u,z,.22,h,stone,.135)
                if m.detail:
                    w.panel(u,z+h-.19,.32,.17,trim,.155)
            if m.detail:
                w.panel(s,z+1.16,b-.37 if floor==3 else b,.073,trim,.106)
        for j in (-1,0,1):
            u = s+j*b*.34
            w.arch(u,18.96,1.22,2.35,shade,.05,n=6 if m.detail else 4)
            if vestry or i!=3 or j:
                w.arch(u,19,1.02,2.17,room_window("536473",*w.pt(u,19)),.09,n=6 if m.detail else 4)
                if m.detail:
                    w.panel(u,20,1.03,.09,trim,.13)
            if m.detail:
                w.panel(u,21.31,.26,.69,trim,.07)
        if m.detail:
            for j in range(6):
                u = s+pitch*(j-2.5)/6
                w.box(u,22.89,.38,.85,.62,stone,.25)
                w.box(u,23.26,.47,1,.21,stone,.26)
    if vestry:
        w.box(w.length-2*pitch,3.99,4*pitch,2.25,.19,iron,1.15)
        if m.detail:
            for j in range(5):
                u = w.length-.4-j*(pitch-.16)
                m.beam(w.pt(u,4.1,2.2),w.pt(u,6.85,.21),.035,iron,4)
    escape(m,w,.25+pitch*(2 if vestry else 1))


def roof(m):
    m.box(-7.35,0,23.23,20.35,22.5,.045,"796b69")
    for x,y,w,d in [(X-.13,0,.26,2*Y),(0,-Y+.13,2*X,.26)]:
        m.box(x,y,23.23,w,d,.65,trim)
    # Registered diagonal penthouse and the tank behind it.
    ring = [(8.24,-9.02),(10.4,-11.14),(11.47,-11.13),
            (17.22,-5.35),(17.41,-3.94),(15.61,-1.65)]
    m.prism(ring,23.23,28,buff,"acaba2")
    if m.detail:
        for j in range(5):
            m.box(10.1+j*1.35,-9.2+j*1.35,28,.12,3.12,.1,slate,.7854)
    x,y = 15.39,-9.24
    for a in (-1.13,1.13):
        for b in (-1.13,1.13):
            m.box(x+a,y+b,23.23,.21,.21,4,iron)
    m.column(x,y,27.2,1.94,4.1,"966e53",16)
    for z in ((27.22,28.4,29.7,31.14) if m.detail else (27.22,31.14)):
        m.column(x,y,z,1.98,.11,iron,16)
    m.column(x,y,31.3,2.12,.93,"bc9072",16,upper=0)
    for x,y in [(-4,0),(9,1),(-1,7)]:
        m.box(x,y,23.23,3,3.6,.53,slate)
        m.box(x,y,23.76,2.85,3.4,.12,"c2bdb2")
    for x,y in [(14,3),(14,6),(-10,6),(5,-8)]:
        m.box(x,y,23.23,1.5,2,1.14,trim)
        m.column(x,y,24.37,.56,.14,iron,8)
    for j in range(3):
        for k in range(3):
            m.column(-.7+j*1.04,-2+k*1.23,23.23,.35,.8,slate,8 if m.detail else 4,cap=trim)


def build(m):
    m.box(0,0,0,2*X,2*Y,23.23,buff,top="bcb9ae",bottom=False)
    m.box(-X-.385,Y+.385,23.5,.77,.77,.35,stone)
    m.box(-X-.42,Y+.42,23.85,.84,.84,.15,trim)
    frontage(m,m.wall((X,Y),(-X,Y)),6)
    frontage(m,m.wall((-X,Y),(-X,-Y)),4)
    rear = m.wall((-X,-Y),(X,-Y))
    for j in range(5):
        for k in range(8):
            s,z = 13+k*2.28,5.4+j*3.49
            rear.panel(s,z,1.19,2.03,room_window("485560",*rear.pt(s,z)))
            if m.detail:
                rear.panel(s,z+1,1.2,.1,trim,.07)
                rear.panel(s,z-.14,1.45,.14,stone,.07)
    roof(m)
