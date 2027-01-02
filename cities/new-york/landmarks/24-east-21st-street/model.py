"""Infinity Flats, looking across East 21st toward the former Gramercy Building."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="Infinity Flats", group="building", angle=-28.93285,
             at=[-73.98901915, 40.73937522], replace=[[0, 0, 2, 2]],
             frame=320, view=[.1, 11.7, 16, 19.55, 27, -162])

# East edge follows the encoded party wall until the adjoining rear corner.
RING = [(-7.201, -15.767), (6.750, -15.767), (6.770, -3.639),
        (6.736, 14.801), (-7.975, 14.801), (-7.975, .662),
        (-2.607, .662), (-2.607, -7.304), (-7.201, -7.304)]
STONE = ashlar("ebdfcc")
TRIM = "fff0d7"
SHADE = "b9a58b"
IRON = metal("393941")
BAYS = [(3, 3, 3.93), (7.355, 2, 2.59), (11.71, 3, 3.93)]


def street(m, f):
    c = f.length / 2
    def band(z, h, d, color):
        f.box(c, z, f.length-.04, d+.02, h, color, d/2-.01)

    def curve(s, z, w, rise, h, out, color):
        # Shallow segmental head, with a narrow visible soffit.
        n = 12 if m.detail else 6
        def point(i, dh, depth):
            t = 2*i/n-1
            return f.pt(s+t*w/2, z+rise*(1-t*t)+dh, depth)
        for i in range(n):
            m.quad(point(i,0,out), point(i+1,0,out),
                   point(i+1,h,out), point(i,h,out), color)
            if m.detail:
                m.quad(point(i,0,.04), point(i+1,0,.04),
                       point(i+1,0,out), point(i,0,out), SHADE)

    # Granite feet, rusticated limestone piers and storefront transoms.
    f.panel(c, 0, f.length, 10.88, STONE, .015)
    for s,w in [(.49,.91),(5.53,1.10),(9.18,1.10),(14.22,.91)]:
        f.box(s,0,w,.26,1.24,"605957",.08)
        f.box(s,1.24,w,.29,.13,TRIM,.09)
        if m.detail:
            for j in range(11):
                f.box(s,1.37+j*.54,w,.155,.51,STONE,.066)
        f.box(s,7.31,w,.32,.15,TRIM,.12)
    for s,n,w in BAYS:
        center = n == 2
        width = 2.04 if center else w
        height = 3.41 if center else 4.06
        f.box(s,0,width,.13,height,IRON,.045)
        div = 2 if center else 3
        for j in range(div):
            x = s+width*((j+.5)/div-.5)
            f.panel(x,.09,width/div-.115,2.51,
                    room_window("486273", *f.pt(x,.09)),.13)
            f.panel(x,2.74,width/div-.115,height-2.86 if center else .88,glass("607680"),.13)
        if not center:
            f.box(s,3.64,w,.21,.29,IRON,.11)
            if m.detail:
                f.box(s,3.94,w,.28,.09,"655f59",.12)
    for sign in (-1,1):
        s = c+sign*1.31
        f.box(s,2.54,.29,.38,.75,SHADE,.18)
        f.box(s,3.11,.42,.48,.24,STONE,.23)
        if m.detail:
            f.box(c+sign*.12,.68,.048,.11,1.42,metal("d2c5a3"),.18)
            f.box(s,2.63,.19,.45,.18,TRIM,.21)
    f.box(c,3.35,3.24,.55,.17,TRIM,.26)
    curve(c,3.52,3.18,.63,.145,.46,TRIM)
    f.box(c,3.88,.33,.54,.43,STONE,.245)

    band(7.46,.58,.22,STONE)
    band(8.04,.16,.36,TRIM)
    if m.detail:
        for j in range(17):
            f.box(.32+j*.878,7.49,.13,.14,.48,SHADE,.237)
        for j in range(4):
            for pier in (.49,5.53,9.18,14.22):
                f.panel(pier,8.41+.55*j,.88,.033,SHADE,.03)
    # Paired centre lights flanked by triples. Each sash keeps its occupancy.
    for floor,z,h in [(2,4.18,2.94),(3,8.32,1.94),
                      (4,11.39,2.06),(5,14.46,2.06),(6,17.53,2.06),
                      (7,20.60,2.06),(8,23.96,1.89),(9,26.91,1.95)]:
        for s,n,w in BAYS:
            f.panel(s,z,w,h,IRON,.065)
            for j in range(n):
                x = s+w*((j+.5)/n-.5)
                pane = room_window("60778a", *f.pt(x,z))
                pw = w/n-(.18 if floor == 3 else .116)
                f.panel(x,z+.08,pw,h-.08 if floor==3 else h-.16,pane,.09)
                if floor == 3:
                    lift = .24 if abs(x-s)<.75 else .11
                    f.panel(x,z+h,pw,lift,pane,.09)
                if m.detail:
                    f.panel(x,z+h*(.8 if floor==2 else .51),pw,.068,IRON,.115)
                    if j:
                        f.box(x-w/n/2,z,.098,.15,h,STONE if floor==3 else IRON,.08)
            f.box(s,z-.095,w+.15,.26,.105,SHADE,.103)
            if floor == 3:
                curve(s,z+h,w+.42,.32,.14,.22,TRIM)
                f.box(s,10.44,.34,.31,.39,TRIM,.14)
            elif 4 <= floor <= 7:
                f.box(s,z+h,w+.11,.21,.19,STONE,.09)
                if m.detail:
                    f.box(s,z+h+.12,.32,.27,.18,TRIM,.13)
            elif floor == 8:
                f.box(s,25.92,w,.22,.76,STONE,.084)
                curve(s,26.02,w*.54,.32,.11,.21,SHADE)
                f.box(s,26.06,.57,.32,.29,TRIM,.14)

    band(23.12,.23,.27,STONE)
    band(23.35,.19,.46,TRIM)
    for s in (.52,5.53,9.18,14.19):
        f.box(s,23.54,.89,.22,5.32,brick("b59974"),.09)
        if m.detail:
            for j in range(10):
                f.box(s,23.64+.49*j,.84,.105,.34,"cbb18c",.224)
        f.box(s,28.49,.96,.39,.37,STONE,.15)
        f.box(s,28.27,.34,.42,.32,TRIM,.19)
    band(28.96,.32,.29,SHADE)
    band(29.28,.36,.42,STONE)
    band(29.64,.23,.75,TRIM)
    band(29.87,.31,.59,"d4c1a4")
    if m.detail:
        for i in range(34):
            f.box(.25+i*.43,29.31,.16,.28,.31,TRIM,.475)


def roof(m):
    z = 30.18
    for i,wall in enumerate(m.walls(RING)):
        # End the cross pieces at the inside of each longitudinal curb.
        length = wall.length
        if i in (0, 3):
            length -= .32
        elif i in (5, 7):
            length -= .16
        offset = {5:.08, 7:-.08}.get(i,0)
        wall.box(wall.length/2+offset,z,length,.16,.44,"b4a89a",-.08)
    # Front terrace with a dogleg service core and a narrow glazed monitor.
    for x,y,w,d,h in [(-5.46,6.1,3.6,4.3,2.72),(-.69,6.45,5.94,3.6,2.26),
                      (-4.86,2.8,4.8,2.3,2.38),(-4.8,-12.45,3.94,5.5,1.2),
                      (1.69,-13,7.16,4.22,1.55)]:
        m.box(x,y,z,w,d,h,"ada59c",top="eee8dc",bottom=False)
    m.box(-.88,1.19,z,2.05,5.9,.61,"625f5a",top=glass("465969"),bottom=False)
    if m.detail:
        for i in range(7):
            m.box(-.88,-1.54+i*.91,z+.61,2.05,.066,.067,"d6cfc2")
    for x in (.66,2.4,4.14):
        m.box(x,-5.31,z,1.42,8.28,.33,"686561",bottom=False)
        for i in range(5):
            y = -8.52+1.6*i
            m.box(x,y,z+.33,1.22,1.26,.81,"bab7af")
            if m.detail:
                m.column(x,y,z+1.14,.446,.073,metal("52575a"),10)
    m.box(5.65,2.64,z,1.01,8.8,.7,"d0cac1",bottom=False)


def build(m):
    m.prism(RING,0,30.18,brick("a96f59"),cap="918b81")
    front = m.wall(RING[3],RING[4])
    front.panel(front.length/2,10.88,front.length,19.3,brick("cdb38c"),.015)
    street(m,front)
    # Rear openings stop at the Broadway return. Light court faces west.
    for a,b,count,start,step in [(0,1,5,6.17,1.69),(6,7,3,1.59,2.38)]:
        wall = m.wall(RING[a],RING[b])
        for level in range(8):
            z = 4.58+level*3.18
            for i in range(count):
                s = start+i*step
                wall.panel(s,z,1.1,1.91,room_window("526572",*wall.pt(s,z)),.05)
                if m.detail:
                    wall.panel(s,z+.96,1.1,.08,IRON,.077)
                    wall.box(s,z-.11,1.28,.19,.11,"bcaa96",.075)
    roof(m)
