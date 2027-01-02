"""Silk Exchange. Local +X runs along Broome toward Broadway."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="Silk Exchange Building (Haggin Building)",
             at=[-74.00037183, 40.72189798], angle=-32.926534,
             group="building", replace=[[0, 0, 2, 2]],
             view=[17, 2, 23, 18.68, 52, -75], frame=340)

stone, light, recess = "dcc7ac", "f4e2c7", "957763"
copper, patina = metal("365854"), metal("619184")
iron = metal("36504d")
roof = "cdcac0"
L, D = 30.4, 4.69
groups = [3, 1, 3, 2, 3, 1, 3, 1, 3, 2, 3, 1, 3]


def build(m):
    corners = [(-L,-D), (L,-D), (L,D), (-L,D)]
    m.prism(corners, 0, 48.4, brick("decbb1"), "998e82")
    for i, wall in enumerate(m.walls(corners)):
        elevation(m, wall, i)
    crown(m)
    escape(m)


def elevation(m, w, side):
    rear = side == 0
    long = side in (0, 2)
    mid = w.length/2
    # Rusticated base, belt over the third floor, attic bed moulding.
    for z, h, depth, tint in [(8.45,.57,.31,stone), (12.33,.38,.43,light),
                              (38.35,.41,.39,light), (45.97,.32,.38,stone),
                              (46.29,1.77,.32,copper), (48.06,.34,1.02,patina)]:
        if rear and z < 22:
            continue
        w.box(mid,z,w.length,depth+.04,h,tint,depth/2-.02)
        if m.detail:
            w.box(mid,z-.12,w.length-.04,depth+.10,.12,
                  copper if z>46 else recess,depth/2)
    counts = groups if long else [3]
    gap = 1.13 if long else 1.95
    pitch = (w.length-(len(counts)+1)*gap)/sum(counts)
    x = gap
    for j, n in enumerate(counts):
        span = n*pitch
        centre = x+span/2
        # Large thermal windows alternate with square heads and oculi.
        fan = n == 3 and (not long or j in (0,6,12))
        if fan:
            for width, tint, depth in [(span+.33, recess,.05),(span+.18,light,.09),
                                       (span,room_window("45606b",*w.pt(centre,35)),.13)]:
                if m.detail or depth>.1:
                    w.arch(centre,35,width,3.02,tint,depth,12 if m.detail else 6)
            for sign in (-1,1):
                w.panel(centre+sign*span/6,35,.16,2.78,stone,.17)
            if m.detail:
                w.box(centre,37.85,.36,.32,.47,stone,.13)
        elif n == 1:
            for radius, tint, offset in [(.82,light,.07),(.65,glass("34494e"),.10)]:
                if m.detail or offset>.08:
                    seg = 12 if m.detail else 7
                    for k in range(seg):
                        def edge(l):
                            a = 2*pi*l/seg
                            return w.pt(centre+radius*cos(a),36.55+radius*sin(a),offset)
                        m.tri(w.pt(centre,36.55,offset),edge(k),edge(k+1),tint)
        if not rear:
            entry = (not long or j == 6)
            w.panel(centre,.12,span,8.25,iron,.045)
            if entry:
                w.box(centre,4.31,span+.21,.63,.24,copper,.28)
            if m.detail:
                for z in (4.65,4.95,5.25):
                    w.panel(centre,z,span-.08,.07,patina,.10)
        for k in range(n):
            s = x+(k+.5)*pitch
            width = pitch-.26
            if not rear:
                for z,h in [(.24,4.0),(5.58,2.69)]:
                    w.panel(s,z,pitch-.14,h,room_window("547674",*w.pt(s,z)),.09)
                if m.detail:
                    w.panel(s,3.27,pitch-.11,.12,iron,.14)
                    if entry and k==n//2:
                        w.panel(s,.24,.09,3.05,iron,.16)
                        w.box(s+.16,1.15,.07,.21,.72,patina,.13)
            for level,z in enumerate([9.38,13,16.65,20.30,23.95,27.60,31.25,35,39.06,42.64]):
                if (rear and (z<22 or (3<=j<=9 and z<27))) or (level==7 and (fan or n==1)):
                    continue
                h = 2.67 if level==9 else 2.31
                b = width-.22 if level==0 else width
                pane = room_window(("445966","516975","415561")[(k+j+level)%3],*w.pt(s,z))
                if level == 9:
                    if m.detail:
                        w.arch(s,z-.08,b+.24,h+.29,recess,.036,8)
                    w.arch(s,z,b,h,pane,.076,7 if m.detail else 4)
                else:
                    if m.detail:
                        w.panel(s,z-.06,b+.14,h+.17,"745f50",.035)
                    w.panel(s,z,b,h,pane,.07)
                if m.detail:
                    w.panel(s,z+1.11,b,.075,iron,.105)
                    if level in (0,7,9):
                        w.box(s,z-.14,b+.16,.24,.125,light,.075)
                    else:
                        w.panel(s,z-.14,b+.16,.125,light,.105)
                    if level in (1,3,5,8):
                        w.panel(s,z+h+.21,b,.77,recess,.047)
                        w.panel(s,z+h+.29,b-.15,.61,"b4987c",.083)
                        w.box(s,z+h+.37,.39,.19,.43,stone,.065)
                    if k and level in (1,8):
                        w.box(s-pitch/2,z-.15,.14,.22,7 if level==8 else 20.98,stone,.08)
            if m.detail:
                w.box(s,46.36,.28,.87,1.58,patina,.4)
                w.box(s,47.46,.43,.96,.42,copper,.45)
        x += span+gap
    # Giant order piers and relief panels.
    x = gap/2
    for j in range(len(counts)+1):
        start = 26.5 if rear else 12.71
        if not rear:
            w.panel(x,0,gap,8.45,stone,.08)
        w.panel(x,start,gap-.12,32.7-start,stone,.12)
        w.panel(x,39,gap-.26,6.53,"ab8c72",.09)
        if m.detail:
            w.box(x,start,gap-.17,.28,32.7-start,stone,.105)
            w.box(x,32.7,gap+.13,.53,.69,"b89676",.235)
            w.box(x,33.39,gap+.38,.64,.24,light,.28)
            for sign in (-1,1):
                w.box(x+sign*(gap/2-.17),39,.13,.32,6.62,light,.12)
                w.box(x+sign*.22,46.32,.29,.89,1.65,patina,.41)
            for z in (39.35,40.6,41.85,43.1,44.35):
                w.panel(x,z,gap-.48,1.04,stone,.14)
                w.box(x,z+.25,.38,.31,.53,"b49478",.135)
        if j<len(counts):
            x += gap+counts[j]*pitch


def crown(m):
    # Upper roof recedes behind the copper lip. South stair/elevator room.
    m.box(-11.5,0,48.4,37.8,8.64,2.7,"bca992",top=roof)
    m.prism([(-4.32,-D),(2.68,-D),(2.68,.28),(-3.58,.28)],51.1,56.6,
            "b9aa98","e1ded5")
    for x in (-2.7,-1.6,-.5):
        m.box(x,.33,53.3,.81,.17,1.39,iron)
        if m.detail:
            for k in range(5):
                m.box(x,.42,53.4+.24*k,.82,.13,.07,patina)
    for x in (-22,-11):
        m.box(x,0,51.1,4.8,1.53,.3,copper,top=glass("668086"))
        if m.detail:
            for i in range(6):
                m.box(x-2+i*.8,0,51.4,.08,1.54,.08,stone)
    for x,y,z in [(13,-1,48.4),(20,-2,48.4),(-26,-2,51.1),(-8,2,51.1)]:
        m.box(x,y,z,2.25,1.45,.82,"9a9388",top="e2dfd4")
        if m.detail:
            m.column(x,y,z+.82,.53,.13,iron,10)
    for y in (-4.49,4.49):
        m.box(18.9,y,48.4,22.96,.23,.43,stone)
    # Timber tank and steel trestle.
    x = -15.9
    for a in (-1,1):
        for b in (-1,1):
            m.box(x+a*.93,b*.93,51.1,.19,.19,1.07,iron)
    m.box(x,0,52.17,3.1,3.1,.24,iron)
    m.column(x,0,52.41,1.48,3.41,"9e7853",12)
    m.column(x,0,55.82,1.48,.78,"746457",12,upper=.06)
    if m.detail:
        for z in (52.56,53.34,54.12,54.9,55.68):
            m.column(x,0,z,1.51,.08,iron,12,cap=False)


def escape(m):
    w = m.wall((L,D),(-L,D))
    rail = metal("9b8b75")
    for i,z in enumerate((5.4,9.18,12.9,16.55,20.2,23.85,27.5,31.15,34.87,38.94,42.5)):
        w.box(8.43,z-.14,3.03,1.36,.14,rail,.65)
        for dx in (-1.45,0,1.45):
            m.wire(w.pt(8.43+dx,z-.05,1.27),w.pt(8.43+dx,z+.94,1.27),.046,rail)
        m.wire(w.pt(6.98,z+.94,1.27),w.pt(9.88,z+.94,1.27),.05,rail)
        if m.detail:
            for k in range(1,14):
                s = 6.98+k*2.9/14
                m.wire(w.pt(s,z,1.27),w.pt(s,z+.94,1.27),.021,rail)
            for s in (6.98,9.88):
                m.wire(w.pt(s,z+.94,0),w.pt(s,z+.94,1.27),.04,rail)
    for s in (7.34,7.95):
        m.wire(w.pt(s,2,.89),w.pt(s,43,.89),.054,rail)
    if m.detail:
        for i in range(119):
            z = 2+.34*i
            m.wire(w.pt(7.34,z,.89),w.pt(7.95,z,.89),.029,rail)
