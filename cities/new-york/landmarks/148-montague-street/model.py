"""Montague Street, looking south along the deep axis of lot 35."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="148 Montague Street", at=[-73.99341348, 40.69432461],
             group="building", angle=-19.943, replace=[[0, 0, 3, 4]],
             frame=360, view=[0, 10.8, 8.4, 20.54, 57, -168])


def build(m):
    front, step, back = 12.302, -4.481, -12.302
    stone, trim, shade = ashlar("a97d68"), "c69a7c", "825b4d"
    wall, roof = brick("986552"), "c8c4b9"
    iron, sage, edge = metal("303039"), "949d74", "c2c69b"
    b = m.box
    # The two survey tiers end at the same party lines. Keep a continuous
    # wall below the step and give the lower roof its own cap.
    b(0, 0, 0, 7.73, 24.604, 8.2, wall, top=False)
    b(0, (front+step)/2, 8.2, 7.73, front-step, 9.4, wall,
      top=False, bottom=False)
    for lo, hi, z, color in [(back, step, 8.2, "54564c"), (step, front, 17.6, roof)]:
        m.quad((-3.865, lo, z), (3.865, lo, z), (3.865, hi, z),
               (-3.865, hi, z), color)

    def face(x, z, w, h, paint, out=.08, depth=.1, y=front, sign=1):
        assert min(w, h, depth) > 0
        b(x, y+sign*(out-depth/2), z, w, depth, h, paint)

    face(0, 0, 7.70, 17.53, stone, .043, .068)

    def sash(x, z, h, y, sign, w):
        def layer(z0, width, height, paint, d):
            face(x, z0, width, height, paint, d, max(.075, d-.018), y, sign)
        pane = room_window("506575", x, y-.10 if sign > 0 else y, z)
        layer(z-.07, w+.16, h+.14, shade, .09)
        layer(z, w, h, pane, .125)
        layer(z-.16, w+.38, .15, trim, .27 if sign > 0 else .18)
        if sign > 0:
            layer(z+h+.05, w+.28, .19, trim, .19)
            if m.detail:
                layer(z+h+.22, w+.44, .085, shade, .25)
                for dx in (-w/2, w/2):
                    face(x+dx, z-.01, .09, h+.05, trim, .17, .11)
                    face(x+dx, z-.31, .15, .16, shade, .205, .18)
        if m.detail:
            layer(z+h*.49, w, .066, iron, .184)
            layer(z, .042, h, iron, .16)

    for z, h in [(7.61, 2.38), (11.07, 2.08), (14.25, 1.69)]:
        for x in (-2.36, 0, 2.36):
            sash(x, z, h, front, 1, 1.16)
            sash(x, max(z, 8.53), h-.29, step, -1, 1.03)
    for z in (.91, 4.67):
        for x in (-2.1, .1, 2.2):
            sash(x, z, 2.01, back, -1, 1.18)

    # Projecting cap and paired end consoles above the short attic sashes.
    for z, h, d, c in [(6.92,.17,.22,trim), (16.52,.13,.21,shade),
                       (16.65,.51,.155,trim), (17.16,.18,.41,shade),
                       (17.34,.20,.55,trim), (17.54,.14,.59,iron)]:
        face(0, z, 7.69, h, c, d, d+.01)
    for x in (-3.54,-3.24,-1.18,1.18,3.24,3.54):
        face(x, 16.55, .18, .63, shade, .34, .31)
        if m.detail:
            face(x, 16.99, .22, .16, trim, .43, .30)
    if m.detail:
        for i in range(29):
            face(-3.5+i*.25, 17.24, .12, .10, trim, .46, .12)

    # Diner, divided door and narrow sidelight under a recessed sage fascia.
    face(.97, .03, 5.13, 3.31, sage, .142, .124)
    face(.97, 2.54, 4.93, .68, "89906b", .178, .06)
    face(.97, 2.46, 5.14, .07, edge, .211)
    face(1.69, .27, 3.46, 2.12, room_window("465967",1.69,front,.27), .19)
    face(-.83, .37, .83, 1.39, glass("384a52"), .188)
    face(-.83, 1.98, 1.27, .41, glass("526773"), .184)
    face(1.69, .18, 3.55, .09, edge, .25, .14)
    face(2.92, .27, .07, 2.12, sage, .25)
    if m.detail:
        for i in range(1,5):
            face(3.18, .27+i*.42, .46, .055, sage, .232)
        for x in (-.97,-.69):
            face(x,.37,.041,1.39,sage,.225)
        for z in (.72,1.07,1.42):
            face(-.83,z,.83,.042,sage,.252)
        for i in range(6):
            face(1.42, 1.91+i*.077, 2.80, .027, "aca48a", .215, .048)

    # Black salon casements flanking a single broad picture window.
    face(.97, 3.34, 5.24, 3.41, iron, .21, .19)
    for x, w in [(-.97,1.16),(.97,2.53),(2.91,1.16)]:
        face(x,3.45,w,3.19,room_window("648094",x,front,3.45),.256)
        if m.detail and x != .97:
            for i in range(1,7):
                face(x,3.45+i*.455,w,.048,iron,.325)
            for dx in (-.19,.19):
                face(x+dx,3.45,.044,3.19,iron,.295)
    face(.97,3.29,5.29,.10,iron,.34,.23)
    # Elevated entry and small dark kiosk below the landing.
    face(-2.75,0,1.87,6.78,"483831",.094)
    face(-2.75,3.01,1.18,2.68,"78543d",.146)
    if m.detail:
        for x in (-3.01,-2.49):
            for z in (3.22,4.36):
                face(x,z,.41,1.01,"624332",.179)
        face(-2.29,4.12,.076,.28,metal("cfb682"),.23)
    face(-2.75,5.8,1.26,.54,glass("43484a"),.154)
    face(-2.75,.13,1.58,2.23,glass("32444a"),.28,.23)
    face(-2.75,2.37,1.85,.43,"36564b",.65,.60)
    b(-2.75,front+.86,2.81,1.93,1.76,.20,iron)

    def railing(x, y, z, end, rise):
        n = 8 if m.detail else 4
        for i in range(n+1):
            b(x,y+(end-y)*i/n,z+rise*i/n-.08,.061,.061,1.04,iron)
        for lift in (.29,.94):
            m.beam((x,y,z+lift),(x,end,z+rise+lift),.041,iron,5)
        if m.detail:
            for i in range(n):
                a, c = i/n, (i+1)/n
                m.beam((x,y+(end-y)*a,z+rise*a+(.29 if i%2 else .94)),
                       (x,y+(end-y)*c,z+rise*c+(.94 if i%2 else .29)),.024,iron,4)

    for i in range(15):
        b(-2.75,front+1.74+(i+.5)*.249,0,1.61,.249,(15-i)*.197,"484344")
    for x in (-3.52,-1.98):
        railing(x,front+1.71,3.01,front+5.45,-2.92)
        railing(x,front+.1,3.01,front+1.70,0)
    railing(-.23,front+.16,.06,front+2.34,0)

    # Pale membrane, low upstands, roof access and inset skylight.
    for x in (-3.74,3.74):
        b(x,3.91,17.6,.20,16.78,.23,shade)
        b(x,-8.4,8.2,.20,7.77,.34,shade)
    b(0, -12.17,8.2,7.28,.2,.34,shade)
    b(1.57,5.64,17.6,3.44,3.12,1.29,"aa9986")
    b(1.57,5.64,18.89,3.55,3.23,.14,roof)
    b(1.57,5.64,19.03,1.55,1.08,.15,glass("61727b"))
    for x,y,z in [(-2.64,4.8,17.6),(2.65,-2.88,17.6),(-2.63,-6.3,8.2)]:
        b(x,y,z,1.02,1.47,.61,metal("928e84"))
        if m.detail:
            m.column(x,y,z+.61,.36,.09,iron,12)
    b(.38,-8.7,8.2,4.74,4.21,.09,"626954")
    if m.detail:
        for y in (-10.2,-7.45):
            b(.35,y,8.29,2.17,.56,.32,"999381")
