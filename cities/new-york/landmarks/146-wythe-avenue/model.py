"""The Wythe and North Eighth corner. Local -Y faces Wythe."""
from art import brick, glass, metal, room_window, window

PLACE = dict(name="146 Wythe Avenue · Dolly’s Swing & Dive",
             at=[-73.95990344, 40.72026962], angle=50.76143, group="building",
             replace=[[0, 0, 2, 2]], view=[0, -2.4, 7.3, 19.9, 62, -21])

PLAN = [(-3.624, -8.3122), (3.6194, -8.3122),
        (3.6238, 8.3129), (-3.6194, 8.3129)]
IRON = metal("343338")
STONE = "c19b77"
WINE = "62373b"


def apartments(m, wall, bays, front=False):
    for floor, z in enumerate((4.47, 7.76, 11.05)):
        for i, s in enumerate(bays):
            pane = room_window(("506370", "465863", "65727a")[(i+floor) % 3],
                               *wall.pt(s, z))
            wall.panel(s, z, .89, 2.06, IRON, .036)
            wall.panel(s, z+.07, .75, 1.91, pane, .065)
            wall.panel(s, z+.97, .81, .072, IRON, .09)
            if floor or not front:
                wall.box(s, z-.12, 1.04, .2, .12, STONE, .065)
            wall.box(s, z+2.06, 1.08, .16, .17, STONE, .055)
            if m.detail:
                wall.box(s, z+2.23, 1.15, .21, .07, "d2b391", .08)
                for d in (-.42, .42):
                    wall.box(s+d, z, .06, .12, 2.06, IRON, .054)
                if (i+floor*3) % 5 == 1:
                    wall.panel(s, z+1.65, .75, .33, "998875", .10)
    if front:
        # Projecting window guard over the third shop bay.
        s = bays[2]
        for z in (4.49, 4.98):
            wall.box(s, z, .91, .05, .045, IRON, .39)
            for d in (-.43, .43):
                wall.box(s+d, z, .05, .39, .045, IRON, .17)
        for j in range(-4, 5, 1 if m.detail else 2):
            wall.box(s+j*.107, 4.53, .033, .04, .46, IRON, .39)


def shop(m, w):
    # Burgundy lift sashes, masonry aprons and inset double doors.
    for s in (1.15, 4.63):
        w.box(s, .05, 1.74, .26, .81, brick("aa5340"), .10)
        w.panel(s, .17, 1.26, .57, "debd98", .25)
        w.panel(s, .23, 1.14, .45, "894738", .27)
        if m.detail:
            for j in range(-2, 3):
                w.panel(s+.222*j, .25, .028, .41, "c49778", .29)
        w.box(s, .86, 1.76, .32, .08, IRON, .13)
        w.box(s, .94, 1.74, .21, 2.54, WINE, .09)
        for z, h, color in ((1.02, .7, "574b4a"), (1.8, .96, "55616a"),
                            (2.85, .55, "76828a")):
            w.panel(s, z, 1.58, h, glass(color), .22)
        if m.detail:
            for z in (1.72, 2.76):
                w.box(s, z, 1.64, .1, .073, WINE, .21)
    w.box(2.89, .02, 1.74, .47, .09, STONE, .2)
    w.panel(2.89, .11, 1.74, 3.37, IRON)
    w.panel(2.89, 2.84, 1.55, .54, glass("384049"), .07)
    for s in (2.49, 3.29):
        w.panel(s, .25, .71, 2.41, window("52464a"), .07)
        if m.detail:
            w.box(s+(.31 if s < 3 else -.31), .89, .04, .14, .4, "c6a16a", .106)
    w.box(6.33, .01, 1.66, .15, 3.47, IRON, .05)
    w.panel(6.16, .1, 1.05, 2.31, "23262b", .16)
    w.panel(6.16, 2.55, 1.04, .75, window("9a815b"), .16)
    for s in (.15, 7.02):
        for z, width, h in ((0, .29, .4), (.4, .21, 2.74), (3.14, .28, .34)):
            w.box(s, z, width, .32, h, IRON, .105)
        if m.detail:
            for d in (-.067, 0, .067):
                w.panel(s+d, .51, .025, 2.55, "625658", .28)
    # Blank blade with two brackets.
    for z in (2.46, 3.12):
        w.box(.16, z, .07, .54, .06, IRON, .37)
    w.box(.16, 2.36, .13, .84, .9, IRON, .98)
    for x in (.082, .238):
        w.box(x, 2.43, .03, .71, .76, "ded5be", .98)


def build(m):
    m.prism(PLAN, 0, 14.97, brick("ae503e"), "928e87")
    front, party, rear, side = m.walls(PLAN)
    shop(m, front)
    apartments(m, front, (1.0, 2.75, 4.49, 6.23), True)
    apartments(m, side, (1.19, 3.17, 6.33, 8.41, 10.59, 13.28, 15.35))
    apartments(m, rear, (1, 2.75, 4.49, 6.23))
    for s in (1.35, 3.43, 6.47, 8.52, 11.52, 13.55, 15.53):
        side.box(s, .86, 1.52, .18, 2.59, WINE, .07)
        side.panel(s, .97, 1.33, 1.79, glass("4a5055"), .19)
        side.panel(s, 2.85, 1.33, .51, glass("66717a"), .19)
        side.box(s, .74, 1.66, .27, .12, STONE, .09)
    for w in (front, side):
        for z, h, depth, tint in ((3.48, .11, .43, IRON), (3.59, .49, .31, IRON),
                                  (4.08, .17, .51, IRON), (4.25, .22, .24, STONE),
                                  (13.73, .15, .26, IRON), (13.88, .64, .21, IRON),
                                  (14.52, .19, .47, IRON), (14.71, .26, .58, IRON)):
            w.box(w.length/2, z, w.length, depth, h, tint, depth/2-.04)
        if m.detail:
            n = round(w.length/.45)
            for j in range(n):
                w.box((j+.5)*w.length/n, 13.97, .13, .23, .55, metal("50494a"), .25)
            for z in (3.66, 3.96, 14.59):
                w.box(w.length/2, z, w.length-.06, .19, .06, metal("514e50"), .31)
    for w in (rear, party, side, front):
        w.box(w.length/2, 14.97, w.length-.06, .16, .22, "786c64", -.1)
    # Low service rack and two vents, no bulkhead above the party line.
    m.box(.34, -2.35, 14.97, 1.38, 3.55, .18, IRON)
    for y in (-3.49, -2.35, -1.21):
        m.box(.34, y, 15.15, 1.04, .96, .67, metal("c2bdb1"))
        m.column(.34, y, 15.79, .35, .07 if m.detail else .10, IRON, 12 if m.detail else 6)
        if m.detail:
            for j in range(-3, 4):
                m.box(.34, y+j*.075, 15.86, .57, .025, .03, "9a9994")
    for x, y in ((-1.4, 5.38), (1.82, 3.95)):
        m.column(x, y, 14.97, .21, .56, IRON, 8)
        m.column(x, y, 15.53, .29, .13, "bfb6a7", 8)
