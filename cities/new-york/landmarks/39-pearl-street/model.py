"""Former Masury factory at Pearl and Plymouth, Brooklyn."""
from art import brick, metal, room_window

PLACE = dict(name="Masury Paint Works at 39 Pearl Street",
             at=[-73.98730639, 40.70364095], angle=-2.56191,
             group="building", replace=[[0, 0, 3, 3]],
             view=[-2, 0, 8.2, 19.86, 57, 124], frame=615)

X, Y = 13.8, 10.513
IRON = "333336"
STONE = "978879"
RENDER = "c2b3a0"


def escape(m, wall):
    # Plymouth landings span the second and third bays from Pearl.
    def run(a, b, r=.033):
        m.wire(wall.pt(*a), wall.pt(*b), r, IRON)

    for f in range(4):
        z = 4.31 + f*3.1
        wall.box(23.1, z, 4.05, 1.26, .12, IRON, .63)
        for s in (21.09, 25.11):
            run((s, z+.05, 1.22), (s, z+.99, 1.22), .05)
            run((s, z+.99, 0), (s, z+.99, 1.22))
            run((s, z-.8, 0), (s, z, 1.2))
        for j in range(1, 20, 1 if m.detail else 4):
            s = 21.09 + .201*j
            run((s, z+.09, 1.22), (s, z+.99, 1.22), .021)
        for h in (.32, .99):
            run((21.09, z+h, 1.22), (25.11, z+h, 1.22), .044)
        if f:
            for d in (.34, 1.13):
                run((22.05, z-3, d), (24.32, z, d), .066)
            for j in range(1, 13, 1 if m.detail else 2):
                s, h = 22.05 + 2.27*j/13, z-3 + 3*j/13
                run((s, h, .34), (s, h, 1.13), .05)
    for s in (23.65, 24.32):
        run((s, 13.7, .46), (s, 18.02, .46), .04)
        run((s, 18.02, .46), (s, 18.02, -.16))
        run((s, 18.02, -.16), (s, 17.22, -.16))
    for j in range(11):
        run((23.65, 14+j*.32, .46), (24.32, 14+j*.32, .46))
    wall.box(22.7, 3.53, 3.9, .81, .12, IRON, .405)
    for s in (21, 24.4):
        run((s, 3.63, .76), (s, 4.32, .76))


def bays(m, wall, side):
    for f in range(4):
        z = 4.83 + 3.1*f
        for i in range(12 if side in 'NS' else 10):
            s = (i+.5)*wall.length/(12 if side in 'NS' else 10)
            if side == 'W' and not f and i in (4, 5):
                continue
            if side == 'S' and (not f or i in (5, 6)):
                continue
            blind = side == 'E' or (side == 'S' and i != f)
            pair = side == 'N' and i in (5, 6)
            for offset in (-.36, .36) if pair else (0,):
                u = s+offset
                w, h, sill = (.48, 1.1, z+.64) if pair else (1.16, 1.87, z)
                if blind:
                    wall.panel(u, sill, w, h, "ac9e8e", .033)
                    wall.panel(u, sill+.04, w-.09, h-.13, "cdc3b5", .065)
                else:
                    pane = room_window(("4e6067", "61727b", "445562")[(i+2*f)%3],
                                       *wall.pt(s, sill))
                    wall.panel(u, sill, w, h, IRON, .035)
                    wall.panel(u, sill+.08, w-.15, h-.16, pane, .072)
                    if m.detail and not pair:
                        wall.panel(u, sill+h*.5, w-.06, .078, IRON, .108)
                        wall.box(u, sill+h, w+.08, .125, .09, STONE, .048)
                if m.detail:
                    wall.box(u, sill-.105, w+.14, .22, .11, STONE, .087)
                else:
                    wall.panel(u, sill-.12, w+.12, .12, STONE, .056)
            if side == 'W' and m.detail:
                if f == 1 and i in (0, 1, 2, 4, 5):
                    wall.box(s, z, .98, .27, .19, "995744", .16)
                if (f, i) in ((1, 8), (3, 7)):
                    wall.box(s, z, .8, .55, .41, "afaead", .26)
                    wall.panel(s, z+.05, .67, .29, IRON, .56)


