"""Holland House. Block coordinates run toward Fifth and uptown."""
from math import cos, sin, pi
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="Holland House", group="building",
             at=[-73.9869358, 40.74590203], angle=-28.9,
             replace=[[0, 0, 4, 4]], frame=380, view=[13, 0, 21, 19.06, 50, -22])

X, Y = 23.01, 15.17
stone, edge, shade = ashlar("dfd1ba"), "f4e6ce", "ad997f"
copper, verdigris = metal("639581"), metal("8eb7a1")
iron, slate = metal("393b40"), "696769"
roof, back = "d6d2c8", brick("ab8f7b")


def build(m):
    # The deep slot opens south above the lower two storeys.
    outline = [(-X,-Y),(-1.45,-Y),(-1.45,-4.1),(2.84,-4.1),
               (2.84,-Y),(X,-Y),(X,Y),(-X,Y)]
    m.prism([(-X,-Y),(X,-Y),(X,Y),(-X,Y)], 0, 10, stone, slate)
    m.prism(outline, 10, 38.3, back, cap=False)
    # Return dressed stone only along the two public elevations.
    front = m.wall((X,-Y),(X,Y))
    side = m.wall((X,Y),(-X,Y))
    for wall in (front, side):
        wall.panel(wall.length/2, 9.99, wall.length, 28.24, stone, .032)
        street(m, wall, wall is front)

    # West and south service elevations, clear of the light slot.
    for w, count in [(m.wall((-X,Y),(-X,-Y)), 8),
                     (m.wall((-X,-Y),(-1.45,-Y)), 6),
                     (m.wall((2.84,-Y),(X,-Y)), 6),
                     (m.wall((-1.45,-Y),(-1.45,-4.1)), 3),
                     (m.wall((2.84,-4.1),(2.84,-Y)), 3)]:
        for j,z in enumerate([11.2,15.35,19.5,23.75,28,31.8,35.4]):
            for i in range(count):
                if w.length > 25 and i in (2,5):
                    continue
                s = (i+.5)*w.length/count
                h = 1.45 if j == 6 else 2.32
                w.panel(s,z,1.22,h,room_window("49535a",*w.pt(s,z)),.055)
                if m.detail:
                    w.panel(s,z-.14,1.5,.14,shade,.09)
                    w.panel(s,z+h*.55,1.24,.09,iron,.09)

    # Low west return, recessed attic and enclosed well.
    step = [(-X,-Y),(-1.45,-Y),(-1.45,-13.9),(-10.68,-13.9),
            (-10.68,-11.55),(-15.38,-11.55),(-15.38,-13.16),
            (-22.36,-13.16),(-22.36,-.67),(-X,-.67)]
    m.prism(step,38.3,40.1,back,slate)
    high = step[2:][::-1] + [(-1.45,-4.1),(2.84,-4.1),(2.84,-Y),
                             (20.9,-Y),(20.9,13.52),(-X,13.52)]
    well = [(-2.89,.08),(-2.89,3.82),(9.1,3.82),(9.1,.08)]
    m.cap(outline,38.3,roof,[well])
    m.cap(well[::-1],38.1,slate)
    m.sides(high,38.3,high,43.3,ashlar("bcb5a9"))
    m.cap(high,43.3,roof,[well])
    m.sides(well,38.1,well,43.3,slate)
    for wall,n in [(m.wall((20.9,-Y),(20.9,13.52)),16),
                   (m.wall((20.9,13.52),(-X,13.52)),20)]:
        for i in range(n):
            s = (i+.5)*wall.length/n
            pane(m,wall,s,39.25,1.13,2.81)
        wall.box(wall.length/2,43.08,wall.length,.22,.22,iron)
    plant(m)


def pane(m,w,s,z,b,h,d=.09,tint=None):
    tint = tint or room_window("425463",*w.pt(s,z))
    w.panel(s,z,b,h,tint,d)
    if m.detail:
        w.panel(s,z+h*.53,b,.09,iron,d+.045)
        for sign in (-1,1):
            w.panel(s+sign*(b/2+.045),z,.09,h,shade,d)
        w.panel(s,z-.12,b+.26,.12,edge,d+.06)


