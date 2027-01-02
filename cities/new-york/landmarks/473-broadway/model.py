"""Southern half of the paired Townsend fronts. Local -Y faces Broadway."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="Hohner Building · 473 Broadway", group="building",
             at=[-74.00073728, 40.72146853], angle=57.076,
             view=[0, -26, 21, 19.38, 48, -43], frame=360,
             replace=[[0, 0, 2, 2]])

stone, trim, shadow = "dcc5a7", "f6e2c3", "ac896b"
copper, bronze = metal("518579"), metal("514f40")
slate, rim = "746f69", "cfc6b6"


def build(m):
    # Split the long south wall where the generated Mercer neighbor begins.
    east = [(-4.12,-30.4),(4.12,-30.4),(4.12,-4.8),(-4.12,-4.8)]
    west = [(-4.093,5.2),(4.12,5.2),(4.12,30.4),(-4.12,30.4)]
    clay = brick("a16650")
    m.prism(east, 0, 38, clay, cap=slate)
    m.prism(west, 0, 38.3, brick("91614d"), cap=slate)
    m.prism([(-4.12,-4.8),(.37,-4.8),(.37,5.2),(-4.093,5.2),
             (-4.09,2.17),(-4.12,2.17)], 0, 33.4, clay, cap="968c7a")
    m.box(2.245,.2,0,3.75,10,17.2,"846b5e",top="605e58")
    b = m.wall(*east[:2])
    w = m.wall(*west[2:])
    fine = m.detail

    def ledge(wall,z,h,d,color):
        wall.box(4.12,z,8.21,d+.02,h,color,d/2-.01)

    def pane(wall,x,z,width,h,arched=False):
        assert width > .3 and h > width/2+.25
        paint = room_window("456070", *wall.pt(x,z))
        for extra,depth,tint in ((.18,.052,shadow),(.09,.084,bronze),(0,.116,paint)):
            if not fine and extra == .09:
                continue
            if arched:
                wall.arch(x,z-extra/2,width+extra,h+extra,tint,depth,10 if fine else 5)
            else:
                wall.panel(x,z-extra/2,width+extra,h+extra,tint,depth)
        if fine:
            wall.box(x,z-.16,width+.33,.29,.14,trim,.123)
            wall.panel(x,z+h*.49,width,.09,bronze,.15)
            if arched:
                wall.panel(x,z+h-width/2,width,.105,bronze,.15)
                for j in range(12):
                    def point(i,r):
                        a = pi*i/12
                        return wall.pt(x+r*cos(a),z+h-width/2+r*sin(a),.175)
                    r = width/2+.08
                    m.quad(point(j,r),point(j,r+.145),point(j+1,r+.145),point(j+1,r),trim)
                wall.box(x,z+h+.04,.27,.28,.37,trim,.15)

    # Two-storey bronze shop opening, small entry at the southern jamb.
    b.panel(4.12,0,8.24,38,stone,.02)
    b.panel(4.15,0,7.25,10.7,bronze,.06)
    for x in (.34,7.96):
        b.box(x,0,.48,.32,10.95,trim,.14)
        b.box(x,0,.57,.45,1.45,"bcae99",.21)
    for i,x in enumerate((1.55,3.98,6.48)):
        width = (1.65,2.75,1.92)[i]
        for z,h in ((.28,3.84),(4.36,1.02),(6.56,3.65)):
            b.panel(x,z,width,h,glass("304a51" if z<6 else "77898a"),.105)
        if fine:
            b.panel(x,9.18,width,.14,bronze,.15)
            b.panel(x,3.45,width,.13,bronze,.15)
            if i<2:
                b.box(x,.24,.095,.19,3.84,bronze,.135)
                for s in (-1,1):
                    b.box(x+s*.14,1.1,.05,.15,.7,"cab281",.21)
    for x in (.65,2.48,5.47,7.58):
        b.box(x,0,.17,.29,10.44,bronze,.135)
    b.box(4.12,5.52,7.14,.34,.86,metal("898268"),.18)
    if fine:
        for i in range(6):
            for j in range(7):
                b.box(1.18+i*1.17+(j-3)*.16,5.69+.038*(j-3)**2,.14,.1,.105,bronze,.38)
        for i in range(16):
            b.panel(4.12,11.65+i*.56,8.2,.042,shadow,.039)

    for z,h,d,tint in ((10.68,.27,.37,shadow),(10.95,.31,.51,trim),
                       (20.46,.26,.38,shadow),(20.72,.32,.51,trim),
                       (25.34,.25,.35,trim),(26.25,.16,.31,trim),
                       (33.45,.28,.27,shadow),(33.73,.32,.48,trim),
                       (36.84,.32,.38,shadow),(37.16,.47,.64,copper),
                       (37.63,.37,.91,copper)):
        ledge(b,z,h,d,tint)
    for x in (.48,7.97):
        b.box(x,21.04,.49,.27,12.41,trim,.118)
        if fine:
            for j in range(4):
                b.panel(x-.135+j*.09,21.4,.033,11.42,"c9ac8e",.28)
            b.box(x,32.88,.54,.41,.5,stone,.19)
    for x in (1.89,4.19,6.49):
        for z,h,width in ((11.72,3.62,1.55),(16.37,3.59,1.55),
                          (21.45,3.58,1.92),(26.74,2.44,1.92),(29.96,3.1,1.83)):
            pane(b,x,z,width,h,z>29)
            if fine and z<20:
                for dx in (-.93,.93):
                    b.box(x+dx,z-.14,.12,.19,h+.26,trim,.09)
                b.box(x,z+h+.11,2.03,.27,.13,trim,.12)
        if fine:
            b.box(x,29.43,1.88,.18,.32,"cfb396",.1)
            b.panel(x,29.5,1.6,.17,stone,.21)
    for x in (1.56,3.32,5.08,6.84):
        pane(b,x,34.48,1.17,1.93)
    if fine:
        for j in range(27):
            b.box(.84+j*.25,25.59,.092,.18,.66,trim,.16)
        for j in range(10):
            b.box(.45+j*.81,37.02,.25,.73,.55,"46675a",.375)
        for j in range(32):
            b.box(.21+j*.25,33.31,.134,.25,.14,trim,.12)
        for x in (3.04,5.34):
            b.box(x,21.06,.21,.24,4.27,trim,.11)
            b.box(x,26.43,.18,.22,5.81,trim,.1)
            b.box(x,32.23,.34,.33,.2,trim,.15)

    # Mercer loft sash and the transomed green shopfront.
    w.panel(4.1,0,8.2,38.3,brick("c49e72"),.022)
    w.panel(4.1,0,8.2,5.8,metal("58604b"),.066)
    ledge(w,5.65,.38,.32,bronze)
    for j in range(4):
        x=1.04+2.04*j
        w.panel(x,.24,1.7,3.93,glass("456166"),.11)
        w.panel(x,4.34,1.7,.85,glass("768688"),.11)
        if fine:
            w.box(x-.91,0,.14,.3,5.63,bronze,.14)
            for k in range(5):
                w.panel(x-.6+.3*k,4.34,.046,.85,bronze,.15)
        for floor in range(7):
            pane(w,x,6.53+4.48*floor,1.29,3.42 if floor<6 else 3.02)
    ledge(w,37.87,.43,.26,rim)

    # Court return windows and the two stepped upper flats.
    for side,base,left,inner,outer in ((-1,38,-.34,-9.55,-20.35),
                                       (1,38.3,-.13,9.8,20.6)):
        court=m.wall((2.25-side*1.87,-4.8 if side<0 else 5.2),
                     (2.25+side*1.87,-4.8 if side<0 else 5.2))
        for z in (18,22.4,26.8,31.2,35):
            for x in (1,2.73):
                court.panel(x,z,1.1,2.45,room_window("455666",*court.pt(x,z)))
        high=41.9 if side<0 else 42.1
        width=4.12-left
        y=(inner+outer)/2
        m.box(left+width/2,y,base,width,10.8,high-base,"9a9287",top="e2dbcb")
        for j in range(4):
            x=left+width*(j+.5)/4
            m.box(x,outer+side*.05,base+.23,width/4-.09,.14,2.95,glass("66818a"))
        for j in range(3):
            m.box(left-.03,y-3.4+j*3.4,base+.5,.1,2.98,2.35,glass("56707d"))
        m.box(0,side*29.95,base,8.21,.26,.4,rim)
        m.box(-3.9,side*17.4,base,.22,25,.38,rim)
        m.box(1.68,outer+side*1.57,base,4.48,2.67,.28,"56656a")
        if fine:
            for j in range(6):
                m.box(-.15+j*.73,outer+side*1.57,base+.28,.05,2.63,.045,rim)
            for j in range(3):
                m.box(1.68,outer+side*1.57+j-1,base+.28,4.45,.065,.06,rim)
        for j in range(3):
            m.box(-2.52,inner+side*(1.4+j*1.68),base,1.42,1.29,.82,rim)
            if fine:
                m.column(-2.52,inner+side*(1.4+j*1.68),base+.82,.46,.08,bronze,10)
        m.box(-1.48,side*26.52,base,4.26,4.8,.09,"bfa78c")
        m.box(-2.38,side*28.47,base+.09,2.15,.51,.5,"696147")
        m.box(-2.38,side*28.47,base+.59,2.1,.49,.35,"657748")
    m.box(-2,.15,33.4,2.9,5.37,1.6,"746961",top=rim)
    for y in (-1.42,.15,1.72):
        m.column(-2,y,35,.63,.25,bronze,10)
