"""Bridgeview Dumbo, facing Adams on the long west side."""
from art import brick, glass, metal, room_window

PLACE = dict(name="Bridgeview Dumbo", at=[-73.98831675, 40.7021197],
             angle=-2.62, group="building", replace=[[0, 0, 2, 2]],
             view=[0, 2, 42, 18.02, 40, 138], detail=52)

# Street grid in local metres, beginning at the southwest party corner.
BASE = [(-13.865,-30.120), (12.903,-30.119), (15.618,-30.119),
        (15.618,-28.489), (16.495,-28.489), (16.440,-9.732),
        (12.870,-9.800), (12.810,26.707), (6.488,32.518), (-13.872,32.517)]
CLAY = brick("a96750")
IVORY = "f2dfbc"
INK = metal("303139")
ZINC = metal("646971")
DECK = "c5c1b6"


def rail(m, w, start, end, z, depth, returns=True):
    assert end > start and depth > 0
    def post(x, d):
        m.wire(w.pt(x,z,d), w.pt(x,z+.98,d), .039, INK)
    post(start, depth)
    post(end, depth)
    if m.detail:
        count = int((end-start)/.38)
        for i in range(1,count):
            post(start+(end-start)*i/count, depth)
    m.wire(w.pt(start,z+.98,depth), w.pt(end,z+.98,depth), .045, INK)
    if returns:
        for x in (start,end):
            m.wire(w.pt(x,z+.98,depth), w.pt(x,z+.98,0), .04, INK)


def landing(m, w, s, z, width, depth, corner=0):
    a, b = s-width/2, s+width/2
    if m.detail:
        w.box(s,z,width,depth,.18,DECK,depth/2)
    else:
        h = z+.18
        m.quad(w.pt(a,h),w.pt(a,h,depth),w.pt(b,h,depth),w.pt(b,h),DECK)
        w.panel(s,z,width,.18,DECK,depth)
    rail(m,w,a+.04,b-.04,z+.18,depth-.04,not corner)
    if corner:
        end = a+.04 if corner==1 else b-.04
        m.wire(w.pt(end,z+1.16,depth-.04),w.pt(end,z+1.16,0),.04,INK)


def podium(m, w, n, adams=False, front=False):
    pitch = w.length/n
    width = pitch-.87
    assert width > 1.6
    for j in range(n):
        s = (j+.5)*pitch
        loggia = (adams and j%2 == 1) or (front and j == 1)
        lobby = adams and j == 7
        w.panel(s,.1,width+.5,5.58,IVORY,.06)
        w.panel(s,.12,width,5.29,glass("344955"),.11)
        w.panel(s,6,width+.42,15.07,IVORY,.06)
        w.panel(s,6.2,width,14.67,"382f30" if loggia else INK,.11)
        if m.detail:
            for k in range(1,5):
                w.panel(s+width*(k/5-.5),.12,.09,5.29,INK,.16)
            for z in (2.6,3.45):
                w.panel(s,z,width,.12,INK,.18)
            if adams or front:
                for x in (s-width/2-.12,s+width/2+.12):
                    w.box(x,.08,.2,.34,5.38,IVORY,.15)
        if lobby or (adams and j == 5):
            w.panel(s,.05,2.34,2.9,INK,.21)
            for dx in (-.54,.54):
                w.panel(s+dx,.13,.98,2.47,glass("725e49"),.25)
            if lobby:
                w.box(s,3.14,3.8,.9,.17,INK,.39)
        for i in range(5):
            z = 6.23+i*2.93
            for sign in (-1,1):
                x = s+sign*width*.255
                w.panel(x,z+.15,width*(.29 if loggia else .405),2.55,
                        room_window("35404b" if loggia else "526572",*w.pt(x,z)),.17)
                if m.detail and not loggia:
                    w.panel(x,z+1.86,width*.405,.075,INK,.21)
            if loggia:
                if m.detail:
                    w.box(s,z,width,.39,.17,ZINC,.18)
                else:
                    w.panel(s,z,width,.17,ZINC,.36)
                rail(m,w,s-width/2,s+width/2,z+.17,.32)
        if m.detail:
            w.box(s,21.25,pitch-.04,.29,.13,IVORY,.09)


