"""Zeckendorf Towers. Street axes, with the park on the left."""
from art import brick, glass, metal, room_window

PLACE = dict(name="Zeckendorf Towers", at=[-73.98921496, 40.73465165],
             group="building", angle=-28.94, replace=[[0, 0, 6, 6]],
             view=[2, 0, 44, 17.93, 49, 98], detail=125)

clay = brick("af6046")
base = brick("994f3d")
stone = "d3b89a"
frame = metal("39454b")
deck = "94877e"
S, N, L, R = -33.38, 29.60, -34.91, 56.90
outline = [(L,S),(R,S),(R,N),(-72.21,29.59),(-72.20,22.48)]


def homes(m, wall, count, start, end, alternating=False):
    pitch = wall.length / count
    for i in range(count):
        s = (i+.5)*pitch
        width = pitch*(.38 if alternating and i%2 == 0 else .68)
        if not m.detail:
            wall.panel(s, 23.35+start*2.81, width, (end-start)*2.81-.85,
                       glass("40535d"), .047)
        for floor in range(start, end):
            z = 23.35 + floor*2.81
            pane = room_window("435967", *wall.pt(s,z))
            if m.detail or pane.kind == 67:
                wall.panel(s,z,width,1.96,pane,.09)
            if m.detail:
                wall.panel(s,z-.15,width+.14,.16,frame,.11)
                if width > 2:
                    wall.panel(s,z,.085,1.96,frame,.14)
                if floor == 21:
                    m.tri(wall.pt(s-width/2,z+1.96,.09),wall.pt(s+width/2,z+1.96,.09),
                          wall.pt(s,z+2.42,.09),pane)


def shops(m,w,n,entrance):
    span = w.length/n
    for j in range(n):
        s = span*(j+.5)
        door = j == entrance
        width = span*.84
        w.panel(s,.12,width,4.6,glass("29414b"),.08)
        if not m.detail and not door:
            w.panel(s,3.65,width+.3,.52,frame,.16)
        else:
            w.box(s,3.65,width+.3,2.7 if door else .58,.52,frame,.85 if door else .2)
        if door:
            for side in (-1,1):
                w.box(s+side*width/2,0,.48,.66,6.45,stone,.23)
            w.box(s,6.1,width+.48,.62,.48,stone,.22)
        if m.detail:
            m.tri(w.pt(s-width/2,4.72,.08),w.pt(s+width/2,4.72,.08),
                  w.pt(s,5.83,.08),glass("47646a"))
            for t in (-.25,0,.25):
                w.panel(s+t*width,0,.13,3.65,frame,.15)
        for k in range(4):
            z = 6.8+k*4.06
            p = room_window("65818a",*w.pt(s,z))
            w.panel(s,z,width,2.15,p,.09)
            if k == 3:
                m.tri(w.pt(s-width*.36,z+2.15,.08),w.pt(s+width*.36,z+2.15,.08),
                      w.pt(s,z+3.28,.08),p)
            if m.detail:
                w.panel(s,z-.13,width+.17,.14,stone,.11)
                for t in (-.25,0,.25):
                    w.panel(s+t*width,z,.105,2.15,frame,.14)


