"""45W27. Local X runs east along the street, Y into the block."""
from art import ashlar, brick, metal, glass, room_window, rectangle

SE = (7.57785, -13.58319)
NE = (7.57219, 13.58702)
NW = (-7.57849, 13.58250)
SW = (-7.57272, -13.58767)
PLACE = dict(name="45 West 27th Street", group="building",
             at=[-73.98996822, 40.74524339], angle=-29,
             replace=[[0, 0, 3, 3]],
             view=[0, -7, 33, 19.65, 39, -20], frame=350)

stone = ashlar("eadbc1")
buff = brick("d6ac7c")
iron = metal("777d6d")
edge = metal("b1b09a")
dark = metal("383e40")
roof = "bdb9ad"


def build(m):
    m.prism([SW, SE, NE, NW], 0, 44.5, brick("9e735b"), cap=roof)
    # Shallow relief with continuous backing. Every glass panel has a frame.
    def panel(x, z, w, h, paint, out, back=False):
        y = (13.585 + out) * (1 if back else -1)
        a, b = x-w/2, x+w/2
        if back:
            a, b = b, a
        m.quad((a,y,z), (b,y,z), (b,y,z+h), (a,y,z+h), paint)

    def trim(x, z, w, h, paint, depth):
        m.box(x, -13.585-depth/2, z, w, depth+.02, h, paint, bottom=False)

    # Granite jambs, dark service opening, brass pub front and office entrance.
    trim(0, 0, 15.08, 5.75, dark, .05)
    for s in (-1, 1):
        trim(s*7.17, 0, .71, 9.77, ashlar("666562"), .22)
        trim(s*6, .05, 1.57, 4.1, metal("292628"), .12)
        if s > 0:
            panel(6, .18, 1.28, 3.17, glass("49616c"), .153)
            panel(6, 3.5, 1.34, .52, glass("253337"), .153)
    brass = metal("b48d53")
    for x,w in [(-4,2.26), (-1.87,1.05), (-.6,1.1), (.6,1.1), (1.87,1.05), (4,2.26)]:
        panel(x, .06 if abs(x)<1 else .65, w, 3.2 if abs(x)<1 else 2.61,
              room_window("38444a", x, -13.7, .6), .085)
        panel(x, 3.39, w, .65, glass("403d36"), .085)
        if m.detail:
            for t in (-1,1):
                trim(x+t*w/2, .09, .052, 4, brass, .14)
            trim(x, .6, w-.08, .06, brass, .14)
    trim(0, 4.15, 13.63, .37, edge, .23)
    for x in (-6, -4.02,-2.9,-1.65,-.55,.55,1.65,2.9,4.02,6):
        panel(x, 4.58, 1.38 if abs(x)==6 else .94, 1.04, glass("514e47"), .1)
    trim(0, 5.75, 13.64, .73, iron, .2)
    if m.detail:
        for i in range(-5,6):
            x = i*1.17
            m.beam((x,-13.77,6.11),(x,-13.86,6.11),.22,edge,8)
            m.beam((x,-13.84,6.11),(x,-13.9,6.11),.13,iron,8)
    bays = (-4.64, 0, 4.64)
    trim(0, 6.48, 13.65, 3.29, iron, .06)
    for x in bays:
        for dx,w in [(-1.53,.84),(0,1.91),(1.53,.84)]:
            panel(x+dx, 6.61, w, 3.02, room_window("465763",x+dx,-13.7,6.61), .095)
    for x in (-2.32,2.32):
        trim(x,6.49,.48,3.27,iron,.21)
        trim(x,6.83,.23,2.35,edge,.27)
    trim(0,9.77,15.08,.41,iron,.32)
    trim(0,10.18,15.13,.24,stone,.51)

    # Eight loft floors and a two-floor pale crown.
    for x in (-6.96,-2.32,2.32,6.96):
        trim(x,10.42,1.15,26.05,buff,.245)
        trim(x,10.42,.82,1.52,stone,.36)
        trim(x,35.46,1.03,1.01,stone,.38)
        trim(x,37.04,1.13,6.79,stone,.28)
        if m.detail:
            trim(x,12.02,.79,23.36,brick("c99b6c"),.273)
            for dx in (-.24,0,.24):
                for z,h in [(10.85,1.08),(35.55,.82),(37.31,6.16)]:
                    trim(x+dx,z,.12,h,"c4ad91",.42)
    for x in bays:
        trim(x,10.42,3.5,33.41,iron,.067)
        trim(x,10.43,.22,33.39,edge,.17)
        for level in range(10):
            z = 10.42 + 3.255*level if level<8 else 37.04+(level-8)*3.39
            for side in (-1,1):
                u = x+side*.91
                panel(u,z+.09,1.52,2.29,room_window("435770",u,-13.7,z+.09),.102)
                panel(u,z+1.12,1.54,.094,dark,.14)
                if m.detail:
                    for dx in (-.79,.79):
                        trim(u+dx,z+.04,.065,2.4,dark,.146)
                    panel(u,z+2.56,1.49,.43,edge,.114)
                    for j in range(-3,4):
                        panel(u+j*.19,z+2.61,.062,.32,iron,.151)
            if m.detail:
                trim(x,z+2.4,3.46,.105,edge,.2)
                trim(x,z+3.07,3.46,.12,edge,.225)
                trim(x,z+2.24,.34,.19,iron,.235)
    trim(0,36.47,15.1,.57,stone,.49)
    trim(0,43.83,15.1,.43,stone,.34)
    trim(0,44.26,15.14,.28,"f7ead5",.54)
    if m.detail:
        for i in range(-22,23):
            trim(i*.326,43.98,.15,.26,"c8b196",.48)
            trim(i*.326,10.22,.18,.14,iron,.55)
    for i,w in enumerate((5.2,3.47,2.03)):
        trim(0,44.54+i*.22,w,.22,stone,.32)
    m.beam((0,-13.84,44.68),(0,-14.23,44.68),.81,stone,10)
    m.beam((0,-14.2,44.68),(0,-14.3,44.68),.55,iron,10)
    m.beam((0,-14.27,44.68),(0,-14.36,44.68),.38,stone,8)

    for i in range(11):
        z = 6.32+i*3.42
        for x in (-6,-4.05,-1.02,1.02,4.05,6):
            panel(x,z,1.26,2.13,room_window("455262",x,13.62,z),.04,True)
            if m.detail:
                panel(x,z+1.12,1.28,.08,dark,.085,True)
                m.box(x,13.65,z-.12,1.44,.18,.12,"b49a80",bottom=False)
    rooftop(m)


