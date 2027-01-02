"""Montague Street, south side. Positive local Y faces the street."""
from art import brick, glass, metal, room_window, window

PLACE = dict(name="106 Montague Street", group="building",
             at=[-73.9952901, 40.6948348], angle=-20,
             replace=[[0, 0, 2, 2]], frame=320, view=[0, 10, 9, 20.94, 53, 187])

F, R = 13.12, -4.292
iron = metal("303337")
sand = "b4785e"
edge = "cd9172"
shade = "8c5444"
roof = "938e88"


def build(m):
    box = m.box
    # Retain the slight party-line skew. The return on the east is a
    # footprint vertex and fixes the division between the two roof planes.
    back = [(-3.627, -13.117), (3.353, -13.123), (3.613, -13.124)]
    split = [(3.618, R), (-3.622, R)]
    front = [(3.628, 13.117), (-3.613, 13.124), (-3.613, 13.068)]
    shell = brick("ab7864")
    m.prism(back + split, 0, 6.9, shell, "b0a69b")
    # Recess the upstairs entry behind the landing.
    for z, top, recess in [(0, 6.9, True), (6.9, 17, False)]:
        ring = split[::-1] + front
        if recess:
            ring = ring[:3] + [(3.07, 13.118), (3.07, 12.25),
                              (1.5, 12.25), (1.5, 13.119)] + ring[3:]
        for a, b in zip(ring, ring[1:] + ring[:1]):
            if a == split[1] and recess:
                continue
            paint = sand if a[1] > 12 else shell
            if a[0] < -3.6 and b[0] < -3.6:
                paint = brick("d2bba5")
            m.quad((*a, z), (*b, z), (*b, top), (*a, top), paint)
        if not recess:
            m.cap(ring, top, roof)
    box(2.285, 12.68, 6.86, 1.57, .88, .04, shade)

    def facing(x, z, w, h, paint, depth=.12, out=0):
        box(x, F + out, z, w, depth, h, paint)

    # The two lower floors share a broad western opening.
    facing(-1.07, 0, 3.91, 2.89, iron)
    for x, w, tint in [(-2.69, .45, glass("485960")), (-1.84, 1.09, glass("566569")),
                       (-.69, 1.09, window("647276")), (.34, .8, glass("495961"))]:
        facing(x, .12, w, 2.16, tint, .05, .075)
        if m.detail:
            facing(x, 2.37, w, .4, glass("394a50"), .05, .075)
    if m.detail:
        facing(-1.3, .88, 2.26, .08, metal("b7b09d"), .06, .12)
        for x in (-3.32, 1.18):
            facing(x, 2.04, .12, .32, iron, .31)
            facing(x, 2.09, .16, .19, "e6c697", .13, .2)
            facing(x, 2.28, .21, .07, iron, .21, .2)
    # Sloping charcoal awning with dropped valance.
    m.prism([(-3.14,F+.78), (.99,F+.78), (.99,F+.91), (-3.14,F+.91)],
            2.65, 3.13, "36353a",
            roof=[(-3.14,F-.03), (.99,F-.03), (.99,F+.1), (-3.14,F+.1)])
    facing(-1.075, 2.46, 4.13, .2, "292831", .13, .845)
    facing(-1.06, 3.85, 3.97, 2.5, iron)
    for x in (-2.32, -1.06, .2):
        facing(x, 3.96, 1.19, 2.29, room_window("73858b", x, F, 3.96), .05, .075)
        if m.detail:
            facing(x, 5.77, 1.21, .06, "d2c6af", .06, .117)
    facing(-1.06, 3.72, 4.08, .13, edge, .3)
    for x in (-1.69, -.43):
        facing(x, 3.95, .055, 2.31, "d5cdbf", .12, .056)
    for x, w in [(-1.06, 4.28), (2.28, 1.99)]:
        facing(x, 6.35, w, .36, shade, .25)
        facing(x, 6.71, w+.16, .13, edge, .54)
        if m.detail:
            facing(x, 6.56, w+.05, .065, sand, .4)
            for side in (-1, 1):
                facing(x+side*(w/2-.12), 6.24, .16, .47, sand, .38)
    box(2.285, 12.27, 3, 1.51, .12, 3.34, "4b342f")
    for x in (1.94, 2.63):
        box(x, 12.35, 3.84, .55, .06, 1.68, glass("344044"))
    box(2.285, 12.36, 5.68, 1.27, .08, .49, glass("56606a"))
    box(2.28, F+.13, 0, 1.79, 2.05, 3, "795448")
    box(2.28, F+.14, 2.88, 1.88, 2.09, .12, iron)
    for i in range(15):
        box(2.28, F+1.32+i*.27, 0, 1.78, .27, 2.8-i*.18, iron)
        if m.detail:
            box(2.28, F+1.445+i*.27, 2.8-i*.18, 1.79, .044, .022, metal("88817b"))
    for x in (1.44, 3.12):
        for i in range(0, 16, 1 if m.detail else 3):
            y = F+1.185+i*.27
            m.wire((x,y,2.96-.18*i), (x,y,3.93-.18*i), .033, iron)
        m.wire((x,F+1.185,3.93), (x,F+5.235,1.23), .046, iron)
        m.wire((x,F,3.93), (x,F+1.185,3.93), .042, iron)
        m.wire((x,F+.07,3), (x,F+.07,3.93), .035, iron)

    # Three diminishing sash rows, with much plainer heads at the attic.
    for i, (z,h) in enumerate([(7.5,2.51), (10.95,2.12), (14.12,1.96)]):
        for x in (-2.27, 0, 2.27):
            for y, sign in [(F,1), (R,-1)]:
                pane = room_window("506574" if sign==1 else "52606b", x, y, z)
                box(x, y, z, 1.28, .15, h, "523e37")
                box(x, y+sign*.087, z+.08, 1.11, .045, h-.16, pane)
                box(x, y, z-.125, 1.47, .38, .125, edge if sign==1 else "b89c85")
                if m.detail:
                    box(x, y+sign*.12, z+h*.51, 1.15, .055, .065, "dfcdb5")
                    for s in (-1,1):
                        box(x+s*.57, y+sign*.092, z+.05, .048, .08, h-.1, "e2cfba")
            facing(x, z+h, 1.49, .22, "a46954", .31)
            if i < 2:
                facing(x, z+h+.22, 1.67, .095, edge, .45)
                if m.detail:
                    for s in (-1,1):
                        facing(x+s*.635, z+h-.11, .105, .3, sand, .35)
    # Pale painted party wall where the low grocery exposes the west side.
    if m.detail:
        box(-3.612, 12.86, 5.25, .13, .37, 11.74, shade)
        for z in (7.08, 10.59, 13.74):
            box(-3.62, 4.31, z, .048, 16.59, .045, "bea48f")
    fire_escape(m)
    facing(0, 16.54, 7.21, .115, edge, .29)
    for x,w,h in [(0,3.74,.87), (-2.48,1.22,.47), (2.48,1.22,.47),
                  (-3.35,.52,.82), (3.35,.52,.82)]:
        box(x, 12.985, 17, w, .27, h-.095, sand)
        box(x, 12.985, 17+h-.095, w, .37, .095, "d19e82")
    for x in (-3.51,3.51):
        box(x, 4.3, 17, .18, 17.08, .24, "a5806c")
        box(x, -8.64, 6.9, .18, 8.7, .25, shade)
    box(0, R+.11, 17, 6.84, .2, .17, "a5806c")
    box(0, -13, 6.9, 6.84, .18, .24, shade)
    # Small service elements leave most of the membrane exposed.
    box(2.81, 3.48, 17, .87, 2.31, .46, metal("768887"))
    box(2.81, 3.48, 17.46, .95, 2.39, .09, "94a6a0")
    for x,y,z in [(2.18,.44,17), (-2.4,-5.61,6.9), (1.5,-10.25,6.9)]:
        m.column(x,y,z,.16,.49,iron,8)
        m.column(x,y,z+.49,.24,.08,metal("bcb6aa"),8)
    if m.detail:
        for i in range(6):
            box(-.04, -2.9+2.55*i, 17, 6.77, .042, .022, "a79e95")
        for i in range(6):
            box(2.81, 2.7+.3*i, 17.55, .64, .08, .035, iron)
    for x in (-2.1,0,2.1):
        box(x,-13.12,3.86,1.21,.15,1.85,shade)
        box(x,-13.21,3.97,1.02,.05,1.61,room_window("495863",x,-13.12,3.97))


