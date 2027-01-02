"""204 Ninth Avenue. Local -Y faces the avenue. +X points downtown."""
from art import brick, glass, metal, room_window

PLACE = dict(name="204 Ninth Avenue", group="building",
             at=[-74.0012851, 40.74597765], angle=-118.7671,
             replace=[[0, 0, 2, 2]], frame=320, view=[0, -9, 10, 20.62, 51, 110])

W, F, BACK = 7.3226, -14.789, 6.559
IRON = metal("383435")
CAP = metal("695444")
STONE = "d2ae89"
ROOF = "d5d0c6"


def rooms(m, wall, street):
    for floor in range(5):
        z = 5.08 + 3.04*floor
        if street:
            wall.panel(W/2, z+1.61, W, .135, STONE, .03)
        for i, s in enumerate((1.33, 3.64, 5.95)):
            pane = room_window(("43535d", "52606a", "374852")[(floor+i)%3],
                               *wall.pt(s, z))
            wall.panel(s, z-.06, 1.28, 1.97, "522f28", .055)
            wall.panel(s, z, 1.09, 1.78, pane, .082)
            wall.panel(s, z+.88, 1.11, .07, "302e2d", .104)
            if street:
                wall.box(s, z+1.79, 1.49, .22, .27, STONE, .069)
                wall.box(s, z-.14, 1.41, .29, .15, STONE, .09)
            if m.detail:
                if street:
                    wall.box(s, z+2.02, 1.57, .27, .075, "efd3aa", .085)
                    wall.panel(s, z+1.84, 1.37, .046, "ac7b59", .2)
                else:
                    wall.box(s, z-.13, 1.35, .23, .13, "ae8871", .08)
                for side in (-.575, .575):
                    wall.box(s+side, z, .07, .11, 1.8, "4e3732", .082)
                wall.panel(s, z+1.61, 1.1, .17, "372c2b", .107)


def escape(m, wall):
    for floor in range(5):
        z = 4.64 + floor*3.04
        wall.box(2.54, z, 4.34, 1.04, .112, IRON, .54)
        wall.box(2.54, z+1.01, 4.34, .065, .071, IRON, 1.03)
        for s in (.41, 2.54, 4.67):
            wall.box(s, z+.11, .069, .07, .92, IRON, 1.03)
        if m.detail:
            for s in (.41, 4.67):
                wall.box(s, z+1, .06, .98, .07, IRON, .51)
                m.beam(wall.pt(s, z-.56), wall.pt(s, z, .88), .047, IRON, 4)
            wall.box(2.54, z+.32, 4.34, .04, .047, IRON, 1.03)
            for i in range(1, 24):
                if i != 12:
                    wall.box(.41+i*.1775, z+.11, .033, .04, .9, IRON, 1.03)
        if floor < 4:
            for d in (.62, .99):
                m.beam(wall.pt(3.68, z+.11, d), wall.pt(1.09, z+3.04, d),
                       .07, IRON, 4)
            if m.detail:
                for i in range(12):
                    wall.box(3.56-i*.215, z+.29+i*.242, .25, .42, .046, IRON, .8)


def shop(m, w):
    wood = "583832"
    w.panel(W/2, 0, W, 4.24, wood)
    # Two leaves at the north end, plate glass, separate apartment entry.
    for s, width, sill in ((.76, .8, .91), (1.64, .8, .91),
                           (3.06, 1.76, .6), (4.86, 1.66, .6),
                           (6.52, .91, .48)):
        w.panel(s, sill, width-.07, 2.49-sill, glass("34464b"), .07)
        w.panel(s, 2.62, width-.07, .55, glass("697b79"), .07)
        if m.detail:
            w.panel(s, .12, width-.12, sill-.24, "795248", .083)
            w.panel(s, .19, width-.24, sill-.38, wood, .1)
    for s in (.14, 2.11, 5.85, 7.19):
        w.box(s, 0, .24, .3, 3.35, wood, .11)
        w.box(s, 0, .26, .34, .44, "74645c", .12)
        w.box(s, 3.05, .26, .35, .24, CAP, .13)
    w.box(2.98, 3.28, 5.84, .31, .79, "803f35", .15)
    w.box(W/2, 4.08, W, .47, .17, CAP, .2)
    if m.detail:
        for s in (1.11, 1.29, 6.85):
            w.box(s, .98, .049, .09, .42, metal("c29662"), .14)
        for z in (3.34, 3.97):
            w.box(2.98, z, 5.71, .05, .054, "d2a677", .33)
        for s in (6, 7.04):
            w.panel(s, .48, .1, 2.02, glass("526467"), .078)


def crown(m, w):
    for z, h, depth, tint in ((19.18,.15,.34,CAP), (19.33,.81,.29,"947254"),
                              (20.14,.19,.63,CAP), (20.33,.25,.79,"886846"),
                              (20.58,.15,.93,CAP)):
        w.box(W/2, z, W, depth, h, tint, depth/2-.04)
    for i in range(5):
        s = .215+1.723*i
        w.box(s, 19.27, .31, .48, .88, CAP, .23)
        w.box(s, 19.88, .37, .64, .28, "ac865d", .31)
        if m.detail:
            w.box(s, 19.4, .18, .19, .51, "b89972", .48)
            if i < 4:
                w.panel(s+.861, 19.46, 1.16, .54, "654733", .27)
                w.panel(s+.861, 19.53, 1.02, .4, "967452", .3)
                for k in range(5):
                    w.box(s+.27+k*.29, 20.08, .12, .21, .12, "d0aa7d", .39)


def build(m):
    m.box(0, 0, 0, W, -2*F, 4.5, brick("865340"), top=ROOF, bottom=False)
    m.box(0, (F+BACK)/2, 4.5, W, BACK-F, 15.8, brick("a45640"),
          top=ROOF, bottom=False)
    front = m.wall((-W/2, F), (W/2, F))
    rear = m.wall((W/2, BACK), (-W/2, BACK))
    shop(m, front)
    rooms(m, front, True)
    rooms(m, rear, False)
    escape(m, front)
    crown(m, front)
    for x in (-3.56, 3.56):
        m.box(x, -4.115, 20.3, .19, 21.348, .4, "b69c86")
        m.box(x, 10.674, 4.5, .19, 8.23, .3, "b69c86")
    m.box(0, 6.45, 20.3, 6.92, .21, .33, "ad9786")
    m.box(0, 14.68, 4.5, 6.92, .21, .28, "ad9786")
    # Low roof lights and a small rear service run.
    for x, y, a, b in ((-2.65, -8, 1.29, 2.51), (1.54, -3.4, 1.32, 1.81)):
        m.box(x, y, 20.3, a, b, .24, CAP)
        m.box(x, y, 20.54, a-.17, b-.17, .15, glass("687478"))
        if m.detail:
            for dy in (-.46, 0, .46):
                m.box(x, y+dy, 20.69, a-.14, .049, .04, CAP)
    for x,y,z in ((-2.84, 1.57, 20.3), (2.74, 4.42, 20.3), (1.8, 11, 4.5)):
        m.column(x, y, z, .23, .78, metal("92877b"), 8)
        m.column(x, y, z+.78, .34, .15, CAP, 8)
    m.box(-2.45, 10.1, 4.5, 1.31, 2.1, .72, metal("979690"))
    m.column(-2.45, 10.1, 5.22, .45, .09, IRON, 10)
