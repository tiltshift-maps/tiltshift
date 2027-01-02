"""Kent Avenue row house and the single-storey bar extension."""
from art import brick, metal, glass, room_window, warm

PLACE = dict(name="229 Kent Avenue", at=[-73.96528754, 40.71672772],
             group="building", replace=[[0, 0, 1.6, 1.6]],
             frame=335, view=[-7.65, 4.7, 5.65, 21.04, 55, 173])

# Walk from the 227 seam along Kent, around the recess and back.
A, B = (-6.851, 8.111), (-11.046, 2.957)
C, D = (-.983, -3.918), (.802, -1.735)
E, F = (10.84, -8.657), (12.984, -5.541)
G = (3.192, 1.2)
iron = metal("373433")
zinc = metal("78736c")
rose = "bd7968"
sash = "ded6c5"


def openings(m, wall, centers, front):
    for z in (4.52, 7.52):
        for i, x in enumerate(centers):
            tint = room_window(("537082", "435766", "627984")[i], *wall.pt(x, z))
            wall.box(x, z, 1.23, .1, 1.86, "503b35", .03)
            wall.panel(x, z+.07, 1.09, 1.72, tint, .103)
            wall.box(x, z-.13, 1.43, .24, .13, rose, .08)
            wall.box(x, z+1.86, 1.44, .16, .22, rose, .05)
            wall.panel(x, z+.92, 1.12, .064, sash, .15)
            if m.detail:
                for s in (-.56, .56):
                    wall.box(x+s, z+.02, .074, .125, 1.82, sash, .091)
                for level in (.05, 1.75):
                    wall.box(x, z+level, 1.05, .08, .067, sash, .084)
                if front:
                    wall.box(x, z+2.065, 1.49, .2, .043, "cc907b", .066)
                    wall.panel(x, z+1.59, 1.02, .14, "a49b88", .13)


def shop(m, w):
    # Separate apartment entry, tavern doors and two fixed lights.
    w.box(1.04, .04, 1.46, .16, 3.38, iron, .05)
    w.panel(1.04, 2.97, 1.25, .39, glass("283234"), .16)
    w.box(1.04, 2.76, 1.52, .24, .13, zinc, .09)
    w.box(1.04, .0, 1.55, .52, .14, "93887b", .22)
    w.box(4.31, .02, 4.32, .14, 3.43, metal("56534b"), .04)
    for i, (x, width) in enumerate(((2.72, .84), (3.61, .84), (4.81, 1.32), (6, .87))):
        base = .52 if i < 2 else .8
        paint = glass("453a31") if i < 2 else glass("70817e")
        w.panel(x, base, width, 2.98-base, paint, .15)
        w.panel(x, 3.09, width, .26, glass("3c494c"), .15)
        if m.detail:
            w.panel(x, .13, width-.12, base-.22, "393636", .15)
            if i < 2:
                w.box(x, .42, width+.02, .14, .1, "785338", .1)
                w.panel(x, .53, .045, 2.44, "886448", .18)
                w.panel(x, 2.29, width, .045, "886448", .18)
            else:
                for j in range(10):
                    w.panel(x, 2.86-j*.085, width-.04, .037, "a29b83", .18)
    for x in (2.22, 4.1, 5.53, 6.49):
        w.box(x, .05, .102, .23, 3.39, iron, .09)
    w.box(3.17, 3.04, 1.88, .36, .35, zinc, .16)
    w.box(5.3, .72, 2.28, .24, .09, zinc, .11)
    if m.detail:
        for x in (.41, 1.67):
            w.box(x, .16, .11, .22, 2.59, metal("484544"), .13)
        for x in (.79, 1.29):
            for z in (.28, 1.3, 2.08):
                w.box(x, z, .41, .07, .63 if z < 2 else .27, "262729", .13)
        w.box(1.49, 1, .06, .12, .2, metal("c4ab7d"), .17)
    # Lantern with bracket and tapered metal hood.
    w.box(1.965, 2.64, .09, .48, .09, iron, .19)
    loc = w.xy(1.965, .34)
    m.column(*loc, 2.38, .115, .32, warm("ffd99b"), 8, upper=.16)
    m.column(*loc, 2.7, .18, .16, iron, 8, upper=.04)
    m.column(*loc, 2.31, .07, .07, iron, 8, upper=.13)


def build(m):
    clay = brick("b96548")
    m.prism([A, B, C, D, E, F], 0, 4.6, clay, "827d73")
    m.prism([A, B, C, G], 4.6, 10.24, clay, "d9d6cc")
    front = m.wall(A, B)
    back = m.wall(C, G)
    shop(m, front)
    openings(m, front, (1.17, 3.38, 5.53), True)
    openings(m, back, (1.12, 3.27, 5.4), False)
    # Cast storefront frieze, then the darker projecting eave.
    for z, depth, h, tint in ((3.45,.26,.09,zinc), (3.54,.23,.29,iron),
                              (3.83,.43,.11,zinc), (3.94,.5,.055,iron),
                              (9.86,.3,.25,iron), (10.11,.56,.13,zinc),
                              (10.24,.64,.08,iron)):
        front.box(3.32, z, 6.58, depth, h, tint, depth/2-.04)
    if m.detail:
        for i in range(36):
            front.box(.17+i*.18, 3.62, .09, .095, .16, metal("72665a"), .207)
        for i in range(14):
            front.box(.22+i*.477, 9.79, .135, .27, .31, "574a40", .22)
    for a, b, z in ((B,C,10.24),(G,A,10.24),(C,G,10.24),
                    (D,E,4.6),(E,F,4.6),(F,G,4.6)):
        side = m.wall(a,b)
        side.box(side.length/2, z-.03, side.length-.14, .14, .19, "b4a89a", -.08)
    # Hatch, flashing, vent stacks and equipment over the kitchen.
    front.box(3.05, 10.24, 1.18, 1.36, .18, zinc, -7.48)
    front.box(3.05, 10.42, .94, 1.12, .07, glass("58646a"), -7.48)
    for x, d, h in ((.6,4.4,.68),(5.48,9.84,.83)):
        front.box(x, 10.24, .55, .84, h, brick("945541"), -d)
        front.box(x, 10.24+h, .65, .94, .1, "b5ab98", -d)
        for s in (-.2,.2):
            m.column(*front.xy(x,-d+s), 10.34+h, .115, .15, iron, 8)
    tail = m.wall(D,E)
    tail.box(5, 4.6, 2.45, 1.36, .46, zinc, -1.6)
    tail.box(5, 5.06, 2.54, 1.45, .07, "b8b7ab", -1.6)
    for x in (4.45,5.55):
        m.column(*tail.xy(x,-1.6), 5.13, .42, .06, iron, 12)
    tail.box(9.15, 4.6, 1.1, 1.2, .29, "aaa79a", -2.5)
    m.column(*tail.xy(9.15,-2.5), 4.89, .32, .59, zinc, 12, upper=.47)
    m.wall(E,F).box(1.15, .02, 1.13, .13, 2.32, iron)
