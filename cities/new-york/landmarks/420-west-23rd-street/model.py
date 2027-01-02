"""West 23rd Street is at positive local Y. The block runs downhill on the map."""
from math import sin, cos, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="420 West 23rd Street Condominium", group="building",
             at=[-74.00239408, 40.74665994], angle=-29.07,
             frame=420, view=[0, 3, 19, 19.55, 38, -157],
             replace=[[0, 0, 2, 2]])

W, F, B = 11.614, 8.10, 12.657
red, base = brick("a45440"), brick("984830")
rim, rail, iron = "ddc8a9", metal("f5eee2"), metal("393536")
deck, flash = "817a77", metal("ada59a")


def build(m):
    box = m.box

    def sheet(x, y, z, w, h, paint):
        a, b = x-w/2, x+w/2
        m.quad((b,y,z), (a,y,z), (a,y,z+h), (b,y,z+h), paint)

    def pane(x, y, z, w, h, n, side=1):
        tint = room_window("506372", x, y, z)
        sheet(x, y+side*.08, z, w, h, tint)
        if m.detail:
            sheet(x, y+side*.04, z-.07, w+.14, h+.14, iron)
            sheet(x, y+side*.12, z+h*.53, w, .055, rim)
            for i in range(1,n):
                sheet(x-w/2+i*w/n, y+side*.15, z, .065, h, rim)
            box(x,y+side*.08,z-.09,w+.19,.21,.085,rim)

    # Rear apron, asymmetric returns and the terrace above the professional suites.
    box(0,0,0,2*W,2*B,3.3,base,top=deck,bottom=False)
    outline = [(-W,-7.9),(-4.29,-7.9),(-4.29,-6.83),(1.49,-6.83),
               (1.49,-8.05),(W,-8.05),(W,F),(-W,F)]
    m.prism(outline,3.3,34.8,red,cap=deck)
    box(0,(F+B)/2,3.3,2*W,B-F,4.6,base,top="b19b88",bottom=False)
    box(0,B-.08,7.9,2*W,.28,.14,rim)
    for z in (8.05,10.86,13.73,16.60,19.47,22.34,25.21,28.08,30.95,33.82):
        box(0,F+.055,z,23.21,.18,.10,rim)

    def post(x,y,z):
        if m.detail:
            box(x,y,z,.09,.09,.95,rail)
        else:
            sheet(x,y,z,.09,.95,rail)
            m.quad((x,y-.045,z),(x,y+.045,z),(x,y+.045,z+.95),(x,y-.045,z+.95),rail)

    def balcony(x,z):
        box(x,F+.91,z,3.62,1.86,.18,"ab9c8e")
        y = F+1.78
        for s in (-1,1):
            u = x+s*1.74
            box(u,F+.86,z+1.11,.09,1.84,.095,rail)
            post(u,y,z+.17)
            if m.detail:
                for j in range(1,10):
                    v = F+j*.178
                    m.quad((u,v,z+.18),(u,v+.045,z+.18),
                           (u,v+.045,z+1.12),(u,v,z+1.12),rail)
        box(x,y,z+1.11,3.39,.09,.095,rail)
        count = 20 if m.detail else 6
        for j in range(1,count):
            sheet(x-1.74+j*3.48/count,y,z+.18,.05 if m.detail else .08,.94,rail)

    for i in range(9):
        z = 7.97+i*2.87
        pane(0,F,z+.92,4.77,1.64,5)
        for s in (-1,1):
            for x in (4.42,5.68):
                pane(s*x,F,z+.92,.87,1.64,1)
            pane(s*9.19,F,z+.2,2.83,2.33,3)
            balcony(s*9.19,z)
            if m.detail:
                for x in (2,5.68):
                    box(s*x,F+.1,z+.22,.72,.26,.47,"ae9277")
                    sheet(s*x,F+.26,z+.27,.62,.36,iron)
                    for j in range(3):
                        sheet(s*x,F+.29,z+.33+j*.105,.58,.027,flash)
    for i in range(10):
        z = 5.07+2.87*i
        for x in (-10,-7.4,-5.35,-2.75,-.3,2.9,5.1,7.35,10):
            y = -7.9 if x < -4 else -6.83 if x < 1 else -8.05
            pane(x,y,z,1.76 if abs(x)==10 else 1.08,1.62,2 if abs(x)==10 else 1,-1)
        if i:
            for x,y in ((-9.7,-7.9),(9.7,-8.05)):
                # Rear balconies just outside the rear wall.
                box(x,y-.78,z-.87,3.46,1.6,.16,"b4a599")
                for s in (-1,1):
                    box(x+s*1.65,y-.75,z+.21,.085,1.59,.09,rail)
                    post(x+s*1.65,y-1.51,z-.71)
                box(x,y-1.51,z+.21,3.215,.085,.09,rail)
                for j in range(-6,7,1 if m.detail else 3):
                    sheet(x+j*.235,y-1.51,z-.71,.055,.93,rail)
    # Sparse side lights above the party walls.
    for i in range(3):
        for y in (-3.9,-2.7):
            z = 25.45+i*2.87
            m.quad((W+.055,y,z),(W+.055,y+.59,z),(W+.055,y+.59,z+1.22),
                   (W+.055,y,z+1.22),room_window("52616a",W,y,z))

    def arch(x,z,r,paint):
        def pt(a,rad):
            return (x+rad*cos(a),B+.14,z+rad*sin(a))
        n = 12 if m.detail else 6
        for k in range(n):
            a,b = pi*k/n,pi*(k+1)/n
            m.tri((x,B+.14,z),pt(b,r),pt(a,r),paint)
            m.quad(pt(a,r),pt(b,r),pt(b,r+.1),pt(a,r+.1),rim)

    for s in (-1,1):
        for j in range(3):
            x = s*(4.05+j*1.93)
            pane(x,B,.84,.95,1.82,2)
            arch(x,2.66,.475,glass("51443e"))
            arch(x,3.92,.41,glass("473733"))
            if m.detail:
                sheet(x,B+.19,.86,.054,2.26,rim)
        for x in (s*9.91,s*2.94):
            sheet(x,B+.09,0,.91,2.66,iron)
            arch(x,2.66,.455,"d4ad7b")
            box(x,B+.12,2.51,1.07,.29,.105,rim)
    if m.detail:
        for i in range(6):
            sheet(0,B+.035,4.68+i*.49,23.16,.042,"d39b73")
            for j in range(-19,20):
                sheet(j*.58+(i%2)*.21,B+.07,4.75+i*.49,.14,.135,"bc7553")
    sheet(0,B+.09,0,4.42,3.52,glass("314047"))
    for x in (-2.18,-.95,0,.95,2.18):
        box(x,B+.104,0,.09,.255,3.51,iron)
    # Curved entrance hood with a solid valance.
    hood = "302e31"
    for j in range(10):
        a,b = j*pi/10,(j+1)*pi/10
        def edge(t,y):
            return 1.52*cos(t),y,3.28+.61*sin(t)
        m.quad(edge(a,B-.02),edge(a,16),edge(b,16),edge(b,B-.02),hood)
        m.tri((0,16,3.28),edge(b,16),edge(a,16),hood)
    box(0,14.31,3.06,3.04,3.38,.22,hood)
    for s in (-1,1):
        box(s*1.44,15.91,0,.09,.09,3.06,iron)

    # Roof coping, T-shaped headhouse and rear water tank on a closed curb.
    for s in (-1,1):
        box(s*(W-.12),.14,34.8,.24,15.91,.32,red,top=flash)
    box(0,F-.12,34.8,2*W-.48,.24,.32,red,top=flash)
    m.prism([(-6.12,.45),(-4.82,.45),(-4.82,-.55),(1.48,-.55),
             (1.48,.45),(3.38,.45),(3.38,3.88),(-6.12,3.88)],34.8,37.8,
            "756761",cap="9b9185")
    box(-1.67,-3.69,34.8,6.3,6.28,1.1,"69605c",top=flash)
    tx,ty = -1.72,-3.83
    m.column(tx,ty,35.9,2.15,2.84,"9b7656",20,cap=False)
    m.column(tx,ty,38.74,2.24,.56,"c6a376",20,upper=.07)
    if m.detail:
        for z in (36.1,36.78,37.46,38.17,38.68):
            m.column(tx,ty,z,2.18,.055,iron,20,cap=False)
    for s in (-1,1):
        for i in range(3):
            x,y = s*(7.6+.96*i),-5.9
            box(x,y,34.8,.88,1.61,1.04,flash)
            m.column(x,y,35.84,.32,.1,iron,8)
        for x in (s*10.8,s*9.8):
            box(x,6.4,34.8,.15,.15,2.35,iron)
            box(x,6.4,35.64,.33,.27,1.37,flash)
        box(s*8,2.3,34.8,.87,3.9,.39,"999089")
