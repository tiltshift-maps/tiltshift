"""The John Watts. Local +Y runs up Washington Street."""
from math import cos, sin, pi
from art import circle, brick, glass, metal, room_window

PLACE = dict(name="The John Watts — 459 Washington Street",
             at=[-74.00992688, 40.72448492], angle=-7.664, group="building",
             view=[-5, 0, 14, 19.48, 56, 79], detail=52,
             replace=[[0, 0, 2, 2]])

X, Y = 11.46, 10.373
buff, stone, shadow = "cbbb99", "e2d2b2", "96846c"
iron, steel = metal("394249"), metal("788186")
roof = "777573"


def build(m):
    # Leave room below the eaves for two slightly misregistered northern walls.
    plan = [(-X,-Y),(X,-Y),(X,Y),(-X,Y)]
    lower = plan[:3]+[(9.57,Y),(9.18,9.88),(8.53,Y),(7.31,Y),
                     (7.31,10.33),(-X,10.34)]
    masonry = brick("916458")
    m.prism(lower, 0, 8.2, masonry, cap=False)
    m.prism(plan[:3]+[(7.31,Y),(7.31,10.33),(-X,10.34)],
            8.2, 18.6, masonry, cap=False, bottom=True)
    m.prism(plan, 18.6, 27.6, masonry, cap=roof, bottom=True)
    front = m.wall(plan[3], plan[0])
    # Buff facing and the dark cast-iron storey beneath it.
    front.box(Y, 0, 2*Y, .18, 4.6, iron)
    front.box(Y, 4.6, 2*Y, .22, 24.9, brick("c8b894"))
    for z,h,d,c in [(4.05,.56,.26,iron),(4.61,.16,.42,steel),
                    (8.02,.21,.35,stone),(19.32,.26,.33,shadow),
                    (19.58,.27,.54,stone),(27.16,.21,.34,stone),
                    (28.62,.24,.38,shadow),(28.86,.32,.55,stone),
                    (29.18,.36,.68,buff)]:
        front.box(Y,z,2*Y,d,h,c,d/2+.04)

    for i in range(5):
        s = Y+(i-2)*4.94
        front.box(s,0,.81,.38,4.05,steel,.12)
        for z,h in [(8.23,10.62),(19.85,6.82)]:
            front.box(s,z,.82,.28,h,buff,.21)
            front.box(s,z+h,.94,.39,.46,stone,.23)
            if m.detail:
                for k in range(-2,3):
                    front.panel(s+.15*k,z+.16,.065,h-.29,shadow,.38)
                for k in (-1,0,1):
                    front.panel(s+.23*k,z+h+.1,.14,.24,shadow,.45)
        if m.detail:
            for k in range(6):
                front.box(s,8.32+k*.56,.88,.26,.47,stone,.29)
            front.box(s,.02,.93,.48,.34,iron,.16)

    for b in range(4):
        centre = Y+(b-1.5)*4.94
        # Tall metal shop lights with a narrower entrance in the south bay.
        for j in range(3):
            s = centre+(j-1)*1.32
            door = (b,j) in [(3,0),(1,1)]
            sill = .13 if door else .52
            front.panel(s,sill,1.22,3.96-sill,glass("435969"),.14)
            front.panel(s,2.84,1.24,.12,iron,.18)
            if door or m.detail:
                front.box(s-.64,0,.08,.16,4,iron,.15)
                if door:
                    front.box(s+.42,1,.06,.21,.73,stone,.19)
        front.box(centre,7.12,4.03,.32,.4,stone,.21)
        for z in (10.9,22.35):
            front.box(centre,z,4.1,.18,.89,shadow,.16)
            if m.detail:
                for k in range(8):
                    s = centre+(k-3.5)*.49
                    for sign in (-1,1):
                        m.quad(front.pt(s-.23,z+.44,.28),front.pt(s,z+.44-sign*.34,.28),
                               front.pt(s+.23,z+.44,.28),front.pt(s,z+.44,.28),stone)
                    front.panel(s,z+.35,.15,.18,buff,.31)
        for row,z in enumerate((4.86,8.29,12.22,16.02,20.04,23.76)):
            arch = row == 5
            h = 3.14 if arch else (2.22 if not row else 2.47)
            front.box(centre,z,.49,.24,h,buff,.2)
            if m.detail:
                for k in (-1,0,1):
                    front.panel(centre+k*.135,z+.11,.056,h-.25,shadow,.35)
                front.box(centre,z-.13,4.12,.33,.13,stone,.24)
            for sign in (-1,1):
                s = centre+sign*1.13
                pane = room_window("536c7a",*front.pt(s,z))
                if arch:
                    front.arch(s,z,1.8,h+.1,iron,.15,8)
                    front.arch(s,z,1.58,h,pane,.19,8)
                    for k in range(10):
                        def arc(t,r):
                            return front.pt(s+r*cos(t*pi/10),z+h-.79+r*sin(t*pi/10),.24)
                        m.quad(arc(k,.91),arc(k,1.065),arc(k+1,1.065),
                               arc(k+1,.91),stone if k%2 else buff)
                else:
                    front.panel(s,z,1.8,h,iron,.15)
                    front.panel(s,z+.08,1.59,h-.16,pane,.19)
                front.panel(s,z+1.21,1.66,.092,iron,.23)
                if m.detail:
                    for side in (-.91,.91):
                        front.box(s+side,z,.085,.19,h-.79 if arch else h,shadow,.18)
                    if arch:
                        front.panel(s,z+2.29,1.65,.1,iron,.24)
        if m.detail:
            for k in range(9):
                front.box(centre+(k-4)*.52,28.15,.24,.32,.45,stone,.22)

    for wall,positions,floors in [
        (m.wall(plan[1],plan[2]),[2,4.4,6.8,9.2,11.6,14,16.4,18.8],range(6)),
        (m.wall(plan[2],plan[3]),[4,7,16,19],(4,5)),
        (m.wall(plan[0],plan[1]),[3,8,11,16,19],(5,))]:
        for i in floors:
            z = 5+i*3.76
            for s in positions:
                wall.panel(s,z,1.52,2.31,iron,.045)
                wall.panel(s,z+.1,1.34,2.1,room_window("506571",*wall.pt(s,z)),.09)
                if m.detail:
                    wall.panel(s,z+1.15,1.41,.09,iron,.13)
                    wall.box(s,z-.14,1.78,.28,.14,buff,.08)
                    wall.box(s,z+2.32,1.7,.21,.18,shadow,.06)
    for y in (-Y+.18,Y-.18):
        m.box(0,y,27.6,22.92,.36,1.15,masonry,top=stone)
    m.box(X-.18,0,27.6,.36,20.02,1.15,masonry,top=stone)
    m.box(-X+.22,0,27.6,.44,20.02,1.77,buff,top=stone)

    # Registered CityGML stair and lift complex.
    m.prism([(-3.7,-3.21),(.09,-3.21),(.09,-.88),(2.34,-.88),
             (2.34,3.54),(-3.7,3.54)],27.6,30.9,"aaa193",cap="d7d4c7")
    m.box(-1.34,2.02,30.9,4.72,3.04,4.7,"a69a89",top="dedbcf")
    m.box(-7.18,0,27.6,6.93,18.86,.19,"a78970")
    if m.detail:
        for i in range(22):
            m.box(-10.45+.31*i,0,27.79,.04,18.8,.025,"846d5b")
        for y in (-8,-6,6,8):
            m.box(-8.7,y,27.79,2.65,.81,.49,"705646",top="69744d")
    for x,y,w,d in [(7.8,1,4,4),(3.8,6.8,3,2.9),(8,-4,2.7,2.7),
                    (1,-5,2.5,1.9),(3.9,-5,2.5,1.9)]:
        m.box(x,y,27.6,w,d,.83,steel,top=iron)
        if m.detail:
            for k in range(5):
                m.box(x,y+(k-2)*d*.18,28.43,w-.19,.11,.1,"c6c6be")
    x,y = 8.48,7.38
    m.box(x,y,27.6,3.96,3.96,.53,iron)
    for a in (-1.18,1.18):
        for b in (-1.18,1.18):
            m.box(x+a,y+b,28.13,.26,.26,1.86,steel)
    m.cap(circle(x,y,1.91,16,0)[::-1],29.99,iron)
    m.column(x,y,29.99,1.91,.26,iron,16)
    m.column(x,y,30.25,1.78,3.68,"987456",16)
    m.cap(circle(x,y,1.95,16,0)[::-1],33.93,"735642")
    m.column(x,y,33.93,1.95,1.23,"735642",16,.09)
    if m.detail:
        for z in (30.5,31.38,32.33,33.43):
            m.column(x,y,z,1.82,.085,iron,16)
