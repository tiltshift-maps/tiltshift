"""200 Montague, looking south from the north side of Montague."""
from art import glass, metal, room_window

NW = (-9.46569, 16.86283)
NE = (18.33339, 6.81354)
SW = (-18.45747, -6.95161)
SE = (9.77728, -16.70001)
PLAN = [SW, SE, NE, NW]
PLACE = dict(name="200 Montague Street", group="building",
             at=[-73.99125113, 40.69372861], angle=0,
             replace=[[0, 0, 2, 2]],
             buildingCut=[[SW, (-17.61, -7.23),
                           (-8.66, 16.55), NW]],
             view=[2, 5, 36, 18.72, 54, -138])

IRON = metal("343239")
BRASS = metal("967456")
SLATE = "494951"
STONE = "22242b"


def along(a, b, f):
    return tuple(x+(y-x)*f for x, y in zip(a, b))


def facade(m, wall, first, stop, base, step):
    # The last row before the terrace splits the outer pairs of bays
    # into two groups of five lights, losing the intermediate heavy pier.
    bay = (wall.length-1.12)/8
    end = base+(stop-first)*step
    foot = first == 2
    for i in range(9):
        s = .56+i*bay
        short = first == 5 and i in (1, 7)
        top = end-step if short else end+(.88 if not foot else 0)
        if not foot:
            profile = [(-.55, 0), (.55, 0), (.55, .36), (.40, .48),
                       (0, .32), (-.40, .48), (-.55, .36)]
            if m.detail:
                m.prism([wall.xy(s+x, d) for x, d in profile[::-1]],
                        base, top, "5c5d64")
                for x in (-.41, .41):
                    wall.panel(s+x, base, .047, top-base, "78757a", .495)
            else:
                wall.box(s, base, 1.1, .38, top-base, SLATE, .18)
        if i == 8:
            continue
        center = s+bay/2
        width = bay-1.12
        high = end-step if first == 5 and i in (0, 1, 6, 7) else end
        wall.box(center, base, .135, .30, high-base, BRASS if foot else IRON, .14)
        if m.detail:
            for sign in (-1, 1):
                wall.box(center+sign*width/2, base, .095, .22, high-base, BRASS, .11)
        for level in range(first, stop):
            z = base+(level-first)*step
            if z >= high-.01:
                continue
            pane = room_window("7896a6", *wall.pt(center, z+.44))
            wall.panel(center, z+.44, width-.09, step-.86, pane, .06)
            if m.detail:
                wall.panel(center, z+.91, width-.06, .079, IRON, .092)
                wall.panel(center, z+.19, width-.08, .087, BRASS if foot else SLATE, .078)
                wall.box(center, z+.32, width-.04, .18, .115, IRON, .085)
    if first == 5:
        for start in (1.11, 1.11+6*bay):
            pitch = (2*bay-1.1)/5
            for i in range(5):
                s = start+(i+.5)*pitch
                z = end-step
                wall.panel(s, z+.4, pitch-.16, step-.78,
                           room_window("7896a6", *wall.pt(s, z+.4)), .06)
                if i:
                    wall.box(s-pitch/2, z, .14, .3, step+.82, IRON, .14)
            wall.box(start+2.5*pitch, z-.08, 5*pitch, .4, .16, SLATE, .18)
    if not foot:
        wall.box(wall.length/2, end, wall.length, .28, .67, SLATE, .08)
        wall.box(wall.length/2, end+.62, wall.length, .38, .085, IRON, .08)