def crown(m,x,y):
    m.box(x,y,84.6,15.46,14.9,5,clay,top=deck,bottom=False)
    if m.detail:
        for side in (-1,1):
            m.box(x,y+side*7.32,89.6,15.46,.26,.42,stone,bottom=False)
            m.box(x+side*7.60,y,89.6,.26,14.38,.42,stone,bottom=False)
    peak = (x,y,99.9)
    points = [(x+i*5.7,y+j*5.7,92.5) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
    for a,b in zip(points,points[1:]+points[:1]):
        m.tri(a,b,peak,metal("b2c5ca"))
        m.box(a[0],a[1],89.6,.45,.45,2.9,frame,bottom=False)
        if m.detail:
            mid = tuple((v+w)/2 for v,w in zip(a,b))
            m.beam(a,b,.16,frame,4)
            m.beam(a,peak,.115,frame,4)
            for corner in (a,b):
                m.beam(mid,tuple((v+w)/2 for v,w in zip(corner,peak)),.10,frame,4)


def tower(m,x,y,dx,dy):
    # Dimensions run from the street corner towards the common garden.
    depth = 19.45 if dy == 1 else 18.6

    def point(u,v):
        return x+dx*u,y+dy*v

    def tier(ring,h):
        pts = [point(*p) for p in ring]
        m.prism(pts if dx*dy>0 else pts[::-1],22.8,h,clay,deck)

    def face(a,b,n,lo,hi,alt=False):
        p,q = point(*a),point(*b)
        homes(m,m.wall(p,q) if dx*dy>0 else m.wall(q,p),n,lo,hi,alt)

    tier([(0,0),(3.7,0),(3.7,4),(0,4)],43)
    tier([(3.7,0),(22.9,0),(22.9,depth),(0,depth),(0,4),(3.7,4)],84.6)
    wing = [(22.9,0),(34,0),(34,3.8),(37.45,3.8),(37.45,12),
            (34,12),(34,15.7),(30.3,15.7),(30.3,depth),(22.9,depth)]
    tier(wing,61.9)
    face((0,0),(3.7,0),1,0,7)
    face((0,4),(0,0),1,2 if dx>0 else 0,7)
    face((3.7,0),(22.9,0),5,0,22)
    face((0,depth),(0,4),5,2 if dx>0 else 0,22,True)
    face((3.7,4),(3.7,0),1,7,22)
    face((0,4),(3.7,4),1,7,22)
    face((22.9,depth),(0,depth),6,2,22,True)
    face((22.9,0),(22.9,depth),5,14,22,True)
    for i in range(1,len(wing)):
        face(wing[i-1],wing[i],[3,1,1,2,1,1,1,1,2][i-1],2,14)
    face((22.9,0),(34,0),3,0,2)
    crown(m,*point(11.45,depth-7.45))
    if m.detail:
        for u,v,w,d in [(13.3,.13,19.2,.26),(.13,(depth+4)/2,.26,depth-4),
                        (22.77,depth/2,.26,depth),(11.45,depth-.13,22.4,.26)]:
            m.box(*point(u,v),84.6,w,d,.55,clay,top=stone,bottom=False)
    m.box(*point(28,7),61.9,6,9,1.35,"a89d91",bottom=False)
    if m.detail:
        for v in (4,7,10):
            m.column(*point(28,v),63.25,1.17,.35,frame,8)
        for v in (6,10,14):
            m.box(*point(32,v),61.9,1.3,2,.8,"d6cdc1")


def build(m):
    m.prism(outline,0,22.8,base,"797853")
    for w,n,entry in zip(m.walls(outline),(14,10,20,1,10),(-1,5,-1,-1,5)):
        shops(m,w,n,entry)

    west = [(L,S),(L,-13.93),(-31.55,-13.93),(-22.12,-5.29),
            (-22.12,11),(L,11),(L,N),outline[3],outline[4]]
    m.prism(west,22.8,28.6,clay,deck)
    for w,n in zip(m.walls(west)[-3:],(10,2,19)):
        homes(m,w,n,0,2)
        w.box(w.length/2,28.6,w.length,.24,.4,stone)
    skylight = [(-42.47,-3.48),(-32.18,3.35),(-43.34,20.04),(-53.63,13.21)]
    m.prism(skylight,28.6,30.3,frame,glass("617b83"))
    if m.detail:
        w = m.walls(skylight)[1]
        for i in range(5):
            w.box(2+i*4,30.3,.15,12.3,.17,stone,-6.15)

        for cx,cy in [(-45,11),(-40,4)]:
            corners = [(cx+u,cy+v,30.3) for u,v in [(-2,-2),(2,-2),(2,2),(-2,2)]]
            for a,b in zip(corners,corners[1:]+corners[:1]):
                m.tri(a,b,(cx,cy,31.8),glass("829fa5"))

    for x,dx in ((L,1),(R,-1)):
        for y,dy in ((S,1),(N,-1)):
            tower(m,x,y,dx,dy)

    # The inward steps leave a wider opening along each street.
    for y,dy,h in ((S,1,29.1),(N,-1,29.4)):
        gap = [(L+34,y),(R-34,y),(R-34,y+3.8*dy),(R-37.45,y+3.8*dy),
               (R-37.45,y+12*dy),(L+37.45,y+12*dy),(L+37.45,y+3.8*dy),(L+34,y+3.8*dy)]
        ring = gap if dy>0 else gap[::-1]
        m.prism(ring,22.8,h,clay,deck)
        homes(m,m.walls(ring)[0 if dy>0 else 6],6,0,2)
    for x,dx in ((L,1),(R,-1)):
        notch = [(x+dx*u,N-v) for u,v in [(30.3,18.6),(30.3,15.7),(34,15.7),
                 (34,12),(39.555,12),(39.555,18.6)]]
        m.prism(notch if dx>0 else notch[::-1],22.8,26.2,clay,deck)
    m.box(10.995,14.3,22.8,12.7,6.6,6.6,base,top=False,bottom=False)
    m.box(10.995,15.4,29.4,12.7,8.8,7.5,base,top=deck,bottom=False)
    m.box(49.1,-1.465,22.8,9.5,24.93,6.4,clay,top=deck,bottom=False)
    m.box(55.375,-1.465,22.8,3.05,24.93,1,clay,bottom=False)
    homes(m,m.wall((53.85,-13.93),(53.85,11)),7,1,2)
    for x in (-14,-2,10,22,34):
        m.box(x,-1,22.8,10,17,.28,"646d46",bottom=False)
    if m.detail:
        for x in (7,11,15):
            m.box(x,16,36.9,3,5,1.2,"b3aca2")
        for x in (-10,2,14):
            m.box(x,-7,23.08,3,3,.35,glass("70848a"))
