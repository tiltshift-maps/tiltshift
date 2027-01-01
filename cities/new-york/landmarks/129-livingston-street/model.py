"""Livingston Street shop and offices. Local +Y runs back into the block."""
from art import brick, metal, glass, room_window

W, D = 7.286, 14.707
X = W / 2
BACK = 10.01
PLACE = dict(name="129 Livingston Street", group="building",
             at=[-73.98858784, 40.69101824], angle=-26.65,
             replace=[[0, 0, 2, 2]],
             buildingCut=[[0, 14.30, 7.28, .81]],
             view=[0, -13.8, 6.55, 21.35, 61, 32])

IRON = metal("323137")
STONE = "d2b997"
EDGE = "ad9076"
BRICK = brick("97594e")
ROOF = "797674"


def build(m):
    # The long upper block stops short of the Board of Education rear wing.
    m.box(0, (BACK-D)/2, 0, W, D+BACK, 12, "b4a395", top=ROOF)
    m.box(0, (BACK+D)/2, 0, W, D-BACK, 3.9, brick("996854"), top="aca694")
    for side in (-1, 1):
        x = side*(X-.1)
        m.box(x, (BACK-D)/2, 12, .2, D+BACK, .47, "ad9581")
        m.box(x, -12.7, 12.47, .2, 4, .36, "ad9581")
        m.box(x, (BACK+D)/2, 3.9, .2, D-BACK, .27, EDGE)
    m.box(0, BACK-.1, 12, W-.4, .2, .47, EDGE)

    front = m.wall((-X, -D), (X, -D))
    def band(z, h, depth, material):
        front.box(X, z, W, depth, h, material, depth/2+.035)

    front.panel(X, 4.58, W, 7.42, BRICK, .024)
    m.box(0, -D+.14, 12, W, .31, 1.09, BRICK)
    band(13.09, .12, .22, STONE)
    band(11.42, .31, .1, STONE)
    band(7.94, .25, .32, STONE)
    band(7.78, .16, .22, EDGE)
    band(4.45, .19, .27, STONE)
    if m.detail:
        band(11.38, .045, .16, EDGE)
        band(8.18, .08, .38, "ead2ac")
        band(7.68, .1, .17, "856855")
        for i in range(39):
            front.box(.17+i*.183, 7.56, .093, .14, .12, STONE, .16)
        # Plain inset parapet tablet and stepped surround.
        front.box(X, 12.01, 2.1, .1, .72, EDGE, .08)
        front.panel(X, 12.09, 1.94, .56, "baa083", .15)
        for s in (X-.94, X+.94):
            front.box(s, 12.08, .06, .07, .58, STONE, .17)
        for z in (12.06, 12.63):
            front.box(X, z, 1.94, .07, .052, STONE, .17)

    # Large middle light flanked by two much narrower double-hung sashes.
    for z, h in ((4.95, 2.45), (8.5, 2.52)):
        front.panel(X, z-.09, 6.25, h+.19, "573f36", .054)
        for x, width in ((-2.34, 1.26), (0, 3.05), (2.34, 1.26)):
            s = X+x
            front.panel(s, z, width, h, IRON, .08)
            pane = room_window("536467", *front.pt(s, z))
            front.panel(s, z+.09, width-.17, h-.18, pane, .108)
            front.panel(s, z+h*.58, width, .092, IRON, .14)
            if not x:
                front.box(s, z, .11, .13, h, IRON, .145)
            if m.detail:
                for sign in (-1, 1):
                    front.box(s+sign*(width/2-.04), z, .08, .12, h, IRON, .135)
                front.box(s, z+h-.06, width, .15, .07, IRON, .155)
        for s in (X-1.61, X+1.61):
            front.box(s, z-.05, .22, .2, h+.14, BRICK, .13)
        front.box(X, z-.15, 6.31, .26, .13, STONE, .16)

    # Separate office door, shop entrance and display glazing.
    front.panel(X, 0, W, 4.45, IRON)
    for s, w in ((.86, 1.12), (2.29, 1.16), (4.04, 2.09), (6.07, 1.79)):
        front.panel(s, .17, w, 2.23, glass("40575a"), .084)
        front.panel(s, 2.52, w, .55, glass("657579"), .084)
        if m.detail:
            front.box(s, .03, w, .12, .14, metal("78675c"), .1)
            if s < 3:
                front.box(s+.39, .8, .046, .12, .58, STONE, .17)
            else:
                front.panel(s, .17, w, .36, "433635", .12)
    for s in (.11, 1.56, W-.11):
        front.box(s, 0, .21, .22, 4.45, "675246", .13)
    front.box(4.35, 3.21, 5.62, .33, 1.17, metal("25252a"), .21)
    front.box(4.35, 3.12, 5.62, .52, .1, "93453a", .29)
    if m.detail:
        front.box(4.35, 4.34, 5.65, .43, .07, EDGE, .24)
        for i in range(7):
            front.panel(.84, 3.3+i*.105, 1.09, .04, "756860", .1)

    rear = m.wall((X, BACK), (-X, BACK))
    for z in (5, 8.62):
        for s in (1.32, X, W-1.32):
            rear.panel(s, z, 1.13, 2.05, IRON)
            rear.panel(s, z+.08, .99, 1.89, room_window("52575a", *rear.pt(s, z)), .07)
            rear.panel(s, z+1, 1.1, .085, IRON, .105)
            if m.detail:
                rear.box(s, z-.09, 1.27, .19, .12, EDGE, .09)

    # Rear service cluster and the pair of short roof vents.
    m.box(-1.98, 8.04, 12, 2.5, 3.18, 1.07, "afa390", top="cec4ae")
    m.box(1.35, 5.6, 12, 1.28, 1.78, .58, metal("858781"))
    for x,y in ((-1, .8), (1.35, 5.68)):
        m.column(x, y, 12, .27, .8, metal("a7a7a1"), 8)
        m.column(x, y, 12.8, .38, .19, metal("d0cbc0"), 8, upper=.27)
    if m.detail:
        for i in range(6):
            m.box(1.35, 4.7, 12.08+i*.075, 1.06, .05, .035, IRON)
        m.box(-1.98, 8.04, 13.07, 2.62, 3.3, .09, metal("cbc2b4"))
        for y in (-9, -4, 1, 6):
            m.box(0, y, 12, W-.45, .047, .023, "918d85")
