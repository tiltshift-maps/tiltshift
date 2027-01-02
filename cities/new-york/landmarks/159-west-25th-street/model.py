from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="159 West 25th Street", at=[-73.99394632, 40.74529777],
             group="building", angle=-28.980487, replace=[[0, 0, 4, 4]],
             view=[0, -12.8, 18, 19.38, 26, 29], frame=360)

X, Y = 11.411, 12.988
stone = ashlar("e6dfcf")
buff = brick("998574")
iron = metal("433d39")
limestone = "d4c7b3"
steel = metal("565959")


def street(m):
    f = m.wall((-X, -Y), (X, -Y))
    bays = [X + i*5.55 for i in (-1.5, -.5, .5, 1.5)]

    def ledge(z, h, depth, color):
        f.box(X, z, 22.8, depth, h, color, depth/2)

    def lights(s, z, w, h, count, transom):
        assert w/count > .36 and .2 < transom < h-.2
        f.panel(s, z, w, h, iron, .04)
        for i in range(count):
            q = s + ((i+.5)/count-.5)*w
            pane = room_window(("617581", "546571", "74858a")[(i+int(z))%3], *f.pt(q, z))
            f.panel(q, z+.09, w/count-.16, h-.18, pane, .08)
            if m.detail and i:
                f.box(q-w/count/2, z, .105, .14, h, iron, .1)
        if m.detail:
            f.box(s, z+h-transom, w, .13, .08, iron, .095)

    # Double-height shop glazing between the end piers and the two inner piers.
    for j, s in enumerate(bays):
        lights(s, 5.26, 4.75, 3.14, 4, .72)
        lights(s, 9.16, 4.46, 3.05, 4, .83)
        if j != 3:
            lights(s, .37, 5.55 if j==1 else 5.15, 4.46, 4, 1.37)
    for s in (.42, X-5.55, X+5.55, 2*X-.42):
        f.box(s, 0, .82, .32, 1.24, "918479", .16)
        f.box(s, 1.24, .78, .27, 7.29, stone, .135)
        if m.detail:
            f.box(s, 1.24, .86, .36, .12, limestone, .18)
    s = bays[-1]
    lights(s, .4, 4.68, 4.43, 4, 1.42)
    f.box(s, 0, 2.43, .23, 2.93, iron, .115)
    for dx in (-.58, .58):
        f.panel(s+dx, .14, 1.08, 2.68, glass("749299"), .26)
        if m.detail:
            f.box(s+dx*.24, .81, .05, .13, 1.39, metal("d1b485"), .31)
    f.box(s, 2.93, 2.46, .26, .51, iron, .13)
    f.box(X+5.55, 3.7, .19, 1, 3.66, metal("2c475f"), .74)
    for z, h, d, c in [(4.83,.43,.21,iron),(8.43,.43,.38,limestone),
                       (8.86,.15,.51,stone),(12.37,.24,.39,"ab987e"),
                       (12.61,.19,.54,limestone),(39.69,.23,.43,limestone),
                       (39.92,.19,.52,stone),(47.73,.27,.26,stone)]:
        ledge(z,h,d,c)

    for j in range(5):
        s = X+(j-2)*5.55
        width = .6 if j in (0,4) else 1.03
        f.box(s,12.8,width,.24,26.89,buff,.12)
        if m.detail:
            f.box(s,12.8,width,.31,.54,limestone,.155)
            f.box(s,39.21,width,.35,.48,limestone,.175)
        f.box(s,40.11,width,.19,7.62,stone,.095)
        if m.detail:
            f.box(s,45.92,width*.69,.27,.94,limestone,.135)
    for row in range(9):
        crown = row >= 7
        z = 40.49+(row-7)*3.68 if crown else 13.14+row*3.83
        for s in bays:
            lights(s,z,4.32,2.71 if crown else 2.84,3,1.24)
            f.box(s,z-.12,4.45,.25,.12,limestone,.125)
            if row in (6,8):
                continue
            f.box(s,z+2.89,4.42,.26,.24,stone,.13)
            if m.detail:
                # Round bosses in the recessed brick spandrels.
                center = z+3.4
                m.beam(f.pt(s,center),f.pt(s,center,.24),.32,limestone,10)
                m.beam(f.pt(s,center,.24),f.pt(s,center,.25),.32,stone,10,.01)
                m.beam(f.pt(s,center,.25),f.pt(s,center,.29),.2,"aa9682",10,.01)
    if m.detail:
        for i in range(62):
            f.box(.43+i*.36,12.43,.19,.16,.16,stone,.43)