def arcade(m, w, n, stacks, north=False, east=False):
    pitch = w.length/n
    width = pitch-.86
    assert 1.4 < width < 3
    for j in range(n):
        s = (j+.5)*pitch
        if m.detail:
            w.panel(s,21.68,width+.29,6.15,IVORY,.055)
        w.panel(s,21.82,width,5.88,INK,.1)
        for i in range(2):
            z = 22+i*2.94
            w.panel(s,z,width-.13,2.55,room_window("50636b",*w.pt(s,z)),.15)
        w.panel(s,28,width,50.6,INK,.055)
        if m.detail:
            for x in (s-width/2-.11,s+width/2+.11):
                w.box(x,28,.18,.24,50.62,brick("b47759"),.09)
        for i in range(16):
            z = 28+i*3.25
            tint = room_window("40515d",*w.pt(s,z))
            if i == 15:
                w.arch(s,z+.23,width,2.92,tint,.115,10 if m.detail else 3)
                if j:
                    w.panel(j*pitch,z+1.96,pitch-width-.16,.55,IVORY,.09)
            else:
                w.panel(s,z+.23,width,2.36,tint,.115)
            if m.detail:
                for x in (s-width*.22,s+width*.22):
                    w.panel(x,z+.23,.072,2.33 if i<15 else 1.83,INK,.16)
                for dz in (.83,1.89):
                    w.panel(s,z+dz,width,.07,INK,.18)
            if j in stacks:
                edge = (north or east and j==n-1 or not east and j==0)
                if north:
                    # Wrap past each corner to meet the side slab.
                    sign = -1 if j == 0 else 1
                    landing(m,w,s+sign*.815,z,pitch+1.63,1.63)
                elif edge:
                    landing(m,w,s,z,pitch,1.63,1 if east else -1)
                else:
                    landing(m,w,s,z,width+.17,1.36)
    w.box(w.length/2,80,w.length,.45,.41,IVORY,.13)


def crown(m):
    # Two penthouse levels and an open north terrace behind a framed screen.
    m.box(1,-1.6,80.41,16,53,3.22,ZINC,top=DECK,bottom=False)
    m.box(1,-5.4,83.63,16,45.4,3.22,ZINC,top="d9d7cc",bottom=False)
    for a,b,n in [((-7,24.9),(-7,-28.1),16),((9,-28.1),(9,24.9),16),
                  ((9,24.9),(-7,24.9),4)]:
        w = m.wall(a,b)
        for i in range(2):
            if i:
                if n == 4:
                    w = m.wall((9,17.3),(-7,17.3))
                else:
                    n = 14
                    w = m.wall((-7,17.3),b) if a[0]<0 else m.wall(a,(9,17.3))
            pitch = w.length/n
            for j in range(n):
                x,z = (j+.5)*pitch,80.65+3.18*i
                w.panel(x,z,pitch-.33,2.69,room_window("568081",*w.pt(x,z)),.08)
                if m.detail:
                    w.panel(x+.5,z,.09,2.69,"bab9ad",.14)
    for a,b in [((-7,17.3),(-7,24.9)),((-7,24.9),(9,24.9)),((9,24.9),(9,17.3))]:
        w = m.wall(a,b)
        for j in range(4):
            rail(m,w,j*w.length/4,(j+1)*w.length/4,83.63,.03,False)
    for x in (-6.88,8.88):
        m.box(x,21.1,86.46,.24,7.6,.39,ZINC)
    for x in (-6.88,-2.94,1,4.94,8.88):
        m.box(x,24.78,83.63,.24,.24,3.22,ZINC)
    m.box(1,24.78,86.65,16,.24,.2,ZINC)
    for x,y,b,d,h in [(1,-10,5.5,14,5.5044),(1,14.6,12.9,5,3.12),
                      (4,9.5,2.5,5,1.8),(-1,-23,2.4,4,2.13)]:
        floor = 86.85
        m.box(x,y,floor,b,d,h,ZINC,top="e4dfd1",bottom=False)
        if m.detail:
            for off in (.24,.58,.92):
                m.box(x,y,floor+h-off,b+.14,d+.14,.09,"949591",bottom=False)
    for x,y,b,d in [(6.11,-16,3.6,12),(4.9,-24,6.4,3.6)]:
        m.box(x,y,86.85,b,d,.98,"777974",bottom=False)
        if m.detail:
            for j in range(int(b)):
                for k in range(int(d)):
                    m.column(x-b/2+j+.63,y-d/2+k+.5,87.83,.35,.14,INK,6)


def build(m):
    m.prism(BASE,0,21.5,CLAY,cap=DECK)
    walls = m.walls(BASE)
    podium(m,walls[9],9,adams=True)
    podium(m,walls[8],3,front=True)
    for idx,n in [(4,3),(6,6),(7,1)]:
        podium(m,walls[idx],n)
    # Long slab is flush at the shared south wall.
    m.box(1,-1.2,21.5,20,57.84,58.91,CLAY,top=DECK,bottom=False)
    west = m.wall((-9,27.72),(-9,-30.12))
    east = m.wall((11,-30.12),(11,27.72))
    north = m.wall((11,27.72),(-9,27.72))
    arcade(m,west,17,{0,3,4,7,8,11,12,16})
    arcade(m,east,17,{2,3,13,14,16},east=True)
    arcade(m,north,6,{0,5},north=True)
    for w in (west,east,north):
        for i in range(8):
            rail(m,w,i*w.length/8,(i+1)*w.length/8,80.41,.04,False)
    crown(m)
