"""Through-block office slab between Montague and Pierrepont."""
from art import glass, metal, room_window

PLACE = dict(name="195 Montague Street", at=[-73.99128446, 40.69434843],
             group="building", angle=-19.73, view=[0, -6, 37, 18.92, 42, 33], frame=365,
             replace=[[0, 0, 5, 5]],
             buildingCut=[[(-19.129, -27.625), (-18.67, -27.625),
                           (-19.08, 27.62), (-19.142, 27.62)]])

coal = "434650"
zinc = metal("adb1b3")
silver = metal("dadbd6")
slate = "696b72"
roof = "585960"


def outline(s, n):
    def edge(y):
        return 19.137 - .00025*y
    return [(-edge(-s), s), (edge(s), s), (edge(n), n), (-edge(-n), n)]


def glazing(m, wall, x, z, width, height, i, floor):
    tint = ("536978", "485e6d", "748996", "607986")[(i*7+floor*3+i*floor)%4]
    wall.panel(x, z, width, height, room_window(tint, *wall.pt(x, z)), .09)
    if m.detail:
        for sign in (-1, 1):
            wall.panel(x+sign*width*.226, z, .055, height, silver, .14)
        wall.panel(x, z-.08, width, .09, silver, .13)
        wall.panel(x, z+height, width, .11, coal, .13)


def elevation(m, north):
    direction = -1 if north else 1
    def face(y):
        return m.wall((-19.137*direction, y), (19.137*direction, y))

    base = face(27.629 if north else -27.629)
    base.panel(19.137, 5.24, 32.4, 12.21, zinc, .04)
    # Six full structural intervals with a double rhythm above the shopfront.
    for i in range(12):
        x = 4.287+2.7*i
        for floor in range(3):
            glazing(m, base, x, 5.68+3.9*floor, 2.45, 2.46, i, floor)
        base.box(x-1.35, 5.22, .18, .18, 12.26, silver, .11)
    base.box(35.337, 5.22, .18, .18, 12.26, silver, .11)
    base.box(19.137, 17.42, 37.95, .31, .21, silver, .1)
    for i in range(6):
        x = 5.637+i*5.4
        door = i == (4 if north else 0) or i == 5
        base.panel(x, .22, 5.02, 3.86 if i < 2 else 4.75, glass("304652"), .08)
        base.box(x-2.7, 0, .43, .34, 5.25, slate, .1)
        if door:
            base.panel(x, .12, 2.64, 2.8, silver, .14)
            for sign in (-1, 1):
                base.panel(x+sign*.62, .22, 1.13, 2.52, glass("405866"), .19)
        if m.detail:
            base.panel(x, 2.9, 5.03, .09, zinc, .15)
            for sign in (-1, 1):
                base.panel(x+sign*1.33, .2, .08, 3.89, zinc, .16)
    base.box(8.337, 4.13, 10.76, .32, 1.03, silver if not north else slate, .24)
    base.box(32.64, 3.34, 5.58, 1.7, .22, coal, .8)

    wall = face(19.14 if north else -18.64)
    top = 55.9 if north else 59.6
    wall.panel(19.137, 17.82, 36, top-18.08, silver, .04)
    for i in range(15):
        x = 2.337+2.4*i
        for floor in range(9):
            z = 18.42+3.64*floor
            glazing(m, wall, x, z, 1.84, 1.66, i, floor)
            if m.detail:
                wall.panel(x, z+1.79, .048, 1.72, zinc, .085)
        # Mechanical register, interrupted at a closed panel on Montague.
        if north or i != 12:
            wall.panel(x, 51.44, 1.84, top-52.75, "746f65", .1)
            if m.detail:
                for j in range(8 if north else 17):
                    wall.panel(x, 51.55+j*.39, 1.84, .095, zinc, .16)
                wall.panel(x, 51.44, .08, top-52.75, silver, .18)
    for i in range(16):
        x = 1.137+2.4*i
        wall.box(x, 17.8, .47, .42, top-17.94, slate, .19)
        wall.panel(x, 17.84, .32, top-18.07, zinc, .43)
    wall.box(19.137, top-.18, 38.2, .48, .18, silver, .15)


