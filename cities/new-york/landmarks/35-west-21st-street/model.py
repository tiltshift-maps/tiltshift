"""Echelon Chelsea. Local x runs along West 21st, y across the block."""
from art import ashlar, brick, metal, glass, room_window, lit

PLACE = dict(name="Echelon Chelsea", at=[-73.99231737, 40.7413332],
             angle=-29.1, group="building", replace=[[0, 0, 4, 4]],
             anchor=[1, -8, 48.6], view=[0, -21, 24, 19.24, 21, 55], frame=330)

stone = ashlar("e0d4bf")
lip = "f3e5cf"
buff = brick("bb9479")
party = brick("aa8976")
roof = "b1a59b"
bronze = metal("948375")
iron = metal("504d49")
zinc = metal("b3b7b4")


def pane(wall, s, z, width, h, offset, index, divisions=0):
    assert width > .3 and h > .4
    tint = ("526875", "617b87", "415868", "72868b")[index % 4]
    room = room_window(tint, *wall.pt(s, z))
    wall.panel(s, z, width, h, room, offset)
    if wall.model.detail:
        for j in range(divisions):
            x = s + (j - (divisions-1)/2)*width*.48
            wall.panel(x, z, .075, h, bronze, offset+.045)
        wall.panel(s, z+h*(.15 if divisions else .52), width, .065, bronze, offset+.055)


def street(m):
    # Survey facade is oblique even in the block coordinate system.
    w = m.wall((-14.33, -20.54), (16.10, -20.64))
    mid = w.length/2
    for sign in (-1, 1):
        # Paired punched openings in the brick wings.
        for d in (8.78, 12.18):
            x = mid+sign*d
            for i in range(9):
                z = 10.94+i*2.91
                for j in (-1, 1):
                    s = x+j*.63
                    pane(w, s, z, 1.06, 1.99, -.255, i+int(d)+j)
                    if m.detail:
                        for side in (-1, 1):
                            w.box(s+side*.565, z, .07, .31, 1.99, buff, -.14)
                        w.box(s, z-.1, 1.23, .41, .1, stone, -.1)
                        w.box(s, z+1.99, 1.22, .32, .24, buff, -.14)
            # Canted bronze oriels at the base and crown.
            for z in (5.03, 7.95, 37.33, 40.19):
                points = [w.xy(x+a,b) for a,b in
                          ((-1.16,-.27),(-.59,.09),(.59,.09),(1.16,-.27))]
                paint = room_window("577587", *w.pt(x,z))
                for a,b in zip(points, points[1:]):
                    face = m.wall(a,b)
                    face.panel(face.length/2,z,face.length,2.14,paint,.02)
                    if m.detail:
                        face.panel(.04,z,.08,2.14,bronze,.06)
                        face.panel(face.length/2,z+.26,face.length,.075,bronze,.065)
                m.prism(points,z-.36,z,bronze)
            for z,h in ((0,10.55),(37,5.92)):
                w.box(x+sign*1.7,z,.88,.44,h,stone,-.09)
        w.box(mid+sign*7.08,0,.92,.47,42.88,buff,-.105)
        for z,h in ((0,10.6),(37,5.92)):
            w.box(mid+sign*7.08,z,.98,.54,h,stone,-.075)
    # Raised limestone grid encloses the central tripartite glazing.
    for j in (-1,0,1):
        w.box(mid+j*3.53,4.62,.67,.44,38.18,stone,-.13)
    for i in range(13):
        z = 5.03+i*2.91
        for j in range(4):
            x = mid+(j-1.5)*3.53
            pane(w,x,z,2.86,2.22,-.23,i*3+j,2)
            w.box(x,z-.55,2.86,.36,.55,stone,-.14)
    for z in (10.22,36.53,42.52):
        for dx,width,p in ((0,13.99,.27),(-11.06,8.13,.42),(11.06,8.13,.42)):
            w.box(mid+dx,z,width,p+.32,.46,stone,(p-.32)/2)
            if m.detail:
                w.box(mid+dx,z+.46,width,p+.43,.12,lip,(p-.21)/2)
                w.panel(mid+dx,z+.11,width,.07,bronze,p+.04)
    # Dark, square-cut lobby surround and sidelights between the shops.
    for side in (-1,1):
        w.box(mid+side*2.87,0,.68,.53,3.82,iron,-.045)
        w.box(mid+side*2.87,1.45,.26,.22,1.04,lit("ffe7be"),.31)
        for d in (5.295,8.78,12.18):
            x = mid+side*d
            w.box(x,3.72,2.58,.37,.89,stone,-.13)
            w.panel(x,.12,2.48,3.6,glass("435962"),-.24)
            if m.detail:
                for a in (-.56,.56):
                    w.box(x+a,.12,.085,.17,3.6,bronze,-.16)
                for h in (.16,2.65,3.35,3.5,3.65):
                    w.panel(x,h,2.49,.085,bronze,-.055)
        w.box(mid+side*3.56,0,.69,.46,4.62,stone,-.08)
    w.box(mid,3.82,6.42,.53,.79,iron,-.045)
    w.panel(mid,.05,5.06,3.76,glass("364a50"),-.25)
    for d in (-1.25,0,1.25):
        w.box(mid+d,0,.11,.2,3.82,bronze,-.16)
    for z in (.15,2.6,3.32):
        w.panel(mid,z,5.06,.105,bronze,-.035)


