from math import pi, sin, cos
from art import glass, metal, room_window

PLACE = dict(name="Sweeney Building", group="building",
             at=[-73.99100364, 40.70303883], angle=-2.56,
             view=[0, 2, 24, 18.90, 44, -149], frame=420,
             replace=[[0, 0, 4, 4]],
             buildingCut=[[-19.695, 2.37, .20, 28.4]])

X, Y = 19.8, 17.47
stone = "acb5b9"
trim = "c4cbca"
iron = metal("35434b")
shade = "75848d"


def facade(m, wall, side):
    count = 8 if side % 2 == 0 else 7
    pitch = wall.length / count
    mid = wall.length / 2
    west = side == 3
    panel = wall.panel
    # The concrete is left flush at the party wall.
    if not west:
        wall.box(mid, 1.16, wall.length, .35, .3, trim)
        wall.box(mid, 9.47, wall.length, .36, .22, trim)
    for z in (37.62, 41.78, 45.55):
        wall.box(mid, z, wall.length, .52, .22, trim)
    if m.detail:
        for j in range(1, count):
            wall.box(j*pitch, 25 if west else 1.46, 1.26, .32,
                     16.7 if west else 40.24, stone)
        for j in range(count*4):
            wall.box((j+.5)*pitch/4, 45.7, .44, .67, .32, shade, .12)
        for j in range(25 if west else 61):
            panel(mid, 41.5-j*.66, wall.length, .065, "89959e", .185)
    for bay in range(count):
        s = (bay+.5)*pitch
        end = bay in (0, count-1)
        width = 2.83 if end else 3.32
        lobby = side == 1 and bay == 3
        service = side == 0 and bay == 0
        if not west and not lobby and not service:
            panel(s, .14, width, .77, iron)
            if m.detail:
                for i in range(-4, 5):
                    panel(s+i*.29, .14, .06, .77, shade, .09)
        for floor in range(7 if west else 1, 12):
            z = (1.64 if floor == 1 else 6.02 if floor == 2
                 else 10.18+(floor-3)*4.0 + (.35 if floor == 11 else 0))
            h = 2.73 if floor < 3 else 2.61
            w = width
            if floor == 1 and (lobby or service):
                panel(s, 0, 3.5, 4.48, iron, .21)
                if lobby:
                    for i in range(-1, 2):
                        panel(s+1.08*i, .12, .98, 3.12, glass("526c72"), .25)
                    wall.box(s, 3.32, 4.44, 2.32, .21, iron, 1.14)
                    wall.box(s, 3.53, 4.44, 2.32, .08, trim, 1.14)
                    if m.detail:
                        for i in (-1, 1):
                            wall.box(s+i*1.98, 0, .11, .11, 3.32, iron, 2)
                continue
            color = ("4e697b", "597586", "627e8c")[(floor*3+bay*5+side+floor*bay)%3]
            pane = room_window(color, *wall.pt(s, z))
            triple = floor == 10 and not end
            curved = floor == 2 or floor == 10
            if triple:
                for i in (-1, 0, 1):
                    c = s+1.17*i
                    if m.detail:
                        wall.arch(c, z-.09, 1.13, 3.23, iron, .225, 8)
                        wall.box(c+.56, z-.35, .3, .46, .35, trim, .1)
                    wall.arch(c, z, .96, 3, pane, .27, 6 if m.detail else 3)
            elif curved:
                # Shallow segmental heads over three lights.
                for offset, extra, paint in ((.22,.12,iron),(.26,0,pane)):
                    if extra and not m.detail:
                        continue
                    panel(s, z-extra, w+2*extra, h-.48+extra, paint, offset)
                    base = wall.pt(s, z+h-.48, offset)
                    def arc(i):
                        a = i*pi/8
                        return wall.pt(s+(w/2+extra)*cos(a),
                                       z+h-.48+(.54+extra)*sin(a), offset)
                    for i in range(8):
                        m.tri(base, arc(i), arc(i+1), paint)
            else:
                if m.detail:
                    panel(s, z-.1, w+.22, h+.22, iron, .21)
                panel(s, z, w, h, pane, .25)
            if m.detail:
                if not triple:
                    for i in (-1, 1):
                        panel(s+i*w/6, z, .115, h-(.09 if curved else 0), iron, .31)
                panel(s, z+1.55, w, .11, iron, .32)
                panel(s, z-.18, w+.31, .11, trim, .34)
                if 3 <= floor <= 9:
                    panel(s, z+h+.34, w, .49, "909da4", .21)
                    panel(s, z+h+.41, w-.18, .35, "b2bbbf", .245)


def build(m):
    ring = [(-X,-Y), (X,-Y), (X,Y), (-X,Y)]
    m.prism(ring, 0, 46.2, stone, cap="b6aba0")
    for i, a in enumerate(ring):
        facade(m, m.wall(a, ring[(i+1)%4]), i)
    m.box(0, 0, 45.97, 40.84, 36.18, .22, trim)
    for i in (-1, 1):
        m.box(0, i*17.28, 46.2, 39.6, .38, 1.04, trim)
        m.box(i*19.61, 0, 46.2, .38, 34.18, 1.04, trim)
    # Registered cabana roof and the stepped mechanical island.
    cabins = [(-17,13.35), (-17,7.65), (-13.8,7.65), (-13.8,-6.7),
              (-14.65,-6.7), (-14.65,-14.35), (-9.5,-14.35), (-9.5,9.05),
              (17.15,9.05), (17.15,5.85), (19.15,5.85), (19.15,13.35)]
    m.prism(cabins, 46.2, 49.4, shade, cap="d4d6cf")
    m.box(-3, -1.4, 46.2, 4.5, 8.6, 3, shade)
    m.box(9.25, .15, 46.2, 6.5, 9.3, 4.6, stone, top="dedbd0")
    m.box(2.6, -1.7, 46.2, 6.7, 11.1, 4.9, "808789")
    m.box(2.6, -4.75, 51.1, 5.7, 4.05, 2, "b9bdb8")
    for x in (1.24, 3.96):
        m.column(x, -4.75, 53.1, 1.18, .13, iron, 10)
        if m.detail:
            for i in range(3):
                m.box(x, -4.75, 53.23, .24, 2.06, .09, trim, i*pi/3)
    m.column(2.6, .55, 51.1, 1.92, 3.75, "a67c58", 14, cap=False)
    m.column(2.6, .55, 54.85, 2.07, 1.1, "b89978", 14, upper=.09)
    if m.detail:
        for i in range(4):
            m.column(2.6, .55, 51.45+i, 1.96, .09, iron, 14, cap=False)
        for j in range(6):
            x = -14+j*5.6
            m.box(x, 13.38, 46.35, 4.65, .1, 2.42, glass("425867"))
            m.box(x+2.7, 15.1, 46.2, .16, 3.45, 1.87, "886c58")
        for j in range(4):
            m.box(-16.8, -11+j*5, 46.2, 4, .16, 1.87, "886c58")
        for x in (-6, -3, 3, 6, 12, 15):
            m.box(x, -13, 46.2, 1.2, 2.35, .38, "d3c7b5")
            m.box(x, -12.2, 46.58, 1.17, .63, .27, "ece1d0")
        for x in (-8, 0, 9, 17):
            m.box(x, -13, 46.2, 1.14, 3, .64, "8a6856")
            m.box(x, -13, 46.84, 1.1, 2.9, .52, "637661")
