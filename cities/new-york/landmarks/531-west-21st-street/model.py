"""Seven-storey West Chelsea warehouse, street along local negative Y."""
from math import sin, cos, pi
from art import brick, metal, glass, room_window, circle

PLACE = dict(name="Manhattan Mini Storage — 531–539 West 21st Street",
             at=[-74.00659209, 40.74727607], angle=-28.99, group="building",
             replace=[[0, 0, 3, 3]], view=[0, -9, 14, 18.95, 44, 10])

F = -13.868
outline = [(-18.823, F), (19.387, F), (19.347, 13.288),
           (-8.274, 13.29), (-8.274, 15.281), (-11.431, 15.281),
           (-18.818, 15.281)]
red = brick("984f40")
umber = brick("7f4237")
cream = "dec5a3"
stone = "d7d4ca"
steel = metal("434a50")
roof = "e7e3d9"
towers = (-10.17, 16.18)
docks = (-4.93, .34, 5.61, 10.88)


def facade(m):
    front = m.wall((0, F), (19.387, F))
    panel, block = front.panel, front.box
    # Painted base and two changes of cornice profile.
    block(.28, 0, 38.18, .12, 4.72, "595757", .02)
    block(.28, 4.72, 38.18, .14, 3.46, brick("c1c1b8"), .03)
    block(.28, 8.13, 38.19, .48, .24, stone, .17)
    block(.28, 8.37, 38.19, .32, .16, "f1eade", .10)
    block(.28, 4.58, 38.13, 1.87, .16, steel, .9)
    block(.28, .05, 37.96, 1.53, .84, "878685", .73)
    block(.28, .84, 38, 1.62, .12, "bbbbb3", .77)
    for x in docks:
        panel(x, .96, 4.12, 3.61, "242832", .12)
        panel(x, 1, 3.84, 3.42, glass("535a5e"), .16)
        block(x, .76, 3.93, .16, .18, "e6b344", 1.56)
        for j in range(1, 5):
            panel(x, .96+j*.7, 3.9, .073, stone, .21)
        if m.detail:
            for dx in (-1.93, -.96, 0, .96, 1.93):
                block(x+dx, .95, .068, .26, 3.52, stone, .115)
            for dx in (-1.74, 1.74):
                block(x+dx, .23, .26, .25, .62, steel, 1.6)
    for x in (-10.1, 17.2):
        block(x, .94, 1.54, .18, 2.52, metal("25303b"), .11)
        if m.detail:
            panel(x, 2, 1.21, 1.23, glass("40535e"), .24)
            block(x+.49, 1.72, .07, .17, .49, stone, .25)
    if m.detail:
        for x in (-15, -9, -2.3, 3, 8.24, 13.52, 18.6):
            m.beam((x, F-1.77, 4.74), (x, F, 6.39), .046, steel)
        for j in range(5):
            block(-12.2, 0, 2.3, .32, .19*(5-j), "adaba6", 1.72+j*.32)
        for x in (-13.31, -11.09):
            for y,z in ((1.7, .85), (3.02, .16)):
                block(x, z, .065, .065, 1, "dfac46", y)
            m.beam((x, F-1.7, 1.82), (x, F-3.02, 1.13), .05, "dfac46")

    for x in towers:
        block(x, 8.54, 5.46, .29, 17.55, umber, .125)
        # Rusticated jambs and flat brick arch infill under a pale key.
        for dx in (-2.12, 2.12):
            block(x+dx, 8.54, 1.16, .41, 17.68, red, .17)
            if m.detail:
                for j in range(30):
                    block(x+dx, 8.7+.55*j, 1.19, .24, .16, brick("b06c56"), .34)
        for j in range(13):
            a, b = j*pi/13, (j+1)*pi/13
            def arc(r, t):
                return (x+r*cos(t), F-.42, 23.79+r*sin(t)*.85)
            m.quad(arc(1.56,a), arc(2.23,a), arc(2.23,b), arc(1.56,b),
                   cream if j == 6 else ("bc7961" if j%2 else "aa604c"))
        block(x, 25.99, 5.48, .44, .24, "aa7964", .17)

    for x in (-7.57, -2.3, 2.975, 8.245, 13.53):
        block(x, 8.55, .92, .25, 16.5, red, .09)
        if m.detail:
            for j in range(5):
                block(x, 9.88+3.12*j, .95, .24, .69, brick("b58b74"), .19)
    for x in (-15.9, *towers, *docks):
        paired = x in towers
        width = 3.06 if paired else 4.31
        for j in range(6):
            z = 5.48 if not j else 9.16+(j-1)*3.12
            depth = .405 if paired and j else .16
            pane = room_window("657079" if not j else "929496", x, F, z)
            panel(x, z-.09, width+.12, 2.21, "402f2c", depth)
            panel(x, z, width, 1.97, pane, depth+.046)
            for d in ([0] if paired else [-.71, .71]):
                block(x+d, z-.02, .56 if paired else .135, depth+.13, 2.06,
                      (red if j else stone) if paired else "bebdb2", (depth+.11)/2)
            if m.detail:
                block(x, z-.17, width+.22, depth+.24, .135, "bdb3a5", depth/2+.09)
                panel(x, z+2.12, width, .095, "a87961" if j else stone, depth+.08)
            if paired and 0 < j < 5:
                block(x, z+2.33, 2.69, .39, .48, cream, .185)
                panel(x, z+2.29, .67, .57, "74908a", .43)
                if m.detail:
                    for d in (-1.05, 1.05):
                        panel(x+d, z+2.47, .42, .16, umber, .46)


