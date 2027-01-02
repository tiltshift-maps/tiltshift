"""Montague at Henry. Positive local Y faces the shopfront."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="128 Montague Street", at=[-73.99425501, 40.69458589],
             angle=-20, group="building", replace=[[0, 0, 1.6, 1.6]],
             view=[0, 3.6, 7.8, 19.86, 60, 178])

# NYC photogrammetric corners in the rotated city plane.
SW, SE = (-4.265, -9.310), (4.283, -9.306)
NE, NW = (4.265, 9.311), (-4.283, 9.306)
stone, wood, iron = "efdfc2", "714635", metal("343135")
green = "154942"


def build(m):
    roof = 15.93
    m.prism([SW, SE, NE, NW], 0, roof, brick("a76850"), cap="e5e2d7")
    front, side, rear = m.wall(NE, NW), m.wall(NW, SW), m.wall(SW, SE)
    front.panel(4.274, 0, 8.548, 15.55, ashlar("cea777"), .015)

    def sash(wall, s, z, h, width, formal=False, ac=False):
        assert width > .3 and h > .4
        pane = room_window("537080", *wall.pt(s, z))
        wall.panel(s, z, width+.15, h+.12, "49352f", .043)
        wall.panel(s, z+.08, width-.05, h-.05, pane, .073)
        wall.box(s, z-.09, width+.28, .25, .14, "d2b897", .095)
        wall.box(s, z+h+.12, width+(.52 if formal else .29), .16,
                 .29 if formal else .17, stone, .056)
        if m.detail:
            wall.panel(s, z+h*.46, width, .075, "e0d6c5", .104)
            for sign in (-1, 1):
                wall.panel(s+sign*(width/2-.02), z+.06, .06, h, "cbbeb0", .102)
                if formal:
                    wall.box(s+sign*width*.46, z-.24, .13, .18, .15, "b29879", .075)
            if ac:
                wall.box(s, z+.04, .51, .37, .35, "cec8b9", .16)
                for i in range(4):
                    wall.panel(s, z+.10+i*.06, .39, .035, "666660", .36)

    for level, (z, h) in enumerate([(6.53, 2.02), (9.87, 1.87), (13.08, 1.57)]):
        for i, s in enumerate((1.46, 4.20, 6.94)):
            sash(front, s, z, h, 1.13 if level < 2 else 1.02, True,
                 (level, i) in ((0, 1), (2, 0), (2, 1)))
        for s in (2.05, 4.33, 8.45, 10.54, 14.64, 16.86):
            sash(side, s, z, h-.12, .96)
        for s in (1.68, 4.27, 6.86):
            sash(rear, s, z, h-.16, 1.04)

    # Panelled entablature and projecting crown.
    for z, depth, height, tint in [(15.10, .22, .10, "56362a"),
                                   (15.20, .17, .37, wood),
                                   (15.57, .43, .16, "56362a"),
                                   (15.73, .56, .20, wood),
                                   (15.93, .61, .075, "94705a")]:
        front.box(4.29, z, 8.54, depth, height, tint, depth/2-.04)
    if m.detail:
        for i in range(5):
            front.panel(.88+1.70*i, 15.26, 1.56, .235, "57352b", .155)
        for i in range(20):
            front.box(.26+.42*i, 15.46, .095, .24, .11, "886047", .21)

    # Raised studio above the garden-level restaurant.
    bay = [(1.36, 9.28), (.52, 10.04), (-3.33, 10.04), (-4.22, 9.28)]
    m.prism(bay, 0, 5.71, wood, cap=False)
    for i, (a, b) in enumerate(zip(bay, bay[1:])):
        w = m.wall(a, b)
        length = w.length
        assert length > .75
        w.box(length/2, 0, length, .14, 1.95, green, .04)
        n = 2 if i == 1 else 1
        for j in range(n):
            s, width = length*(j+.5)/n, length/n-.14
            assert width > .3
            w.panel(s, .12, width, 1.57, glass("29434a"), .13)
            w.panel(s, 2.47, width, 2.21, glass("395567"), .035)
            w.panel(s, 4.82, width, .79, glass("304351"), .035)
            if i == 0:
                w.panel(s, .02, width-.08, 1.74, green, .16)
                w.panel(s, .31, width-.22, 1.32, glass("3d5156"), .19)
                w.box(s+.30, .69, .047, .10, .37, "dbac68", .21)
            elif m.detail:
                w.panel(s, .99, .055, .7, green, .16)
                w.panel(s, 1.45, width, .055, green, .17)
                w.box(s, 4.69, width+.05, .13, .10, "99674a", .04)
        w.box(length/2, 1.88, length, .42, .51, stone, .16)
        for j in range(4*n):
            s = length*(j+.5)/(4*n)
            x, y = w.xy(s, .33)
            m.ellipsoid(x, y, 2.37, .29, .17, .16+.05*(j%3),
                        ("496536", "a85728", "637934")[j%3], 6, 3, w.angle)
            if m.detail:
                m.ellipsoid(*w.xy(s, .45), 2.41, .14, .10, .12,
                            "dd782d" if j%2 else "eea745", 6, 3)
    m.prism([(1.5, 9.26), (.61, 10.2), (-3.43, 10.2), (-4.37, 9.26)],
            5.71, 6.04, "432f2a", cap="716058", bottom=True)
    m.prism([(1.59, 9.25), (.64, 10.29), (-3.46, 10.29), (-4.46, 9.25)],
            6.04, 6.13, wood, bottom=True)

    front.panel(1.44, 0, 2.77, 5.64, "47312b", .055)
    for s in (.90, 2.02):
        front.panel(s, 2.23, 1.01, 2.92, wood, .08)
        front.panel(s, 2.94, .81, 1.99, glass("293c42"), .11)
    front.box(1.44, 5.16, 2.76, .3, .69, "d8c8ab", .12)
    for s in (.18, 2.73):
        front.box(s, 2.19, .17, .32, 2.97, wood, .14)
    m.box(2.81, 9.68, 0, 2.55, .79, 2.2, "826757")
    for i in range(11):
        m.box(3.10, 10.2+i*.25, 0, 1.65, .25, 2.02-.185*i, "655853")
    for x in (2.32, 3.88):
        for i in range(0, 11, 1 if m.detail else 5):
            m.box(x, 10.2+i*.25, 1.99-.185*i, .065, .065, .97, iron)
        m.beam((x, 10.2, 2.92), (x, 12.7, 1.07), .059, iron, 6)
    for j in range(17 if m.detail else 5):
        m.box(-3.88+4.16*j/(16 if m.detail else 4), 10.83, 0, .05, .05, .96, iron)
    m.box(-1.8, 10.83, .92, 4.22, .075, .07, iron)

    # Less documented elevations, with narrower service lights.
    for s in (2.05, 4.33, 8.45, 10.54, 16.86):
        sash(side, s, 2.68, 2.36, 1.19)
        side.panel(s, .24, 1.08, 1.32, glass("374649"), .05)
    side.box(14.64, 0, 1.67, .21, 3.72, wood, .045)
    side.panel(14.64, .74, 1.28, 2.62, glass("344756"), .18)
    side.box(14.64, 3.72, 1.95, .41, .22, stone, .15)
    for s in (1.68, 4.27, 6.86):
        sash(rear, s, 2.8, 2.15, 1.05)

    for w in (side, rear, m.wall(SE, NE)):
        w.box(w.length/2, roof, w.length, .19, .19, "b9ac97", -.095)
    for x, y in [(-3.58, 5.6), (-3.62, .24), (2.86, -3.84)]:
        m.box(x, y, roof, .81, 1.39, .41, "b8ad9f")
        m.box(x, y, roof+.41, .89, 1.47, .09, "edece2")
    for x, y in [(-2.71, 2.85), (-.94, 2.58), (1.19, 6.37),
                                (1.49, -1.33), (3.59, -5.67), (-.9, -5.87)]:
        m.column(x, y, roof, .14, .59, metal("908478"), 8)
        if m.detail:
            m.column(x, y, roof+.49, .195, .08, "544f4a", 8)
