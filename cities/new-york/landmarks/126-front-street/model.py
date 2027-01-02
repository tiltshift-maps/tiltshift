"""The clipped Bliss pattern store at Front and Pearl."""
from math import cos, sin, pi
from art import brick, metal, room_window, glass, window, circle

PLACE = dict(name="126 Front Street", at=[-73.98739725, 40.70225653],
             angle=-2.56, group="building", replace=[[0, 0, 4, 4]],
             view=[-1, 1, 12.8, 19.49, 53, 150])

# Survey axes along Front and the east alley. Start at the NE corner.
PLAN = [(10.025, 13.392), (-13.46, 13.393), (-13.46, 5.744),
        (-2.372, -16.616), (10.025, -16.616)]
IRON = "713d36"
STONE = "d4bda0"
FRAME = "382f2b"
WALL = brick("ac6047")
ZINC = metal("757779")


def opening(m, w, s, z, width, height, pane, old=False):
    w.panel(s, z, width, height, FRAME, .035)
    w.panel(s, z+.09, width-.18, height-.18, pane, .067)
    if m.detail:
        w.box(s, z+height, width+.22, .13, .245, STONE, .05)
        w.box(s, z-.12, width+.16, .24, .12, "b59c84", .09)
        w.panel(s, z+height*.49, width-.1, .087, FRAME, .098)
        if old:
            for k in (-1, 1):
                w.panel(s+k*width/6, z+.09, .045, height-.18, FRAME, .118)
                w.panel(s, z+height*(.5+k*.25), width-.18, .04, FRAME, .097)
    else:
        w.panel(s, z+height, width+.22, .24, STONE, .06)
        w.panel(s, z-.12, width+.16, .12, "b59c84", .08)


def portal(m, w, s, front):
    # Corbelled archivolt above a squared-off glazed infill.
    r = 1.87 if front else 1.48
    w.arch(s, 0, 2*r, 4.63, "542c24", .045)
    w.arch(s, 0, 2*r-.24, 4.48, IRON, .077)
    w.panel(s, 0, 2*r-.54, 3.48, FRAME, .11)
    if front:
        w.panel(s, .1, 2*r-.8, 3.12, window("574439"), .14)
        for dx in (-.72, 0, .72):
            w.panel(s+dx, .1, .085, 3.12, FRAME, .17)
        w.panel(s, 2.17, 2*r-.7, .115, FRAME, .18)
    if not m.detail:
        return
    for i in range(19):
        def point(j, radius):
            a = pi*j/19
            return w.pt(s+radius*cos(a), 4.63-r+radius*sin(a), .125)
        m.quad(point(i, r+.145), point(i+1, r+.145),
               point(i+1, r-.09), point(i, r-.09), ("8c4732", "a95a40")[i%2])
    if front:
        for dx in (-2.12, 2.12):
            w.box(s+dx, 2.85, .21, .26, .38, window("f5ce8e"), .11)
    else:
        for i in range(15):
            w.panel(s, .2+i*.21, 2*r-.74, .175, "646260", .15)


def escape(m, w):
    center = 11.63
    def line(a, b, r=.032):
        m.wire(w.pt(*a), w.pt(*b), r, IRON)

    for floor in range(5):
        z = 5.14+3.38*floor
        w.box(center, z-.13, 5.24, 1.19, .13, IRON, .57)
        for dx in (-2.5, 0, 2.5):
            line((center+dx, z-.84, 0), (center+dx, z-.1, 1.13), .058)
        for dx in (-2.56, 2.56):
            line((center+dx, z+1, 0), (center+dx, z+1, 1.12))
        for j in range(17 if m.detail else 9):
            x = center-2.56+5.12*j/(16 if m.detail else 8)
            line((x, z, 1.12), (x, z+1, 1.12))
        line((center-2.56, z+1, 1.12), (center+2.56, z+1, 1.12), .05)
        if floor:
            for out in (.32, 1.04):
                line((center-1.71, z-3.38, out), (center+1.71, z, out), .085)
                line((center-1.71, z-2.38, out), (center+1.71, z+1, out))
            if not m.detail:
                for j in range(1, 8):
                    x, h = center-1.71+3.42*j/8, z-3.38+3.38*j/8
                    line((x, h, .32), (x, h, 1.04), .08)
                    line((x, h, 1.04), (x, h+1, 1.04))
            else:
                for j in range(1, 16):
                    x, h = center-1.71+3.42*j/16, z-3.38+3.38*j/16
                    w.box(x, h, .23, .74, .06, IRON, .68)
                    if j%2 == 0:
                        line((x, h, 1.04), (x, h+1, 1.04))
    for offset in (-.28, .28):
        line((9.56+offset, 2.26, .92), (9.56+offset, 5.16, .92), .045)
    for j in range(10):
        line((9.28, 2.3+j*.29, .92), (9.84, 2.3+j*.29, .92))


