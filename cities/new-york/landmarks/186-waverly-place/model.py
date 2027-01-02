"""Julius’ at the bend of Waverly. Local x follows West 10th toward the corner."""
from math import cos, sin, pi
from art import glass, metal, room_window, lit

W, S, N = -11.374, -3.1338, 3.1358
A, B = -4.66, .44
SE, NE = (11.4028, S), (11.3442, N)
PLACE = dict(name="Julius’ Bar Building", at=[-74.00163339, 40.73455383],
             group="building", angle=11.005366, view=[2.25, -1, 5, 20.53, 55, -49],
             replace=[[0, 0, 2, 2]])

plaster, stone, trim = "d7bb97", "ac9072", "efe0c8"
iron, bronze = metal("49423e"), metal("856951")
shadow, oak = "473535", "663933"


def sash(m, wall, x, z, w=.91, h=1.68, old=False, pale=True):
    frame = "e3ded0" if pale else "997d65"
    pane = room_window("47565d" if pale else "514e4a", *wall.pt(x, z))
    wall.box(x, z-.035, w+.12, .075, h+.1, shadow)
    wall.panel(x, z, w, h, frame, .05)
    wall.panel(x, z+.065, w-.13, h-.13, pane, .067)
    wall.box(x, z-.12, w+.21, .24, .12, stone, .063)
    wall.panel(x, z+h/2-.031, w, .062, frame, .093)
    if old:
        wall.box(x, z+h+.04, w+.23, .16, .19, "99715b", .04)
    if m.detail:
        for sign in (-1, 1):
            wall.box(x+sign*(w/2-.035), z, .07, .095, h, frame, .048)
        if not old:
            for sign in (-1, 1):
                wall.panel(x+sign*w/6, z+.06, .024, h-.12, frame, .08)
                wall.panel(x, z+h*(.5+sign*.232), w-.13, .024, frame, .082)


def tavern(m, wall, x, width):
    wall.box(x, 1.07, width+.14, .10, 2.15, shadow)
    wall.panel(x, 1.13, width, 2.03, glass("293337"), .063)
    wall.box(x, .96, width+.25, .28, .12, trim, .08)
    for d in (-.5, -.25, .25, .5):
        wall.box(x+d*width, 1.11, .06, .13, 2.06, iron, .055)
    for z in (1.48, 2.71):
        wall.box(x, z, width+.06, .14, .055, iron, .06)
    if m.detail:
        for i in range(1, 8, 2):
            wall.panel(x+width*(i/8-.5), 2.76, .03, .39, bronze, .096)
        for i in range(8):
            s = x+width*((i+.5)/8-.5)
            wall.panel(s, 1.15, width/8-.05, .28, "988674", .081)
            wall.panel(s, 1.19, width/8-.14, .20, "66534a", .094)


def flag(m, wall, x):
    # Draped stripes, with a short return fold at the fly.
    def point(t, drop):
        return wall.pt(x-.18*t, 4.72-.42*t-drop, .035+1.12*t+.13*sin(t*pi))
    m.beam(point(0, 0), point(1.06, 0), .029, bronze)
    for i, color in enumerate(("b54543", "df8440", "ebc95e", "418b65", "4268a2", "794c77")):
        for a, b in ((0, .63), (.63, 1)):
            pts = [point(t, j*.15) for t, j in ((a,i),(b,i),(b,i+1),(a,i+1))]
            m.quad(*pts, color)
            m.quad(*pts[::-1], color)


