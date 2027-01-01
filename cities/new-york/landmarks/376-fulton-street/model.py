"""Fulton Street cast iron loft. Local north points out across Fulton."""
from art import brick, glass, metal, room_window

PLACE = dict(name="376 Fulton Street", group="building",
             at=[-73.98774498, 40.69129245], angle=-26.77408,
             replace=[[0, 0, 2, 2]], buildingCut=[[-2.856, 0, .55, 40.21]],
             view=[0, 15.5, 12.4, 20.35, 54, -158])

ivory, pearl, stone = "eee5d1", "d3cabc", "a39d92"
iron, sash = metal("54575c"), metal("813f38")
slate, felt = metal("596473"), "49484a"
wall = brick("926951")


def build(m):
    fine = m.detail
    box = m.box
    # Shallow skew of the surveyed end walls, collinear side points omitted.
    back = [(-3.132, -20.108), (3.132, -20.111)]
    step = [(3.132, -12.2), (-3.132, -12.2)]
    front = [(3.132, 20.107), (-3.132, 20.111)]
    main = step[::-1] + front
    m.prism(back + step, 0, 7.9, wall, felt)
    m.prism(main, 0, 19.65, wall, False)
    crown = step[::-1] + [(3.132, 19.19), (-3.132, 19.19)]
    m.prism(main, 19.65, 22.56, slate, felt, crown)

    # Plain service elevation above the low tail.
    for z in (8.7, 12.6, 16.5, 20):
        for x in (-1.9, 0, 1.9):
            pane = room_window("475762", x, -12.2, z)
            box(x, -12.24, z, 1.03, .11, 1.85, pane)
            if fine:
                box(x, -12.33, z-.11, 1.26, .23, .14, stone)
                box(x, -12.31, z+1, 1.06, .07, .08, iron)
    for x in (-3.04, 3.04):
        box(x, 3.49, 22.56, .18, 31.38, .26, stone)
        box(x, -16.15, 7.9, .18, 7.9, .21, stone)
    box(0, -12.11, 22.56, 5.9, .18, .26, stone)
    box(0, 19.1, 22.56, 5.9, .18, .24, slate)
    for x, y, z, w, d in ((-.85, -7.7, 22.56, 2.3, 2.5),
                           (.54, 16.5, 22.56, 1.55, 1),
                           (-1, -16, 7.9, 1.8, 1.6)):
        box(x, y, z, w, d, .38, iron)
        box(x, y, z+.38, w+.1, d+.1, .16, "cecabe")
        if fine:
            for i in range(5):
                box(x, y+(i-2)*d*.16, z+.54, w*.83, .05, .04, stone)
    if fine:
        for y in range(-10, 16, 3):
            box(0, y, 22.56, 5.89, .055, .026, "605d5c")

    def face(x, z, width, height, paint, depth, out=0):
        box(x, 20.11+out+depth/2, z, width, depth, height, paint)

    # Single shutter with a perforated viewing band under the blank fascia.
    face(0, 0, 6.25, 5.96, "baa586", .09)
    face(0, .03, 5.12, 4.02, iron, .08, .09)
    face(0, 4.05, 6.26, 1.92, "dbc7a2", .32)
    for x in (-2.66, 2.66):
        face(x, 0, .18, 4.05, "95846d", .21)
    if fine:
        for i in range(26):
            face(0, .11+i*.15, 5.1, .036, "777573", .05, .17)
        for i in range(16):
            face((i-7.5)*.31, 1.66, .23, .47, "323941", .04, .22)
    face(0, 5.97, 6.25, 13.66, pearl, .08)
    bays = [(-2, 1.19), (0, 1.68), (2, 1.19)]

    # Segmental transoms. The archivolt follows the same curve as the glass.
    def opening(x, z, w, h):
        pane = room_window("37688b", x, 20.11, z)
        top = z+h-.27
        face(x, z, w, h-.27, pane, .08, .08)
        count = 10 if fine else 4
        def arc(i, dy, lift):
            u = 2*i/count-1
            return x+u*(w/2+lift*.5), 20.11+dy, top+.27*(1-u*u)+lift
        for i in range(count):
            a, b = arc(i, .16, 0), arc(i+1, .16, 0)
            m.tri((x, a[1], top), a, b, pane)
            m.quad(arc(i, .32, 0), arc(i, .32, .16),
                   arc(i+1, .32, .16), arc(i+1, .32, 0), ivory)
            m.quad(a, arc(i, .32, 0), arc(i+1, .32, 0), b, stone)
            if fine:
                m.beam(a, b, .048, sash, 5)
                m.beam(arc(i, .31, .16), arc(i+1, .31, .16), .046, pearl, 5)
        face(x, top-.59, w, .11, sash, .09, .16)
        for side in (-1, 1):
            face(x+side*w/2, z, .09, h-.27, sash, .08, .16)

    for z, h in ((6.12, 3.34), (10.32, 3.04), (14.27, 2.86)):
        face(0, z-.18, 6.26, .18, stone, .36)
        face(0, z-.095, 6.26, .095, ivory, .42)
        for x, w in bays:
            opening(x, z, w, h)
        for x in (-2.94, -1.12, 1.12, 2.94):
            if abs(x) < 2:
                m.column(x, 20.34, z, .173, h-.54, ivory, 12 if fine else 6, upper=.146)
            else:
                face(x, z, .31, h-.34, ivory, .31)
            face(x, z, .38, .48, pearl, .44)
            face(x, z+h-.65, .38, .31, stone, .45)
            face(x, z+h-.34, .38, .13, ivory, .49)
            if fine:
                for dz in (.44, .52, h-.7):
                    face(x, z+dz, .37, .058, ivory, .46)
                for s in (-1, 1):
                    m.beam((x, 20.57, z+h-.64),
                           (x+s*.14, 20.6, z+h-.4), .045, ivory)
                face(x, z-.42, .22, .24, stone, .32)
    # Corbelled balcony on the middle tier.
    face(0, 9.99, 2.75, .24, stone, .78)
    face(0, 10.2, 2.84, .11, ivory, .83)
    for x in (-1.13, 0, 1.13):
        m.beam((x, 20.3, 9.59), (x, 20.73, 10.04), .13, pearl, 6, .18)
    for i in range(-5, 6):
        m.column(i*.246, 20.77, 10.31, .069, .48, pearl, 6, upper=.044)
        if fine:
            m.column(i*.246, 20.77, 10.38, .087, .15, ivory, 7, upper=.055)
    face(0, 10.79, 2.72, .115, stone, .21, .55)
    for x in (-1.26, 1.26):
        face(x, 10.31, .17, .62, pearl, .7, .1)

    # Deep cornice and three projecting dormers in a slate apron.
    for z, h, d, paint in ((17.66,.14,.36,ivory),(17.8,1.09,.21,stone),
                           (18.89,.14,.63,pearl),(19.03,.36,.72,ivory),
                           (19.39,.26,.78,stone)):
        face(0, z, 6.26, h, paint, d)
    for i in range(-6, 7):
        x = i*.482
        m.beam((x,20.31,17.85), (x,20.69,18.91), .092, pearl, 5, .145)
        if fine:
            face(x,18.68,.23,.21,ivory,.49,.2)
            face(x,17.84,.18,.26,pearl,.31)
    for x, _ in bays:
        box(x, 19.79, 19.65, 1.42, 1.16, 2.64, pearl)
        box(x, 20.4, 19.95, 1.06, .08, 1.99, sash)
        box(x, 20.46, 20.06, .91, .07, 1.77, room_window("455463", x,20.46,20.06))
        box(x, 19.9, 22.29, 1.58, 1.26, .13, ivory)
        a,b,c = (x-.77,20.52,22.42),(x,20.52,22.82),(x+.77,20.52,22.42)
        m.tri(a,b,c,pearl)
        for l,r in ((a,b),(b,c)):
            m.quad(l, r, (r[0],19.24,r[2]), (l[0],19.24,l[2]), slate)
            if fine:
                m.beam((l[0], 20.54, l[2]-.05), (r[0], 20.54, r[2]-.05), .043, ivory)
