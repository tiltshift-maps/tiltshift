"""West 23rd Street, viewed from the north side of the street."""
from art import brick, glass, metal, room_window

PLACE = dict(name="466 West 23rd Street", group="building",
             at=[-74.00396901, 40.74736751], angle=-29.06261,
             frame=320, view=[0, 8.5, 11.8, 20.67, 52, -126],
             replace=[[0, 0, 1, 1]],
             # The adjacent CityGML skin passes through the surveyed party wall.
             buildingCut=[[-3.063, 0, .80, 17.19]])

PLAN = [(-3.46926, -8.59849), (3.46646, -8.59849),
        (3.46841, 8.59913), (-3.46732, 8.59913)]
IRON = metal("302d32")
STONE = "ae7458"
TRIM = "cb926d"
CROWN = "473a39"


def segment(w, s, z, width, height, paint, out):
    # Six chords over a very shallow segmental head.
    spring = z + height - .125
    w.panel(s, z, width, height-.125, paint, out)
    def point(i):
        return w.pt(s+width*i/6, spring+.125*(1-(i/3)**2), out)
    for i in range(-2, 3):
        w.model.tri(point(-3), point(i), point(i+1), paint)


def sash(w, s, z, h, bay, front):
    color = ("52616a", "667177", "475563")[bay]
    pane = room_window(color, *w.pt(s, z))
    if front:
        segment(w, s, z, 1.13, h, IRON, .035)
        segment(w, s, z+.09, .932, h-.19, pane, .067)
        w.box(s, z-.15, 1.35, .22, .15, STONE, .08)
    else:
        w.panel(s, z, 1.08, h, "493731")
        w.panel(s, z+.09, .90, h-.2, pane, .065)
        w.panel(s, z-.12, 1.25, .12, "c9ae93")
    if w.model.detail:
        w.panel(s, z+h*.48, .97, .074, IRON, .097)
        w.panel(s, z+.085, .04, h-.205, IRON, .105)
        if front:
            w.box(s, z-.05, 1.38, .25, .055, TRIM, .09)


def entrance(w):
    # Splayed reveals to a dark door behind the street face.
    w.panel(1.13, 0, 1.52, 2.75, "422f29")
    w.panel(1.23, .04, 1.06, 2.52, IRON, .063)
    w.panel(1.23, 2.15, .9, .31, glass("9e9581"), .10)
    for x in (.37, 1.89):
        w.box(x, 0, .15, .21, 2.8, STONE, .08)
    for z, width, depth, tint in ((2.68, 1.67, .16, TRIM),
                                  (2.79, 1.85, .25, STONE),
                                  (2.90, 2.01, .36, TRIM)):
        w.box(1.13, z, width, depth, .11, tint, depth/2)
    w.panel(5.13, .61, 2.12, 2, IRON)
    w.panel(5.13, .73, 1.91, 1.78, room_window("485c60", *w.pt(5.13, .73)), .076)
    w.box(5.13, .45, 2.23, .24, .16, STONE, .12)
    w.panel(5.13, .66, .12, 1.9, IRON, .11)
    if w.model.detail:
        for x in (1.02, 1.44):
            w.panel(x, .87, .34, 1.12, glass("40505b"), .11)
            w.panel(x, .2, .34, .51, "423939", .11)
        w.box(.82, .91, .05, .09, .29, metal("bc9459"), .14)
        for i in range(15):
            w.panel(4.15+.14*i, .63, .035, 1.96, IRON, .15)
        for z in (.79, 1.58, 2.42):
            w.panel(5.13, z, 2.08, .044, IRON, .16)


def cornice(w):
    for z, h, d, tint in [(18.93, .11, .19, CROWN), (19.04, .72, .13, "59443d"),
                          (19.76, .13, .31, CROWN), (19.89, .28, .43, "392f31"),
                          (20.17, .18, .62, CROWN), (20.35, .12, .69, "69524a"),
                          (20.47, .14, .54, "413738")]:
        w.box(3.468, z, 6.936, d, h, tint, d/2)
    for s in (.26, 1.98, 2.38, 4.54, 4.94, 6.67):
        w.box(s, 18.72, .226, .29, 1.04, CROWN, .26)
        w.box(s, 19.54, .28, .27, .63, "554545", .44)
        if w.model.detail:
            w.box(s, 18.85, .29, .22, .18, "695249", .37)
            w.box(s, 19.36, .25, .18, .18, "382d30", .36)
    if w.model.detail:
        for i in range(21):
            w.box(.16+i*.33, 19.91, .14, .16, .26, "725b50", .5)
        for s in (1.12, 3.46, 5.8):
            w.panel(s, 19.21, 1.17, .4, "392e2f", .16)
            w.panel(s, 19.27, 1.04, .28, "655047", .19)


def build(m):
    m.cap(PLAN, 20.12, "d5cfc0")
    for i in (0, 1, 3):
        wall = m.wall(PLAN[i], PLAN[(i+1) % 4])
        wall.panel(wall.length/2, 0, wall.length, 20.12, brick("925745"), 0)
    front = m.wall(PLAN[2], PLAN[3])
    rear = m.wall(PLAN[0], PLAN[1])
    front.panel(3.468, 4.01, 6.936, 16.11, "b67c65", 0)
    front.panel(3.468, 0, 6.936, 4.01, "bd8060", 0)
    entrance(front)
    for floor, (z, h) in enumerate(((3.53, 3.17), (8.27, 2.67),
                                    (12.34, 2.31), (16.05, 1.96))):
        for i, x in enumerate((1.14, 3.46, 5.78)):
            sash(front, x, z, h, i, True)
            sash(rear, x, z, h*.87, i, False)
            if (floor, i) in ((0, 1), (1, 1), (1, 2), (2, 1), (2, 2)):
                grille(front, x, z-.68, floor == i == 2)
    grille(front, 2.94, .74, True)
    for i, x in enumerate((1.14, 3.46, 5.78)):
        sash(rear, x, .46, 2.15, i, False)
    cornice(front)
    for x in (-3.35, 3.35):
        m.box(x, 0, 20.12, .22, 17.18, .49, "c2b8aa")
    for y in (-8.48, 8.48):
        m.box(0, y, 20.12, 6.46, .22, .49, "bdb2a3")
    # Party wall upstand beside the higher central roof next door.
    m.box(-3.35, -2.16, 20.61, .22, 4.28, .68, "a18f83")
    m.box(0, .12, 20.12, 6.3, 3.42, .09, "898681")
    m.box(-.35, -.5, 20.21, 4.46, 1.42, .19, "aca59c")
    for x, y in ((2.87, 4.76), (-2.94, -5.55)):
        m.box(x, y, 20.12, .53, .89, 1.79, brick("955c4c"))
        m.box(x, y, 21.91, .65, 1, .16, "cabca6")
        for dy in (-.22, .22):
            m.box(x, y+dy, 22.07, .32, .31, .05, "534948", bottom=False)
    if m.detail:
        for x in (-1.36, .84):
            m.box(x, -.5, 20.4, 1.73, 1.12, .06, "766f68")


def grille(w, x, z, pale):
    w.panel(x, z, .79, .48, "d1b395", .05)
    w.panel(x, z+.04, .71, .40, "aca79d" if pale else "524746", .083)
    if w.model.detail:
        for i in range(3):
            w.panel(x, z+.12+i*.1, .72, .026, "b9ac9a", .12)
