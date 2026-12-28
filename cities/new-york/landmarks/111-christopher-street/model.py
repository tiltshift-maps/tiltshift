"""111 Christopher, looking north past the two display windows."""
from art import brick, glass, metal, room_window, warm

# Local X follows Christopher. Both long sides use the NYC plan lines.
X, Y = 3.9912, 10.9454
PLACE = dict(name="111 Christopher Street", at=[-74.00525337, 40.73342049],
             group="building", angle=12.11471, view=[0, -10.4, 8.3, 20.77, 41, 3],
             frame=350, replace=[[0, 0, 1, 1]], detail=55,
             buildingCut=[[3.951, -7.67, .078, 6.54],
                          [-3.979, -7.95, .022, 5.98]])

iron = metal("303137")
trim = "926c56"
stone = "d5af91"


def sash(m, wall, s, z, h, front):
    # One room per opening, with a deep reveal and a projecting sill.
    w = .98 if front else .91
    paint = room_window("52616a", *wall.pt(s, z))
    wall.panel(s, z-.04, w+.16, h+.12, "493937", .025)
    wall.panel(s, z, w, h, paint, .051)
    wall.box(s, z-.11, w+.29, .23, .115, stone, .065)
    if front:
        wall.box(s, z+h+.04, 1.32, .19, .19, trim, .066)
        wall.box(s, z+h+.23, 1.45, .29, .086, stone, .1)
    if m.detail:
        wall.panel(s, z+h*.49, w, .064, "302e30", .08)
        for dx in (-1, 1):
            wall.box(s+dx*(w/2+.022), z, .052, .065, h, "392e2d", .07)
            if front:
                wall.box(s+dx*.5, z-.25, .116, .15, .14, trim, .07)
                wall.box(s+dx*.57, z+h-.056, .125, .175, .16, stone, .071)
        if front:
            wall.box(s, z+h+.145, 1.35, .225, .045, "bb9073", .08)


def escape(m, side, base, rise, count):
    # Open iron decks. Stairs repeat in one direction past the inner pair.
    def bar(x, out, z, w, d, h):
        m.box(x, side*(Y+out), z, w, d, h, iron)

    for i in range(count):
        z = base+rise*i
        for out in (.12, 1.07):
            bar(0, out, z, 4.13, .09, .115)
        for x in (-2, 2):
            bar(x, .55, z, .085, 1.05, .1)
            bar(x, .55, z+1, .055, 1.1, .056)
            bar(x, 1.07, z, .065, .065, 1.05)
        bar(0, 1.07, z+1, 4.1, .065, .065)
        if m.detail:
            for j in range(1, 24):
                bar(-2+j/6, 1.07, z+.1, .028, .028, .91)
            for j in range(1, 6):
                for x in (-2, 2):
                    bar(x, j*.18, z+.09, .032, .032, .92)
                bar(0, j*.18, z+.03, 4, .076, .052)
            for x in (-1.76, 1.76):
                m.beam((x, side*Y, z-.58), (x, side*(Y+1), z), .04, iron, 4)
        if i+1 < count:
            for out in (.27, .89):
                y = side*(Y+out)
                m.beam((-.98, y, z), (.98, y, z+rise), .078, iron, 4)
                if m.detail:
                    m.beam((-.98, y, z+.81), (.98, y, z+rise+.81), .024, iron, 4)
            if m.detail:
                for j in range(1, 13):
                    bar(-.98+j*1.96/13, .58, z+j*rise/13, .18, .65, .046)


