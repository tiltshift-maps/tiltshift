"""Morgan residence. Street datum is the south edge in this rotated frame."""
from art import brick, metal, glass, room_window, ashlar

PLACE = dict(name="26 Washington Square North", group="building",
             at=[-73.99820591, 40.73225163], angle=-32.702802,
             view=[.5, -7.6, 8, 21, 56, 52], frame=340,
             replace=[[0, 0, 2, 2]])

A, B = (-3.36043,-8.81915), (4.84262,-8.81915)
C, D = (3.71252,7.84382), (-1.27178,7.50617)
E, F = (-1.47268,10.46884), (-4.65395,10.25337)
G = (-4.45305,7.29070)
red = brick("b65e44")
stone, shadow, edge = "987360", "654437", "b69077"
sash, ivory = "efe4cf", "f7ecd9"
iron, dark = metal("303338"), "302e30"


def opening(m, wall, x, z, w, h, street=False):
    frame = sash if street else dark
    pane = room_window("516576" if street else "405564", *wall.pt(x,z+h*.5,.4) if street else wall.pt(x,z))
    wall.panel(x,z,w,h,frame,.04)
    wall.panel(x,z+.085,w-.17,h-.17,pane,.082)
    wall.panel(x,z+h*.5-.035,w-.14,.07,frame,.12)
    if m.detail:
        for side in (-1,1):
            wall.panel(x+side*(w-.17)/6,z+.08,.032,h-.16,frame,.123)
            wall.panel(x+side*(w/2+.03),z,.06,h,shadow if street else stone,.056)
        rows = 6 if h>2.45 else 4
        for k in range(1,rows):
            if k != rows//2:
                wall.panel(x,z+h*k/rows,w-.16,.032,frame,.122)
    if z>.25:
        wall.box(x,z-.095,w+.16,.24,.095,shadow if street else edge,.09)
    if street and z>2:
        # Splayed carved brownstone heads with a projecting drip.
        l,r = x-w/2-.05,x+w/2+.05
        t = z+h
        m.quad(wall.pt(l,t,.13),wall.pt(r,t,.13),
               wall.pt(r+.09,t+.26,.13),wall.pt(l-.09,t+.26,.13),shadow)
        wall.box(x,t+.26,w+.34,.23,.074,shadow,.09)
        if m.detail:
            for i in range(-3,4):
                s=x+i*.18
                m.tri(wall.pt(s,t+.032,.165),wall.pt(s+.067,t+.215,.165),
                      wall.pt(s-.067,t+.215,.165),stone)


def porch(m, f):
    x=-1.48
    center=x-A[0]
    f.panel(center,2.26,1.86,2.77,ivory,.052)
    f.panel(center,2.26,.99,2.39,"673821",.1)
    f.panel(center,5.03,1.86,.32,glass("393438"),.08)
    if m.detail:
        for dx in [-.78,.78]:
            f.panel(center+dx,2.35,.21,2.18,glass("3d454e"),.124)
        for z in [2.47,3.58]:
            for dx in [-.215,.215]:
                f.panel(center+dx,z,.34,.91,"87492b",.145)
        m.wire((x,-9.42,5.36),(x,-9.42,4.94),.022,dark)
        m.column(x,-9.42,4.68,.13,.28,"f3c685",6,upper=.18)
    m.box(x,-9.54,0,2.28,1.46,2.26,stone)
    for dx in (-1,1):
        u=x+dx*.87
        m.box(u,-9.91,2.26,.48,.48,.15,edge)
        m.column(u,-9.91,2.41,.213,2.75,stone,16 if m.detail else 8,upper=.18)
        m.column(u,-9.91,5.16,.24,.10,edge,12)
        m.box(u,-9.91,5.26,.49,.49,.1,stone)
        if m.detail:
            m.box(u,-8.92,2.26,.36,.22,3.1,stone)
            for z in [2.41,5.06]:
                m.column(u,-9.91,z,.226,.063,edge,16)
    for z,w,d,h,col in [(5.36,2.26,1.54,.15,edge),(5.51,2.17,1.48,.39,stone),
                        (5.9,2.28,1.62,.09,shadow),(5.99,2.36,1.71,.16,edge)]:
        m.box(x,-8.81-d/2,z,w,d,h,col)
    # Broad brownstone flight and raking wrought iron.
    for i in range(12):
        m.box(x,-13.145+i*.25,0,2.28,.25,(i+1)*2.26/13,stone,top=edge)
    for u in [x-1.05,x+1.05]:
        for i in range(13):
            y,z=-13.145+.25*i,2.26*(i+1)/13
            if m.detail or i%3==0:
                m.wire((u,y,z-.06),(u,y,z+.86),.026,dark)
        m.beam((u,-13.145,.87),(u,-10.145,3.12),.049,iron,6)
        m.column(u,-13.145,.15,.073,.94,iron,8)
    for z in [.23,.91]:
        m.box(2.29,-13.03,z,4.9,.052,.056,iron)
    for i in range(33):
        if m.detail or i%4==0:
            u=-.16+i*4.9/32
            m.wire((u,-13.03,0),(u,-13.03,1.08),.024,dark)
            if m.detail:
                m.column(u,-13.03,1.05,.05,.11,iron,4,upper=0)