def tank(m,x,y,base,r,h,color,cap):
    n = 16 if m.detail else 10
    m.box(x,y,base,2*r,2*r,.25,steel)
    m.column(x,y,base+.25,r,h,color,n,cap=False)
    if m.detail:
        for t in (.08,.26,.68,.91):
            m.column(x,y,base+.25+t*h,r+.046,.07,iron,n)
    m.column(x,y,base+.25+h,r+.1,.62,cap,n,upper=.11)


def roof(m):
    # Terrace tiles on the front part of the membrane.
    m.box(-1.2,-7.74,48,19.8,9.9,.09,"dcd3c1")
    for i in range(18):
        for j in range(9):
            if (i+j)%2:
                x,y = -11.1+1.1*i,-12.69+1.1*j
                m.quad((x,y,48.12),(x+1.1,y,48.12),(x+1.1,y+1.1,48.12),(x,y+1.1,48.12),"978b82")
    for x in (-11.26,11.26):
        m.box(x,0,48,.29,25.96,.72,limestone)
    for y in (-12.84,12.84):
        m.box(0,y,48,22.23,.29,.91,stone)
    m.box(9.89,-.65,48,3.02,9.26,2.9,brick("927968"),top="807b74")
    m.box(2.55,3.44,48,3.46,10.9,4,brick("856855"),top="706a64")
    tank(m,2.55,.42,52,2.14,4.3,"926344","c08955")
    for dx in (-1.1,1.1):
        for dy in (-1.1,1.1):
            m.box(7+dx,1.7+dy,48,.21,.21,3.45,steel)
        if m.detail:
            for dy in (-1.1,1.1):
                m.beam((7+dx,1.7+dy,48),(7+dx,1.7-dy,51.45),.077,steel,4)
    tank(m,7,1.7,51.45,1.63,3.16,metal("969893"),"cbccc1")
    for x,y in [(-9,0),(-9,3),(-5,1),(-5,4),(-4.1,6.4)]:
        m.box(x,y,48,1.64,1.88,1.18,metal("b7b8ac"))
        if m.detail:
            m.column(x,y,49.18,.64,.11,steel,10)
            m.column(x,y,49.29,.2,.08,"94958c",8)
    if m.detail:
        for x in (2.55,9.89):
            m.box(x,-1.98 if x<4 else -5.35,48.1,1.32,.15,2.12,steel)


def build(m):
    for lo,hi,paint in [(0,12.8,stone),(12.8,40.11,buff),(40.11,48,stone)]:
        m.box(0,0,lo,2*X,2*Y,hi-lo,paint,top="b5ab9c" if hi==48 else False,bottom=False)
    street(m)
    back = m.wall((X,Y),(-X,Y))
    west = m.wall((-X,Y),(-X,-Y))
    for wall, count, span in [(back,10,22.82),(west,8,20.96)]:
        for floor in range(2 if wall is west else 4,12):
            z = 9.39+3.83*(floor-2)
            for j in range(count):
                s = (j+.5)*span/count
                wall.panel(s,z,1.42,2.46,room_window("596971",*wall.pt(s,z)),.05)
                if m.detail:
                    wall.panel(s,z+1.26,1.42,.1,iron,.09)
                    wall.box(s,z-.13,1.63,.18,.13,limestone,.09)
    roof(m)
