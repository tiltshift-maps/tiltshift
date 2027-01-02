"""Astor's narrow store and loft building, looking south from West 27th."""
from art import brick, metal, glass, room_window

PLACE = dict(name="20 West 27th Street", group="building",
             at=[-73.98956089, 40.7446005], angle=-29,
             replace=[[0, 0, 1, 1]], view=[0, 14.25, 14, 20.55, 48, -154])

iron = metal("39383c")
edge = metal("636165")
patina = metal("485954")
buff = brick("c8ad88")
roof = "898788"


def build(m):
    # Register the two roof faces to the footprint. Follow the packed wall
    # of 22–24 until it stops, then return to the full width street piers.
    y = 14.602
    back = -7.98
    east = 3.95
    m.prism([(-3.37, -14.602), (east, -14.602), (east, back),
             (-3.38, back)], 0, 5.3, brick("997663"), "aaa59b")
    m.prism([(-3.38, back), (east, back), (east, y), (-3.949, y),
             (-3.949, 12.91), (-3.36, 12.91), (-3.35, 6.17),
             (-3.397, -1.36)], 0, 25.65, brick("ad8970"), roof)

    def front(x, z, w, h, depth, color, start=-.02):
        assert min(w, h, depth) > 0
        m.box(x, y+start+depth/2, z, w, depth, h, color)

    # Looking in from the north, positive x is the residential entrance.
    front(0, 0, 7.82, 5.37, .09, iron)
    front(0, 5.37, 6.32, 19.83, .08, iron)
    for sign in (-1, 1):
        x = sign*3.54
        front(x, 5.37, .8, 20.29, .26, buff)
        front(x, 0, .78, 5.37, .29, "443e3b")
        if m.detail:
            front(x, .19, .56, 3.79, .06, iron, .26)
            for z in (5.55, 9.56, 13.52, 17.48, 21.44, 24.9):
                front(x, z, .8, .18, .09, "dfc7a3", .22)
            # Oval cartouche and the rolled shoulders of the base pier.
            for dx in (-.24, .24):
                front(x+dx, 4.64, .13, .45, .19, edge, .26)
            for z, w in ((4.22,.24),(4.35,.42),(4.48,.55),(4.91,.4),(5.04,.26)):
                front(x, z, w, .43 if z == 4.48 else .13, .23, edge, .25)
            front(x, 4.46, .35, .46, .09, iron, .47)

    for x, w in ((-2.48,1.13),(-.91,1.84),(.71,1.24),(2.29,1.42)):
        front(x, .16, w, 3.22, .09, glass("49626b"), .06)
        if m.detail:
            front(x, 2.75, w, .09, .1, edge, .14)
            front(x, .16, w, .22, .1, iron, .14)
            if x > 0:
                front(x-.4, 1, .06, .58, .12, "baa578", .14)
    front(2.29, 3.53, 1.46, .86, .1, glass("968576"), .06)
    if m.detail:
        for i in range(7):
            front(1.69+i*.2, 3.52, .038, .88, .08, iron, .15)
        for i in range(11):
            front(1.67+i*.125, 4.61, .05, .48, .1, edge, .06)
    front(-.85, 3.36, 4.62, 1.75, .77, "137966")
    front(-.85, 3.31, 4.65, .1, .82, "10544e")
    front(0, 5.19, 6.36, .18, .38, edge)

    bays = [(-2.26, 1.59), (0, 2.53), (2.26, 1.59)]
    for floor in range(5):
        z = 5.51+3.96*floor
        for x, w in bays:
            pane = room_window("708896", x, y, z)
            front(x, z, w, 2.94, .07, pane, .05)
            front(x, z+2.18, w, .105, .12, iron, .11)
            if m.detail:
                for side in (-1, 1):
                    front(x+side*(w/2-.035), z, .07, 2.94, .08, edge, .11)
                if floor == 4:
                    for j in range(1, 4):
                        front(x+w*(j/4-.5), z, .045, 2.94, .06, iron, .11)
                    for dh in (1.08, 2.56):
                        front(x, z+dh, w, .05, .07, iron, .11)
        for x in (-1.36, 1.36):
            front(x, z-.1, .17, 3.18, .32, iron)
            if m.detail:
                front(x, z, .07, 2.93, .08, edge, .29)
                front(x, z+2.9, .28, .17, .36, edge)
        if floor == 4:
            continue
        b = z+3.05
        front(0, b, 6.28, .73, .23, "47444a")
        for dz in (0,.65):
            front(0, b+dz, 6.32, .085, .19, edge, .2)
        for x, w in bays:
            front(x, b+.14, w, .44, .08, iron, .2)
            if m.detail:
                for j in range(-8, 9):
                    if .38 < abs(j*.146) < w/2-.05:
                        front(x+j*.146, b+.17, .052, .38, .08, edge, .27)
            front(x, b+.24, .3, .24, .13, iron, .27)
            for r, t, paint in ((.4,.36,edge),(.28,.39,iron)):
                m.quad((x+r,y+t,b+.36),(x,y+t,b+.61 if r==.4 else b+.52),
                       (x-r,y+t,b+.36),(x,y+t,b+.11 if r==.4 else b+.2),paint)

    # Wrought iron balcony with returned rails.
    front(0, 21.09, 6.54, .19, 1.04, patina)
    for z in (21.39, 22.22):
        front(0, z, 6.48, .08, .09, iron, .9)
        for x in (-3.2, 3.2):
            front(x, z, .08, .08, .94, iron)
    n = 40 if m.detail else 12
    for j in range(n+1):
        front(-3.2+j*6.4/n, 21.27, .05, .99, .06, iron, .915)
    for x in (-3.1, -1.36, 1.36, 3.1):
        front(x, 20.78, .15, .31, .75, iron)
        front(x, 24.56, .24, 1.39, 1.04, patina)
        if m.detail:
            for i in range(4):
                front(x, 24.62+i*.26, .28, .25, .36+i*.22, edge, .13)
    front(0, 24.61, 6.34, 1.2, .27, iron)
    front(0, 25.8, 7.84, .31, 1.15, patina)
    front(0, 26.11, 7.88, .19, 1.24, edge)
    if m.detail:
        for i in range(31):
            front(-3.6+i*.24, 25.69, .13, .13, .2, patina, .68)

    rear = m.wall((-3.38, back), (east, back))
    for i in range(5):
        z = 6.02+i*3.93
        for j in range(4):
            s = .98+1.79*j
            rear.panel(s, z, 1.34, 2.32, room_window("586871", *rear.pt(s,z)), .06)
            rear.box(s, z-.13, 1.5, .23, .13, "ceb898", .05)
            if m.detail:
                rear.box(s, z+1.49, 1.34, .12, .08, iron, .08)
                rear.box(s, z, .07, .13, 2.32, iron, .08)
                rear.box(s, z+2.32, 1.48, .2, .22, "926851", .04)

    for x in (-3.19, 3.78):
        m.box(x, 3.3, 25.65, .22, 22.6, .65, buff)
    m.box(.29, -7.86, 25.65, 6.76, .24, .5, buff)
    m.box(.29, 14.45, 25.65, 6.76, .3, .65, buff)
    # Shaded utility strip, hatch and low terrace deck.
    m.box(-1.88, -.75, 25.65, 2.15, 5.6, 1.95, brick("977864"))
    m.box(-1.88, -.75, 27.6, 2.32, 5.78, .17, "bab5a7")
    m.box(.34, 8.2, 25.65, 5.1, 8, .12, "998476")
    for x, yy, z in ((1.95,-4,25.65),(1.95,-1.5,25.65),(.36,-11,5.3)):
        m.box(x, yy, z, 1.67, 1.96, .37, edge)
        m.box(x, yy, z+.37, 1.51, 1.8, .1, glass("789197"))
        if m.detail:
            for dx in (-.54,0,.54):
                m.box(x+dx, yy, z+.45, .07, 1.84, .08, iron)