def build(m):
    plan = [A,B,C,D,E,F]
    m.prism(plan,0,2.22,ashlar("997966"),cap=False)
    m.prism(plan,2.22,14.21,red,cap="b6a390")
    m.prism([A,B,C,G],14.21,18.09,red,cap="d1cbc0")
    f = m.wall(A,B)
    f.box(4.1,2.13,8.2,.16,.12,edge,.07)
    for i,x in enumerate([1.48,4.04,6.61]):
        if i:
            opening(m,f,x,.26,1.23,1.47,True)
            opening(m,f,x,2.29,1.25,2.79,True)
        for z,h in [(6.94,2.26),(10.7,2.04),(14.32,1.62)]:
            opening(m,f,x,z,1.24,h,True)
    porch(m,f)
    # White fascia, two ranks of teeth and deep projecting crown.
    for z,d,h,col in [(15.61,.16,.17,ivory),(15.78,.12,.38,"e2d5c2"),
                      (16.16,.29,.12,sash),(16.28,.21,.31,"b6a797"),
                      (16.59,.47,.14,ivory),(16.73,.39,.21,"e1d3c2"),
                      (16.94,.56,.17,ivory)]:
        f.box(4.1,z+.98,8.19,d,h,col,d/2-.02)
    if m.detail:
        for i in range(41):
            f.box(.1+.2*i,17.31,.092,.18,.26,ivory,.26)
    rear = m.wall(C,G)
    for wall,centers in [(rear,[1.36,3.75]),(m.wall(E,F),[1.55]),(m.wall(D,E),[2.02])]:
        for x in centers:
            for z,h in [(.1,2.0),(3.05,2.22),(7.08,1.92),(10.51,1.88)]:
                opening(m,wall,x,z,1.58 if wall==rear else 1.12,h)
    for x in [1.36,3.75,6.63]:
        opening(m,rear,x,14.24 if x>5 else 14.69,1.2,2.17 if x>5 else 1.72)
    for wall in [m.wall(D,E),m.wall(E,F),m.wall(F,G)]:
        m.beam(wall.pt(0,15.21),wall.pt(wall.length,15.21),.04,iron)
        for i in range(7):
            s=i*wall.length/6
            m.wire(wall.pt(s,14.2),wall.pt(s,15.21),.025,dark)
    # Low coping on skew perimeter, service curbs and flues.
    for wall in [m.wall(B,C),rear,m.wall(G,A)]:
        wall.box(wall.length/2,18.09,wall.length,.16,.22,"ae9784",-.09)
    west,east=m.wall(G,A),m.wall(B,C)
    for wall,s in [(east,3.1),(east,9.8),(west,5.7)]:
        wall.box(s,18.09,1.43,.49,1.06,brick("915543"),-.32)
        wall.box(s,19.15,1.54,.6,.12,"c1ada0",-.32)
        for dx in [-.43,0,.43]:
            m.column(*wall.xy(s+dx,-.32),19.27,.126,.33,metal("645954"),8)
    for x,y,w,d in [(-2.9,.6,1.19,2.04),(-1.5,6,1.86,1.24),(1.29,6,1.6,1.59)]:
        m.box(x,y,18.09,w,d,.42,"a0988c")
        m.box(x,y,18.51,w-.18,d-.18,.09,glass("58616a"))
        if m.detail:
            for i in range(1,6):
                m.box(x,y+d*(i/6-.5),18.6,w-.16,.046,.052,"d9d3cb")