def rooftop(m):
    # Two surveyed headhouses, on the registered footprint axes.
    rear = [(-2.34, -16.56), (2.16, -16.56), (2.16, -13.12),
            (-1.04, -13.12), (-2.45, -10.25), (-4.88, -11.48)]
    m.prism(rear, 22.5, 25.5, brick("94543d"), "c6bfb2")
    m.box(5.01, -3.74, 22.5, 9.91, 3.51, 4, brick("9c5944"), top="c3bdb1")
    m.box(2, -1.91, 22.51, 1.13, .2, 2.21, ZINC)
    m.box(4.2, -15.37, 22.5, 10.9, 1.4, .72, "a19b90")
    m.box(4.18, 8, 22.5, 2.26, 5, .31, ZINC)
    if m.detail:
        for j in range(3):
            for i in (-1, 1):
                m.box(4.18+i*.53, 6.42+j*1.58, 22.81, .96, 1.44, .09, glass("89a0a7"))
        for j in range(8):
            m.box(7.4, -1.96, 23.58+j*.14, 2.8, .14, .082, ZINC)
        for x, y in [(-2, 3), (-8, 7), (8.8, 11), (-.2, -15)]:
            h = 25.5 if y < -10 else 22.5
            m.column(x, y, h, .17, .66, ZINC, 8)
            m.column(x, y, h+.66, .26, .14, "464549", 8)

    # Timber cistern, braced steel trestle and conical sheet-metal cover.
    x, y = 5.83, -11.45
    for side in (-1, 1):
        for axis in (0, 1):
            def leg(t, z):
                a, b = t*1.4, side*1.4
                return (x+a, y+b, z) if axis else (x+b, y+a, z)
            m.box(*leg(side if axis else -side, 22.5), .21, .21, 4.3, FRAME)
            for sign in (-1, 1):
                m.wire(leg(sign, 22.57), leg(-sign, 26.75), .072, FRAME)
    n = 20 if m.detail else 12
    m.box(x, y, 26.8, 3.98, 3.98, .24, FRAME)
    start = 27.04
    for dz in (.12, 1.23, 2.57, 3.72):
        h = 27.04+dz
        m.column(x, y, start, 1.94, h-start, "a6744c", n, cap=False)
        m.lathe(x, y, [(1.94, h), (1.98, h+.018), (1.98, h+.07),
                       (1.94, h+.088)], FRAME, n)
        start = h+.088
    m.column(x, y, start, 1.94, 30.94-start, "a6744c", n, cap=False)
    m.sides(circle(x, y, 1.94, n), 30.94, circle(x, y, 2.11, n), 30.94, FRAME)
    m.column(x, y, 30.94, 2.11, .87, "956544", n, upper=.12)
    if m.detail:
        for j in range(n):
            a = 2*pi*j/n
            u, v = x+1.94*cos(a), y+1.94*sin(a)
            m.wire((u, v, 27.04), (u, v, 30.94), .018, "734e32")


def build(m):
    m.prism(PLAN, 0, 22.5, WALL, "b8afa1")
    front, turn, pearl, back, alley = m.walls(PLAN)
    for w in (front, turn, pearl, back, alley):
        mid = w.length/2
        w.box(mid, 22.5, w.length, .26, .44, WALL, -.13)
        w.box(mid, 22.94, w.length+.05, .41, .13, "bea689", -.12)
        if w in (front, turn, pearl):
            w.box(mid, 22.17, w.length, .22, .19, brick("92452f"), .07)
            if m.detail:
                w.box(mid, 21.83, w.length, .18, .105, "83412f", .05)
                for i in range(round(w.length/.37)):
                    w.panel(.21+i*.37, 21.96, .155, .18, "703928", .04)
                m.wire(w.pt(0, 4.94, .04), w.pt(w.length, 4.94, .04), .034, FRAME)
    for w, bays in ((front, 9), (turn, 3), (pearl, 11), (alley, 13)):
        for i in range(bays):
            s = .26+(i+.5)*(w.length-.52)/bays
            for f in range(5):
                z = 5.64+f*3.38
                if w is alley and f == 0:
                    if i in (2, 4, 8, 10):
                        opening(m, w, s, z+.63, 1, 1.1, glass("53616a"))
                    continue
                paint = room_window(("44545b", "53646a", "3c494f")[(i+f*2)%3], *w.pt(s, z))
                if w is front and i in (3, 5):
                    w.panel(s, z-.5, 1.48, 2.68, IRON)
                    w.panel(s, z+.33, 1.21, 1.58, paint, .081)
                    w.panel(s, z+2.18, 1.68, .24, "584338", .06)
                elif w is alley and i in (0, 1) and f < 3:
                    w.panel(s, z, 1.32, 2.12, brick("934e3a"))
                else:
                    opening(m, w, s, z, 1.46 if w is front else 1.34, 2.18,
                            paint, w is front and f == 0 and i >= 6)
                if m.detail and w is front and i < 8:
                    w.panel(s+1.27, z-.42, .14, .19, FRAME, .047)
            if w is alley:
                continue
            if w is front and i in (5, 6):
                if i == 5:
                    portal(m, w, s+1.276, True)
            elif w is pearl and i in (9, 10):
                if i == 9:
                    portal(m, w, s+.62, False)
            elif w is front and i in (1, 2, 8):
                z = .48 if i == 8 else .04
                w.panel(s, z, 1.41, 4.24-z, "582f23")
                w.panel(s, z+.24, 1.14, 3.7-z, glass("423e38"), .075)
                w.panel(s, 2.45, 1.22, .11, FRAME, .105)
                w.box(s, 4.24, 1.68, .17, .26, STONE, .055)
                if i == 8:
                    for j in range(3):
                        w.box(s, 0, 1.64, .37, .48-.16*j, "71665c", .185+j*.37)
            else:
                opening(m, w, s, 1.1, 1.41, 3.14, room_window("504944", *w.pt(s, 1.1)))
                if m.detail:
                    for j in range(3):
                        w.panel(s, 3.81+j*.12, 1.25, .087, FRAME, .103)
    for s in (4.91, 7.28):
        opening(m, back, s, 19.56, 1.3, 1.77, room_window("414e54", *back.pt(s, 19.56)))
    if m.detail:
        front.box(19.41, 5.53, 1.03, .74, .66, "c6b9a6", .35)
        front.panel(19.41, 5.61, .87, .51, ZINC, .75)
    escape(m, front)
    rooftop(m)
