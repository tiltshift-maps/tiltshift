"""Park Avenue South at East 18th. Local x follows the cross street."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="215 Park Avenue South", at=[-73.98826704, 40.73680802],
             angle=-28.973, group="building", view=[0, 0, 40, 18.37, 48, 143],
             detail=90, replace=[[0, 0, 4, 4]])

stone = ashlar("d7c5ab")
trim = "eedec4"
shade = "aa9278"
copper = metal("42776c")
bronze = metal("284944")
iron = metal("353b3d")
roof = "938e84"
rear = brick("956e5c")
plan = [(-27.05,-12.20), (8.60,-12.19), (8.60,-4.60), (13.54,-4.60),
        (13.55,-14.04), (26.92,-14.04), (26.92,12.21), (-27.05,12.20)]
upper = [plan[0], (1.85,-12.19), (1.85,-6.64), (8.60,-6.64)] + plan[2:]


def pane(w, s, z):
    return room_window("435560", *w.pt(s, z))


def oriel(m, w, s):
    # Canted copper cheeks and a broad central sash.
    p = [w.xy(s-1.78,.08), w.xy(s-1.02,.83),
         w.xy(s+1.02,.83), w.xy(s+1.78,.08)]
    m.prism(p, 63.95, 79.55, bronze, copper, bottom=True)
    for i in range(4):
        z = 64.55 + i*3.78
        paint = pane(w, s, z)
        for a,b in zip(p, p[1:]):
            face = m.wall(a,b)
            mid = face.length/2
            face.panel(mid,z,face.length-.14,2.68,paint,.06)
            if m.detail:
                face.panel(mid,z-.51,face.length-.12,.36,copper,.07)
                face.panel(mid,z+1.65,face.length,.09,bronze,.1)
                face.panel(mid,z-.14,face.length,.13,"80a590",.12)
    if m.detail:
        for a in p:
            m.column(*a,64,.115,15.6,copper,6)


def front(m, w, avenue):
    n = 5 if avenue else 11
    step = (w.length-.9)/n
    mid = w.length/2
    w.panel(mid,0,w.length,14.7,stone,.05)
    w.panel(mid,14.7,w.length,45.6,brick("c8b79f"),.05)
    w.panel(mid,60.3,w.length,20.1,stone,.05)
    for z,h,d,t in [(14.55,.36,.44,trim),(18.42,.25,.28,trim),
                    (60.05,.34,.35,trim),(63.58,.47,.55,trim),
                    (79.35,.56,.52,trim),(80.05,.7,1.28,bronze),
                    (80.75,1.96,1.13,copper),(82.71,.59,1.42,copper)]:
        w.box(mid,z,w.length+d,d+.14,h,t,d/2)
    if m.detail:
        for z,d,t in [(5.65,.22,trim),(14.33,.28,shade),(18.28,.21,shade),
                      (60.39,.24,shade),(63.33,.32,shade),(79.91,.85,shade),
                      (81.02,1.26,"77a08e"),(82.45,1.2,bronze)]:
            w.box(mid,z,w.length+d,d+.1,.14,t,d/2)
    for j in range(n):
        s = .45+(j+.5)*step
        end = j in (0,n-1)
        width = 1.72 if end and avenue else 3.48
        door = avenue and j==n-1
        w.panel(s,.12,3.45 if door else 3.85,4.6,iron,.1)
        w.panel(s,.23 if door or (avenue and j==0) else .68,3.25,3.48,pane(w,s,.5),.16)
        if not (avenue and j==0) and (avenue or j>=4):
            tint = bronze if door else "bb3941"
            a,b = s-1.98,s+1.98
            m.quad(w.pt(a,3.21,1.53),w.pt(b,3.21,1.53),
                   w.pt(b,4.16,.12),w.pt(a,4.16,.12),tint)
            w.panel(s,2.96,3.96,.25,tint,1.53)
        if m.detail:
            for x in (-.82,.82):
                w.panel(s+x,.14,.11,4.47,iron,.21)
            w.box(s,5.33,3.8,.26,.24,trim,.14)
            if avenue and j==0:
                for x in (-1.68,1.68):
                    w.box(s+x,0,.4,.45,5.48,trim,.26)
                    w.box(s+x,4.68,.62,.75,.6,shade,.38)
        for z in (6.23,10.65):
            w.panel(s,z,width,3.23,pane(w,s,z),.1)
            if m.detail:
                w.panel(s,z,.12,3.23,iron,.15)
                w.panel(s,z+2.45,width,.12,iron,.16)
                w.box(s,z-.17,width+.26,.24,.17,trim,.14)
        # Paired bays between single end windows on the avenue.
        offsets = [0] if end and avenue else [-1.04,1.04]
        for x in offsets:
            for i in range(13):
                z = 15.48+i*3.75
                u = s+x
                h = 2.38 if i<12 else 2.08
                w.panel(u,z,1.65,h,pane(w,u,z),.1)
                if m.detail:
                    w.panel(u,z,.075,h,iron,.15)
                    w.panel(u,z+1.28,1.66,.085,iron,.16)
                    w.panel(u,z+h,1.85,.22,shade,.12)
                    w.panel(u,z-.15,1.91,.15,trim,.14)
        if end:
            for i in range(4):
                z = 64.55+i*3.78
                for x in offsets:
                    w.panel(s+x,z,1.6,2.56,pane(w,s+x,z),.12)
                w.panel(s,z-.24,width+.3,.23,trim,.2)
        else:
            oriel(m,w,s)
    for j in range(n+1):
        u = .45+j*step
        w.box(u,79.1,.8,1.15,1.61,trim,.56)
        if m.detail:
            w.box(u,60.42,.87,.23,2.88,trim,.15)
            w.panel(u,60.92,.63,1.51,shade,.31)
            w.panel(u,61.18,.43,.98,stone,.35)
            w.box(u,78.53,.53,.72,.64,stone,.39)
            w.box(u,80.32,1.1,1.45,.34,stone,.7)
            w.box(u,14,.38,.45,.56,trim,.27)
            if j<n:
                for k in range(1,6):
                    w.box(u+k*step/6,79.79,.26,.85,.4,trim,.47)


def build(m):
    m.prism(plan,0,60.6,rear,roof)
    m.prism(upper,60.6,80.4,rear,roof)
    front(m,m.wall(plan[6],plan[7]),False)
    front(m,m.wall(plan[7],plan[0]),True)
    for i,count in [(0,10),(2,2),(3,1),(4,2),(5,3),(6,5),(7,9)]:
        w = m.wall(upper[i],upper[i+1])
        for j in range(count):
            s = w.length*(j+.5)/count
            for f in range(15):
                z = 23+3.75*f
                if i in (2,3) and z<61:
                    continue
                w.panel(s,z,1.37,2.29,pane(w,s,z),.07)
                if m.detail:
                    w.panel(s,z+1.19,1.4,.09,iron,.12)
                    w.panel(s,z-.15,1.63,.15,"c5987e",.14)
        w.box(w.length/2,80.4,w.length,.23,.54,shade,-.13)
    # Registered roof houses and the high street parapet.
    m.box(-.06,11.52,80.4,53.96,1.36,2.9,stone)
    m.box(-26.57,-.68,80.4,.94,23.03,2.9,stone)
    m.box(26.04,9.02,80.4,1.75,3.62,2.9,stone)
    m.prism([(-15,-12.19),(-3.15,-12.19),(-3.15,-8.41),(-6.9,-8.41),
             (-6.9,-6.13),(-8.9,-6.13),(-8.9,-5.11),(-12.95,-5.11),
             (-12.95,-6.32),(-15,-6.32)],80.4,83.2,"706c67","595b59")
    m.prism([(19,-.78),(23.81,-.78),(23.81,-5.83),(26.92,-5.83),
             (26.92,5.6),(19,5.6)],80.4,83.6,"777875","b3b5ac")
    m.box(-.64,2.51,80.4,8.42,6.8,3.8,"777471")
    for x,y,z,r,t in [(-.6,2.5,84.2,2.18,"9e9282"),(10.4,2,80.4,1.87,"b78f65")]:
        if z<84:
            for dx in (-1,1):
                for dy in (-1,1):
                    m.box(x+dx,y+dy,z,.25,.25,3.8,iron)
        m.column(x,y,84.17,r,4.4,t,12)
        m.column(x,y,88.57,r+.19,1.08,"898077",12,.12)
        if m.detail:
            for h in (84.48,86.7,88.23):
                m.column(x,y,h,r+.05,.12,iron,12)
    if m.detail:
        for x,y in [(-18,3),(-13,1),(-8,2),(-6,-3),(4,1),(16,2),(18,-5),(21,-5)]:
            m.box(x,y,80.4,1.45,2.08,.4,"686965")
            m.box(x,y,80.8,1.1,1.76,.12,glass("738687"))
        for i in range(9):
            m.box(-22+i*5.45,10.6,80.4,1.8,.57,2.97,trim)
