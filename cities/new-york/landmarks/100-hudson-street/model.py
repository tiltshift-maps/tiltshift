"""Franklin, Hudson and Leonard, in counterclockwise street order."""
from math import cos, sin, pi
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="Franklin-Hudson Building", group="building",
             at=[-74.00840626, 40.71907671], angle=0,
             replace=[[0, 0, 4, 4]], frame=320, view=[-3, 2, 22, 19.04, 44, 146])

PLAN = [(14.1138, 9.9453), (-12.0964, 13.1865), (-14.1771, -3.6491),
        (7.0145, -16.4355), (8.1141, -17.099), (14.2066, -6.9953),
        (10.6795, -4.8673), (6.3386, -2.2481), (6.8322, .0166),
        (10.2708, -.7334), (10.9469, 2.3682)]
BUFF = brick("bc9879")
TILE = ashlar("d7bea4")
STONE = "dfc8ac"
SHADE = "a48a73"
IRON = metal("393b3d")
GREEN = metal("34655d")
LIP = metal("649388")


def arcade(m, w, s, width):
    # One room behind the whole arch, including the fan.
    r = width / 2
    paint = room_window("527080", *w.pt(s, 35.5))
    w.panel(s, 35.5, width, 1.28, paint, .082)
    n = 10 if m.detail else 6
    def arc(i, radius, out):
        a = pi * i / n
        return w.pt(s + radius*cos(a), 36.78 + radius*sin(a), out)
    for i in range(n):
        m.tri(w.pt(s, 36.78, .082), arc(i, r, .082), arc(i+1, r, .082), paint)
        if m.detail:
            m.quad(arc(i, r, .11), arc(i, r+.18, .11),
                   arc(i+1, r+.18, .11), arc(i+1, r, .11), SHADE)
    w.panel(s, 32, width, 3.49, IRON, .045)
    w.panel(s, 32.35, width-.16, 2.28, room_window("587181", *w.pt(s, 32.35)), .08)
    for side in (-1, 1):
        w.panel(s+side*r*.43, 32.29, .13, 4.45+r*.87, IRON, .13)
    w.panel(s, 36.69, width, .11, IRON, .14)
    w.box(s, 32.63, width+.14, .32, .15, STONE, .15)
    for i in range(11 if m.detail else 6):
        count = 10 if m.detail else 5
        w.panel(s+width*(i/count-.5), 32.04, .12, .6, STONE, .21)
    if m.detail:
        w.box(s, 36.73+r, .35, .34, 39.18-36.73-r, STONE, .13)
        w.panel(s, 34.84, width, .13, metal("60605a"), .16)


def street(m, w, count, face):
    length = w.length
    pitch = (length-.94)/count
    width = pitch-.98
    for j in range(count+1):
        s = .47+j*pitch
        w.box(s, 0, .86, .23, 8.56, TILE, .09)
        w.box(s, 32, .61, .29, 7.2, TILE, .11)
        if face == 1 and 0 < j < count:
            m.column(*w.xy(s, .18), 32.13, .34, 6.74, STONE, 10)
        if m.detail:
            w.box(s, .02, .98, .44, .83, SHADE, .12)
            w.box(s, 8.24, 1.06, .45, .3, STONE, .13)
            w.box(s, 9.49, .8, .21, 21.87, BUFF, .07)
            w.box(s, 38.77, .87, .48, .39, STONE, .17)
    for j in range(count):
        s = .47+(j+.5)*pitch
        door = face == 1 and j == 1
        service = (face, j) in ((0, 0), (2, 4))
        w.panel(s, .04, width+.09, 8.47, IRON, .04)
        for z, h in ((.38, 3.14), (3.68, .77), (5.56, 2.64)):
            color = "80969b" if z < 1 and not door else "4b616b"
            pane = room_window(color, *w.pt(s, z))
            w.panel(s, z, width-.17, h, pane, .08)
        for t in (-.22, .22):
            w.panel(s+t*width, .32, .13, 7.98, IRON, .12)
        if door:
            w.panel(s, 0, 2.53, 4.36, IRON, .16)
            w.panel(s, .18, 1.85, 3.23, glass("956c48"), .2)
            w.panel(s, .18, .09, 3.23, IRON, .23)
            m.tri(w.pt(s-1.65, 4.36, .24), w.pt(s+1.65, 4.36, .24),
                  w.pt(s, 5.31, .24), IRON)
            for t in (-1, 1):
                w.box(s+1.14*t, 0, .23, .44, 4.36, IRON, .18)
                if m.detail:
                    m.beam(w.pt(s+1.65*t, 4.36, .23), w.pt(s, 5.31, .23), .14, SHADE)
        elif service:
            w.panel(s, 0, 2.72, 3.63, metal("565452"), .18)
            if m.detail:
                for k in range(8):
                    w.panel(s, .31+k*.42, 2.62, .07, IRON, .22)
        if m.detail:
            w.box(s, 4.58, width, .31, .16, IRON, .14)
            w.panel(s, 5.25, width, .09, SHADE, .18)
        for floor in range(6):
            z = 10.05 + 3.6*floor
            w.panel(s, z+2.41, width+.12, .26, STONE, .065)
            w.panel(s, z-.11, width+.12, .12, STONE, .075)
            for k in (-1, 0, 1):
                x = s+k*width*.362
                size = width*(.346 if not k else .235)
                if m.detail:
                    w.panel(x, z, size+.13, 2.41, IRON, .041)
                    w.panel(x, z+1.25, size, .09, IRON, .112)
                w.panel(x, z+.07, size, 2.25,
                        room_window("526a79" if (j+floor+k)%4 else "74878b",
                                    *w.pt(x, z)), .08)
        arcade(m, w, s, width)
    if m.detail:
        for j in range(count*6):
            s = (j+.5)*length/(count*6)
            w.box(s, 39.98, .23, 1.21, .46, GREEN, .57)


