"""75 Washington Place. X runs along the stoop front, Y into the lot."""
from art import brick, metal, glass, room_window, warm

PLACE = dict(name="75 Washington Place", at=[-73.99961272, 40.73211747],
             angle=-32.849, group="building", replace=[[0, 0, 1, 1]],
             frame=320, view=[0, -12.0, 6.9, 20.91, 46, 26], detail=66)

F, B, R = -12.8963, 1.48, 12.8963
W = 6.8574
clay = brick("ab5642")
yard = brick("925141")
sand = "a6745e"
cap = "c18f73"
cream = "efe6d4"
iron = metal("302d31")
slate = metal("535354")


def build(m):
    box = m.box
    box(0, (F+B)/2, 0, W, B-F, 15.05, clay, top="585655")
    box(0, (B+8.60)/2, 0, W, 8.60-B, 3.2, yard, top="807c76")
    box(0, (8.60+R)/2, 0, W, R-8.60, 5.5, yard, top="696561")

    def front(x, z, w, h, paint, out=.12):
        box(x, F-out/2+.005, z, w, out+.01, h, paint)

    def sash(x, y, z, w, h, side, attic=False):
        assert w > .3 and h > .3
        pane = room_window("45616b", x, y, z+.067)
        def layer(dx, dz, width, height, depth, color):
            box(x+dx, y+side*(depth-.01)/2, z+dz,
                width, depth+.01, height, color)
        layer(0, 0, w, h, .064, cream)
        layer(0, .067, w-.134, h-.134, .082, pane)
        layer(0, -.092, w+.22, .11, .19, sand)
        if not attic:
            layer(0, h, w+.16, .22, .155, sand)
            layer(0, h+.22, w+.32, .083, .236, cap)
        if m.detail:
            if not attic:
                layer(0, h+.16, w+.245, .045, .20, "815745")
                layer(0, h*.5-.026, w-.09, .052, .121, cream)
                for n in (1, 2, 4, 5):
                    layer(0, h*n/6-.013, w-.10, .026, .098, "dbd4c4")
            for dx in (-w*.145, w*.145):
                layer(dx, .05, .026, h-.10, .108, cream)

    for x in (-2.19, 0, 2.19):
        for z, h in ((2.03, 2.82), (6.19, 2.37), (9.94, 2.01), (13.14, .68)):
            if z > 3 or x >= 0:
                sash(x, F, z, 1.19, h, -1, z > 13)
            if z > 3:
                sash(x, B, z, 1.10, h, 1, z > 13)
        sash(x, R, 1.14, 1.04, 1.62, 1)

    # Shallow fascia, tooth course, shadow reveal and stepped crown.
    for z, h, depth, paint in ((14.04,.37,.135,"d5c0aa"), (14.41,.19,.22,"816152"),
                                (14.60,.14,.405,cream), (14.74,.12,.47,"c5b19f"),
                                (14.86,.19,.51,cream)):
        front(0, z, W-.04, h, paint, depth)
    if m.detail:
        for i in range(36):
            front((i-17.5)*.186, 14.435, .098, .165, cream, .355)
        front(0, 14.03, W-.05, .06, cream, .182)
        front(3.34, .15, .066, 13.87, slate, .124)

    # Residential entrance above the restaurant level.
    front(0, 0, W-.018, 1.89, "916a58", .07)
    front(0, 1.89, W-.024, .105, sand, .145)
    front(-2.15, 1.74, 1.56, 3.07, "2f2523", .10)
    for x in (-3.05, -1.25):
        front(x, 1.70, .32, 3.08, sand, .235)
        front(x, 4.62, .41, .14, cap, .294)
        front(x, 1.68, .39, .245, cap, .267)
    for z,h,w,d,c in ((4.76,.15,2.29,.31,cap),(4.91,.34,2.18,.26,sand),
                       (5.25,.095,2.3,.325,"895843"),(5.345,.13,2.45,.417,cap)):
        front(-2.15,z,w,h,c,d)
    front(-2.15,4.17,1.32,.39,glass("394448"),.123)
    if m.detail:
        for x in (-2.49,-1.81):
            for z,h in ((1.98,.61),(2.75,1.21)):
                front(x,z,.574,h,"52403a",.14)
                front(x,z+.055,.46,h-.11,"332b2a",.157)
        front(-2.15,2.79,.17,.055,metal("c99d56"),.178)
        m.column(-2.15,F-.39,4.19,.135,.29,warm("f9ca89"),6)
        m.column(-2.15,F-.39,4.48,.032,.315,iron,6)

    box(-2.15,F-.52,0,2.12,1.04,1.8,sand)
    for i in range(9):
        box(-2.15,F-1.18-i*.28,0,2.12,.28,1.62-.18*i,sand,top=cap)
        if m.detail:
            box(-2.15,F-1.331-i*.28,1.563-.18*i,2.146,.045,.052,"cf9f82")
    for x in (-3.125,-1.175):
        m.beam((x,F,2.65),(x,F-1.05,2.65),.045,iron)
        m.beam((x,F-1.05,2.65),(x,F-3.48,1.01),.046,iron)
        for i in range(12):
            if m.detail or i in (0,2,3,7,11):
                y = F-.19-.39*i if i<3 else F-1.18-.28*(i-3)
                z = 1.8 if i<3 else 1.62-.18*(i-3)
                box(x,y,z-.02,.047,.047,.955,iron)
                if m.detail:
                    m.column(x,y,z+.37,.067,.137,iron,6,upper=.039)

    # The below-grade entry is compressed to the visible portion above grade.
    front(.04,0,1.15,1.43,iron,.13)
    front(.04,.09,.94,1.24,glass("514441"),.16)
    front(2.19,.19,1.26,1.22,"473932",.13)
    front(2.19,.27,1.09,1.06,warm("bf8960"),.17)
    if m.detail:
        for z in (.41,.83,1.25):
            for x,w in ((1.087,.88),(2.975,.26)):
                front(x,z,w,.026,"574238",.095)
        front(1.12,1.55,.24,.106,warm("ffe2a6"),.226)
        for x in (1.39,2.94):
            m.column(x,F-1.12,0,.209,.52,"86654e",8,upper=.32)
            m.ellipsoid(x,F-1.12,.74,.342,.342,.39,"496039",8,5)

    # Peaked canvas and iron standards.
    for sign in (-1,1):
        x = .04+sign*.92
        box(x,F-3.31,0,.056,.056,2.48,iron)
        box(x,F-1.69,2.41,.068,3.41,.071,iron)
        a,b = sorted((x,.04))
        def edge(t, y):
            return (t,y,2.42 if t==x else 2.78)
        m.quad(edge(a,F-3.4),edge(b,F-3.4),edge(b,F),edge(a,F),"683738")
        m.tri((.04,F-3.4,2.78),(a,F-3.4,2.42),(b,F-3.4,2.42),"562e32")
    box(.04,F-3.39,2.42,1.84,.04,.065,"562e32")

    # Low party upstands and roof lights.
    for sign in (-1,1):
        box(sign*(W/2-.09),(F+B)/2,15.05,.18,B-F,.32,yard,top="b6a99b")
    box(0,B-.09,15.05,W-.36,.18,.26,yard)
    box(-.56,-8.21,15.05,1.36,1.79,.19,slate)
    box(-.56,-8.21,15.24,1.14,1.57,.066,glass("7d969f"))
    box(2.38,-1.32,15.05,1.27,2.08,.95,slate,top="999791")
    if m.detail:
        for i in range(3):
            box(-.56,-8.73+.52*i,15.30,1.21,.046,.04,slate)
        for i in range(7):
            box(2.38,-2.38,15.18+i*.096,1.08,.087,.042,iron)
    for x in (-2.71,2.71):
        box(x,10.64,5.5,.38,2.8,.27,slate)