def fire_escape(m):
    def bar(a,b,r=.027):
        m.wire(a,b,r,iron)

    levels = (7.28,10.74,13.94)
    for i,z in enumerate(levels):
        left, right = -3.02, 3.12 if i==2 else .82
        y = F+1
        m.box((left+right)/2, F+.49, z-.09, right-left, 1.04, .09, iron)
        for x in (left,right):
            bar((x,F,z+.9), (x,y,z+.9), .04)
            bar((x,F+.06,z), (x,F+.06,z+.9))
        bar((left,y,z+.9), (right,y,z+.9), .04)
        count = round((right-left)/(.18 if m.detail else .71))
        for j in range(count+1):
            x = left+(right-left)*j/count
            bar((x,y,z), (x,y,z+.9))
        for j in range(5 if i==2 else 4):
            x = left+.12+j*(right-left-.24)/(4 if i==2 else 3)
            bar((x,F,z-.54),(x,y,z-.06),.039)
        if i:
            low = levels[i-1]
            for x in (-.16,.33):
                bar((x,y,low), (x-1.64,y,z), .051)
            for j in range(1,12):
                x, t = -.16-1.64*j/12, low+(z-low)*j/12
                bar((x,y,t),(x+.49,y,t))
    for x in (.34,.82):
        bar((x,F+1,3.6),(x,F+1,7.28),.037)
    for i in range(12):
        z = 3.64+i*.3
        bar((.34,F+1,z),(.82,F+1,z))
