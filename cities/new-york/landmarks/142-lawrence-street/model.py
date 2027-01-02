"""Lawrence Street shop house. Local X runs towards Willoughby."""
from art import brick, glass, metal, room_window

PLACE = dict(name="142 Lawrence Street", at=[-73.98649717, 40.69190922],
             angle=87.869, group="building", replace=[[0, 0, 2, 2]],
             view=[0, -7, 6.25, 20.85, 58, -78], detail=46)


def build(m):
    b = m.box
    iron = metal("413b3a")
    cream = "eee7d7"
    stone = "a46748"
    copper = metal("685046")
    zinc = metal("898787")
    red = "d32f30"
    # Low back shop, tall core, and projecting two-storey shopfront.
    width = 6.355
    b(0, 5.9055, 0, width, 5.231, 3.4, brick("95634e"), top="928984")
    b(0, -2.295, 0, width, 11.17, 11.9, brick("c34f38"), top="c6c0b5")
    b(0, -8.2005, 0, width, .641, 3.7, iron)
    b(0, -8.2005, 3.7, width, .641, 2.76, "d7d4ca")
    # Sloping slate apron across the change in wall depth.
    m.quad((-3.177, -8.58, 6.52), (3.177, -8.58, 6.52),
           (3.177, -7.88, 6.80), (-3.177, -7.88, 6.80), "555254")
    for x in (-3.177, 3.177):
        m.quad((x, -8.58, 6.46), (x, -7.88, 6.46),
               (x, -7.88, 6.80), (x, -8.58, 6.52), zinc)
    b(0, -8.55, 6.39, 6.35, .1, .14, copper)
    if m.detail:
        for i in range(-20, 21):
            b(.15*i, -8.526, 3.78, .018, .018, 2.6, "bdbab1")

    def sash(x, y, z, w, h, side, frame, lintel=True):
        def face(d, base, span, depth, rise, paint):
            b(x, y+side*d, base, span, depth, rise, paint)
        face(.035, z, w, .10, h, frame)
        pane = room_window("62808a", x, y, z)
        face(.088, z+.09, w-.16, .046, h-.18, pane)
        face(.09, z-.08, w+.16, .22, .1, stone if lintel else cream)
        if lintel:
            face(.064, z+h, w+.23, .16, .19, stone)
        if m.detail:
            face(.115, z+h*.5, w-.10, .046, .056, frame)
            if lintel and (z < 9 or x != 0):
                face(.093, z+h+.19, w+.30, .21, .05, copper)
            if not lintel:
                for j in range(8):
                    face(.119, z+h-.18-j*.084, w-.18, .024, .041, "b4b0a4")

    for x in (-1.59, -.31, 1.96):
        sash(x, -8.521, 4.16, 1.04, 1.87, -1, cream, False)
    for x in (-2, 0, 2):
        for z in (6.97, 9.61):
            sash(x, -7.88, z, 1.15, 1.73, -1, cream)
        for z in (4.16, 6.97, 9.61):
            sash(x, 3.29, z, .96, 1.54, 1, iron)

    # Frieze and four built-up modillions.
    b(0, -7.96, 11.62, 6.33, .22, .52, copper)
    b(0, -8.02, 11.56, 6.34, .31, .09, iron)
    b(0, -7.72, 11.90, 6.35, .26, .24, copper)
    b(0, -7.98, 12.14, width, .78, .16, zinc)
    for x in (-3, -1, 1, 3):
        b(x, -8.06, 11.41, .26, .42, .72, stone)
        b(x, -8.19, 11.97, .32, .34, .17, copper)
        if m.detail:
            b(x, -8.12, 11.33, .19, .3, .08, copper)
            b(x, -8.28, 11.51, .13, .09, .46, copper)
            m.beam((x-.14,-8.31,12.03), (x+.14,-8.31,12.03), .091, stone, 10)
    if m.detail:
        for x in (-2, 0, 2):
            b(x, -8.08, 11.73, 1.56, .04, .29, "503c36")
        b(0, -8.22, 12.21, 6.34, .39, .05, "c5b498")

    # Large display, dark entrance surround, sidelight and red apartment door.
    b(-1.24, -8.56, .44, 3.31, .12, 2.27, glass("527782"))
    b(-1.24, -8.60, .36, 3.43, .21, .08, zinc)
    b(1, -8.55, .06, 1.02, .10, 2.25, metal("222329"))
    b(1, -8.61, .24, .86, .05, 1.96, glass("405762"))
    b(1.83, -8.56, .45, .48, .12, 2.23, glass("678993"))
    b(2.64, -8.554, .05, .91, .11, 2.59, "9d3925")
    b(1, -8.64, 2.33, .81, .29, .34, "c1b8a5")
    if m.detail:
        b(1, -8.79, 2.39, .63, .04, .21, iron)
        b(1, -8.65, 1.04, .92, .06, .068, iron)
        for x in (1.32, 2.33):
            b(x, -8.68, .92, .047, .16, .28, zinc)
        for x in (-2.96, .44, 2.13):
            b(x, -8.59, .02, .069, .18, 2.68, copper)
        b(2.64, -8.62, 1.18, .63, .05, 1.11, "6c372b")
    b(0, -8.8, 2.73, 6.31, .62, 1.31, red)
    b(0, -8.84, 2.68, 6.3, .54, .05, iron)
    # Two blank blade signs, one retained above the cladding.
    for x, y, z, reach, h, color in [(1.51,-8.521,5.04,1.12,1,red),
                                      (-2.76,-7.88,7.94,1.63,.99,cream)]:
        b(x, y-reach/2, z+h+.08, .09, reach+.08, .09, copper)
        b(x, y-reach*.59, z, .15, reach*.77, h, color)
        for f in (.28, .89):
            b(x, y-reach*f, z+h, .045, .044, .08, iron)

    # Party parapets and small roof services.
    for x in (-3.09, 3.09):
        b(x, -2.14, 11.9, .175, 10.9, .24, "ac8971", top=cream)
        b(x, 5.91, 3.4, .16, 5.20, .15, copper)
    b(0, 3.18, 11.9, 5.99, .21, .21, "ac8971", top=cream)
    for x,y,z in [(-1.01,-3.16,11.9), (1.69,1.65,11.9), (-1,5.31,3.4)]:
        b(x,y,z,1.17,.87,.11,iron)
        b(x,y,z+.11,1.06,.78,.32,zinc)
        if m.detail:
            m.column(x,y,z+.43,.29,.045,iron,12)
            for i in range(-2,3):
                b(x,y+i*.09,z+.475,.49,.021,.022,zinc)
    for x,y in [(-2.64,2.31), (-2.61,-5.29), (2.55,.2)]:
        m.column(x,y,11.9,.117,.47,copper,8)
        m.column(x,y,12.37,.163,.075,zinc,8)
