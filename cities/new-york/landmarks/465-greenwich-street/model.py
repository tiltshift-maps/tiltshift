"""Greenwich, Desbrosses and Watts. Axes follow the block."""
from art import brick, glass, metal, room_window

PLACE = dict(name="465 Greenwich Street", at=[-74.00920505, 40.72372709],
             angle=-7.483, group="building", view=[-2, 0, 12, 19.28, 55, 53],
             detail=61, replace=[[0, 0, 3, 3]])

red = brick("b66348")
rust = brick("974833")
stone = "e3d6bc"
iron = metal("302f34")
sash = "302e2d"
roof = "a29a8c"
W, E, N, S = -13.733, 16.95, 28.839, -24.99
R, T = 9.245, 2.513


def escape(m, w, s, extension):
    # Grated landings, front balustrades and alternating flights.
    for i in range(5):
        z = 5.6 + i*3.75
        extra = extension if i in (0, 2) else 0
        span = 4.6 + abs(extra)
        mid = s + extra/2
        w.box(mid, z, span, 1.48, .14, iron, .69)
        w.panel(mid, z+1, span, .095, iron, 1.40)
        n = round(span * (2 if m.detail else .65))
        for k in range(n+1):
            w.panel(mid+(k/n-.5)*(span-.08), z+.11, .075, .93, iron, 1.4)
        for side in (-1, 1):
            x = mid+side*(span/2-.04)
            m.quad(w.pt(x, z+1, 0), w.pt(x, z+1, 1.42),
                   w.pt(x, z+1.09, 1.42), w.pt(x, z+1.09, 0), iron)
        if m.detail:
            w.panel(mid, z+.5, span, .055, iron, 1.42)
        if i == 4:
            break
        dx = 1.68*(-1)**i
        for u in (.4, 1.17):
            for h in (0, .94) if m.detail else (0,):
                m.quad(w.pt(s-dx,z+h,u), w.pt(s+dx,z+3.75+h,u),
                       w.pt(s+dx,z+3.95+h,u), w.pt(s-dx,z+.20+h,u), iron)
        if m.detail:
            for j in range(1, 15):
                x = s+dx*(j/7.5-1)
                a = z+.25*j+.13
                m.quad(w.pt(x-.14,a,.4), w.pt(x+.14,a,.4),
                       w.pt(x+.14,a,1.17), w.pt(x-.14,a,1.17), iron)
                if j%3 == 0:
                    w.panel(x,a-.04,.065,1,iron,1.17)


def street(m, w, groups, count, west=False):
    L = w.length
    pitch = L/groups
    for z, h, depth, color in [(4.56,.64,.32,stone), (5.2,.24,.49,"c5b598"),
                               (20.53,.21,.28,stone), (24.27,.33,.34,rust),
                               (24.6,.16,.57,stone), (25.08,.12,.43,stone)]:
        w.box(L/2,z,L,depth,h,color)
    for g in range(groups):
        center = (g+.5)*pitch
        # Cast iron shop bays alternate with brick service bays on Greenwich.
        solid = west and g in (2,4)
        for k in range(2 if solid else 3):
            b = pitch/(2 if solid else 3)
            x = g*pitch+(k+.5)*b
            if solid:
                w.arch(x,1.72,1.05,2.22,glass("444749"),.07,5)
                continue
            door = (west and g == 1 and k == 2) or (not west and k == 1)
            w.panel(x,.42,b,4.1,"434442",.045)
            w.panel(x, .69 if door else 1.52, b-.33, 3.58 if door else 2.75,
                    room_window("596568", *w.pt(x,1)),.08)
            if m.detail:
                w.panel(x,3.22,b-.24,.13,sash,.11)
                w.panel(x,.67,.095,3.66,sash,.12)
                w.box(x-b/2,.42,.23,.36,4.14,"aca99e")
                w.box(x-b/2,.36,.42,.48,.67,stone)
                w.box(x-b/2,4.14,.46,.46,.36,stone)
        if west and g == 1:
            w.box(center+pitch/3,3.77,2.91,1.45,.21,iron,.65)
        for k in range(count):
            x = center+(k-(count-1)/2)*(pitch-1.1)/count
            for i in range(5):
                z = 5.74+i*3.75
                pane = room_window("41515c", *w.pt(x,z))
                width = 1.19
                if i == 4:
                    w.arch(x,z,width,2.29,pane,.071,6 if m.detail else 3)
                else:
                    w.panel(x,z,width,2.42,pane,.071)
                    if i%2 and m.detail:
                        m.tri(w.pt(x+.595,z+2.42,.071), w.pt(x,z+2.60,.071),
                              w.pt(x-.595,z+2.42,.071),pane)
                if m.detail:
                    w.panel(x,z-.04,1.39,2.54 if i<4 else 1.77,sash,.04)
                    w.panel(x,z+1.14,width,.105,sash,.094)
                    w.panel(x,z,.063,2.18,sash,.106)
                    if i in (0,2):
                        w.panel(x,z+2.5,1.53,.21,rust,.064)
                    if (g*7+k*3+i)%19 == 3:
                        w.box(x,z+.04,.86,.59,.39,"c2bbaa",.22)
                        w.panel(x,z+.11,.71,.22,"736c62",.53)
                if i == 4 and m.detail:
                    for side in (-1,1):
                        w.box(x+side*.26,23.62,.24,.29,.65,red)
        for i in range(4):
            z = 5.74+i*3.75
            w.panel(center,z-.22,pitch-1,.22,stone,.115)
            if m.detail:
                w.panel(center,z+2.85,pitch-1,.145,rust,.056)
        x = g*pitch
        w.box(x,.51,.88,.56,4.05,stone)
        if m.detail:
            w.box(x,5.48,.88,.245,14.5,red)
            for z in (1.22,2.54,3.83,4.35):
                w.box(x,z,.96,.63,.115,"cbb99e")
    for j in range(3 if m.detail else 1):
        w.box(L/2,0,L,1.4-.33*j,.19*(j+1),"656367",.68-.165*j)


