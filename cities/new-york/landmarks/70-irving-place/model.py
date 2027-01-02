"""70 Irving Place. Local +x runs down Irving toward East 18th."""
from art import brick, metal, glass, room_window

PLACE = dict(name="70 Irving Place", at=[-73.98656811, 40.73656247],
             angle=-118.58505, group="building", replace=[[0, 0, 2, 2]],
             view=[0, -12, 9.6, 20.94, 44, 111], detail=52, frame=320)

PLAN = [(-7.771, -12.492), (7.718, -12.492), (7.718, -4.293),
        (6.306, -3.401), (6.306, 3.276), (7.718, 3.659),
        (7.718, 12.474), (-7.770, 12.474), (-7.770, 7.992),
        (-7.770, 3.813), (-6.148, 3.276), (-6.148, -3.401),
        (-7.770, -4.128)]
CREAM = brick("e1cda9")
FRAME = metal("34373a")
CAP = "f0dfc0"
DECK = 16.75


def sash(m, wall, x, z, width, h, front=False, grille=False):
    tint = room_window("45606c", *wall.pt(x, z))
    wall.panel(x, z, width, h, FRAME, .035)
    wall.panel(x, z+.08, width-.16, h-.16, tint, .065)
    if front or m.detail:
        wall.box(x, z-.075, width+.13, .19, .085, CAP, .06)
        wall.panel(x, z+h*.49, width-.1, .052, FRAME, .09)
        for dx in ((-.26, .26) if width > 2 else (0,)):
            wall.panel(x+dx*width, z+.05, .065, h-.1, FRAME, .1)
    if m.detail and front:
        for sign in (-1, 1):
            for f in (.25, .74):
                wall.panel(x+sign*width*.38, z+h*f, width*.22, .035, FRAME, .095)
        if grille:
            for j in range(1, int(width*7)):
                wall.panel(x+width*(j/int(width*7)-.5), z, .03, h, FRAME, .13)


def entry(m, w):
    x = 7.64
    w.panel(x, 0, 2.35, 2.88, "302926", .04)
    for sign in (-1, 1):
        p = x+sign*1.35
        w.box(p, 0, .48, .52, 3.18, "e7ca91", .21)
        w.panel(x+sign*.49, .28, .84, 2.02, glass("33464b"), .09)
        for z in (.28, .48, 1.95, 2.35):
            w.panel(p, z, .48, .045, "a08563", .485)
        if m.detail:
            w.box(x+sign*.12, .96, .045, .07, .46, metal("bb945b"), .12)
            w.box(p, 2.03, .11, .28, .09, FRAME, .57)
            w.box(p, 1.76, .16, .16, .29, "ffe2a4", .68)
            w.box(p, 1.72, .2, .2, .055, FRAME, .68)
    w.box(x, 2.88, 2.24, .5, .30, "e7ca91", .2)
    w.box(x, 0, 2.19, .53, .09, "ad9f8e", .22)
    # Deep blue fabric hood, pitched shoulders and straight valance.
    w.box(x, 2.52, 3.28, 2.82, .32, "20283e", 1.4)
    m.sides([(a, b) for a, b in (w.xy(x-1.64, 2.81), w.xy(x+1.64, 2.81),
                                w.xy(x+1.64, 0), w.xy(x-1.64, 0))], 2.84,
            [w.xy(x-1.32, 2.81), w.xy(x+1.32, 2.81),
             w.xy(x+1.32), w.xy(x-1.32)], 3.14, "303956")
    w.box(x, 3.14, 2.64, 2.81, .03, "37405a", 1.405)


def avenue(m, w):
    entry(m, w)
    for x, width in [(2.96, 3.76), (9.94, 1.03), (12.17, 1.03), (14.21, 1.49)]:
        sash(m, w, x, .65, width, 1.83, True, True)
    for i in range(5):
        z = 3.52+i*2.716
        for j, (x, width) in enumerate([(3.15, 3.55), (7.73, 2.32), (12.31, 3.55)]):
            sash(m, w, x, z, width, 1.65, True)
            if j != 1:
                for sign in (-1, 1):
                    for k in range(6):
                        w.box(x+sign*2.3, z+.04+.286*k, 1.0, .105, .112,
                              "ecd9b7", .035)
            if (i, j) in {(0, 1), (1, 0), (2, 2), (3, 0), (3, 2), (4, 1)}:
                a = x+width*(.34 if i != 4 else -.34)
                w.box(a, z+.035, .64, .55, .39, metal("aca99b"), .27)
                if m.detail:
                    for k in range(4):
                        w.panel(a, z+.09+k*.075, .52, .04, "555b58", .56)
    w.box(7.744, 16.23, 15.47, .21, .13, CAP, .085)
    if m.detail:
        for i in range(44):
            w.box(.22+i*.35, 16.36, .17, .16, .16, CAP, .07)
    w.box(7.744, 16.52, 15.47, .31, .14, CAP, .12)
    for x in (1.02, 5.45, 9.99, 14.46):
        w.box(x, 17.22, 1.96, .28, .36, CREAM, -.14)
        w.box(x, 17.58, 2.01, .36, .09, CAP, -.14)


def roof(m, walls):
    for w in walls:
        w.box(w.length/2, DECK, w.length, .28, .47, CREAM, -.14, top=CAP)
    # Central elevator head, lower access house, vents and small condenser bank.
    for x, y, a, b, top in [(-1.54, -.55, 3.15, 3.83, 20.2),
                             (.47, 2.16, 2.86, 1.58, 19.16)]:
        m.box(x, y, DECK, a, b, top-DECK-.16, brick("ac9078"))
        m.box(x, y, top-.16, a+.21, b+.21, .16, metal("716c65"), top="b4afa3")
        m.box(x, y-b/2, 17, 1, .09, 1.74, metal("625e56"))
    for x, y in [(2, -.68), (2, .5), (.83, -1.78)]:
        m.box(x, y, DECK, .92, .98, .72, metal("aaa79d"))
        m.column(x, y, 17.47, .35, .08, FRAME, 8)
    for x, y in [(-4, -3), (3.08, 2.42), (3.6, -.88), (-3.64, 2.02)]:
        m.column(x, y, DECK, .15, .93, metal("827b73"), 8)
        m.column(x, y, 17.68, .21, .1, FRAME, 8)


def build(m):
    m.prism(PLAN, 0, DECK, CREAM, cap="cdc9bd")
    walls = [m.wall(a, b) for a, b in zip(PLAN, PLAN[1:]+PLAN[:1])]
    avenue(m, walls[0])
    for i in range(6):
        z = .69 if not i else 3.52+(i-1)*2.716
        for x, width in [(2, 2.55), (5.15, 1.55), (7.75, 1.26),
                         (10.35, 1.55), (13.5, 2.55)]:
            sash(m, walls[6], x, z, width, 1.61)
        for side in (3, 10):
            for x in (1.15, 3.32, 5.55):
                sash(m, walls[side], x, z+.18, .95, 1.36)
        sash(m, walls[7], 2, z, 1.66, 1.61)
    roof(m, walls)
