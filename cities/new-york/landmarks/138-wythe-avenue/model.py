"""Wythe Avenue six-flat, looking up the block toward the old firehouse."""
from art import glass, metal, room_window

PLACE = dict(name="138 Wythe Avenue", at=[-73.95979242, 40.72037683],
             group="building", angle=50.761, replace=[[0, 0, 2, 2]],
             view=[0, -4.7, 5.45, 20.36, 46, -76], detail=52)

# Survey vertices in street axes, including the registration points on both lots.
PLAN = [(-3.890, -8.580), (3.886, -8.580), (3.889, .167),
        (3.891, 8.581), (-3.886, 8.581), (-3.886, 8.045), (-3.889, -5.156)]
ZINC = metal("586361")
LIME = "dbd8be"
REVEAL = "344343"


def sash(m, wall, s, z, w, h, index, unit=False, guard=False):
    assert w > .4 and h > .8
    pane = room_window(("486574", "57717a", "3d5867")[index % 3], *wall.pt(s, z))
    wall.box(s, z-.085, w+.19, .13, h+.18, REVEAL, .055)
    wall.panel(s, z, w, h, pane, .14)
    wall.box(s, z-.135, w+.33, .24, .11, "aaa994", .095)
    wall.panel(s, z+h*.48, w, .064, LIME, .17)
    if m.detail:
        for sign in (-1, 1):
            wall.box(s+sign*(w/2+.023), z-.02, .065, .065, h+.06, "c8ccb9", .144)
        wall.box(s, z+h+.015, w+.23, .20, .095, "778676", .09)
        wall.panel(s, z+h-.075, w, .07, LIME, .162)
        if index % 4 == 2:
            wall.panel(s, z+h-.39, w-.05, .30, "bcbbaa", .155)
        if guard:
            for j in range(-3, 4):
                wall.box(s+j*.11, z, .026, .04, h-.02, REVEAL, .208)
            for y in (.23, h-.26):
                wall.box(s, z+y, w+.14, .15, .042, REVEAL, .18)
    if unit:
        wall.box(s, z, .72, .56, .39, metal("b3b5a6"), .335)
        wall.panel(s, z+.05, .61, .28, "414e50", .63)
        if m.detail:
            for k in range(4):
                wall.panel(s, z+.08+k*.06, .58, .025, "949e98", .65)


def vestibule(m, f):
    s = 2.87
    f.box(s, .27, 1.36, .16, 2.99, "48534b", .065)
    f.panel(s, .31, 1.1, 2.32, "273736", .17)
    f.panel(s, 2.73, 1.04, .39, glass("495d63"), .17)
    f.box(s, 3.24, 1.61, .43, .15, ZINC, .18)
    for j in range(2):
        f.box(s, j*.15, 1.51, .77-j*.32, .15, "958f81", .36-j*.16)
    if m.detail:
        for sign in (-1, 1):
            f.box(s+sign*.62, .30, .10, .22, 2.91, "657265", .11)
            f.panel(s+sign*.245, .48, .4, .67, "465049", .204)
            f.panel(s+sign*.245, 1.28, .4, 1.18, glass("384d50"), .204)
        f.box(s, 2.63, 1.12, .12, .085, ZINC, .158)
        f.box(s+.42, 1.16, .045, .14, .32, metal("ba985b"), .239)
        f.box(s-.83, 1.37, .16, .11, .36, ZINC, .05)


def build(m):
    m.prism(PLAN, 0, 11.71, "728775", cap="d8d6c9")
    front = m.wall(PLAN[0], PLAN[1])
    rear = m.wall(PLAN[3], PLAN[4])
    flank = m.wall(PLAN[1], PLAN[3])
    # Mottled narrow courses on the avenue elevation.
    if m.detail:
        for i in range(46):
            for j in range(8):
                a = max(0, j*1.12-.56*(i%2))
                b = min(front.length, (j+1)*1.12-.56*(i%2))
                if b-a > .10:
                    color = ("91a18c", "82947f", "798e7c", "8a9b88")[(i*7+j*3+i*j)%4]
                    front.panel((a+b)/2, .48+i*.24, b-a-.016, .224, color, .025)
    front.box(3.888, 0, 7.76, .125, .455, "66766b", .046)
    vestibule(m, front)
    for level, sill in enumerate((.98, 4.65, 8.21)):
        for j, s in enumerate((1.02, 2.87, 4.79, 6.77)):
            if level or j != 1:
                sash(m, front, s, sill, .88, 2.06 if level else 2.19,
                     level*4+j, (level, j) in ((1, 3), (2, 0)), level == 0)
            sash(m, rear, s, sill, .84, 1.86, level*4+j+2)
        if level:
            for j, s in enumerate((5.23, 10.45)):
                # Only the upper light clears the neighboring roof on floor two.
                base = max(6.22, sill+.13)
                sash(m, flank, s, base, .77, 1.78 if level == 2 else .91, j+level)

    # Low parapets and folded coping. The avenue edge has a shallow raised center.
    for x in (-3.785, 3.785):
        m.box(x, 0, 11.71, .19, 16.76, .29, "748375")
        m.box(x, 0, 12, .207, 16.76, .08, ZINC)
    for face in (front, rear):
        face.box(3.888, 11.71, 7.77, .2, .29, "81917f", -.1)
        face.box(3.888, 12, 7.77, .28, .08, ZINC, -.06)
    front.box(3.888, 11.53, 7.74, .14, .11, "596e61", .055)
    front.box(3.888, 12.08, 4.32, .21, .13, "728473", -.09)
    front.box(3.888, 12.21, 4.41, .27, .07, ZINC, -.09)
    for s in (.32, 7.45):
        front.box(s, 12.08, .53, .25, .19, "657668", -.09)
    # White membrane, central raised light and adjacent flue, small rear vents.
    m.box(.04, .38, 11.71, 1.04, 1.66, .26, ZINC)
    m.box(.04, .38, 11.97, .89, 1.5, .09, glass("899a9b"))
    if m.detail:
        for y in (-.02, .38, .78):
            m.box(.04, y, 12.06, .95, .05, .05, ZINC)
        for x in (-2.8, -1.4, 1.4, 2.8):
            m.box(x, 0, 11.71, .035, 16.69, .024, "c4c4b9")
    m.box(.07, -1.08, 11.71, .72, .68, .64, "876859")
    m.box(.07, -1.08, 12.35, .84, .79, .10, "b8ad97")
    m.column(.07, -1.08, 12.45, .19, .28, ZINC, 8)
    for x, y in ((-2.87, 6.29), (-1.98, 5.8), (3.22, 4.75), (3.22, -4.6)):
        m.column(x, y, 11.71, .18, .53, ZINC, 8)
        m.column(x, y, 12.24, .225, .09, metal("a2a89f"), 8)
