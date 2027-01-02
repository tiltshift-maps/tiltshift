"""Van Voorst. Local X follows the Waverly frontage toward 121."""
from art import brick, metal, glass, room_window, circle

PLAN = [(-6.265, -14.722), (8.068, -14.722), (8.068, -7.338),
        (6.171, -7.338), (5.110, -6.055), (5.110, 15.554),
        (-5.896, 15.555), (-5.603, 11.133), (-7.966, 10.976),
        (-7.396, 2.369), (-3.130, 2.369), (-3.130, -6.895),
        (-6.783, -6.895)]

PLACE = dict(name="Van Voorst — 123 Waverly Place", group="building",
             at=[-73.9994579, 40.73289984], angle=-32.78367,
             view=[.6, -8, 19.5, 19.67, 63, 48], replace=[[0, 0, 2, 2]],
             # Trim only the centimetres of tile rounding inside the west returns.
             buildingCut=[[PLAN[12], PLAN[0], (-6, -14.722), (-6, -6.895)],
                          [PLAN[8], PLAN[9], (-7, 2.369), (-7, 10.976)]])

STONE = "e5d6bb"
IRON = metal("39373a")
RED = brick("b66850")
ROOF = "bcb5a2"


def sash(m, w, x, z, width, h, front=False):
    tint = room_window("516674" if front else "475862", *w.pt(x, z))
    w.panel(x, z, width, h, "352f2e", .035)
    w.panel(x, z+.08, width-.15, h-.18, tint, .07)
    if m.detail:
        w.panel(x, z+h*.49, width-.09, .075, IRON, .11)
        if front:
            w.box(x, z+h, width+.09, .17, .10, brick("8d4836"), .045)
            w.box(x, z-.105, width+.18, .26, .105, STONE, .08)
        else:
            w.panel(x, z-.08, width+.13, .08, "998473", .06)
    else:
        # Keep the sash divisions and sill colours at the detail switch.
        w.panel(x, z+h*.49, width-.09, .075, IRON, .11)
        if front:
            w.panel(x, z-.105, width+.18, .105, STONE, .08)
        else:
            w.panel(x, z-.08, width+.13, .08, "998473", .06)


def railing(m, w, x, length, z, depth):
    for side in (-1, 1):
        u = x + side*length/2
        w.box(u, z+.75, .055, depth, .065, IRON, depth/2)
        w.box(u, z, .065, .065, .75, IRON, .02)
    w.box(x, z+.75, length, .07, .065, IRON, depth)
    count = round(length/(.16 if m.detail else .83))
    for i in range(count+1):
        u = x + length*(i/count-.5)
        m.wire(w.pt(u, z, depth), w.pt(u, z+.76, depth), .023, "39373a")


def facade(m, w):
    c = w.length/2
    w.box(c, 0, w.length, .20, .82, STONE)
    w.box(c, .82, w.length, .3, .12, "bba588")
    for i, x in enumerate((1.69, 4.03, c, 2*c-4.03, 2*c-1.69)):
        sash(m, w, x, 4.55, 1.09, 1.91, True)
        if i == 2:
            continue
        door = i == 1
        w.arch(x, 2.72, 1.24, .64, STONE, .095)
        w.box(x, 3.26, .21, .26, .35, STONE, .07)
        w.panel(x, .06 if door else .96, 1.15, 2.67 if door else 1.77,
                IRON if door else glass("38474a"), .15)
        if m.detail:
            for k in range(-3, 4):
                w.panel(x+k*.145, .96, .044, 1.77, IRON, .18)
            for z in (1.18, 2.36):
                w.panel(x, z, 1.17, .065, IRON, .19)

    # Paired stone supports, curved reveal and gabled pediment below a dark hood.
    w.arch(c, .03, 2.61, 3.88, STONE, .15)
    w.panel(c, .04, 1.86, 2.65, glass("293337"), .19)
    w.box(c, .05, .085, .25, 2.64, IRON, .15)
    for side in (-1, 1):
        x = c+side*1.29
        w.box(x, 0, .43, .68, .42, STONE, .28)
        m.column(*w.xy(x, .35), .42, .185, 2.62, STONE, 10, upper=.15)
        w.box(x, 3.04, .49, .77, .25, STONE, .32)
        m.beam(w.pt(x+side*.25, 3.30, .56), w.pt(c, 4.12, .56), .17, STONE, 6)
        if m.detail:
            w.box(c+side*.17, .98, .04, .12, .56, "c39555", .24)
            m.wire(w.pt(c+side*1.91, 6.09), w.pt(c+side*1.91, 4.34, 1.8), .03, "282729")
    m.tri(w.pt(c-1.53, 3.26, .38), w.pt(c+1.53, 3.26, .38), w.pt(c, 4.1, .38), STONE)
    w.box(c, 4.19, 4.08, 1.99, .16, IRON, .94)

    for f in range(7):
        z = 7.87+3.22*f
        for dx in (-5.41, -2.48, -1.24, 1.24, 2.48, 5.41):
            sash(m, w, c+dx, z, 1.20, 2.50 if not f else 2.13, True)
        if f >= 5:
            for dx, half in ((-5.41, .73), (-1.86, 1.36), (1.86, 1.36), (5.41, .73)):
                for side in (-1, 1):
                    w.box(c+dx+side*half, z-.35, .19, .22, 2.86, STONE, .045)
                w.box(c+dx, z+2.28, half*2-.19, .23, .23, STONE, .06)
                if f == 6:
                    w.box(c+dx, z-.35, half*2-.19, .23, .21, STONE, .06)
    for z, span, depth, brackets in ((7.38, 14.29, .76, (-6.78,-5.89,5.89,6.78)),
                                     (20.49, 6.89, .61, (-3,-.32,.32,3))):
        w.box(c, z, span, depth+.07, .27, STONE if z < 10 else "955840", depth/2)
        railing(m, w, c, span-.11, z+.27, depth-.055)
        for dx in brackets:
            w.box(c+dx, z-.49, .28, depth*.68, .49, STONE, depth*.29)
    for z, d, h in ((23.18,.24,.16), (23.34,.39,.18), (29.78,.32,.19),
                    (30.28,.61,.27), (30.55,.79,.18)):
        w.box(c, z, 14.33, d+.06, h, STONE, d/2)
    if m.detail:
        for i in range(29):
            w.box(.17+i*.5, 29.97, .19, .47, .31, "d5c5ac", .19)
        for dx, f in ((1.24,0), (-5.41,4), (5.41,5)):
            w.box(c+dx, 7.87+3.22*f, .76, .49, .43, "a9a89d", .19)
            w.panel(c+dx, 7.96+3.22*f, .61, .24, "585b56", .45)