def tank(m):
    x,y = 6.6, 8.45
    n = 20 if m.detail else 10
    for dx in (-1.38, 1.38):
        for dy in (-1.38, 1.38):
            m.box(x+dx, y+dy, 25, .23, .23, 2.23, steel)
            if m.detail:
                m.beam((x+dx,y+dy,25), (x-dx,y+dy,27.19), .065, steel)
                m.beam((x+dx,y+dy,25), (x+dx,y-dy,27.19), .065, steel)
        m.box(x+dx, y, 27.19, .31, 4, .24, steel)
    m.prism(circle(x,y,2.16,n), 27.39, 27.65, steel, bottom=True)
    m.column(x,y,27.65,2.09,4.47,"805f49",n,cap=False)
    m.column(x,y,32.12,2.2,.94,metal("69594b"),n,upper=.13)
    if m.detail:
        for j in range(8):
            m.column(x,y,27.75+j*.59,2.14,.067,steel,n)
        for dx in (-.25,.25):
            m.box(x+dx,y-2.19,27.4,.073,.1,5,stone)
        for j in range(14):
            m.box(x,y-2.19,27.51+j*.35,.57,.08,.052,stone)


def build(m):
    m.prism(outline, 0, 25, red, cap=roof)
    m.prism([(13.1,F),(19.387,F),(19.374,-4.56),(15.96,-4.56),
             (15.96,-6.81),(15.26,-6.81),(15.26,-8.18),(13.1,-8.18)],
            25,27.8,red,cap=roof)
    m.prism([(16.25,8.95),(19.353,8.95),(19.347,13.288),(16.25,13.288)],
            25,27.8,umber,cap=steel)
    m.box(-9.77,-11.85,25,3.54,4.036,3,umber,top=steel,bottom=False)
    for x,z in ((-10.17,28),(16.18,27.8)):
        m.box(x,F+.16,26.16,5.47,.61,z-26.30,brick("b87864"))
        m.box(x,F+.12,z-.14,5.56,.73,.14,stone,bottom=False)
    facade(m)
    # Blind east tower face, narrower punched openings beyond it.
    east = m.wall(outline[1], outline[2])
    rear = m.wall(outline[2], outline[3])
    for wall, centers, w in ((east, [10.9,14.3,17.7,21.1],1.96),
                              (rear,[4.95,9.02,13.09,17.16,21.23,25.3],2.68)):
        for s in centers:
            for j in range(5):
                z = 9.19+j*3.12
                wall.panel(s,z,w,2,room_window("554846", *wall.pt(s,z)), .055)
                if m.detail:
                    wall.box(s,z-.13,w+.14,.19,.15,"875544",.06)
                    wall.panel(s,z+2,w+.12,.16,umber,.08)
    # Pale upstands and four rectangular roof lights.
    for i,p in enumerate(outline):
        wall = m.wall(p, outline[(i+1)%len(outline)])
        wall.box(wall.length/2,25,.999*wall.length,.19,.34,"b19785",-.115)
    m.box(-9.37,7.47,25,2.19,11.65,.36,"c4b9ab")
    m.box(-10.22,-4.1,25,.21,11.5,.42,"b2a495")
    for x in (-4, 9.3):
        for y in (-6.75,3.2):
            m.box(x,y,25,4.2,3.89,.34,"aca99e",top="cfcfc3",bottom=False)
            m.box(x,y,25.34,3.93,3.63,.12,"faf6ea",bottom=False)
    tank(m)
    if m.detail:
        for x,y in ((-7.32,.8), (-6.5,1), (6.3,-2.23), (12.1,7.7), (1,3.5)):
            m.column(x,y,25,.31,.58,steel,8)
            m.column(x,y,25.58,.38,.13,"bdbcb4",8)