def shops(m):
    # Set the ground floor back behind the cast-iron framework.
    def block(x, out, z, w, d, h, paint):
        m.box(x, -Y-out, z, w, d, h, paint)

    dark = "332c2a"
    green = "354f48"
    block(0, -.37, .02, 1.29, .78, .17, "827a72")
    block(0, -.62, .19, 1.26, .23, 3.57, dark)
    block(0, -.49, .45, .86, .045, 1.94, glass("485158"))
    block(0, -.49, 2.59, .92, .045, .56, glass("364049"))
    for side, finish in ((-1, green), (1, iron)):
        block(side*2.31, -.39, 0, 3.32, .74, 3.86, finish)
        for x in (.68, 3.85):
            block(side*x, .055, 0, .21, .21, 3.84, finish)
            if m.detail:
                block(side*x, .09, .02, .275, .23, .38, dark)
                block(side*x, .09, 3.52, .27, .25, .18, trim)
        door = "ac382c" if side == 1 else "537067"
        block(side*1.33, .018, .12, 1.02, .105, 2.46, door)
        block(side*1.33, .09, .57, .77, .052, 1.81, glass("42535c"))
        block(side*1.33, .044, 2.69, .91, .09, .64, glass("2d363d"))
        cx = side*2.79
        block(cx, .087, .12, 1.82, .23, 3.43, finish)
        block(cx, .22, .91 if side==1 else .57, 1.64, .055,
              2.52 if side==1 else 2.86, glass("506174") if side==1 else warm("846d53"))
        block(cx, .22, .82 if side==1 else .48, 1.86, .22, .087, finish)
        block(side*2.29, .12, 3.48, 3.28, .45, .36, finish)
        if m.detail:
            block(side*.98, .134, 1.02, .045, .07, .37, "c6a775")
            block(cx, .215, .19, 1.48, .035, .24, dark)
            if side == -1:
                block(cx, .27, 2.82, 1.71, .07, .05, finish)
                block(cx, .27, .53, .047, .07, 2.92, finish)
    block(0, .055, 3.87, 7.98, .32, .19, trim)
    block(0, .14, 4.06, 7.98, .42, .1, stone)


def build(m):
    back = brick("915c49")
    m.box(0, .36, 0, 2*X, 2*Y-.72, 4.15, back, top=False, bottom=False)
    m.box(0, 0, 4.15, 2*X, 2*Y, 12.96, back, top="49454a", bottom=False)
    face = m.wall((-X, -Y), (X, -Y))
    rear = m.wall((X, Y), (-X, Y))
    face.panel(X, 4.15, X*2, 12.96, "bd9076", .012)
    shops(m)
    for i in range(4):
        for s in (-2.91, -.96, .96, 2.91):
            sash(m, face, X+s, 4.76+3.11*i, 2.11-.119*i, True)
            sash(m, rear, X+s, 4.76+3.11*i, 1.77, False)
    for s in (-2.91, -.96, .96, 2.91):
        sash(m, rear, X+s, 1.06, 2.04, False)
    escape(m, -1, 4.39, 3.11, 4)
    escape(m, 1, 4.39, 3.11, 4)
    if m.detail:
        for x in (.94, 1.5):
            m.box(x, -Y-1.16, 2.91, .046, .046, 2.58, iron)
        for i in range(9):
            m.box(1.22, -Y-1.16, 2.97+.3*i, .58, .046, .038, iron)
        for x, z in ((-2.91, 7.87), (2.91, 10.98), (-.96, 14.09)):
            face.box(X+x, z, .73, .51, .39, "b4ada0", .24)
            face.panel(X+x, z+.065, .61, .26, "635e59", .52)

    # Low stucco parapet in place of the former pediment.
    for side in (-1, 1):
        m.box(side*(X-.095), 0, 17.11, .19, 2*Y-.4, .34, back, top="968576")
        m.box(0, side*(Y-.1), 17.11, 2*X, .2, .34,
              "bd9076" if side<0 else back, top=stone)
    m.box(.38, 1.65, 17.11, 1.75, 2.62, 1.75, brick("785142"), top="534d4e")
    m.box(.38, -.96, 17.11, 1.42, 2.53, .38, "d4ceba")
    m.box(.38, -.96, 17.49, 1.16, 2.18, .13, glass("879da1"))
    for x,y in ((-3.36, 3.8), (3.39, -4.6), (-3.35, -5.2)):
        m.box(x, y, 17.11, .69, 1.17, 1.02, back, top="a58d81")
        if m.detail:
            for dy in (-.24, .24):
                m.column(x, y+dy, 18.13, .165, .24, "905c48", 8, cap="383339")
    if m.detail:
        for y in (-1.64, -.96, -.28):
            m.box(.38, y, 17.62, 1.16, .053, .045, "d8d1bf")
        for x,y in ((-1.9, 3), (2.3, -.92), (-1.7, -3.2)):
            m.column(x, y, 17.11, .15, .57, iron, 8)
            m.column(x, y, 17.68, .24, .11, "8d8d87", 8)