def rooftop(m):
    # The stepped 32.9 m plane registered to the lower roof perimeter.
    upper = [(-3.64,-12.49), (.34,-12.49), (.34,-11.9), (1.08,-11.9),
             (1.08,-12.61), (5.22,-12.61), (5.22,-8.42), (4.27,-8.42),
             (4.27,-7.31), (3.1,-7.31), (3.1,-5.23), (5.04,-5.23),
             (5.04,1.82), (3.75,1.82), (3.75,12.14), (-4.3,12.14),
             (-4.3,8.86), (-6.05,8.86), (-6.05,3.9), (-.94,3.9),
             (-.94,1.24), (-.4,1.24), (-.4,.06), (-3.07,.06),
             (-3.07,-5.2), (-.52,-5.2), (-.52,-8.4), (-3.64,-8.4)]
    m.prism(upper, 30.48, 32.9, brick("97513e"), "dbd0b5")
    west = m.wall((-6.05,8.86), (-6.05,3.9))
    for u in (1.15, 3.55):
        sash(m, west, u, 30.99, 1.28, 1.26)
    if m.detail:
        for w in m.walls(upper):
            w.box(w.length/2, 32.9, w.length, .16, .09, metal("706154"), -.05)
    for x,y in ((-6.92,10), (-5.11,14.38), (-5.99,-7.8), (4.56,6)):
        m.box(x,y,30.48,.63,1.24,2.61,brick("af7656"))
        m.box(x,y,33.09,.75,1.36,.16,"6a584c")
    for x,y,z,width in ((2.9,-13.55,30.48,3.74), (-1.78,-13.54,30.48,2.26),
                        (-1.85,-2.54,32.9,1.37), (2.79,-2.48,32.9,1.23)):
        m.box(x,y,z,width,1.15,.58,metal("786f65"),top="656867")
        if m.detail:
            for k in range(3):
                m.box(x,y-.36+k*.36,z+.58,width-.14,.27,.07,metal("83918e"))
    x,y = 2.02,4.46
    n = 20 if m.detail else 12
    for a in (-1,1):
        for b in (-1,1):
            m.box(x+a*1.13,y+b*1.13,32.9,.18,.18,1.72,IRON)
        m.box(x+a*1.13,y,34.62,.26,3.62,.25,IRON)
        if m.detail:
            for b in (-1,1):
                m.beam((x+a*1.13,y+b*1.13,32.91),(x-a*1.13,y+b*1.13,34.62),.056,IRON)
    rim = circle(x,y,2,n)
    for i, a in enumerate(rim):
        m.tri((x,y,34.87), (*a,34.87), (*rim[i-1],34.87), "524139")
    m.column(x,y,34.87,2,4.14,"725444",n,cap=False)
    for i in range(7 if m.detail else 2):
        m.column(x,y,34.87+i*(.67 if m.detail else 4.02),2.045,.085,IRON,n,cap=False)
    m.column(x,y,39.01,2.16,.91,metal("897666"),n,upper=.13)
    m.column(x,y,39.92,.115,.29,IRON,8)


def build(m):
    walls = m.walls(PLAN)
    m.cap(PLAN,30.48,ROOF)
    for i,w in enumerate(walls):
        paint = {0:RED, 8:brick("67534a"), 12:brick("a85542")}.get(i,brick("92654c"))
        w.panel(w.length/2,0,w.length,30.48,paint,0)
        if i == 0:
            facade(m,w)
            continue
        w.box(w.length/2,30.48,w.length,.18,.38,paint,-.1)
        if m.detail:
            w.box(w.length/2,30.86,w.length,.21,.09,"a28b74",-.11)
        if i in (1,12):
            w.panel(w.length/2,28.88,w.length,1.6,brick("723f33"),.03)
            continue
        bays = {2:[.94], 4:[1.35,3.63,6,9.2,12.3,15.43,18,20.28],
                5:[1.31,3.3,6.85,9.57], 6:[1.18], 8:[3.23,5.41],
                9:[1.11,3.01], 10:[1.13,4.21,7.92], 11:[1.05,2.58]}
        for k,x in enumerate(bays.get(i, [])):
            stair = i == 10 and k == 1
            for floor in range(2 if i in (6,8) else 0,9):
                z = 1.01+floor*3.29-(1.46 if stair else 0)
                if z < .3:
                    continue
                sash(m,w,x,z,1.18 if stair else .96,1.94 if i in (4,5,10) else 1.62)
                if m.detail and (floor*3+i+k*7)%13 == 1:
                    w.box(x,z,.68,.49,.39,"bab5a5",.18)
                    w.panel(x,z+.07,.57,.24,"666260",.45)
    rooftop(m)
