"""108 Montague. Local north is out toward the street."""
from art import glass, metal, brick, room_window

W = (-4.0052, 9.49055)
E = (3.66089, 9.48314)
SW = (-4.01453, -7.91835)
SE = (3.65161, -7.92583)
BACK = [SW, (.76783, -7.92303), (.76579, -11.62643), (3.64963, -11.62923)]
PLACE = dict(name="108 Montague Street", at=[-73.9951905, 40.69484198],
             angle=-20, group="building", view=[-.18, 6, 10, 20.96, 44, -154],
             frame=320, detail=52, replace=[[0, 0, 2, 2]])


def build(m):
    stone, edge, shadow = "a77961", "c1987d", "79523f"
    iron, sash = metal("302f31"), "453c39"
    slate, tin = "855d50", metal("514644")
    deck = "b4aba2"
    fine = m.detail
    box = m.box
    main = [SW, SE, E, W]
    m.prism(BACK + [E, W], 0, 3.4, brick("925f4b"), deck)
    m.prism(main, 3.4, 14.35, brick("936552"), False)
    upper = [SW, SE, (3.66, 8.37), (-4.006, 8.377)]
    m.prism(main, 14.35, 18, slate, deck, roof=upper)
    # Smooth sandstone facing and the deep horizontal cornice below the slope.
    box(-.173, 9.494, 0, 7.65, .068, 14.18, stone)
    def band(z, w, d, h, paint, x=-.17):
        box(x, 9.5+d/2, z, w, d, h, paint)
    band(14.06, 7.62, .23, .18, shadow)
    band(14.24, 7.65, .41, .14, tin)
    if fine:
        band(13.98, 7.59, .14, .08, edge)
        for i in range(1, 17):
            z = 14.36+i*.21
            box(-.17, 9.49-(z-14.35)*.305, z, 7.47, .06, .028, shadow)
    box(-.17, 8.43, 17.78, 7.63, .32, .25, tin)
    for x in (-3.89, 3.54):
        m.prism([(x-.11, 8.2), (x+.11, 8.2), (x+.11, 9.67), (x-.11, 9.67)],
                14.38, 18.17, edge, roof=[(x-.11, 8.2), (x+.11, 8.2),
                                           (x+.11, 8.6), (x-.11, 8.6)])
        box(x, 8.44, 18.17, .23, .47, .12, shadow)
        box(x, .22, 18, .16, 15.92, .19, stone)

    def pane(x, y, z, w, h, color, back=False):
        a = -w/2 if back else w/2
        m.quad((x+a,y,z), (x-a,y,z), (x-a,y,z+h), (x+a,y,z+h), color)

    def window(x, z, w, h, y=9.52, rear=False, divided=False):
        s = -1 if rear else 1
        box(x, y+s*.031, z-.08, w+.16, .12, h+.16, sash)
        pane(x, y+s*.11, z, w, h, room_window("526373", x, y, z), rear)
        box(x, y+s*.076, z-.16, w+.4, .26, .13, shadow if rear else edge)
        if fine:
            box(x, y+s*.118, z+h*.49, w+.05, .054, .06, sash)
            if divided:
                box(x, y+s*.123, z-.02, .055, .067, h+.04, sash)
                for i in (.24, .74):
                    box(x, y+s*.113, z+h*i, w, .035, .032, sash)

    # Two peaked dormers with solid cheeks returning into the sloping roof.
    for x in (-1.6, 1.26):
        box(x, 9.055, 14.45, 1.8, 1.18, 2.64, stone)
        window(x, 14.69, .94, 1.91, 9.645, divided=True)
        for y in (9.645, 8.465):
            m.tri((x+.9,y,17.09), (x-.9,y,17.09), (x,y,17.54), stone)
        for s in (-1, 1):
            a, b = (x+s,9.77,17.04), (x,9.77,17.54)
            m.quad(a, b, (x,8.43,17.54), (x+s,8.43,17.04), tin)
            m.beam(a, b, .074, shadow, 4)
            if fine:
                m.beam((x+s*.9,9.68,16.99), (x,9.68,17.44), .045, edge, 4)

    for z, h in ((7.88, 2.46), (11.58, 1.94)):
        for x in (-2.54, -.17, 2.2):
            window(x, z, 1.12, h)
            band(z+h+.06, 1.52, .16, .14, shadow, x)
            if fine:
                band(z+h+.2, 1.65, .23, .075, edge, x)
                for dx in (-.69,.69):
                    band(z-.025, .094, .11, h+.085, "b68a70", x+dx)
    for z in (4.03, 7.96, 11.65, 15.04):
        for x in (-2.6, -.27, 2.15):
            window(x, z, 1.02, 1.89, -7.92, True)
    window(2.18, .65, 1.24, 1.99, -11.628, True)

    # Shop below the parlor, entrance at the left of the plate glass.
    for z, h, w, x in ((.12,2.32,4.61,-1.13),(3.96,2.81,4.8,-1.11)):
        band(z, w, .14, h, iron, x)
        for i in range(3):
            cx = x+(i-1)*(w-.1)/3
            sill = z+(.43 if z<1 and i!=2 else .11)
            pane(cx, 9.66, sill, (w-.1)/3-.1, z+h-sill-.1,
                 room_window("486170", cx, 9.66, sill))
        if fine:
            box(x,9.67,z+h-.55,w-.03,.07,.08,iron)
            if z < 1:
                for dx in (-.22,.22):
                    box(cx+dx,9.68,.2,.045,.1,2.14,iron)
                for k in range(1,5):
                    box(cx,9.666,.23+k*.41,1.46,.075,.033,sash)
    for z,w,d,h,p in [(2.46,4.89,.21,.37,stone),(2.83,5.03,.32,.11,edge),
                      (2.94,5.19,.4,.13,shadow),(3.07,4.94,.2,.63,"885b49"),
                      (3.7,5.08,.27,.13,edge),(6.77,5,.19,.19,shadow)]:
        band(z,w,d,h,p,-1.12)
    band(3.23, 2, .19, 3.34, shadow, 2.35)
    band(3.28, 1.57, .22, 2.99, iron, 2.35)
    pane(2.35,9.74,5.79,1.39,.39,glass("556672"))
    if fine:
        for x in (1.99,2.71):
            for z,h in ((3.55,.6),(4.31,1.29)):
                box(x,9.729,z,.57,.067,h,sash)
        for i in range(12):
            band(6.48,.08,.251,.16,edge,1.47+i*.16)
    band(6.64,2.32,.4,.15,edge,2.35)
    band(6.79,2.41,.45,.1,shadow,2.35)

    # Raised stoop, landing and two sloping handrails.
    box(2.35,10.12,0,2.17,1.22,3.28,stone)
    for i in range(16):
        z = 3.28-i*.2
        box(2.35,10.855+i*.25,0,2.04,.25,z,shadow)
        if fine:
            box(2.35,10.876+i*.25,z-.064,2.1,.268,.078,edge)
    for x in (1.38,3.32):
        box(x,10.18,4.16,.082,1.34,.082,iron)
        m.beam((x,10.85,4.2),(x,14.65,1.16),.056,iron,5)
        for i in range(-4,16):
            if fine or i in (-4,-2,0,4,8,12,15):
                box(x,10.855+i*.25,3.24-max(i,0)*.2,.057,.057,.97,iron)
        if fine:
            m.beam((x,10.85,3.62),(x,14.65,.58),.035,iron,4)

    # Roof lights, curb-mounted equipment and rear exhaust.
    for x,y,w in ((-.67,.24,1.53),(-1.24,-4.96,1.12),(2.64,.7,1.18)):
        box(x,y,18,w,1.18,.23,tin)
        box(x,y,18.23,w-.16,1,.08,glass("63737a"))
        if fine:
            box(x,y,18.31,.05,1.07,.044,iron)
    for y in (-1.8,2.67):
        box(2.95,y,18,.89,1.2,.56,metal("847973"))
        if fine:
            m.column(2.95,y,18.56,.32,.075,iron,10)
    for x in (-2.92,.38):
        m.column(x,-7.06,18,.18,.83,tin,8)
        m.column(x,-7.06,18.83,.24,.12,iron,8)
    box(2.26,-9.24,3.4,1.18,1.4,.76,metal("817875"))
