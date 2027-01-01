"""The Hoxton. Local X runs from North 10th toward North 9th."""
from art import brick, clear_glass, glass, metal, room_window, warm

PLACE = dict(name="The Hoxton, Williamsburg", at=[-73.9587469, 40.72075992],
             group="building", angle=-129.2, replace=[[0, 0, 3, 3]],
             view=[0, 0, 16, 18.65, 63, 105])

# Clockwise from the courtyard return. Rear of the low wing meets tile 27.
BASE = [(10.085,-7.634), (10.346,-14.441), (-.131,-14.379),
        (-.229,-11), (-12.296,-10.919), (-12.183,-13.795),
        (-31.973,-13.817), (-32.058,-.105), (-26.493,-.173),
        (-26.522,5.416), (-.544,5.35), (-.703,15.957),
        (28.246,15.966), (28.539,1.636), (22.766,-.763), (22.953,-7.811)]


def build(m):
    sand = brick("b9947b")
    iron, zinc = metal("292b31"), metal("515259")
    trim, roof = metal("96989a"), "a59e91"
    box = m.box
    m.prism(BASE[::-1], 0, 5.45, sand, cap=roof)

    def edge(i):
        return m.wall(BASE[i], BASE[i-1])

    def shop(w, s, width, n, z=.19, h=3.67):
        w.panel(s, z-.09, width+.23, h+.27, iron)
        for i in range(n):
            u = s + width*((i+.5)/n-.5)
            w.panel(u, z, width/n-.09, h, room_window("47616a", *w.pt(u,z)), .09)
        if m.detail:
            w.panel(s,z+h*.71,width,.09,iron,.15)
            w.box(s,z+h+.1,width+.35,.35,.15,iron,.14)
            w.box(s,z-.12,width+.3,.28,.1,trim,.11)

    for i, n in [(6,4),(7,3)]:
        w = edge(i)
        for j in range(n):
            shop(w,w.length*(j+1)/(n+1),1.72,1,.32,3.13)
    shop(edge(4),6,11.45,8)
    shop(edge(2),5.85,4.16,4,.14,3.18)
    shop(edge(1),3.38,5.47,4)
    shop(edge(0),6.5,10.6,6)
    shop(edge(13),6.8,8,4)
    shop(edge(10),13,17,7)
    for i in (1,2,3,4,5,6,7,8,13,14,15,0):
        w = edge(i)
        w.box(w.length/2,5.42,w.length,.19,.13,zinc)
    # Suspended canopy, light boxes, paired planters and entry pulls.
    box(5.7,-15.46,3.68,6.48,2.43,.24,iron)
    for x in (2.9,8.5):
        box(x,-14.6,1.99,.27,.39,1.15,warm("ffe6bc"))
        if m.detail:
            m.beam((x,-16.58,3.91),(x,-14.38,4.78),.035,iron)
            box(x,-15.08,0,.76,.76,.62,"725042")
            m.column(x,-15.08,.62,.43,.79,"526440",7)
    if m.detail:
        for x in (5.57,5.88):
            box(x,-14.67,.79,.055,.09,.84,trim)
    # Skylight and parapet on the North 10th terrace.
    box(-21,-11.2,5.45,5,2.75,.41,zinc)
    for j in range(4):
        box(-22.8+1.2*j,-11.2,5.86,1.12,2.55,.06,glass("73988d"))
    for i in (6,7):
        w = edge(i)
        w.box(w.length/2,5.49,w.length,.07,.89,clear_glass("90a9ad"))
        w.box(w.length/2,6.38,w.length,.1,.07,zinc)
    # Recessed intermediate level and the open southern end under the slab.
    box(-8,-1.27,5.45,36,12.86,3.04,sand)
    w = m.wall((-26,-7.7),(10,-7.7))
    for i in range(5):
        shop(w,4.2+6.96*i,4.67,3,5.69,2.39)
    box(16.27,.51,5.45,12.54,9.26,3.04,zinc)
    shop(m.wall((10,-4.12),(22.54,-4.12)),6.27,11.7,6,5.7,2.33)
    for x in (19.9,20.51):
        m.beam((20.2,-8,0),(x+(x-20.2)*2,-9,8.52),.28,iron,4)
    if m.detail:
        # Patio tables under the projecting rooms and light over the doors.
        for x in (12.4,15.4,18.4):
            for y in (-9.1,-11.7):
                box(x,y,0,.17,.17,.76,iron)
                box(x,y,.76,1.5,.85,.09,"c29668")
                for side in (-1,1):
                    box(x+.93*side,y,0,.35,.56,.53,"835a46")
                    box(x+1.11*side,y,.53,.09,.56,.43,zinc)
        for x in (4.1,5.7,7.3):
            m.light(x,-15.91,3.45,3.6,"ffc480",True)
        for x in (13,16,19):
            box(x,-7.96,3.96,2.72,.84,.13,"dfd2ba")
            m.light(x,-8.18,3.7,3.2,"ffcb94",True)
    for i in range(6):
        box(23.46+.78*i,-6.36,0,.78,10.3,.36*(i+1),"a08470")
    box(17,-13.6,0,13,.08,1.11,clear_glass("778890"))
    box(17,-13.6,1.11,13,.11,.09,iron)
    if m.detail:
        for i in range(11):
            box(10.5+1.3*i,-13.6,0,.07,.1,1.11,iron)

    # Seven floors in the projecting metal frame, with alternating handed sash.
    box(-2,-2.5,8.48,49,15.6,22.12,zinc)
    box(-2,-2.5,8.35,49.22,15.84,.34,iron)
    box(-2,-2.5,30.5,49.26,15.88,.22,iron)
    for x in (-26.5,22.5):
        box(x,-2.5,8.72,.21,.49,21.78,iron)
        if m.detail:
            for j in range(1,7):
                box(x,-2.5,9+j*2.97,.09,15.6,.052,iron)
    for w,n in [(m.wall((-26.5,-10.3),(22.5,-10.3)),15),
                (m.wall((22.5,5.3),(-26.5,5.3)),10)]:
        for s in (.41,48.59):
            w.box(s,8.74,.82,.37,21.68,iron,.15)
            w.box(s,9.08,.12,.28,20.97,trim,.27)
        for floor in range(7):
            z = 9.27+floor*2.97
            w.box(24.5,z-.18,47.5,.37,.16,iron,.14)
            for j in range(n):
                s = 1+47*(j+.5)/n
                pane = room_window(("5a7e89","83a2a7","426371","6a8991")[(floor*3+j*7+j//3)%4], *w.pt(s,z))
                w.panel(s,z,2.24,2.39,pane,.068)
                if m.detail:
                    side = (-1)**j
                    w.panel(s,z-.07,2.42,2.54,iron,.021)
                    w.panel(s+side*.47,z,.085,2.39,iron,.135)
                    w.panel(s+side*.81,z+.99,.62,.081,iron,.135)
                    w.panel(s-side*.98,z,.17,2.39,"bac2b8",.12)
        if m.detail:
            for j in range(118):
                w.panel(.28+.414*j,8.71,.13,.4,iron,.06)
                w.panel(.28+.414*j,30.02,.13,.45,iron,.06)

    # Windbreak and narrow rooftop dining room with a segmented canopy.
    box(-2,-9.95,30.72,48.7,.09,1.04,clear_glass("87aeba"))
    box(-2,-9.95,31.76,48.7,.1,.07,trim)
    box(-1,-5.45,30.72,40,5.6,2.98,zinc)
    w = m.wall((-21,-8.25),(19,-8.25))
    w.row(30,30.8,2.53,1.26,lambda i: room_window("405461",*w.pt((i+.5)*40/30,30.8)))
    box(-1,-5.45,33.7,40.36,5.97,.21,iron)
    if not m.detail:
        box(-1,-5.45,33.91,39.9,5.68,.09,glass("73858b"))
    for i in range(20 if m.detail else 0):
        box(-20+2*i,-5.45,33.91,1.91,5.68,.09,glass("73858b"))
    box(-10,1,30.72,23,7,3.42,sand)
    # Cluster small equipment around the larger round exhaust.
    for x,y,w,d,h in [(-18,.7,5,4.6,1.06), (-12,1.7,5,3,.85),
                      (-7,-.6,3.3,2.5,1.32), (-2,.6,4,4,1.13),
                      (6,.4,5.8,3.3,1.24), (12,2.6,6.8,2.5,1.05),
                      (17,-.8,4,2.2,1.91), (20,3,2,2,1.4)]:
        z = 34.14 if x<0 else 30.72
        box(x,y,z,w,d,h,"92928e",bottom=False)
        seat = z+h
        if m.detail:
            box(x,y,seat,w+.08,d+.08,.09,"b8b8b1",bottom=False)
            seat += .09
            box(x,y-d/2,z+.15,w*.83,.08,h*.61,zinc)
        # Each stack starts on its own housing, including the close-view lid.
        fans = {-2: [(-2,.6,1.54)], -18: [(-16.8,.5,.81),(-19,.5,.81)],
                17: [(17,-.8,.82)]}
        for fx,fy,r in fans.get(x, ()):
            m.column(fx,fy,seat,r,.2,iron,10)
            if m.detail:
                m.column(fx,fy,seat+.2,r*.76,.08,trim,10)
                m.column(fx,fy,seat+.28,r*.29,.1,zinc,8)
        if m.detail and x == 6:
            for j in range(4):
                box(4.5+j,0,seat,.7,1.91,.17,iron,bottom=False)
    if m.detail:
        # One continuous elbow between the two units, on roof-mounted sleepers.
        duct = [(8.85,-1.39),(14.525,-1.39),(14.525,1.4),
                (13.875,1.4),(13.875,-.71),(8.85,-.71)]
        m.prism(duct,31.12,31.65,trim,bottom=True)
        for x in (9.45,11.8,14.2):
            box(x,-1.05,30.72,.26,.58,.4,zinc,top=False,bottom=False)
        box(14.2,.8,30.72,.56,.26,.4,zinc,top=False,bottom=False)
        box(18,2.98,30.72,1.55,1.6,.84,zinc,bottom=False)
    for y in (-2.56,4.56):
        box(-10,y,34.14,23.2,.11,2.44,clear_glass("444044"))
        for z in (34.18,36.44):
            box(-10,y,z,23.2,.17,.14,iron)
        for i in range(37 if m.detail else 6):
            box(-21.5+i*23/(36 if m.detail else 5),y,34.14,.13,.24,2.44,zinc)
    for x in (-21.5,1.5):
        box(x,1,34.14,.1,7.16,2.44,clear_glass("444044"))
        box(x,1,36.44,.16,7.16,.14,iron)