def rooftop(m):
    for s in (-1,1):
        m.box(s*7.43,0,44.5,.24,27.14,.68,"86796a",bottom=False)
        m.box(0,s*13.42,44.5,14.62,.26,.68,"86796a",bottom=False)
    m.box(5.95,-1.28,44.5,3.18,8.04,4.1,dark,top="777875",bottom=False)
    m.box(-5.66,-6.1,44.5,3.2,4.18,3.65,dark,bottom=False)
    for x,y,z in [(0,i,44.5) for i in (-7,-2,3,8)] + [(-5.66,-6.1,48.15),(5.95,-1.28,48.6)]:
        m.box(x,y,z,2.53,2.53,.34,metal("898f90"),bottom=False)
        m.prism(rectangle(x,y,2.48,2.48),z+.34,z+1.13,glass("72939e"),
                roof=rectangle(x,y,.55,.55),cap=edge)
        if m.detail:
            for a,b in ((-1,-1),(-1,1),(1,-1),(1,1)):
                m.beam((x+1.24*a,y+1.24*b,z+.34),(x+.275*a,y+.275*b,z+1.13),.05,edge,4)
    for x,y in [(-4,4),(-4,6.1),(3,-10),(5,-10)]:
        m.box(x,y,44.5,1.48,1.58,.92,"9b9c93",bottom=False)
        if m.detail:
            m.column(x,y,45.42,.54,.09,dark,10)
    # Rear tank on shaft, forward one on open braced trestle.
    x = 5.2
    for y in (5.04,9.64):
        if y>8:
            m.box(x,y,44.5,3.68,3.78,6.02,dark,bottom=False)
        else:
            for s in (-1,1):
                for t in (-1,1):
                    m.box(x+s*1.39,y+t*1.39,44.5,.23,.23,6.02,dark,bottom=False)
                    if m.detail:
                        m.beam((x+s*1.39,y+t*1.39,44.65),(x-s*1.39,y+t*1.39,50.46),.067,dark,4)
                        m.beam((x+s*1.39,y+t*1.39,44.65),(x+s*1.39,y-t*1.39,50.46),.067,dark,4)
        m.box(x,y,50.52,3.94,3.94,.3,dark)
        n = 12 if m.detail else 10
        m.column(x,y,50.82,1.88,3.86,"876551",n)
        m.column(x,y,54.68,1.95,.64,metal("604a41"),n,upper=.11)
        if m.detail:
            for h in (.14,.39,.74,1.3,2.09,2.99,3.73):
                m.column(x,y,50.82+h,1.924,.073,dark,n,cap=False)