def build(m):
    for z, top, paint in [(0, 13.25, TILE), (13.25, 40.7, BUFF)]:
        m.prism(PLAN, z, top, paint, "928982" if top > 40 else False)
    streets = [m.wall(PLAN[i], PLAN[j]) for i, j in [(0,1), (1,2), (2,4)]]
    for i, w in enumerate(streets):
        street(m, w, (5,3,5)[i], i)

    # Mitred ledges run continuously around both Hudson corners.
    def edge(d):
        pts = [streets[0].xy(0, d)]
        for a, b in zip(streets, streets[1:]):
            extra = (a.cs*b.sn-a.sn*b.cs)/(1+a.cs*b.cs+a.sn*b.sn)
            pts.append(a.xy(a.length+d*extra, d))
        return pts+[streets[-1].xy(streets[-1].length, d)]

    for z, h, d, paint in [(8.54,.63,.33,STONE), (9.17,.31,.6,SHADE),
                           (13.05,.21,.31,STONE), (31.27,.43,.35,SHADE),
                           (31.7,.34,.57,STONE), (39.16,.43,.42,STONE),
                           (39.76,.67,.39,GREEN), (40.43,.36,1.56,GREEN),
                           (40.79,.19,1.68,LIP)]:
        m.prism(edge(d)+edge(-.05)[::-1], z, z+h, paint, bottom=True)
    for i in range(4, len(PLAN)):
        w = m.wall(PLAN[i], PLAN[(i+1)%len(PLAN)])
        w.box(w.length/2, 40.68, w.length, .27, .46, TILE, -.14)
        if i in (4, 7, 9, 10):
            for level in range(4):
                for j in range(int(w.length/2.5)):
                    x = (j+.5)*w.length/int(w.length/2.5)
                    z = 24.45+level*3.6
                    w.panel(x, z, 1.11, 2.13, room_window("596871", *w.pt(x,z)), .06)

    core = [(1.97,5.83), (-3.1,6.45), (-3.28,5.01), (-6.35,5.39),
            (-7.03,-.11), (-3.28,-.55), (-3.1,1.08), (1.34,.51)]
    m.prism(core, 40.7, 43.4, brick("896959"), "bcb6a8")
    m.prism([(-.1,-11.45),(7.74,-16.18),(13.39,-6.82),(5.55,-2.09)],
            40.7, 43.7, ashlar("a18b78"), "b5aea4")
    m.box(-2.7,-5.25,40.7,5.5,5.1,.13,"c6a587",-.543)
    m.box(-5,2.6,43.4,1.9,3.8,.27,metal("66797a"),-.123)
    m.box(6.75,-9.2,43.7,2.6,3.4,.28,metal("657576"),-.543)
    if m.detail:
        for k in range(5):
            m.box(6.75+.31*(k-2),-9.2+.51*(k-2),43.98,2.58,.09,.06,LIP,-.543)
        for x in (4, 6, 8):
            m.box(x, 7, 40.7, 1.42, 1.64, .84, metal("8a8680"), -.123)
            m.column(x, 7, 41.54, .51, .1, IRON, 10)
    else:
        m.box(6.75,-9.2,43.98,2.58,3,.06,LIP,-.543)
