"""William Cooke House. Local X runs along West Fourth toward MacDougal."""
from art import ashlar, brick, glass, metal, room_window, warm

PLACE = dict(name="William Cooke House · 141 West 4th Street",
             at=[-74.00013958, 40.73150878], angle=-32.819, group="building",
             view=[-.35, -7.9, 7.25, 21.38, 38, 30], frame=390, replace=[[0, 0, 2, 2]])

L, R, F, B = -3.91, 3.207, -8.837, 3.926
W, E = -1.085, 10.925
C = (L + R) / 2
iron, soot = metal("282932"), "29252a"
stone, cream, shadow = "d9c7b0", "f0e4ce", "89746b"


def build(m):
    box = m.box
    fine = m.detail

    def front(x, z, w, h, color, depth=.08, out=.04):
        box(x, F-out, z, w, depth, h, color)

    def sash(x, y, z, w, h, street=False):
        sign = -1 if street else 1
        pane = room_window("394651" if street else "485461", x, y, z)

        def layer(dx, dz, width, height, d, offset, paint):
            box(x+dx, y+sign*offset, z+dz, width, d, height, paint)

        layer(0, 0, w, h, .08, .039, soot)
        layer(0, .09, w-.16, h-.18, .04, .099, pane)
        layer(0, -.12, w+.22, .13, .25, .115, stone)
        layer(0, h, w+.27, .2, .21, .096, cream if street else shadow)
        layer(0, h/2-.035, w-.1, .07, .05, .138, iron)
        if fine:
            layer(0, h+.2, w+.33, .05, .28, .125, stone)
            layer(0, -.17, w+.16, .05, .18, .081, shadow)
            for s in (-1, 1):
                layer(s*(w/2-.073), .04, .055, h-.08, .055, .132, iron)
                if street:
                    layer(s*(w-.16)/6, .09, .029, h-.18, .03, .13, iron)
                    layer(0, h*(.5+s*.235), w-.16, .03, .03, .13, iron)

    # The entry void runs back behind the pilasters.
    red = brick("b75c40")
    box(C, (F+B)/2, 0, R-L, B-F, 1.92, ashlar("d5c5ac"))
    box(C, (F+B+.48)/2, 1.92, R-L, B-F-.48, 4.04, red)
    for x1, x2 in ((L, 1.02), (2.91, R)):
        box((x1+x2)/2, F+.24, 1.92, x2-x1, .48, 4.04, red)
    box(C, (F+B)/2, 5.96, R-L, B-F, 4.19, red)
    box(C, (F+B)/2, 10.15, R-L, B-F, 4.65, brick("9f493a"))
    box((W+R)/2, (B+E)/2, 0, R-W, E-B, 10.2, brick("915244"))
    front(C, 1.78, R-L, .23, cream, .22, .092)
    for i, x in enumerate((-2.72, -.35, 2.02)):
        if i < 2:
            sash(x, F, .31, 1.2, 1.13, True)
            sash(x, F, 3, 1.28, 2.62, True)
        sash(x, F, 6.95, 1.21, 2.29, True)
        sash(x, F, 11.1, 1.14, 1.62, True)
    for x in (-.05, 2.14):
        for z in (.85, 4.1, 7.38):
            sash(x, E, z, 1.04, 1.83)
    for z in (3, 6.95, 11.1):
        sash(-2.49, B, z, 1.06, 1.8)
    for x in (.02, 2.12):
        sash(x, B, 11.1, 1, 1.75)

    # Layered black crown and a line of small exposed modillions.
    for z, h, d, paint in ((13.79,.1,.22,iron),(13.89,.61,.15,soot),
                           (14.5,.16,.46,iron),(14.66,.14,.53,soot)):
        front(C, z, R-L, h, paint, d, d/2-.01)
    if fine:
        for i in range(16):
            front(L+.26+i*.44, 14.29, .134, .21, iron, .25, .263)
        for z in (13.99, 14.18, 14.61):
            front(C, z, R-L, .046, metal("48434a"), .22, .121)
        front(-1.54, 3.39, .54, .46, metal("574a3e"))
        front(-1.54, 2.32, .14, .24, iron, .12, .08)

    # Stone portal, sidelights and a recessed glazed door.
    door = 1.965
    front(door, 1.92, 1.91, 3.8, cream, .09, -.43)
    front(door, 1.95, 1.08, 2.71, soot, .12, -.32)
    front(door, 2.96, .84, 1.53, glass("48454a"), .04, -.24)
    front(door, 4.84, 1.62, .53, glass("363138"), .05, -.352)
    for s in (-1, 1):
        front(door+s*.731, 2.77, .215, 1.81, glass("494044"), .05, -.35)
        front(door+s*.588, 1.98, .093, 3.45, cream, .12, -.26)
        x = door+s*1.05
        front(x, 1.91, .31, 3.69, stone, .41, .125)
        for z in (1.9, 5.42):
            front(x, z, .395, .17, cream, .49, .15)
        front(x-s*.2, 4.23, .09, .32, warm("ffbc69"), .16, .23)
    for z, w, h, d in ((5.59,2.55,.26,.42),(5.85,2.67,.11,.55),(5.96,2.75,.08,.61)):
        front(door, z, w, h, stone if h>.12 else cream, d, d/2-.05)
    if fine:
        for i in range(-3, 4):
            front(door+i*.114, 2.96, .029, 1.53, iron, .045, -.196)
        for z in (3.14, 3.91, 4.34):
            front(door, z, .85, .043, iron, .04, -.164)
        front(door-.41, 2.79, .08, .08, metal("be945d"), .07, -.224)
        front(door, 2.17, .79, .55, "27242a", .036, -.24)

    # Raised stoop and basement area railing.
    front(door, 0, 2.12, 1.94, stone, 1.22, .126)
    for j in range(10):
        t = 1.94-.194*j
        front(door, 0, 1.86, t, shadow, .268, .87+j*.268)
        front(door, t-.066, 1.92, .066, stone, .305, .89+j*.268)
    for s in (-1, 1):
        x = door+s*.89
        m.beam((x,F-.8,2.87),(x,F-3.46,.94),.046,iron)
        front(x, 2.8, .076, .08, iron, .53, .545)
        for j in range(10 if fine else 4):
            k = j if fine else j*3
            front(x, 1.93-.194*k, .042, .92, iron, .042, .88+k*.268)
        front(x, 0, .11, 1.03, iron, .11, 3.44)
    front(-1.45, 0, 4.86, .18, stone, .27, 1.31)
    for z in (.41, 1.39):
        front(-1.45, z, 4.86, .06, iron, .074, 1.31)
    count = 30 if fine else 12
    for i in range(count+1):
        x = -3.85+4.8*i/count
        front(x, .18, .037, 1.32, iron, .04, 1.31)
        if fine:
            front(x, 1.46, .08, .081, iron, .08, 1.31)
            if i%3 == 0:
                for s in (-1, 1):
                    m.beam((x,F-1.31,1.21),(x+s*.133,F-1.31,1.44),.018,iron)

    # Pale membrane, low edge flashing, service stacks and rear vent hood.
    for a, b, y, end, h in ((L,R,F,B,14.8),(W,R,B,E,10.2)):
        box((a+b)/2, (y+end)/2, h, b-a, end-y, .045, "c3bbb0")
        for x in (a+.075,b-.075):
            box(x, (y+end)/2, h+.045, .15, end-y, .23, "947566")
        box((a+b)/2, end-.075, h+.045, b-a-.3, .15, .19, stone)
    box(-3.5, -.86, 14.84, .51, 1.12, 1.12, brick("8a4535"))
    box(-3.5, -.86, 15.96, .62, 1.23, .14, stone)
    for y in (-1.14,-.58):
        m.column(-3.5,y,16.1,.15,.21,soot,8)
    for x,y,h in ((-2.9,-.28,.55),(-2.43,-.6,.72),(-2.16,.03,.43),(.62,1.17,.37)):
        m.column(x,y,14.84,.102,h,iron,8)
        m.column(x,y,14.84+h,.137,.08,stone,8)
    box(.11, 5.68, 10.24, 1.48, 1.74, .68, metal("736f68"))
    box(.11, 5.68, 10.92, 1.58, 1.84, .09, metal("aba99e"))
    if fine:
        for i in range(5):
            box(.11,6.57,10.33+i*.104,1.27,.06,.052,iron)
