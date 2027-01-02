"""447 West 24th. Local south is the shuttered street elevation."""
from math import cos, sin, pi
from art import brick, glass, metal, window, warm

PLACE = dict(name="447 West 24th Street House", group="building",
             at=[-74.0026592, 40.74815427], angle=-28.97387,
             replace=[[0, 0, 1.4, 1.4]],
             buildingCut=[[(-3.09, -8.269), (-2.50, -8.269),
                           (-2.50, 7.54), (-3.088, 7.54)]],
             clear=[[2.84, -12.78, .64, .64]],
             view=[0, -7.72, 6.3, 21.1, 42, 10], frame=320)

F, BACK = -8.2695, 5.13
W = 6.178
cream, ivory, sand = "e1c9a6", "fff1d5", "b99a7c"
iron, slate = metal("353238"), metal("655c55")
wall = brick("994d3e")


def build(m):
    box = m.box
    # Retain the slight skew of the two party lines, including the low rear.
    def course(y, end, z, top, paint, cap):
        def left(t):
            return -3.0905 + .0019*(t-F)/16.5393
        m.prism([(left(y), y), (left(y)+W, y), (left(end)+W, end),
                 (left(end), end)], z, top, paint, cap=cap)

    course(F, BACK, 0, 12.48, wall, "aaa69d")
    course(BACK, 8.2698, 0, 2.7, brick("815244"), "928a80")

    def face(x, z, w, h, depth, paint, out=0):
        assert min(w, h, depth) > 0
        box(x, F-out-depth/2, z, w, depth, h, paint)

    # Rusticated garden level with a projecting water table.
    for j in range(5):
        face(0, j*.4, 6.17, .375, .085, "cfb799")
    face(0, 1.98, 6.17, .13, .18, cream)

    bays = (-1.98, -.02, 1.96)
    occupied = {(0, 1), (1, 0), (2, 2)}
    for level, (sill, height) in enumerate(((.18, 1.39), (2.19, 2.52),
                                              (5.94, 2.02), (9.03, 1.78))):
        for i, x in enumerate(bays):
            if i == 2 and level < 2:
                continue
            pane = window("697981") if (level, i) in occupied else glass("516571")
            face(x, sill-.065, 1.09, height+.13, .125, cream)
            face(x, sill, .95, height, .034, pane, .123)
            face(x, sill+height/2-.025, .97, .055, .04, ivory, .155)
            if m.detail:
                for side in (-1, 1):
                    face(x+side*.16, sill, .024, height, .023, ivory, .156)
                for j in ((1, 2, 4, 5) if level == 1 else (1, 3)):
                    face(x, sill+height*j/(6 if level == 1 else 4),
                         .95, .022, .014, cream, .156)
            if not level:
                continue
            head = sill+height+.06
            face(x, sill-.13, 1.19, .10, .21, cream)
            face(x, head, 1.24, .15, .20, sand)
            face(x, head+.14, 1.39, .085, .29, ivory)
            if m.detail:
                face(x, head+.09, 1.32, .055, .24, cream)
            for side in (-1, 1):
                u = x+side*.754
                face(u, sill-.05, .357, height+.10, .094, cream)
                for k in range(2):
                    z = sill+k*height/2
                    face(u, z, .285, height/2-.05, .024, "897867", .092)
                    if m.detail:
                        for n in range(10):
                            face(u, z+n*(height/2-.05)/10, .28, .043,
                                 .036, "c4ae91", .115)
            if level == 1:
                face(x, 2.065, .87, .20, .32, "a94e32", .12)
                face(x, 2.24, .93, .06, .37, "d0744b", .10)
                box(x, F-.30, 2.295, .86, .30, .11, "425438")
                if m.detail:
                    for k in range(7):
                        m.ellipsoid(x-.36+k*.12, F-.34, 2.41+.04*(k%2),
                                    .082, .09, .078, "b63137" if k%3 else "822831", 6, 4)
    if m.detail:
        face(1.96, 5.57, .72, .25, .27, slate)
        for j in range(3):
            face(1.96, 5.61+j*.07, .65, .024, .035, cream, .267)

    # Deep right-hand portal, single sidelight and radial fan.
    face(1.99, 2, 1.79, 3.13, .051, sand)
    face(2.12, 2, 1.035, 2.34, .095, cream)
    face(1.42, 2.75, .235, 1.52, .084, warm("ffbd72"))
    face(2.11, 4.31, 1.16, .078, .148, ivory)
    for x in (1.13, 2.88):
        face(x, 2, .17, 3.12, .42, cream)
        if m.detail:
            face(x, 2, .09, 3.03, .036, ivory, .417)
        face(x, 4.04, .09, .36, .23, iron, .39)
        face(x, 4.11, .153, .195, .154, warm("ffce85"), .57)
        face(x, 4.30, .206, .075, .202, iron, .55)
    face(2, 5.06, 1.95, .18, .465, cream)
    face(2, 5.24, 2.12, .098, .55, ivory)
    center = (2.12, F-.108, 4.39)
    for j in range(12):
        def arc(k):
            return (2.12+.51*cos(k*pi/12), F-.108, 4.39+.51*sin(k*pi/12))
        m.tri(center, arc(j), arc(j+1), warm("ffcc8e"))
        if m.detail:
            m.beam(arc(j), arc(j+1), .029, iron, 5)
            if j%2 == 0:
                m.beam(center, arc(j), .014, slate, 4)
    if m.detail:
        for x in (1.88, 2.36):
            for z, h in ((2.14, .81), (3.14, 1.03)):
                face(x, z, .37, h, .022, sand, .094)
                face(x, z+.047, .30, h-.094, .034, cream, .115)
        for z in (3.24, 3.74):
            face(1.42, z, .245, .039, .06, cream, .082)
        face(2.12, 3.02, .29, .07, .09, metal("a88145"), .09)

    stone = "79574d"
    box(2, F-.53, 0, 1.95, 1.06, 2, stone)
    for k in range(10):
        y, h = F-1.20-.28*k, (10-k)*2/11
        box(2, y, 0, 1.95, .28, h, stone)
        if m.detail:
            box(2, y-.14, h-.038, 1.98, .077, .054, "b48e74")
    for x in (1.08, 2.92):
        def hand(t):
            return (x, F-1.06-2.8*t, 2.91-20*t/11)
        m.beam(hand(0), hand(1), .048, iron, 6)
        m.beam((x, F-.40, 2.91), hand(0), .048, iron, 6)
        count = 20 if m.detail else 6
        for j in range(count+1):
            _, y, z = hand(j/count)
            box(x, y, z-1.07, .047, .047, 1.08, iron)
            if m.detail:
                box(x, y, z-.31, .074, .074, .094, iron)
        box(x, F-3.86, 0, .114, .114, 1.16, iron)
        m.column(x, F-3.86, 1.15, .098, .115, iron, 8, upper=.046)
        for j in range(1, 4):
            box(x, F-1.06+.16*j, 2, .046, .046, .92, iron)

    # Vented entablature, bracket rhythm and pressed metal coping.
    face(0, 11.35, 6.17, .12, .23, ivory)
    face(0, 11.47, 6.17, .68, .16, cream)
    for x in bays:
        face(x, 11.57, .70, .27, .05, slate, .158)
        if m.detail:
            for j in range(3):
                face(x, 11.60+j*.077, .68, .025, .053, sand, .205)
    for i in range(17):
        x = (i-8)*.366
        face(x, 11.92, .144, .27, .46, cream, .12)
        if m.detail:
            face(x, 11.85, .107, .10, .29, sand, .138)
    face(0, 12.15, 6.175, .18, .64, ivory)
    box(0, F-.29, 12.33, 6.176, .82, .15, "a29079")

    for i, x in enumerate(bays):
        for j, z in enumerate((3.14, 6.12, 9.16, .37)):
            y = BACK if j != 3 else 8.2698
            paint = window("77848a") if (i, j) in {(2, 0), (1, 2)} else glass("50616b")
            box(x, y+.04, z, 1.18, .10, 1.86, sand)
            box(x, y+.11, z+.07, 1.01, .055, 1.72, paint)
            if m.detail:
                box(x, y+.14, z+.91, 1.04, .045, .052, cream)
                box(x, y+.10, z-.08, 1.29, .27, .10, "cab798")

    for x in (-2.99, 2.99):
        box(x, -1.50, 12.47, .18, 13.22, .22, "c6bcab")
    box(0, 5, 12.46, 5.84, .23, .19, "c6bcab")
    box(.93, -.54, 12.47, 1.52, 2.16, .39, slate)
    box(.93, -.54, 12.85, 1.31, 1.94, .06, glass("7a9097"))
    box(-2.52, 2.09, 12.45, .72, 1.33, 1.02, wall)
    box(-2.52, 2.09, 13.46, .85, 1.44, .13, "c0b69f")
    for x, y in ((-1.51, -1.8), (-1.51, -.52), (1.75, 3.36)):
        box(x, y, 12.46, .94, .96, .56, "d2cec2")
        m.column(x, y, 13, .336, .064, slate, 10)
        if m.detail:
            for k in range(-2, 3):
                box(x, y+k*.11, 13.06, .54, .034, .036, "aeb0ab")
    if m.detail:
        for j in range(3):
            box(.93, -.54+(j-1)*.58, 12.90, 1.37, .05, .076, slate)