def build(m):
    base = [(W,S),(E,S),(E,T),(R,T),(R,N),(W,N)]
    upper = [(W,S),(E,S),(E,-.53),(-3.35,-.53),(-3.35,T),
             (5.84,T),(5.84,19.32),(R,19.32),(R,N),(W,N)]
    m.prism(base,0,8.1,red,cap="756e61")
    m.prism(upper,8.1,25.2,red,cap=roof)
    west, south, north = m.wall(base[5],base[0]), m.wall(*base[:2]), m.wall(*base[4:])
    street(m, west, 6, 4, True)
    street(m, south, 3, 4)
    street(m, north, 3, 3)
    for w, centers in [(west,[(14.1,0),(23,7)]), (south,[(8,0),(17,-3.8),(27,0)])]:
        for x, extension in centers:
            escape(m,w,x,extension)
    for j in (2,3,4,5):
        w = m.wall(upper[j],upper[j+1])
        n = round(w.length/2.52)
        for k in range(n):
            x = (k+.5)*w.length/n
            for z in (9.49,13.24,16.99,20.74):
                w.panel(x,z,1.18,2.22,room_window("52616a",*w.pt(x,z)))
    # Rooftop access structures and separated deck areas.
    m.box(-8.64,-17.15,25.2,2.82,6,3.9,"766559",top="c6bfb0")
    m.box(W+4.51,1.18,25.2,9.02,2.77,4.4,"785b50",top="c1baab")
    m.prism([(3.2,22.05),(6.35,22.05),(6.35,23.5),(R,23.5),
             (R,N),(6.39,N),(6.39,25.68),(3.2,25.68)],25.2,29.1,rust,cap="b7b2a6")
    for a,b in zip(upper[2:8], upper[3:9]):
        wall = m.wall(a,b)
        wall.box(wall.length/2,25.2,wall.length,.22,.32,"92614f",-.11)
    for x,y,b,d,color in [(-2,13,14,7,"947258"),(-8,-6,8,8,"beaa93"),
                           (9,-12,12,22,"bcb29e"),(-1,-12,6,22,"736f67")]:
        m.box(x,y,25.2,b,d,.14,color)
    # Terrace on the north wing, utility run along the eastern roof.
    for y in (10.9, 15.55):
        x = -2
        m.box(x,y,25.34,12,1.15,.45,"695443")
        for j in range(7):
            m.box(x-5.1+j*1.7,y,25.79,1.6,1.1,(.61+.22*(j%3)) if y<12 else .39,"536442")
    for x,y in [(-2,-4),(1,-4),(0,-10),(-1,-15),(-2,4),(2,4),(1,7), (10,-4)]:
        m.box(x,y,25.2,2,2,.52,"807974")
        m.box(x,y,25.72,1.65,1.65,.17,glass("60717b"))
    for y in (-13,-16,-19,-22):
        m.box(6,y,25.34,2.5,2.3,.51,"908980")
        if m.detail:
            m.box(6,y,25.85,1.9,1.7,.14,"777873")
    m.box(12,-21,25.34,4,4,.4,"8b928b")
    if m.detail:
        for x in (10.6,12,13.4):
            m.box(x,-21,25.74,1.19,3.73,.12,glass("556872"))
        for y in (12,12.5,13,13.5,14,14.5):
            m.box(-2,y,25.34,13.8,.065,.035,"795848")
        for x,y,b,d in [(-8.64,-17.15,3,6.18),(7.78,26.42,2.96,4.95)]:
            m.box(x,y,29.1,b,d,.16,"afa798")
        for y in (-19,-18,-17,-16):
            m.box(-10.07,y,25.66,.12,.11,3.31,"594d47")
        for x in (-12,-10.5,-9,-7.5,-6):
            m.box(x,-.23,26.22,1.13,.12,1.47,"574a43")
    for x,y in [(-9,19),(-6,19),(-3,19),(0,19),(6,-7),(6,-10)]:
        m.box(x,y,25.2,2.32,1.8,1.14,"bcb7ab")
        if m.detail:
            m.column(x,y,26.34,.67,.14,iron,8)
    if m.detail:
        for x,y,b,d in [(-8,12,.28,11.5),(3,-13,.25,22),(-3.8,-13,.28,22),(-3.4,17.86,18,.22)]:
            m.box(x,y,25.2,b,d,1,"8f7966")
