"""North-facing bank and office building on Montague Street."""
from math import sin, cos, pi
from art import ashlar, brick, metal, room_window, glass

PLACE = dict(name="186 Montague Street", at=[-73.99166648, 40.69385002],
             angle=-20.2, group="building", frame=320, view=[0, 9, 11, 20.65, 45, 197],
             replace=[[0, 0, 3, 3]],
             buildingCut=[[(-8.010, -12.02), (-7.54, -12.02),
                           (-7.54, 8.87), (-8.009, 8.87)]])

plan = [(-8.012, -12.032), (-2.544, -12.028), (8.012, -12.021),
        (8.013, -.328), (8.014, 12.023), (-8.010, 12.032), (-8.010, 9.684)]
stone, edge, shade = ashlar("ddceb3"), "eee1c9", "af9c80"
bronze, iron = metal("463d36"), metal("272935")


def hood(m, w, s):
    # Quarter ellipsoid with a short hanging hem.
    def point(i, j):
        a, b = pi*i/16, pi*j/12
        return w.pt(s+1.57*cos(a), 6.58+1.51*sin(a)*sin(b), .19+1.02*sin(a)*cos(b))
    for i in range(16):
        for j in range(6):
            m.quad(point(i, j+1), point(i+1, j+1), point(i+1, j), point(i, j),
                   "252839" if i%4 else "303245")
        a, b = point(i, 0), point(i+1, 0)
        m.quad(a, b, (*b[:2], 6.38), (*a[:2], 6.38), "181b29")


def build(m):
    m.prism(plan, 0, 18.8, brick("988071"), cap="867f78")
    w = m.wall(plan[4], plan[5])
    c = w.length/2
    w.panel(c, 0, 16, 18.8, stone)
    # Two orders separated by a deep shelf with modillions.
    for z, h, depth, color in [
        (0,.46,.22,shade), (8.93,.17,.33,edge), (9.1,.58,.2,stone),
        (9.68,.16,.38,shade), (9.84,.28,.43,stone), (10.12,.18,.82,edge),
        (10.3,.12,.65,shade), (10.42,.13,.7,edge), (17.25,.21,.38,edge),
        (17.46,.69,.21,stone), (18.15,.18,.43,shade), (18.33,.29,.76,edge),
        (18.62,.18,.54,stone)]:
        w.box(c,z,16,depth,h,color,depth/2)
    if m.detail:
        for count,z,d,h in [(28,9.86,.68,.25),(64,18.23,.54,.13),(76,9.58,.33,.11)]:
            for i in range(count):
                w.box(c-7.85+15.7*(i+.5)/count,z,8/count,.19,h,edge,d-.095)
    for x in (-7.15,-2.38,2.38,7.15):
        s = c+x
        for z, top, width in [(.46,8.93,1.02),(10.55,17.25,.88)]:
            w.box(s,z,width,.22,top-z,stone,.16)
            w.box(s,z,width+.24,.37,.27,edge,.21)
            w.box(s,top-.51,width+.18,.39,.32,stone,.23)
            w.box(s,top-.19,width+.41,.46,.19,edge,.24)
            if m.detail:
                for i in range(-3,4):
                    w.panel(s+i*width/8,z+.34,.05,top-z-.94,"bda98c",.279)
                for sign in (-1,1):
                    t=s+sign*width*.47
                    m.beam(w.pt(t,top-.31,.42),w.pt(t,top-.31,.53),.146,shade,10)
                    m.beam(w.pt(t,top-.31,.53),w.pt(t,top-.31,.56),.078,edge,8)
    for k in range(3):
        s = c+(k-1)*4.76
        w.arch(s,0,3.26,8.18,iron,.08,16)
        w.box(s,8.16,.43,.28,.58,stone,.19)
        hood(m,w,s)
        w.panel(s,3.84,3.09,2.53,room_window("465765",*w.pt(s,3.84)),.12)
        if k<2:
            # Office door in the stone surround, then the bank vestibule.
            surround = edge if k==0 else bronze
            w.box(s,0,2.61,.23,3.77,surround,.21)
            w.panel(s,0,1.85,3.26,iron,.34)
            w.panel(s,.14,1.59,2.91,room_window("465565",*w.pt(s,.14)),.36)
            w.box(s,0,.085,.08,2.38,surround,.39)
            w.box(s,2.29,1.71,.08,.1,surround,.39)
            w.box(s,3.56,2.9,.49,.22,surround,.28)
            if k==1:
                w.box(s,3.05,3.35,1.03,.51,"244680",.59)
                w.box(s,3,3.49,1.14,.09,bronze,.62)
            elif m.detail:
                for a in (-1,1):
                    w.box(s+a*1.19,.12,.21,.34,3.38,stone,.27)
                    w.box(s+a*.13,.89,.045,.08,.51,bronze,.47)
        else:
            w.panel(s,.89,3.08,2.79,room_window("67594a",*w.pt(s,.89)),.12)
            w.box(s,.45,3.23,.24,.43,shade,.14)
        if m.detail:
            for i in range(-4,5):
                z = .9 if k==2 else 3.82
                w.panel(s+i*.34,z,.06 if i%3 else .105,6.38-z,bronze,.15)
            for z in (3.76,5.51):
                w.box(s,z,3.2,.09,.105,bronze,.17)
        w.panel(s,10.56,2.98,6.56,iron,.083)
        for z, h in [(10.68,1.92),(14.17,2.72)]:
            pane=room_window("596778" if k!=1 else "69747c",*w.pt(s,z))
            for a in (-1,1):
                t=s+.714*a
                w.panel(t,z,1.27,h,pane,.127)
                if m.detail:
                    w.panel(t,z+h*.51,1.29,.092,bronze,.16)
                    w.box(t,12.83,1.27,.05,1.12,metal("3b3940"),.12)
                    w.panel(t,12.92,1.09,.94,"292a33",.16)
                    for i in (-1,1):
                        w.panel(t+i*.23,z,.035,h,iron,.15)
            w.box(s,z,.14,.15,h,iron,.16)
    rear=m.wall(plan[0], plan[2])
    for z in (1,5.4,10.8,14.7):
        for i in range(6):
            s=1.65+i*2.54
            rear.panel(s,z,1.49,2.51,bronze)
            rear.panel(s,z+.12,1.27,2.26,room_window("556573",*rear.pt(s,z)),.08)
            if m.detail:
                rear.box(s,z,1.65,.26,.12,shade)
                rear.panel(s,z+1.18,1.3,.09,iron,.12)
    for x in (-7.87,7.87):
        m.box(x,0,18.8,.26,24,.36,shade)
    for y in (-11.88,11.88):
        m.box(0,y,18.8,15.48,.24,.36,stone)
    m.box(2.98,-4.74,18.8,5.6,4.33,2.56,brick("917b68"))
    m.box(2.98,-4.74,21.36,5.79,4.49,.14,"aba397")
    for x,y in [(-4.4,-9.7),(-4.4,-7.3),(-1.3,-8.4)]:
        m.box(x,y,18.8,1.68,2.18,.75,metal("b5b4a9"))
        m.column(x,y,19.55,.65,.11,iron,12)
        if m.detail:
            for i in range(-2,3):
                m.box(x+i*.21,y,19.66,.055,.97,.048,"908e85")