def build(m):
    street = m.wall((0, S), SE)
    east = m.wall(SE, NE)
    rear = m.wall((B, N), (B, S))
    # Western house, connector with a vaulted reveal, and reconstructed corner.
    m.prism([(W,S),(A,S),(A,N),(W,N)], 0, 9.5, plaster, "d9d3c6")
    arch = -1.72
    r = .67
    left, right = arch-r, arch+r
    m.prism([(A,S),(left,S),(left,S+.54),(right,S+.54),(right,S),
             (B,S),(B,N),(A,N)], 0, 6.61, plaster, "a99d8b")
    for i in range(12):
        def curve(j):
            t = pi*j/12
            return arch-r*cos(t), 2.18+r*sin(t)
        a, z = curve(i)
        b, h = curve(i+1)
        m.quad((a,S,z),(b,S,h),(b,S,6.61),(a,S,6.61),plaster)
        m.quad((a,S,z),(a,S+.54,z),(b,S+.54,h),(b,S,h),stone)
    street.box(arch, .09, 1.24, .10, 2.28, shadow, -.54)
    street.panel(arch, .13, 1.04, 2.12, oak, -.47)
    street.box(arch, 0, 1.33, .66, .11, stone, -.22)
    street.box(arch, 2.52, .15, .17, .18, lit("ffcd88"), -.46)
    street.box((A+B)/2, 6.61, B-A, .23, .14, stone, -.07)

    p, q = (9.85, S), east.xy(1.55)
    corner = m.wall(p, q)
    m.prism([(B,S),p,q,NE,(B,N)], 0, 3.32, plaster, False)
    m.tri((*p,3.32),(*q,3.32),(*SE,3.32),stone)
    m.prism([(B,S),SE,NE,(B,N)], 3.32, 10.49, plaster, "d1cdbf")
    corner.box(1.09, .13, 1.55, .105, 2.58, shadow)
    corner.panel(1.09, .18, 1.34, 2.40, oak, .075)
    corner.box(1.09, 0, 1.79, .44, .15, stone, .16)
    corner.box(1.09, 2.84, .22, .27, .25, iron, .11)
    corner.panel(1.09, 2.88, .14, .16, lit("ffc78c"), .26)
    tavern(m, street, 7.47, 3.17)
    tavern(m, east, 4.01, 3.11)
    flag(m, street, 2.76)
    flag(m, east, 1.74)

    # Doors of 159 and the narrow glazed entrance beside the link.
    for x, h in ((-9.32,2.17),(-5.81,2.77),(1.55,2.97)):
        street.box(x, .1, 1.12, .10, h, shadow)
        street.panel(x, .16, .945, h-.14, oak, .065)
        street.box(x, 0, 1.25, .38, .16, "a16c52" if x < -9 else stone, .12)
        if x > 0:
            street.panel(x, 1, .82, 1.97, glass("303941"), .09)
            for z in (1.42, 1.86, 2.39):
                street.panel(x, z, .84, .045, bronze, .11)
            street.panel(x, 1, .04, 1.39, bronze, .112)
        elif x > -9:
            street.arch(x, 1.2, .70, 1.36, glass("39434a"), .085)
        if m.detail:
            for d in (-.206,.206):
                street.panel(x+d, .29, .33, .59, "502e29", .094)
            street.box(x+.35, .93, .055, .15, .18, bronze, .067)
    street.box(-10.53, 2.06, .71, .23, .65, iron, .065)
    street.box(-8.72, 3.04, 5.28, .11, .095, stone)
    street.box(-8.017, 9.41, 6.7, .24, .19, iron, .04)
    m.column(W+.115, S-.057, 0, .086, 9.48, iron, 8)
    for row in range(2):
        for x in (-10.19,-8.02,-5.85):
            sash(m, street, x, 3.85+row*2.89, .96, 1.66, True, False)
        for x in (4.96,6.79):
            sash(m, street, x, 4.65+row*2.91, pale=bool(row))
        for x in (1.56,3.22,4.88):
            sash(m, east, x, 4.65+row*2.91, pale=bool(row))
    for x in (1.14,2.57,5.04):
        sash(m, rear, x, 8 if x<3 else 7.56, .80, 1.24 if x<3 else 1.68)
    # Surface strip marking the lost gable, below the current flat parapet.
    for x in (B, SE[0]):
        m.beam(street.pt(x, 6.72, .03), street.pt(5.85, 10.52, .03), .067, stone, 6)
    if m.detail:
        for i in range(5):
            street.panel(-10.53, 2.14+i*.1, .62, .038, "968375", .192)
        for wall, x in ((street,-3.95),(street,1.55),(east,3.22)):
            if wall is east:
                wall.box(x, 4.65, .52, .38, .34, "bcb9ad", .14)
                wall.panel(x, 4.71, .44, .22, iron, .34)
            else:
                wall.box(x, 3.14, .18, .23, .25, iron, .07)
                wall.panel(x, 3.18, .13, .16, "f0dcb2", .20)
        corner.box(1.63, .93, .04, .145, .36, bronze, .075)
        street.box(9.3, 2.19, .38, .09, .40, bronze)
        street.box(-8.02, 3.86, .47, .36, .32, "b6ab99", .13)

    for wall, length in ((street, SE[0]-B), (east, east.length)):
        x = B+length/2 if wall is street else length/2
        wall.box(x, 10.49, length, .19, .26, plaster, -.095)
        wall.box(x, 10.75, length, .26, .10, stone, -.095)
    m.box(5.89, N-.095, 10.49, 10.90, .19, .32, plaster)
    rear.box(3.12, 10.45, 6.2, .18, .14, iron)
    m.column(B-.06, N-.25, 6.61, .068, 3.91, iron, 8)
    m.box(A-.095, 0, 9.5, .19, 6.27, .43, plaster, top=stone)
    m.box(-8.01, N-.09, 9.5, 6.69, .18, .22, stone)
    # Duct from the connector and small roof plant by the party wall.
    m.column(A+.23, 2.31, 6.61, .24, 3.91, metal("95897a"), 10)
    m.column(A+.23, 2.31, 10.52, .31, .12, iron, 10)
    for x,y,z,w,d in ((-6.89,1.3,9.5,1.53,1.45),(-2.87,1.54,6.61,1.62,1.15)):
        m.box(x,y,z,w,d,.18,iron)
        m.box(x,y,z+.18,w-.16,d-.16,.53,"aea89a",top="d5cdbc")
        if m.detail:
            m.column(x,y,z+.71,.396,.06,iron,12)
            for i in range(-2,3):
                m.box(x+i*.122,y,z+.77,.026,.58,.02,"baae9d")
    for x,y,z in ((-8.92,.47,9.5),(3.12,-2.68,10.49),(6.03,2.43,10.49)):
        m.column(x,y,z,.095,.79,bronze,8)
        m.column(x,y,z+.79,.14,.085,iron,8)
    if m.detail:
        for i in range(1,10):
            m.box(B+i*1.09,0,10.49,.025,5.85,.015,"bdb7aa")