def build(m):
    front = m.wall(NE, NW)
    rear = m.wall(SW, SE)
    m.prism(PLAN, 0, 15.55, STONE, False)
    # Short return to the adjoining plinth, stopping below its projecting belt.
    m.prism([along(SE, NE, .19), (12.543, -12.841),
             (19.462, 6.244), along(SE, NE, .992)], 0, 12.96, STONE)
    m.prism(PLAN, 15.55, 49.52, "36363c", "aaa49c")
    upper = [SW, SE, along(NE, SE, .177), along(NW, SW, .174)]
    m.prism(upper, 49.52, 65.532, "3e3f45", "cbc6b9")
    for a, b in ((upper[3], NW), (NE, upper[2])):
        edge = m.wall(a, b)
        edge.box(edge.length/2, 49.52, edge.length, .17, .87, SLATE, -.09)
    for side in (m.wall(SE, NE), m.wall(NW, SW)):
        for z in (15.55, 49.3):
            side.panel(side.length/2, z-.16, side.length, .16, IRON)
    # Paired upper base lights framed in bronze, black granite shop surrounds.
    for i in range(4):
        s = front.length*(i+.5)/4
        front.panel(s, .08, 6.64, 3.99, BRASS, .04)
        for j in range(5):
            mid = s+(j-2)*1.28
            front.panel(mid, .12, 1.19, 3.81, glass("456070"), .09)
            if m.detail:
                front.panel(mid, 2.7, 1.21, .12, IRON, .14)
                if j in (1, 2):
                    front.panel(mid+.49, .88, .038, .86, BRASS, .16)
    door = front.length/8
    front.box(door, 3.72, 6.74, 1.84, .27, BRASS, .91)
    front.box(door, 3.99, 6.87, 1.94, .11, IRON, .94)
    if m.detail:
        for dx in (-3, 3):
            front.box(door+dx, 0, .72, .69, .63, BRASS, .56)
            m.column(*front.xy(door+dx, .56), .63, .32, 1.4, "566a48", 7, .09)
        front.box(front.length/2, 15.33, front.length, .48, .22, IRON, .18)
    facade(m, front, 2, 5, 5.05, 3.5)
    facade(m, front, 5, 16, 15.55, (49.52-15.55)/11)
    facade(m, m.wall(upper[2], upper[3]), 16, 21, 49.52, (65.532-49.52)/5)

    for i in range(10):
        s = rear.length*(i+.5)/10
        for level in range(19):
            z = 5.6+level*3.18
            rear.panel(s, z, 1.96, 2.22, room_window("718792", *rear.pt(s, z)), .065)
            if m.detail:
                rear.panel(s, z, .115, 2.22, IRON, .11)
                rear.panel(s, z-.12, 2.18, .12, "908782", .1)

    # Roof garden facing the street, with screened plant to the rear.
    roof = 65.532
    for w in m.walls(upper):
        w.box(w.length/2, roof, w.length, .19, .75, SLATE, -.1)
    rear.box(15, roof, 28.8, 5.6, 2.62, "56565b", -3.35, "888789")
    rear.box(24, roof, 8, 5.2, 3.68, SLATE, -8.75, "66656b")
    rear.box(10, roof, 12.5, 3.84, .34, "56604c", -8.22)
    rear.box(4.7, roof, 6.8, 4.9, .14, "9f876e", -16.95)
    for j in range(8):
        s = 2.8+3.44*j
        rear.box(s, roof+2.62, 2.86, 4.24, .53, "aaa9a6", -3.3)
        if m.detail:
            for y in (2.38, 4.23):
                m.column(*rear.xy(s, -y), roof+3.15, .79, .11, IRON, 10)
            rear.panel(s, roof+.35, 2.95, 1.93, IRON, -0.52)
    for x in (2, 7.4):
        for y in (15, 18.9):
            rear.box(x, roof+.14, .18, .18, 2.4, IRON, -y)
    rear.box(4.7, roof+2.54, 5.75, 4.26, .24, IRON, -16.95)
    if m.detail:
        for x in (10.6, 15.2, 19.8, 24.4):
            rear.box(x, roof, 4.25, 1.27, .52, "857664", -19.31)
            rear.box(x, roof+.52, 4.07, 1.18, .52, "586b4d", -19.31)
        for x in (11, 14, 17):
            rear.box(x, roof, 2, 1, .58, "a7947e", -13)