def machinery(m):
    # Stepped service core with an open equipment well at its north end.
    for x,y,w,d,z in [(-8.66,-7.82,8.42,6.03,62.3),(-8.66,.13,8.42,9.87,64.2),
                       (-8.14,6.93,7.36,3.73,64.2)]:
        m.box(x,y,59.6,w,d,z-59.6,slate,top="8b8882",bottom=False)
    for x in (-11.65,-4.63):
        m.box(x,10.17,59.6,.34,2.75,4.4,zinc)
    m.box(-8.14,11.4,55.9,6.7,.29,8.1,slate)
    for i in range(4):
        x = -10.1+i*7.25
        m.box(x,15.1,55.9,6.35,3.7,3.02,"899496",top="b4beb9")
        for dx in (-1.5,1.5):
            m.column(x+dx,15.1,58.92,1.26,.15,coal,12 if m.detail else 8)
            if m.detail:
                m.column(x+dx,15.1,59.07,.23,.12,zinc,8)
                for angle in (0,1.047,2.094):
                    m.box(x+dx,15.1,59.08,2.3,.11,.055,slate,angle)
    # Light parapet caps and service runs around the dark membrane.
    for side in (-1, 1):
        m.box(side*18.97,-3.65,59.6,.27,29.95,.32,slate,top=zinc)
        m.box(side*18.97,15.24,55.9,.27,7.8,.34,slate,top=zinc)
    m.box(0,11.17,59.6,37.68,.26,.32,slate,top=zinc)
    if m.detail:
        for x in (-12.9,-4.4):
            m.box(x,.13,63.86,.23,9.85,.27,zinc)
        for y in (3.75,4.55):
            m.box(-1.6,y,59.6,5.8,.38,.44,zinc)
            m.beam((1.3,y,59.82),(6.6,y+5,59.82),.21,zinc)
        for j in range(7):
            m.box(-3,-9+j*1.4,59.6,1.05,.79,.66,slate,top=zinc)
        m.column(7,9,59.6,.68,.96,zinc,10)
        m.column(7,9,60.56,.43,.84,coal,10)
    for y in (3.2,8):
        m.box(14.9,y,59.6,4.6,4.25,.42,coal)
        m.box(14.9,y,60.02,3.34,3.25,.54,zinc)
    for x,y in ((-1,-15),(6,-15),(13,-15),(4,-9),(12,-9)):
        m.box(x,y,59.6,2.8,3,.32,"938f87")
        if m.detail:
            for dx in (-.85,0,.85):
                m.box(x+dx,y,59.92,.12,3,.09,zinc)
    if m.detail:
        for x in (-11,-8,-5):
            m.column(x,-9,62.3,.31,.9,coal,8)
        for x in (-2,1,4,7):
            m.box(x,22,17.8,1.6,3,1.4,zinc)
        for x in (-16,16):
            m.box(x,-22,17.6,1.1,2,.8,slate)


def build(m):
    m.prism(outline(-27.629,27.629),0,17.6,coal,cap=roof)
    m.prism(outline(19.14,27.629),17.6,17.8,coal,cap=roof)
    m.prism(outline(-18.64,19.14),17.6,55.9,coal,cap=roof)
    m.prism(outline(-18.64,11.33),55.9,59.6,coal,cap=roof)
    for north in (False,True):
        elevation(m,north)
    # Unfenestrated end walls with subtle metal panel joints.
    if m.detail:
        for side in (-1,1):
            for i in range(1,10):
                y = -18.64+i*3.75
                m.box(side*19.137,y,17.65,.085,.065,41.8 if i<8 else 38.15,slate)
            for i in range(10):
                m.box(side*19.137,.25,18+i*3.64,.16,37.74,.06,slate)
    machinery(m)