def arch(m,w,s,z,r,h,tint):
    n = 10 if m.detail else 6
    w.arch(s,z,2*r,h,tint,.12,n)
    if m.detail:
        for i in range(n):
            def arc(k,dr):
                a = pi*k/n
                return w.pt(s+(r+dr)*cos(a),z+h-r+(r+dr)*sin(a),.21)
            m.quad(arc(i,0),arc(i,.21),arc(i+1,.21),arc(i+1,0),edge)
        w.panel(s,z+h-r,2*r,.095,iron,.18)
        w.panel(s,z,.095,h,iron,.175)
        w.panel(s,z+h-.12,.29,.46,shade,.27)


def street(m,w,fifth):
    L = w.length
    # Faceted oriels on Fifth, flatter paired lights down the cross street.
    if fifth:
        major = [2.85,9.9,L-9.9,L-2.85]
        minor = [6.39,14.02,L-14.02,L-6.39]
    else:
        major = [2.92+i*(L-5.84)/6 for i in range(7)]
        minor = [(a+b)/2 for a,b in zip(major,major[1:])]

    for z,h,depth,color in [(9.95,.34,.32,shade),(10.29,.37,.52,edge),
                            (22.57,.33,.43,edge),(26.94,.55,.28,shade),
                            (27.49,.18,.37,edge),(34.72,.22,.32,edge),
                            (36.83,.23,.42,copper),(37.06,.58,.55,verdigris),
                            (37.64,.27,1.06,copper),(37.91,.22,1.25,verdigris),
                            (38.13,.66,.23,shade),(38.79,.18,.36,copper)]:
        w.box(L/2,z,L,depth+.06,h,color,(depth-.06)/2)
    if m.detail:
        for j in range(round(L/1.03)):
            s = L*(j+.5)/round(L/1.03)
            w.box(s,37.11,.32,.53,.53,verdigris,.635)
            w.panel(s,27.05,.55,.28,stone,.33)
        for j in range(round(L/.44)):
            w.panel(L*(j+.5)/round(L/.44),10.04,.18,.21,edge,.36)

    for s in major:
        for dx in (-.92,.92):
            pane(m,w,s+dx,6.26,1.37,3.02)
        if fifth:
            pts = [w.xy(s+x,d) for x,d in
                   [(-2.04,.01),(-1.05,.77),(1.05,.77),(2.04,.01)]]
            m.prism(pts,10.68,23.38,stone,edge,bottom=True)
            for i,(a,b) in enumerate(zip(pts,pts[1:])):
                face = m.wall(a,b)
                u = face.length/2
                for z in (10.93,15.04,19.15):
                    pane(m,face,u,z,face.length-.37,2.99,.07,
                         room_window("415463",*w.pt(s,z)))
                    if m.detail and z < 19:
                        face.panel(u,z+3.17,face.length-.24,.62,shade,.05)
                        face.panel(u,z+3.27,face.length-.47,.42,stone,.1)
                if m.detail:
                    face.box(u,22.26,face.length,.24,.26,edge,.065)
                    for k in range(4):
                        face.panel((k+.5)*face.length/4,22.75,.18,.35,slate,.08)
        else:
            for z in (10.93,15.04,19.15):
                for dx in (-.76,.76):
                    pane(m,w,s+dx,z,1.26,2.94)
                if m.detail and z < 19:
                    w.panel(s,z+3.12,2.78,.64,shade,.1)
                    w.panel(s,z+3.22,2.49,.44,stone,.15)
        arch(m,w,s,23.35,1.7 if fifth else 1.47,3.21,
             room_window("344657",*w.pt(s,23.35)))
        for z in (27.91,31.58):
            tint = room_window("425568",*w.pt(s,z))
            if z > 31:
                arch(m,w,s,z,.83,2.61,tint)
            else:
                pane(m,w,s,z,1.63,2.76,.11,tint)
            for dx in (-1.38,1.38):
                pane(m,w,s+dx,z,.53,2.07 if z>31 else 2.76,.1,tint)
            if m.detail:
                w.panel(s,z-.38,3.63,.2,edge,.2)
                for dx in (-.99,.99):
                    w.panel(s+dx,z,.16,2.71,edge,.19)

    for s in minor:
        for z,h in [(6.26,3.02),(10.93,2.9),(15.04,2.9),(19.15,2.9),
                    (23.53,2.43),(27.91,2.52),(31.58,2.04)]:
            pane(m,w,s,z,1.23,h)
            if m.detail:
                w.box(s,z-.23,1.65,.27,.13,edge,.12)
    for i in range(16 if fifth else 20):
        s = L*(i+.5)/(16 if fifth else 20)
        pane(m,w,s,35.13,1.02,1.42)
    shops(m,w,major,minor,fifth)


