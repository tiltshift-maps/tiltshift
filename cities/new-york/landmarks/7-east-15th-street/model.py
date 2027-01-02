"""Former YWCA, north side of East 15th Street."""
from math import cos, sin, pi
from art import ashlar, brick, metal, room_window, glass

PLACE = dict(name="SGI-USA New York Culture Center", group="building",
             at=[-73.99230523, 40.73661348], angle=-28.664415,
             view=[0, -11, 14, 19.65, 48, 10], frame=390,
             replace=[[0, 0, 3, 3]])

F, B, W = -15.349, 15.349, 11.36
rose = ashlar("aa897b")
light = "d7bba1"
edge = "97776b"
shade = "533e3c"
iron = metal("274044")
red = brick("bf6043")
rear = brick("925540")
slate = "635d5a"


def build(m):
    box = m.box
    fine = m.detail
    front = m.wall((0, F), (1, F))

    def ledge(x, z, w, h, d, color):
        box(x, F-d/2+.015, z, w, d+.03, h, color)

    # Hipped street range and three lower rear roof levels.
    def block(l, r, a, b, z, h, color, top):
        box((l+r)/2, (a+b)/2, z, r-l, b-a, h-z, color, top=top, bottom=False)

    for z, h, color in [(0, 6.4, rose), (6.4, 20.5, red), (20.5, 24.1, rose)]:
        block(-W, W, F, -2.57, z, h, color, False)
    block(-W, W, -2.57, .41, 0, 21.6, rear, slate)
    block(-7.27, 6.61, .41, B, 0, 21.6, rear, slate)
    block(-W, -7.27, .41, B, 0, 8.9, rear, "80716a")
    block(6.61, W, .41, B, 0, 10.4, rear, "837872")
    block(-3, 2.45, -2.57, .51, 21.6, 30, rear, "716766")
    a, b, c, d = [(-W,F,24.1),(W,F,24.1),(W,-2.57,24.1),(-W,-2.57,24.1)]
    p, q = (-4.97,-8.96,30), (4.97,-8.96,30)
    m.quad(a,b,q,p,"bc5c40")
    m.tri(b,c,q,"ad5139")
    m.quad(c,d,p,q,"974334")
    m.tri(d,a,p,"b3563b")
    box(0,-8.96,29.88,10,.22,.12,"974535")
    # Attic pavilion with a small blind hip returning into the main slope.
    m.prism([(-3.4,F-.24),(3.4,F-.24),(3.4,-11),(-3.4,-11)],24,25,rose)
    m.prism([(-3.5,F-.33),(3.5,F-.33),(3.5,-11),(-3.5,-11)],25,27.5,
            "b3583e",roof=[(-.16,-13),(.16,-13),(.16,-11),(-.16,-11)])
    for x in (-7.14,6.48):
        box(x,7.83,21.6,.22,14.86,.46,edge)
    box(-.33,15.22,21.6,13.88,.25,.46,edge)
    for x in (-4.4,-1.6,1.2,4):
        box(x,12.6,21.6,1.54,1.64,.4,"674f46")
        box(x,12.6,22,1.32,1.42,.13,"b67f65")
    box(.14,4.55,21.6,3.75,6.18,1.52,metal("938e81"))
    box(.14,4.55,23.12,3.94,6.37,.19,"ccc4b1")
    for y in (3.23,5.88):
        m.column(.14,y,23.31,1.02,.14,iron,12)
        if fine:
            m.column(.14,y,23.45,.25,.11,"aea695",8)
            for i in range(6):
                t = pi*i/3
                box(.14+.56*cos(t),y+.56*sin(t),23.46,.67,.16,.05,"a39f94",t+.32)
    for i in range(4):
        m.column(-9.7+i*.66,-1.02,21.6,.23,1.28,"b4a598",8)

    def arcade(x, sill, spring, r, depth, paint, trim, fan=False):
        w = front
        segments = 16 if fine else 8
        w.arch(x,sill,2*r,spring-sill+r,paint,depth,segments)
        def arc(radius, index, out):
            t = pi*index/segments
            return w.pt(x+radius*cos(t), spring+radius*sin(t), out)
        for i in range(segments):
            for inner, outer, off, color in [(r,r+.25,.08,trim), (r-.06,r,.02,shade)]:
                if not fine and inner < r:
                    continue
                m.quad(arc(inner,i,depth+off),arc(outer,i,depth+off),
                       arc(outer,i+1,depth+off),arc(inner,i+1,depth+off),color)
            if fine:
                m.quad(arc(r,i,depth+.015),arc(r,i,depth+.08),
                       arc(r,i+1,depth+.08),arc(r,i+1,depth+.015),edge)
                if fan and i%2 == 0:
                    m.beam(w.pt(x,spring,depth+.1),arc(r,i,depth+.1),.027,iron,4)
        for side in (-1,1):
            w.box(x+side*(r+.10),sill,.26,.16,spring-sill,trim,depth)
        w.panel(x,sill,.13,spring-sill+r,iron,depth+.12)
        w.panel(x,spring-.08,2*r,.16,iron,depth+.13)

    for z,h,depth,color in [(2.98,.17,.24,light),(6.14,.28,.32,light),
                             (11.16,.54,.23,"c19e88"),(20.08,.27,.35,edge),
                             (20.35,.23,.51,light),(23.73,.37,.35,light)]:
        ledge(0,z,22.72,h,depth,color)
    for side in (-1,1):
        for x in (3.23,10.93):
            ledge(side*x,6.42,.85,17.28,.12,rose)
            ledge(side*x,24.1,.88,.36,.28,light)
            if fine:
                for row in range(23):
                    ledge(side*x,6.59+row*.58,.82,.48,.19,"b39684")
        for i in range(2):
            x = side*(5.24+i*3.58)
            arcade(x,.9,3.05,1.44,.17,glass("485559"),"c19f89",True)
            arcade(x,16.65,18.22,1.42,.11,room_window("425d66",x,F,16.65),light)
            ledge(x,16.12,3.16,.51,.16,rose)
            for z,h in [(6.86,4.15),(11.91,4.04)]:
                front.panel(x,z,2.91,h,room_window("506970",x,F,z),.08)
                for u in (-1,1):
                    front.box(x+u*1.51,z,.18,.19,h,light,.11)
                front.panel(x,z,.16,h,light if z<10 else iron,.16)
                for dz in ([2.34,3.23] if z<10 else [2.86]):
                    front.panel(x,z+dz,2.9,.13,iron,.19)
                ledge(x,z-.16,3.21,.16,.24,light)
                if fine:
                    for u in (-1,1):
                        front.panel(x+u*1.34,z,.09,h,iron,.13)
                    front.panel(x,z+1.24,2.9,.06,iron,.14)
            if fine:
                for j in range(9):
                    front.panel(x+(j-4)*.3,.91,.039,2.06,iron,.33)
                for j in range(4):
                    ledge(x-1.14+j*.76,16.18,.7,.34,.21,"c4a892")
        for j in range(4):
            x = side*(4.61+j*1.61)
            front.panel(x,20.82,1.32,2.62,room_window("475964",x,F,20.82),.07)
            front.panel(x,22.14,1.32,.1,iron,.14)
            if fine:
                m.column(x-side*.81,F-.13,20.71,.14,2.85,light,8)
                ledge(x-side*.81,23.35,.4,.34,.27,light)
        if fine:
            for j in range(9):
                ledge(side*7.03,6.64+j*1.02,.76,.16,.1,light)
            for j in range(12):
                ledge(side*7.1,4.84+j*.106,7.48,.062,.09,"b89987")
            # Fenced areaways flank the entrance landing.
            for z in (.31,1.16):
                box(side*7.14,F-1.52,z,7.66,.09,.09,iron)
            for i in range(32):
                box(side*(3.4+i*.24),F-1.52,.2,.044,.06,1,iron)

    # Projecting entrance, recessed door and concentric archivolts.
    ledge(0,0,5.58,6.14,.58,"bb9985")
    for s in (-1,1):
        m.column(s*2.58,F-.58,0,.56,6.16,rose,12)
        for z in (.67,3.02,5.93):
            m.column(s*2.58,F-.58,z,.64,.19,light,12)
    arcade(0,.27,3.07,1.94,.72,shade,light)
    arcade(0,.29,3.07,1.49,.86,glass("253941"),edge,True)
    ledge(0,5.51,3.7,.42,.74,iron)
    ledge(0,6.14,6.26,.29,1.21,light)
    for i in range(2):
        ledge(0,i*.14,6.48,.14,2.12-i*.34,light)
    if fine:
        for s in (-1,1):
            m.column(s*3,F-1.76,.28,.32,1.06,rose,10)
            m.column(s*3,F-1.76,1.34,.095,2,iron,8)
            m.column(s*3,F-1.76,3.34,.3,.39,"ffebc4",10,upper=.2)
            front.panel(s*.17,1.2,.06,.63,light,1.05)

    arcade(0,16.26,17,2.56,.18,room_window("435461",0,F,16.26),light)
    for x in (-1.29,1.29):
        front.panel(x,16,.16,3.1,light,.35)
    front.panel(0,18.55,4,.18,light,.36)
    bow = [(-2.56,F),(-1.13,F-1.36),(1.13,F-1.36),(2.56,F)]
    m.prism(bow,6.44,16.26,rose,cap=edge)
    for a,b in zip(bow,bow[1:]):
        w = m.wall(a,b)
        mid = w.length/2
        for z in (7.16,11.97):
            w.panel(mid,z,w.length-.28,3.78,room_window("58717a",*w.pt(mid,z)),.06)
            w.panel(mid,z+2.66,w.length-.26,.15,iron,.12)
        for z in (6.52,11.23,15.97):
            w.box(mid,z,w.length+.12,.19,.23,light,.09)
        if fine:
            m.column(*a,6.67,.115,9.4,light,8)
    ledge(0,20.58,6.2,3.51,.25,rose)
    for s in (-1,1):
        front.panel(s*1.25,20.87,2.16,2.56,room_window("4e626a",s*1.25,F,20.87),.32)
        front.panel(s*1.25,22.09,2.16,.11,iron,.38)
        if fine:
            for j in range(3):
                m.column(s*(2.47+j*.25),F-.32,20.72,.12,2.93,light,8)
    ledge(0,23.48,6.26,.48,.45,light)

    # High rear hall and exposed flanks above the two low roofs.
    for a,b in [((6.61,B),(-7.27,B)),((-7.27,B),(-7.27,.41)),((6.61,.41),(6.61,B))]:
        w = m.wall(a,b)
        for z in (11.48,15.1,18.64):
            for j in range(5):
                x = (j+.5)*w.length/5
                w.panel(x,z,1.38,2.13,room_window("405660",*w.pt(x,z)),.05)
                if fine:
                    w.panel(x,z+1.18,1.38,.09,iron,.1)
                    w.box(x,z-.12,1.65,.18,.13,"bd9982",.08)
