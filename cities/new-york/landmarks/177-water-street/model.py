"""Water Street front of the former Masury factory, facing local south."""
from art import brick, glass, metal, room_window

PLACE = dict(name="177 Water Street", at=[-73.98711675, 40.70331382],
             angle=-2.5594, group="building", frame=320, view=[0, -14.6, 11.8, 21.32, 35, -18],
             replace=[[0, 0, 2, 2]], detail=58,
             buildingCut=[[-3.705, 6.86, .236, 14.24]])

W, D = 7.6486, 29.7704
X, Y = W/2, D/2
red = brick("a25840")
iron = metal("343033")
stone = "908478"
sills = (4.28, 7.56, 10.84)


def arches(m, wall, rear=False):
    for row, z in enumerate(sills):
        for bay, s in enumerate((1.20, 2.95, W-2.95, W-1.20)):
            h = 1.97 if row == 2 else 2.12
            pane = room_window(("566470", "465662", "67676a")[(bay+row)%3],
                               *wall.pt(s, z))
            wall.panel(s, z, 1.06, h, iron)
            wall.panel(s, z+.08, .86, h-.13, pane, .065)
            wall.panel(s, z+h*.5, .92, .07, iron, .085)
            wall.box(s, z-.13, 1.19, .25, .14, stone, .035)
            # Two rings of header bricks around a shallow segmental head.
            n = 8 if m.detail else 4
            def point(i, radius, out):
                u = 2*i/n-1
                return wall.pt(s+u*(.53+radius*.55), z+h+.14*(1-u*u)+radius, out)
            for i in range(n):
                m.tri(wall.pt(s, z+h-.01, .045), point(i+1, 0, .045), point(i, 0, .045), iron)
                for a,b,c in ((0,.13,"854332"),(.13,.245,"bc7354")):
                    m.quad(point(i,a,.085), point(i+1,a,.085),
                           point(i+1,b,.085), point(i,b,.085), c)
            if m.detail:
                for side in (-1,1):
                    wall.box(s+side*.49,z,.085,.115,h,"503734",.048)
                    for dz in (.23,h-.24):
                        wall.box(s+side*.59,z+dz,.065,.19,.08,iron,.065)
                    if rear:
                        wall.box(s+side*.68,z,.27,.08,h,metal("54453d"),.085)
                if (row,bay) in ((0,3),(2,1)):
                    wall.box(s,z,.53,.39,.34,"b7afa2",.22)
                    wall.panel(s,z+.045,.45,.24,"575350",.43)


def shop(m, wall):
    # Recessed doors either side of the former loading opening.
    for x, w in ((.39,.78),(2.02,.72),(W-2.02,.72),(W-.39,.78)):
        wall.box(x,0,w,.32,3.51,red,-.16)
    wall.box(X,0,2.9,.32,.48,red,-.16)
    for s,w,z,n in ((1.22,.88,.02,2),(X,2.89,.48,5),(W-1.22,.88,.02,2)):
        wall.panel(s,z,w,3.24-z,iron,-.22)
        wall.panel(s,z+.065,w-.12,3.1-z,room_window("455360",*wall.pt(s,z)),-.19)
        for j in range(1,n):
            wall.panel(s-w/2+j*w/n,z,.049,3.22-z,iron,-.16)
        for j in range(1,6 if m.detail and s!=W-1.22 else 2):
            wall.panel(s,3.2-.52*j,w,.055,iron,-.15)
        wall.box(s,3.21,w+.24,.39,.29,iron,-.095)
        if s != X and m.detail:
            wall.box(s+.29,1,.04,.09,.49,stone,-.11)
    wall.box(X,.4,3.02,.46,.13,iron,-.07)
    wall.box(X,3.49,4.48,.25,.64,iron,.1)
    wall.panel(X,3.535,4.37,.54,"f6db9e",.24)
    wall.box(5.72,3.05,.09,.77,.35,"d0b58b",.46)


def escape(m, w):
    for z in sills:
        w.box(X,z-.26,5.98,1.05,.12,iron,.565)
        for dz in (.28,.86):
            w.box(X,z+dz,6,.06,.055,iron,1.06)
        for i in range(25 if m.detail else 7):
            w.box(X-3+i*(.25 if m.detail else 1),z-.15,.045,.05,1.05,iron,1.06)
        if m.detail:
            for a in (-.33,.33):
                m.beam(w.pt(X+1.28,z-.18,.58+a),w.pt(X-1.28,z-3.46,.58+a),.055,iron,4)
            for i in range(12):
                w.box(X+1.28-2.56*i/12,z-.2-3.28*i/12,.24,.74,.045,iron,.58)


def roof(m):
    for side in (-1,1):
        m.box(side*(X-.12),0,14.61,.24,D,.32,red,top="b4a89b")
        m.box(0,side*(Y-.12),14.61,W-.48,.24,.32,red,top="c9beb2")
    for y in (-4.45,2.55):
        m.box(.08,y,14.61,1.79,2.85,.21,"857e75")
        for side in (-1,1):
            x = .08+side*.79
            m.quad((x,y-1.3,14.84),(x,y+1.3,14.84),
                   (.08,y+1.3,15.17),(.08,y-1.3,15.17),glass("657780")) if side>0 else m.quad(
                   (.08,y-1.3,15.17),(.08,y+1.3,15.17),
                   (x,y+1.3,14.84),(x,y-1.3,14.84),glass("657780"))
            m.tri((.08-.79*side,y-1.3*side,14.83),(.08+.79*side,y-1.3*side,14.83),
                  (.08,y-1.3*side,15.17),stone)
            if m.detail:
                for dy in (-1.29,-.43,.43,1.29):
                    m.beam((x,y+dy,14.85),(.08,y+dy,15.18),.035,stone,4)
        m.box(.08,y,15.15,.09,2.7,.08,"ccc2af")
    m.box(-1,-7.93,14.61,5.1,.12,.14,stone)
    for x,y in ((-2.81,-7.14),(-1.75,-7.17),(2.61,12.92)):
        m.box(x,y,14.61,.91,.95,.62,"aaa59a")
        m.column(x,y,15.23,.35,.06,iron,10)
    for x,y in ((-3,8),(2.85,.65),(-.81,-8.52)):
        m.column(x,y,14.61,.15,1.12,metal("887b6e"),8)
        m.column(x,y,15.73,.22,.11,iron,8)


def build(m):
    m.box(0,.16,0,W,D-.32,14.61,brick("955842"),top="d6d1c4",bottom=False)
    m.box(0,-Y+.16,3.5,W,.32,11.11,red,top="d6d1c4")
    front = m.wall((-X,-Y),(X,-Y))
    back = m.wall((X,Y),(-X,Y))
    shop(m,front)
    arches(m,front)
    arches(m,back,True)
    escape(m,back)
    for z,w in ((13.59,.09),(14.23,.18),(14.51,.26),(14.81,.31)):
        front.box(X,z,W,w,.12,brick("b56646"),w/2)
    for i in range(17):
        s = .31+i*(W-.62)/16
        front.box(s,13.82,.22,.14,.41,red,.07)
        front.box(s,14.08,.31,.21,.15,brick("ae6044"),.105)
    east = m.wall((X,-Y),(X,Y))
    east.panel(11.45,8.4,.83,1.23,iron)
    east.panel(11.45,8.48,.68,1.07,glass("525962"),.07)
    east.box(11.45,8.3,.95,.22,.11,stone)
    roof(m)
