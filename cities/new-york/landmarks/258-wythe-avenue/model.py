"""258 Wythe. Local X follows the shopfront toward North Third."""
from art import brick, glass, metal, room_window, warm

PLACE = dict(name="258 Wythe Avenue", group="building",
             at=[-73.96328716, 40.71711197], angle=50.224163,
             view=[.35, -2.4, 7.6, 20.65, 59, -29],
             replace=[[0, 0, 2, 2]])

PLAN = [(-2.7012, -7.6206), (4.6694, -7.6206), (4.6737, 5.4538),
        (4.6741, 6.6167), (-6.2862, 6.0757), (-6.1944, .0517),
        (-3.3412, .0517)]
RUST = brick("ad6046")
IRON = metal("403e3a")
STONE = "9c8975"
WOOD = "91512e"


def sash(m, wall, s, z, width, front=False):
    h = 1.99 if front else 1.78
    pane = room_window("59717a", *wall.pt(s, z))
    wall.box(s, z, width, .12, h, IRON, .035)
    wall.panel(s, z+.09, width-.16, h-.18, pane, .119)
    wall.box(s, z-.115, width+.19, .26, .115, STONE, .08)
    if m.detail:
        wall.box(s, z+h*.49, width-.1, .082, .067, IRON, .121)
        wall.box(s, z+h, width+.14, .16, .14, brick("8c4737"), .034)
        for u in (-1, 1):
            wall.box(s+u*(width/2-.048), z+.02, .061, .06, h-.04, "66554c", .112)


def cafe(m, w):
    # Two folding screens divided by a banded brick pier. Entry beside pier.
    for c in (1.91, 5.46):
        w.box(c, .21, 3.17, .18, 3.27, WOOD, .055)
        for i in range(5):
            x = c + (i-2)*.612
            door = c > 3 and i == 0
            tint = glass("34494a") if door else glass("506567")
            w.panel(x, .39, .515, 2.26, tint, .17)
            if m.detail:
                w.box(x-.277, .32, .052, .07, 2.44, "b87848", .16)
                w.box(x, .295, .54, .06, .055, "613c29", .156)
                if door:
                    w.box(x+.188, 1.06, .038, .13, .48, metal("caa367"), .21)
        for i in (-1, 1):
            w.panel(c+i*.764, 2.83, 1.43, .52, glass("435758"), .17)
        w.box(c, 2.69, 3.16, .125, .105, "673c2a", .142)
        w.box(c, 0, 3.21, .55, .21, STONE, .235)
    w.box(3.685, 0, .37, .24, 3.51, RUST, .082)
    if m.detail:
        for z in (.62, 1.49, 2.36):
            w.box(3.685, z, .37, .31, .124, STONE, .075)
        for x, z in ((3.685, 1.96), (.17, 2.91), (7.20, 2.91)):
            w.box(x, z, .085, .46, .09, IRON, .19)
            m.column(*w.xy(x, .365), z-.21, .122, .23, warm("ffe5c3"), 10)
    # Sewn stripes on both sides of the slope, with a hanging valance.
    for i in range(24):
        for a, b, color in ((0, .19, "357469"), (.19, 1, "f4e8ce")):
            l, r = [.085+.30*(i+t) for t in (a, b)]
            A, B = w.pt(l, 3.12, 1.14), w.pt(r, 3.12, 1.14)
            C, D = w.pt(r, 3.69, 0), w.pt(l, 3.69, 0)
            m.quad(A, B, C, D, color)
            m.quad(D, C, B, A, color)
            m.quad(w.pt(l, 2.91, 1.14), w.pt(r, 2.91, 1.14), B, A, color)
    for s in (.15, 3.685, 7.22):
        m.beam(w.pt(s, 2.82), w.pt(s, 3.09, 1.14), .031, IRON)


def build(m):
    roof = "8c8983"
    m.prism(PLAN, 0, 14.5, brick("925846"), cap=roof)
    walls = list(m.walls(PLAN))
    front = walls[0]
    front.box(3.685, 3.72, 7.34, .09, 10.78, RUST, .012)
    cafe(m, front)
    for z in (4.51, 7.73, 10.95):
        for s in (.98, 2.49, 4.88, 6.39):
            sash(m, front, s, z, 1.11, True)
        for s in (1.05, 2.57, 4.91, 6.45, 8.47, 9.91):
            sash(m, walls[3], s, z, .96)
        for s in (1.35, 4.22, 6.32):
            sash(m, walls[6], s, z, .91)
        sash(m, walls[5], 1.26, z, .93)
    for s in (1.03, 2.58, 6.45, 9.88):
        sash(m, walls[3], s, 1.17, .97)
    walls[5].box(1.3, 0, 1.27, .15, 2.7, IRON, .052)
    walls[5].panel(1.3, .6, 1.05, 1.89, glass("405352"), .16)

    for s in (.17, 3.685, 7.2):
        front.box(s, 3.81, .286, .215, 9.95, RUST, .064)
        if m.detail:
            for z in (4.09, 7.31, 10.53, 13.37):
                front.box(s, z, .34, .29, .145, brick("bf7253"), .071)
    for z, d, h, color in ((3.71, .34, .16, IRON), (3.87, .23, .19, RUST),
                           (13.44, .28, .15, STONE), (13.59, .24, .5, RUST),
                           (14.09, .44, .14, IRON), (14.23, .58, .18, metal("706556"))):
        front.box(3.685, z, 7.36, d, h, color, d*.41)
    if m.detail:
        for i in range(19):
            front.box(.3+i*.376, 13.79, .145, .35, .30, brick("ca805a"), .165)
        for z in (4.19, 7.41, 10.63):
            for s in (1.735, 5.635):
                front.box(s, z, 2.91, .21, .085, brick("ce8664"), .052)

    for i, w in enumerate(walls):
        h = .98 if i == 0 else .36
        w.box(w.length/2, 14.5, w.length, .17, h-.08, RUST, -.085)
        w.box(w.length/2, 14.5+h-.08, w.length, .19, .08, "c2b39d", -.095)
    # Registered high roof follows the dogleg at the head of the side court.
    head = [PLAN[5], PLAN[6], (-.79, .094), (-.84, 3.556), (-6.246, 3.427)]
    m.prism(head, 14.5, 16.8, brick("94523d"), cap="b6afa2")
    m.box(-4.53, 1.85, 16.8, 1.84, 1.72, .16, IRON)
    m.box(-4.53, 1.85, 16.96, 1.57, 1.47, .09, glass("789196"))
    m.box(-1.18, -5.72, 14.5, 1.54, 1.18, .22, IRON)
    m.box(-1.18, -5.72, 14.72, 1.39, 1.07, .79, metal("adaea1"))
    m.box(-4.53, 1.85, 17.05, .064, 1.47, .05, IRON)
    if m.detail:
        m.column(-1.18, -5.72, 15.51, .41, .06, IRON, 12)
        for i in range(5):
            m.box(-1.18, -6.261, 14.84+.12*i, 1.13, .062, .061, IRON)
        for x, y in ((2.72, 3.92), (1.77, -3.4), (-2.1, 4.96)):
            m.column(x, y, 14.5, .13, .49, metal("7c7972"), 8)
            m.column(x, y, 14.99, .19, .09, IRON, 8)