def court(m):
    for w,n,floors in ((m.wall((16.06,-.34),(-14.42,-.34)),10,13),
                       (m.wall((-6.25,18.42),(1.09,18.42)),3,7),
                       (m.wall((1.06,39.22),(-6.34,39.56)),3,7)):
        gap = w.length/n
        for i in range(floors):
            z = 4.19+i*2.95
            for j in range(n):
                x = (j+.5)*gap
                pane(w,x,z,gap*.71,2.16,.075,i+j,2)
                if m.detail:
                    w.box(x,z-.1,gap*.78,.22,.1,stone,.08)
        w.box(w.length/2,3.6,w.length-.12,.33,.31,stone,.11)
        if n == 3:
            w.box(w.length/2,23.63,7.09,.39,.4,lip,.13)
            for j in range(3):
                pane(w,(j+.5)*gap,.16,1.93,3.29,.08,j,1)
    west = m.wall((-14.93,-.34),(-14.93,-20.54))
    for i in range(7):
        pane(west,10.36,22.5+i*2.91,2.1,1.95,.14,i,1)
    for x in (-10,-7,6,10):
        m.box(x,5.6,3.7,2,.83,.48,bronze)
        m.box(x,5.6,4.18,1.9,.75,.48,"677553")


def plant(m):
    m.box(.56,-7.74,46.1,9.57,5.28,2.5,party,top=roof)
    m.prism([(-6.27,27),(-3.88,27),(-3.88,26.4),(.07,26.4),
             (.07,33.6),(-3.72,33.6),(-3.72,32.15),(-6.27,32.15)],24.2,26.7,stone,roof)
    for x,y in ((9,-6),(12.4,-6),(-9,-10)):
        m.box(x,y,46.1,2.56,2.65,.4,iron)
        m.box(x,y,46.5,2.36,2.43,1.27,zinc,top=iron)
        m.column(x,y,47.77,.87,.17,bronze,12,cap="44474a")
        if m.detail:
            m.column(x,y,47.94,.21,.13,zinc,8)
            for i in range(5):
                m.box(x,y-1.23,46.61+i*.21,2.1,.09,.08,iron)
    for x in (-10.5,-7.4,7.4):
        m.box(x,-14.27,46.1,1.34,1.73,.7,zinc)
    if m.detail:
        for x in (-9,9):
            m.box(x,-8.8,46.1,.56,4.12,.57,zinc)
            m.box(x*.75,-8.7,46.1,4.5,.67,.52,zinc)
        m.box(-2.7,24,24.2,1.1,2.8,.49,zinc)


def build(m):
    # Keep the west jog of existing command 239 only up to its roof.
    east = [(16.1,-20.32),(16.08,-5.14),(16.07,.16),(16.12,6.38),
            (16.12,8.98),(1.11,8.95),(1.09,18.33),(1.06,39.22)]
    stem = [(-6.34,39.56),(-6.23,12.05),(-6,8.67),(-14.86,8.65),
            (-15.01,6.84),(-15,6.09),(-14.47,6.09)]
    low = [(-14.45,1.16),(-14.36,-9.02),(-14.39,-18.61),(-14.34,-20.23)]
    m.prism(east+stem+low,0,3.7,party,roof)
    m.prism([(-6.26,18.42),(1.09,18.42),(1.06,39.22),(-6.34,39.56)],
            3.7,24.2,buff,roof)
    m.prism([low[-1],east[0],east[1],(16.07,-.34),(-14.44,-.34)]+low[1:-1],
            3.7,19.71,buff,False)
    m.prism([(-14.89,-20.23),east[0],east[1],(16.07,-.34),(-14.97,-.34)],
            19.71,43.1,buff,roof,bottom=True)
    m.box(.56,-1.74,43.1,30.91,2.79,.3,stone)
    m.box(.56,-9.7,43.1,30.91,13.1,3,stone,top=roof)
    street(m)
    court(m)
    for side in (-1,1):
        wall = m.wall((.56-15.45*side,-9.7-6.55*side),(.56+15.45*side,-9.7-6.55*side))
        for j in range(9):
            pane(wall,1.85+j*3.39,43.39,2.61,2.31,.06,j,2)
        # Continuous parapet at the terrace edge with fixed uprights.
        y = -20.11 if side==1 else -.52
        z = 43.1 if side==1 else 43.4
        m.box(.55,y,z,30.7,.19,.32,stone)
        m.box(.55,y,z+1,30.7,.09,.09,iron)
        for j in range(21 if m.detail else 11):
            m.box(-14.75+j*(1.53 if m.detail else 3.06),y,z+.32,.08,.09,.68,iron)
    plant(m)
