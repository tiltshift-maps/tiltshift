from math import pi, sin, cos
from art import ashlar, brick, glass, metal, rectangle, room_window, shingle

PLACE = dict(name="The Watermark at Brooklyn Heights", group="building",
             at=[-73.99504291, 40.6983829], angle=-19.93,
             replace=[[0, 0, 4, 4]], view=[0, 0, 28, 18.75, 59, 65])

red = brick("895247")
brown = brick("71443e")
buff = brick("c9af86")
trim = "e8ca99"
stone = ashlar("b49d84")
slate = "857e75"
tile = shingle("ad4936")
iron = metal("3b3835")
gold = metal("c69548")


def build(m):
    fine = m.detail

    def pane(w, x, z, width=1.12, height=1.83, arch=False, casing=False):
        tint = room_window("304255", *w.pt(x, z))
        if fine:
            if arch:
                w.arch(x, z-.1, width+.32, height+.29, brown, .04, 5)
                w.arch(x, z, width, height, tint, .085, 5)
            else:
                w.panel(x, z-.08, width+.22, height+.2, trim if casing else "503632")
                w.panel(x, z, width, height, tint, .08)
            w.panel(x, z-.11, width+.22, .115, trim, .115)
            w.panel(x, z+height*.51, width, .07, iron, .12)
        else:
            w.panel(x, z, width, height, tint, .08)

    # Clark, Pineapple and Willow, then the two returns into the light courts.
    def outline(w, s, n):
        return [(-w,-s), (15.18,-s), (15.18,-14.23), (.23,-14.23),
                (.23,-7.84), (9.19,-7.84), (9.19,-1.46), (10.13,-1.46),
                (10.13,1.74), (9.19,1.74), (9.19,8.11), (.23,8.11),
                (.23,14.37), (15.18,14.37), (15.18,n), (-w,n)]

    base = outline(15.18,30.73,30.73)
    mid = outline(14.03,29.09,29.02)
    high = outline(11.73,27.66,26.96)
    m.prism(rectangle(0,0,30.36,61.46), 0,5.3,stone,cap=slate)
    m.prism(base,5.3,7.25,stone,cap=False)
    m.prism(base,7.25,30.03,red,cap=False)
    m.prism(base,30.03,33.5,ashlar("ddbf91"),cap=slate)
    m.prism(mid,33.5,39.9,red,cap=slate)
    m.prism(high,39.9,50.2,brown,cap="aca193")

    for ring, rows, counts in (
        (base,[.94,4.22,7.96,11.18,14.4,17.62,20.84,24.06,27.28,30.5],(7,14)),
        (mid,[34.02,37.17],(6,13)),
        (high,[40.43,43.7,46.99],(4,11))):
        walls = m.walls(ring)
        for side in [0,14,15]:
            wall = walls[side]
            length = wall.length
            count = counts[side==15]
            margin = 3.7 if ring is high else .45
            for z in rows:
                arch = z in (4.22,37.17,46.99)
                for i in range(count):
                    x = margin+(length-2*margin)*(i+.5)/count
                    if side==0 and z<2 and abs(i-3)<=1:
                        for dx in [-1,1]:
                            wall.box(x+dx*1.11,.05,.27,.27,3.32,trim,.1)
                        wall.box(x,3.37,2.53,.31,.28,trim,.12)
                        wall.panel(x,.02,1.97,3.32,iron,.09)
                        for dx in [-.45,.45]:
                            wall.panel(x+dx,.18,.81,2.39,metal("895839"),.15)
                            wall.panel(x+dx,.66,.59,1.67,glass("42332b"),.2)
                        continue
                    if fine and z in (.94,11.18):
                        wall.panel(x,z-.19,3.16,2.37,trim,.023)
                        wall.box(x,z+2.14,3.38,.27,.15,trim,.12)
                    for dx in [-.76,.76]:
                        pane(wall,x+dx,z,1.16,2.14 if arch else 1.87,arch,z==11.18)
                    if fine and arch:
                        wall.panel(x,z-.15,.16,1.88,trim,.135)
                        wall.panel(x,z+1.92,.23,.26,trim,.15)
            bands = ((.62,7.19,10.62,29.87,33.32) if ring is base else
                     (39.68,) if ring is mid else (43.14,50.02,))
            for z in bands:
                if not fine and z in (.62,10.62,29.87,43.14):
                    continue
                wall.box(length/2,z,length,.44,.22,trim,.16)
                if fine:
                    wall.box(length/2,z-.18,length,.28,.15,stone,.105)
                    if z in (33.32,39.68):
                        for j in range(int(length)):
                            wall.panel(j+.5,z-.54,.32,.33,trim,.18)
        # Pale service walls framed by brick end piers.
        for side,count in [(1,2),(2,6),(3,2),(4,3),(5,2),(7,1),(9,2),
                           (10,3),(11,2),(12,6),(13,2)]:
            w = walls[side]
            bottom = 7.25 if ring is base else 33.5 if ring is mid else 39.9
            w.panel(w.length/2,bottom,w.length-(3 if side in (1,13) else .15),
                    (33.5 if ring is base else 39.9 if ring is mid else 46.84)-bottom,buff,.016)
            for z in rows:
                if z<7 or (side==1 and z<23):
                    continue
                for i in range(count):
                    pane(w,(i+.5)*w.length/count,z,1.42 if i%2 else 1.02,1.76)

    m.box(0,-32.53,3.93,16.8,3.8,.38,gold)
    if fine:
        m.box(0,-32.56,4.32,16.92,3.86,.1,trim)
        for x in range(-8,9,4):
            m.beam((x,-30.74,5.88),(x,-34.37,4.31),.065,gold)

    def hip(x,y,w,d,eave,peak):
        r = rectangle(x,y,w,d)
        for a,b in zip(r,r[1:]+r[:1]):
            m.tri((*a,eave),(*b,eave),(x,y,peak),tile)

    # Tall lift house and lower Willow pavilion.
    m.box(1.67,.14,50.2,15.04,15.95,8.32,brown,top=False)
    m.box(1.67,.14,58.52,15.68,16.55,.34,iron)
    hip(1.67,.14,15.68,16.55,58.86,62.5)
    m.box(-9.16,.24,50.2,6.86,12.5,3.5,red)
    hip(-9.16,.24,7.25,13,53.7,55.02)
    for wall in m.walls(rectangle(1.67,.14,15.04,15.95)):
        for i in range(5):
            wall.panel(wall.length*(i+.5)/5,55.12,1.36,2.12,iron,.07)
    for i in range(3):
        for dx in [-.72,.72]:
            pane(m.wall((-12.59,6.49),(-12.59,-6.01)),2.25+4*i+dx,50.63,1.06,2.24,True)
    east = m.wall((9.19,-7.84),(9.19,8.11))
    east.panel(11.46,50.42,4.73,3.86,iron,.09)
    if fine:
        for i in range(8):
            east.panel(11.46,50.6+i*.46,4.73,.1,slate,.17)
        east.panel(11.46,50.42,.14,3.86,brown,.2)
        for wall in m.walls(rectangle(1.67,.14,15.04,15.95)):
            for i in range(16):
                wall.box((i+.5)*wall.length/16,58.08,.28,.32,.44,red,.12)
    m.box(1.94,17.21,50.2,13.35,8.15,2.9,slate)
    m.box(3.08,17.44,53.1,10.6,4.3,1.23,"d3c9b7")
    for x in (1,6.3):
        m.column(x,17.44,54.33,1.72,.14,iron,10)
        if fine:
            for a in range(3):
                m.box(x,17.44,54.48,3.4,.13,.09,slate,a*pi/3)
    for x,y,w,d,h in [(11,-20,4,5,2.7),(10.45,22.12,6.23,1.6,2),(-2.8,11.2,5.9,6,2.8)]:
        m.box(x,y,50.2,w,d,h,brown,top=slate)
    for i in range(4):
        m.box(-4+2.8*i,-16.2,50.2,2.1,1.56,.97,"b5b1a7")
        m.box(-3.68,14.6+i*1.65,53.1,1.43,1.29,.73,"b5b1a7")

    for sy in [-1,1]:
        y = .25+sy*25.62
        m.box(.7,y,52.78,22.5,.52,.24,iron)
        if fine:
            for i in range(5):
                m.box(-6.9+3.8*i,y,50.2,.32,.45,2.58,red)
            for i in range(31):
                m.box(-8+i*.58,y,53.02,.13,1.43,.15,slate)
        for x in [-10.64,11.95]:
            def octagon(r):
                return [(x+r*cos((j+.5)*pi/4),y+r*sin((j+.5)*pi/4)) for j in range(8)]
            shaft = octagon(3.02)
            m.prism(shaft,39.9,54.36,brown,cap=False)
            m.prism(octagon(3.21),54.36,54.99,trim)
            m.prism(octagon(2.55),54.99,58.22,stone)
            m.column(x,y,58.22,2.92,1.95,tile,8,upper=0,phase=pi/8)
            for j,w in enumerate(m.walls(shaft)):
                if fine:
                    m.column(*w.a,42.86,.14,11.47,trim,6)
                    for dx in [-.68,0,.68]:
                        w.arch(w.length/2+dx,50.31,.52,3.38,glass("261e20"),.08,4)
                        w.panel(w.length/2+dx-.31,50.26,.12,3.11,trim,.13)
                    w.panel(w.length/2,50.13,2.27,.17,trim,.11)
                else:
                    w.panel(w.length/2,50.31,1.92,3.38,glass("261e20"))
                if (w.xy(1.15,.2)[0]-x)*x>10 or (w.xy(1.15,.2)[1]-y)*sy>1:
                    for z in [43.7,46.99]:
                        pane(w,w.length/2,z,1.34,2.12,z>46)
            for j,w in enumerate(m.walls(octagon(2.55))):
                if fine:
                    for dx in ([-.39,.39] if j%2 else [0]):
                        w.arch(w.length/2+dx,55.43,.61 if j%2 else 1.25,2.23,iron,.07,5)
                    w.panel(w.length/2,57.92,2,.18,trim,.08)
                else:
                    w.panel(w.length/2,55.43,1.29,2.25,iron)
    for sign in [-1,1]:
        m.box(-10.64,sign*15.94+.24,52.78,.48,19.4,.24,iron)
        if fine:
            for i in range(4):
                m.box(-10.64,sign*(8+4*i),50.2,.39,.39,2.58,red)
            for i in range(27):
                m.box(-10.64,sign*(6.84+i*.59),53.02,1.35,.12,.14,slate)
