"""The little gallery between the warehouse and the west tower."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="515 West 19th Street", group="building",
             at=[-74.00666842, 40.74577193], angle=-29.1,
             replace=[[0, 0, 1.4, 2]], anchor=[0, -10, 9],
             view=[0, -13, 4.5, 21.35, 54, 36])

F = -13.63
IRON = metal("29292e")
SLATE = "414149"
STONE = "88817e"
MASONRY = brick("565251")


def build(m):
    # Local x runs east along 19th. Fit west to command 86 and east
    # to the High Line group's actual tower. Step around command 4.
    def left(y):
        return -2.928 - .00146*(y-F)

    def right(y):
        return 3.112 - .00204*(y-F)

    for a, b, h, roof in [(F, .25, 8.4, "a7a29a"), (.25, 6.98, 5.2, "8c8982"),
                          (6.98, 13.87, 9.3, "c1bbb1")]:
        ring = [(left(a), a), (right(a), a), (right(b), b), (left(b), b)]
        if a == 6.98:
            ring[2:] = [(right(b), 13.877), (-2.39, 13.864),
                        (-2.39, 13.68), (left(b), 13.68)]
        m.prism(ring, 0, h, MASONRY if a == F else brick("78665b"), cap=roof)
        for x in (left(a)+.095, right(a)-.095):
            m.box(x, (a+b)/2, h, .14, b-a-.42, .19 if a == F else .14, "726d68")

    # Raised lights in the roof and service plant, with a low connecting roof.
    for y, z, w, d in [(-9, 8.4, 1.65, 2.1), (-3.6, 8.4, 2.5, 1.6),
                       (3.7, 5.2, 2.25, 2.8)]:
        m.box(.56, y, z, w, d, .21, SLATE)
        m.box(.56, y, z+.21, w-.18, d-.18, .08, glass("76929b"))
        if m.detail:
            for i in (-1, 0, 1):
                m.box(.56, y+i*d/4, z+.29, w-.18, .048, .04, IRON)
    for x, y, z in [(-1.72, -10.8, 8.4), (-1.72, -9.3, 8.4), (1.62, 9.2, 9.3)]:
        m.box(x, y, z, 1.06, 1.27, .13, SLATE)
        m.box(x, y, z+.13, .95, 1.16, .5, "c1bcb0")
        m.column(x, y, z+.63, .37, .055, IRON, 10)
        if m.detail:
            m.column(x, y, z+.685, .12, .04, STONE, 8)
            for i in range(-2, 3):
                m.box(x+i*.12, y, z+.702, .025, .54, .025, STONE)
    for y, z in [(.25, 5.2), (6.98, 5.2)]:
        wall = m.wall((2.8, y), (-2.8, y)) if y < 1 else m.wall((-2.8, y), (2.8, y))
        for s in (1.1, 2.8, 4.5):
            wall.panel(s, z+.55, 1.14, 1.84, IRON)
            wall.panel(s, z+.63, .96, 1.66, room_window("566974", *wall.pt(s, z+.63)), .065)
            if m.detail:
                wall.box(s, z+.43, 1.3, .22, .12, STONE, .07)
                wall.panel(s, z+1.44, .98, .07, IRON, .09)
    facade(m)
    stoop(m)


def facade(m):
    def trim(x, z, w, h, tint, depth=.12):
        m.box(x, F-depth/2, z, w, depth, h, tint)

    wall = m.wall((0, F), (3, F))

    def sash(x, z, w, h, cols=3, rows=4):
        assert w > .18 and h > .18 and cols > 0 and rows > 0
        trim(x, z, w, h, IRON, .065)
        wall.panel(x, z+.07, w-.14, h-.14, room_window("526471", x, F, z), .085)
        for i in range(1, rows):
            if m.detail or i*2 == rows:
                wall.panel(x, z+i*h/rows-.02, w-.12, .055 if i*2 == rows else .03, IRON, .11)
        if m.detail:
            for i in range(1, cols):
                wall.panel(x+w*(i/cols-.5), z+.06, .035, h-.12, IRON, .135)

    for x, z, w, h in [(-1.75, 2.85, 1.28, 1.77),
                        *((x, 5.65, .96, 1.94) for x in (-1.75, .08, 1.91))]:
        sash(x, z, w, h)
        trim(x, z-.12, w+.16, .12, SLATE, .21)
        trim(x, z+h, w+.23, .25, SLATE)
    trim(.1, 5.00, 1.95, .28, "625e57", .31)
    trim(-1.75, 1.92, 1.54, .32, SLATE)
    trim(.95, 1.56, 4.16, .19, SLATE)
    trim(-2.68, 1.56, .46, .19, SLATE)
    trim(1.54, 4.62, 2.92, .18, IRON, .17)
    trim(1.67, 1.75, .24, 2.87, SLATE, .16)
    sash(.98, 3.65, 1.14, .97, 3, 2)
    sash(2.22, 3.65, .86, .97, 2, 2)
    sash(2.22, 1.75, .86, 1.9, 1, 1)
    for x, z, w, h in [(-1.75, .01, 1.22, 1.91), (.98, 1.35, 1.14, 2.30)]:
        trim(x, z, w, h, IRON, .08)
        wall.panel(x, z+.04, w-.12, h-.12, "90513a", .105)
        if m.detail:
            for dx in (-.28, 0, .28):
                wall.panel(x+dx, z+.12, .23, h-.32, "763e30", .13)
            trim(x+.42, z+.88, .055, .27, metal("bc9564"), .19)
    if m.detail:
        wall.panel(-1.75, 1.16, .25, .28, IRON, .155)
        for i in range(7):
            m.beam((.23+i*.43, F-.17, 4.71), (.23+i*.43, F-.22, 4.71), .048, "90483e", 8)
        m.beam((1.67, F-.15, 4.28), (1.67, F-.51, 4.13), .035, IRON)
        m.column(1.67, F-.51, 3.97, .19, .18, metal("75777a"), 10, upper=.045)
        for x in (-2.59, 2.72):
            for z in (5.91, 7.66):
                def point(i):
                    r = .146 if i%2 == 0 else .062
                    return (x+r*sin(i*pi/5), F-.09, z+r*cos(i*pi/5))
                for i in range(10):
                    m.tri((x, F-.15, z), point(i+1), point(i), "784543")
    # Stepped brick corbels below the sheet metal crown.
    trim(.09, 8.13, 5.58, .19, MASONRY, .17)
    for i in range(10):
        x = -2.43+i*.56
        trim(x, 7.91, .22, .22, MASONRY, .15)
        if m.detail:
            trim(x, 7.80, .20, .11, MASONRY, .11)
            if i < 9:
                trim(x+.28, 7.82, .08, .09, MASONRY, .1)
    if m.detail:
        for i in range(27):
            trim(-2.51+i*.20, 8.32, .105, .12, IRON, .245)
    m.box(.09, F+.07, 8.32, 5.86, .32, .39, MASONRY)
    trim(.09, 8.44, 5.62, .13, IRON, .32)
    trim(.09, 8.57, 5.75, .16, SLATE, .42)
    m.box(.09, F-.16, 8.73, 5.98, .74, .16, IRON, top="877f75")


def stoop(m):
    # Right-hand flight turning onto the raised landing.
    m.box(1, F-.75, 0, 1.82, 1.5, 1.35, "686262")
    m.box(1, F-1.46, 1.35, 1.82, .21, .34, STONE)
    for x in (.34, 1, 1.66):
        m.box(x, F-1.46, .91, .43, .24, .44, brick("514948"))
    m.box(-1.88, F-1.44, 0, 1.84, .22, .73, STONE)
    for i in range(7):
        m.box(2.45, F-.125-i*.25, 0, 1.08, .25, (7-i)*1.35/8, "646065")
    for x, w, z in [(1, 1.69, 1.69), (-1.88, 1.72, .73), (-.44, 1, 0)]:
        h = .23 if z else .88
        n = 3 if z else 6
        for i in range(n+1):
            m.box(x+w*(i/n-.5), F-1.45, z, .046, .046, h, IRON)
        m.box(x, F-1.45, z+h, w+.05, .05, .05, IRON)
    for x in (1.94, 2.96):
        for y, z in [(.23, 1.16), (1.61, .17)]:
            m.box(x, F-y, z, .048, .048, .82, IRON)
        m.beam((x, F-.23, 1.98), (x, F-1.61, .99), .034, IRON)
    if m.detail:
        m.ellipsoid(-.49, F-.74, .73, .37, .39, .76, "476144")