def base(m, wall, doors):
    for s, w, z, h in doors:
        wall.panel(s, z, w+.19, h, IRON, .038)
        wall.panel(s, z+.05, w, h-.08, metal("887f78"), .081)
        wall.box(s, z+h, w+.31, .43, .34, metal("555153"), .2)
        if m.detail:
            for j in range(1, int(h/.17)):
                wall.panel(s, z+j*.17, w, .036, "595457", .116)


def build(m):
    m.box(0, 0, 0, 2*X, 2*Y, 16.7, RENDER, top="a5a19b")
    n = m.wall((X, Y), (-X, Y))
    w = m.wall((-X, Y), (-X, -Y))
    e = m.wall((X, -Y), (X, Y))
    south = m.wall((-X, -Y), (X, -Y))
    for wall, side in zip((n, w, e, south), 'NWES'):
        bays(m, wall, side)
        if side in 'NW':
            wall.panel(wall.length/2, 0, wall.length, 4.04, "b19d8e", .016)
            wall.box(wall.length/2, 16.85, wall.length, .23, .19,
                     brick("815849"), .02)
            if m.detail:
                for j in range(int(wall.length/.34)):
                    wall.box(.17+j*.34, 16.65, .16, .18, .2, "926f5c", .073)
    base(m, w, [(1.33, 1.53, 0, 3.63), (10.65, 3.36, 0, 3.25)])
    base(m, n, [(1.23, 1.64, 0, 2.94), (7.9, 1.13, 1.47, 1.56),
                (20.12, 1.72, 0, 2.95), (24.61, 1.06, 1.3, 1.62)])
    w.panel(19.88, 0, 1.48, 2.7, "443c38", .052)
    w.panel(19.88, 0, 1.16, 2.42, "28272a", .09)
    w.panel(10.52, 5.72, .77, .86, "737173", .05)
    for j in range(6):
        w.panel(10.52, 5.8+.13*j, .69, .065, "c9c4bb", .095)
    for s in (12.2, 14.65):
        n.panel(s, 1.98, 1.19, 1.21, "454044", .06)
        if m.detail:
            for j in range(6):
                n.panel(s-.5+.2*j, 1.98, .045, 1.21, "201f20", .1)
    escape(m, n)

    # Raised perimeter and central seam, broken around the brick stair head.
    for x in (-X+.14, X-.14):
        m.box(x, 0, 16.7, .28, 2*Y, .53, RENDER, top="ddd2bf")
    for a, b, y in [(-13.52, 13.52, Y-.14), (-13.52, -1.5, -Y+.14),
                    (2.1, 13.52, -Y+.14)]:
        m.box((a+b)/2, y, 16.7, b-a, .28, .53, RENDER, top="ddd2bf")
    m.box(.3, -Y+1.58, 16.7, 3.6, 3.16, 4.48, brick("976955"))
    m.box(.3, -Y+1.68, 21.18, 3.84, 3.36, .22, "706965")
    m.box(-1.08, 1.44, 16.7, .26, 17.58, .29, "e1daca")
    for x, y in [(-3, 4.8), (-3, .2), (2, 5.1), (2, .8), (6.7, -7.1),
                 (-11.1, 2.3), (11.2, 3.5)]:
        m.box(x, y, 16.7, 1.6, 1.44, .28, "dad1bf", top="ded9cf")
        m.box(x, y, 16.98, 1.24, 1.1, .09, metal("586468"))
        if m.detail:
            m.box(x, y, 17.07, .08, 1.1, .06, "cbc5b7")
    if m.detail:
        for y in (-9.2, 9.2):
            for j in range(23):
                x = -12.1+j*1.1
                if abs(x) > 2.3:
                    m.box(x, y, 16.7, .65, .6, .09, "c9c2b2")
        for x in (-12.7, 12.7):
            for j in range(-7, 8):
                m.box(x, j*1.14, 16.7, .6, .65, .09, "c9c2b2")
