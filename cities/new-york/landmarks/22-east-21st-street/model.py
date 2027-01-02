"""No. 22, looking from East 21st toward the middle of block 849."""
from art import brick, glass, metal, room_window

PLACE = dict(name="22 East 21st Street", group="building",
             at=[-73.98912802, 40.73944593], angle=-28.9331,
             view=[0, 11.7, 15, 20.52, 32, -158], replace=[[0, 0, 2, 2]])

F = 12.378
cream = brick("d6c3a7")
stone = "e3d3b9"
shade = "b49a7e"
iron = metal("414042")
edge = metal("645e57")
sash = "332f30"


def build(m):
    # Party walls and court return. Leave room for the Broadway corner moulding.
    ring = [(-3.872, -F), (3.872, -F), (3.872, -1.76), (3.872, F),
            (-3.75, F), (-3.75, 12.12), (-3.872, 12.12)]
    m.prism(ring, 0, 26.15, brick("997661"), cap="b9b3a8")

    def front(x, z, w, h, out, paint, start=-.025):
        assert w > 0 and h > 0 and out > start
        m.box(x, F + (start + out)/2, z, w, out-start, h, paint)

    def pane(x, z, w, h, transom=False):
        front(x, z, w, h, .082, sash)
        front(x, z+.09, w-.16, h-.18, .112,
              room_window("526875", x, F+.112, z+.09), .065)
        if m.detail:
            front(x, z+h*.46, w-.08, .056, .15, iron, .07)
            if transom:
                front(x, z+h-.55, w-.08, .083, .16, iron, .07)
            for side in (-1, 1):
                front(x+side*(w/2-.04), z+.05, .06, h-.1, .14, edge, .05)

    # Shopfront with a separate narrow office entry, kick plates and transoms.
    front(.05, 0, 7.5, 3.96, .04, iron)
    for x, w in ((-2.66, 1.38), (-1.04, 1.21), (1.55, 3.65)):
        front(x, .24, w, 2.71, .103, glass("425962"), .022)
        front(x, 2.46, w, .09, .17, edge, .065)
        if m.detail:
            front(x, .08, w, .15, .145, edge, .02)
            if x < 0:
                front(x+.4, .88, .05, .56, .21, "c6a475", .085)
            else:
                front(x, .24, .08, 2.2, .15, iron, .08)
    front(.86, 3.01, 5.38, .77, .29, "292932")
    front(.86, 3.78, 5.46, .085, .36, edge)
    front(-2.67, 3.12, 1.58, .21, .56, edge)
    for x in (-3.52, 3.59):
        front(x, 0, .36, 7.85, .22, stone)
    front(0, 3.96, 7.44, 3.72, .055, stone)
    for x, w in ((-2.49, 1.21), (0, 3.55), (2.49, 1.21)):
        pane(x, 4.19, w, 2.81, True)
    for x in (-3.21, 3.21):
        front(x, 4.09, .18, 3.07, .26, shade)
    front(0, 7.05, 6.62, .15, .32, shade)
    front(0, 7.28, .68, .48, .34, stone)
    if m.detail:
        for sign in (-1, 1):
            front(sign*.49, 7.39, .32, .23, .3, shade)
            front(sign*.34, 7.32, .09, .36, .39, "efe0c7")
        front(0, 7.19, .37, .49, .42, shade)
    front(0, 7.77, 7.46, .23, .44, stone)

    # Four loft floors held between long coursed piers.
    for x in (-3.36, 3.36):
        front(x, 8, .76, 13.09, .235, cream)
        if m.detail:
            for k in range(29):
                front(x, 8.05+k*.45, .77, .055, .265, shade, .21)
    for floor in range(4):
        z = 8.06 + floor*3.15
        for i, x in enumerate((-2.22, -.74, .74, 2.22)):
            pane(x, z, 1.455, 2.34 + (.19 if floor == 3 and i in (1, 2) else 0))
        for x in (-1.48, 0, 1.48):
            front(x, z, .115, 2.34, .194, iron)
            if m.detail:
                for dz in (.04, 2.14):
                    front(x, z+dz, .195, .15, .24, edge)
        front(0, z-.087, 5.96, .085, .26, edge)
        if floor < 3:
            front(0, z+2.34, 5.95, .81, .13, cream)
            front(0, z+2.35, 5.97, .138, .27, iron)
            if m.detail:
                front(0, z+2.52, 5.94, .06, .21, shade)
                for x in (-2.22, -.74, .74, 2.22):
                    front(x, z+2.64, 1.31, .31, .155, stone, .11)

    # Shallow segmental head above the top quartet.
    front(0, 19.83, 5.96, 1.26, .067, cream)
    n = 18 if m.detail else 8
    for i in range(n):
        a, b = -3+6*i/n, -3+6*(i+1)/n
        za, zb = (19.82+.32*(1-(x/3)**2) for x in (a,b))
        m.quad((b,F+.21,zb), (a,F+.21,za), (a,F+.21,za+.38),
               (b,F+.21,zb+.38), stone if i%3 else "d8c5a9")
        m.quad((a,F,za), (a,F+.21,za), (b,F+.21,zb), (b,F,zb), shade)
        m.quad((a,F,za+.38), (b,F,zb+.38), (b,F+.21,zb+.38),
               (a,F+.21,za+.38), stone)
    for x in (-3.3, 0, 3.3):
        front(x, 20.44, .29, .52, .36, shade)
    front(0, 20.94, 7.46, .19, .46, stone)
    front(0, 21.13, 7.42, .09, .39, shade)

    # Narrower seventh-storey lights, attic and bracketed sheet metal crown.
    front(0, 21.22, 7.47, 3.45, .05, cream)
    for x in (-2.64, -.88, .88, 2.64):
        pane(x, 21.38, 1.11, 2.74, True)
        front(x, 24.13, 1.32, .14, .29, stone)
        front(x, 24.78, 1.22, .61, .143, glass("293741"))
        if m.detail:
            front(x, 25.29, 1.24, .08, .2, edge)
            front(x, 24.8, .053, .47, .21, iron)
    for x in (-3.48, -1.76, 0, 1.76, 3.48):
        front(x, 21.23, .46, 3.24, .221, cream)
        front(x, 24.47, .32, 1.28, .45, iron)
        front(x, 25.07, .38, .62, .65, edge)
        if m.detail:
            for j in range(4):
                front(x, 21.43+j*.74, .49, .13, .27, stone)
            front(x, 24.31, .54, .19, .37, shade)
            front(x, 25.49, .49, .19, .79, iron)
    front(0, 24.56, 7.44, .15, .32, edge)
    front(0, 25.61, 7.45, .34, .71, iron)
    front(0, 25.95, 7.47, .2, .85, edge)
    if m.detail:
        for i in range(26):
            front(-3.5+i*.28, 25.55, .135, .12, .704, "847563", .47)

    # East light court, bounded by the returns of No. 24.
    for floor in range(7):
        z = 1.15+floor*3.45
        for y in (-8.34, -6.18, -4.02):
            m.box(3.89, y, z, .084, 1.07, 1.94, room_window("465964", 3.87, y, z))
            if m.detail:
                m.box(3.93, y, z-.11, .21, 1.24, .12, shade)
                m.box(3.94, y, z+.96, .052, 1.09, .068, sash)

    for x in (-3.69, 3.69):
        m.box(x, 0, 26.15, .24, 24.52, .39, shade, top=stone)
    m.box(0, -12.18, 26.15, 7.1, .25, .34, stone)
    m.box(0, 7.03, 26.15, 6.94, 4.35, 1.74, "b5ab98", top="ded9c9")
    # Glazed penthouse slope, including closed cheeks.
    for x in (-3.47, 3.47):
        m.tri((x,9.2,26.15),(x,12.25,26.15),(x,9.2,27.89), edge)
    m.quad((-3.47,12.25,26.15),(3.47,12.25,26.15),
           (3.47,9.2,27.89),(-3.47,9.2,27.89), glass("91a5ac"))
    for i in range(9 if m.detail else 5):
        x = -3.45 + i*(.8625 if m.detail else 1.725)
        m.beam((x,12.25,26.16),(x,9.2,27.9),.045,iron)
    # Round rooftop service vessel on a solid curb.
    m.column(-1.65, 3.08, 26.15, 1.35, .52, edge, 16)
    m.column(-1.65, 3.08, 26.67, 1.28, 2.14, "97755b", 16)
    m.column(-1.65, 3.08, 28.81, 1.31, .32, "b49b7a", 16, upper=.12)
    if m.detail:
        for z in (26.75, 27.26, 28, 28.68):
            m.column(-1.65, 3.08, z, 1.304, .066, iron, 16)
    for x,y,w,d,h in ((1.64,2.3,2.15,3.45,1.24),(-1,-1.84,4.73,2.48,.54),
                      (.47,-7.1,5.75,4.72,.35)):
        m.box(x,y,26.15,w,d,h,"968979",top="dad5c9")
        if m.detail:
            for j in (-1,1):
                m.box(x+j*w*.21,y,26.15+h,w*.33,d*.71,.08,"bdb8ad")
    for y in (-4.1,-6.4,-8.7,-11):
        m.column(-2.98,y,26.15,.21,.92,edge,8)
        m.column(-2.98,y,27.07,.28,.1,iron,8)