def shops(m,w,major,minor,fifth):
    L = w.length
    w.box(L/2,0,L,.12,.46,iron,.02)
    if fifth:
        bays = [(5.72,9.87),(20.39,3.97),(26.97,4.45)]
        s = L/2
        w.panel(s,.32,4.1,5.11,iron,.13)
        for dx in (-.74,.74):
            w.panel(s+dx,.6,1.38,3.96,glass("524e49"),.19)
            w.panel(s+dx,.62,1.38,.25,metal("bd955b"),.23)
        for dx in (-2.26,2.26):
            w.box(s+dx,.01,.46,.66,5.66,edge,.29)
        w.box(s,4.86,4.4,.43,.89,shade,.25)
        w.box(s,5.75,5.46,.85,.28,edge,.39)
        for j in range(4):
            w.box(s,j*.16,4.05,1.19-j*.21,.16,stone,.71-j*.105)
    else:
        bays = [(s,3.86) for s in major]
        for s in minor:
            w.arch(s,.19,1.37,3.94,glass("343133"),.12,6)
    for s,b in bays:
        w.panel(s,.12,b,5.41,iron,.11)
        n = 5 if b>5 else 2
        for j in range(n):
            x = s+b*((j+.5)/n-.5)
            w.panel(x,.48,b/n-.21,4.24,room_window("32464d",*w.pt(x,.48)),.17)
            if m.detail:
                w.panel(x,3.74,b/n-.21,.12,iron,.23)
        w.box(s,5.36,b+.12,.38,.19,iron,.17)


def plant(m):
    m.box(-18.66,.04,43.3,6.85,25.9,.11,slate)
    for x,y,b in [(7.5,11.3,26.5),(11.8,-9.1,17.5)]:
        m.box(x,y,43.3,b,3.9,.09,"b9b6b0")
    for x,y in [(-10.6,6.9),(-6.1,-6.3)]:
        m.box(x,y,43.3,4.58,2.14,.38,iron)
        m.box(x,y,43.68,4.28,1.9,.14,glass("839496"))
        if m.detail:
            for i in range(6):
                m.box(x-1.85+.74*i,y,43.82,.09,1.95,.08,edge)
    for x,y in [(11,1.18),(13.4,1.18),(15.8,1.18),(-10,1.6),(-7,1.6)]:
        m.box(x,y,43.3,2.09,2.35,1.11,"938d82",top="bbb8af")
        m.column(x,y,44.41,.72,.13,iron,10)
    # Continuous drum support and enclosed bottom under the curb.
    x,y = -15.17, 3.34
    m.box(x,y,43.24,3.36,3.36,.55,iron)
    m.column(x,y,43.79,1.62,2.32,"896f55",16)
    for z in (43.79,44.69,45.91):
        m.column(x,y,z,1.66,.1,iron,16)
    m.column(x,y,46.11,1.67,.3,metal("b4afa4"),16,upper=.15)
