"""West 22nd Street loft. Positive Y faces the street, east is viewer left."""
from art import circle, ashlar, brick, glass, metal, room_window

PLACE = dict(name="118 West 22nd Street", group="building",
             at=[-73.99440772, 40.74247624], angle=-29.11554,
             replace=[[0, 0, 4, 4]], view=[0, 4, 27, 19.1, 36, -122], frame=408)

W, F = 11.327, 13.339
buff = brick("c7ab94")
stone = ashlar("e1cbb2")
cream = "eedcc4"
shade = "ab8d7a"
iron = metal("473d40")
slate = metal("56565e")
party = brick("997767")
roof = "54535a"


def build(m):
    m.box(0, -.12, 0, 2*W, 2*F-.24, 45.83, party, top=roof)
    front(m)
    back(m)
    plant(m)


def front(m):
    wall = m.wall((0, F), (-1, F))

    def block(x, z, w, h, out, paint):
        assert min(w, h, out+.24) > 0
        wall.box(-x, z, w, out+.24, h, paint, (out-.24)/2)

    def band(z, h, out, paint):
        block(0, z, 2*W, h, out, paint)

    def pane(x, z, w, h, index):
        assert w > .17 and h > .2
        color = ("475967", "62717a", "52606e", "75818a", "495361")[index % 5]
        paint = room_window(color, x, F, z)
        if m.detail:
            wall.panel(-x, z, w, h, iron, -.15)
            wall.panel(-x, z+.1, w-.17, h-.2, paint, -.11)
            wall.panel(-x, z+h*.45, w-.13, .09, iron, -.07)
        else:
            wall.panel(-x, z, w, h, paint, -.18)

    # Four two-light openings above the lobby, double showroom and paired doors.
    for x in (-10.97, -5.38, 5.38, 10.97):
        block(x, 0, .71 if abs(x)>10 else 1.08, 8.78, .04, stone)
        block(x, 0, .71 if abs(x)>10 else 1.18, .47, .14, shade)
        if m.detail:
            block(x, 8.05, .7 if abs(x)>10 else 1.17, .51, .19, cream)
            block(x, 7.97, .4, .42, .28, stone)
    for x, span, n in ((-8.26, 4.66, 2), (0, 9.68, 8), (8.26, 4.66, 2)):
        step = span/n
        for j in range(n):
            u = x + (j+.5)*step-span/2
            pane(u, .09, step-.045, 4.12, j+2)
            if m.detail:
                finish = metal("b7975d") if u>8 else iron
                block(u, 2.78, step-.04, .12, -.02, finish)
                if u>8 or u< -6:
                    block(u, .1, .095, 2.68, -.025, finish)
                    block(u, .1, step-.09, .2, -.01, finish)
        block(x, 4.22, span, .81, .04, iron)
        block(x, 5.03, span, .13, .16, slate)
        if m.detail:
            for j in range(n*2):
                u = x + (j+.5)*step/2-span/2
                wall.panel(-u, 4.36, step/2-.14, .49, slate, .08)
    for i, x in enumerate((-8.25, -2.75, 2.75, 8.25)):
        for j in (-1, 1):
            pane(x+j*1.16, 5.16, 2.28, 3.23, i+j)
    block(0, 5.16, .64, 3.25, .065, iron)
    band(8.41, .9, .11, stone)
    band(9.31, .18, .32, cream)

    # Triplet sash groups, with separate lintels and flush brick spandrels.
    rows = [9.49] + [13.1+3.48*i for i in range(7)] + [37.86, 41.33]
    for k, z in enumerate(rows):
        h = 2.14 if k in (0, 8, 9) else 2.35
        end = rows[k+1] if k<9 else 43.6
        band(z+h, end-z-h, -.065, stone if k in (0, 8) else buff)
        for i, x in enumerate((-8.25, -2.75, 2.75, 8.25)):
            for j in (-1, 0, 1):
                u = x+j*1.49
                pane(u, z, 1.29, h, i*3+j+2*k)
                if m.detail and k==3 and (i,j) in ((0,0),(0,1),(1,0),(2,-1),(3,-1),(3,0)):
                    block(u, z+.06, .86, .51, .35, slate)
                    wall.panel(-u, z+.14, .69, .31, iron, .39)
            for j in (-1, 1):
                block(x+j*.745, z, .21, h, -.052, buff)
            if m.detail:
                wall.panel(-x, z-.085, 4.39, .085, stone, .047)
                wall.panel(-x, z+h, 4.37, .13, shade, -.022)
    for x in (-10.86, -5.5, 0, 5.5, 10.86):
        w = .93 if abs(x)>10 else 1.19
        block(x, 9.49, w, 34.11, 0, buff)
        if m.detail:
            for z,h in ((9.72,1.75),(37.96,5.19)):
                block(x, z, w-.18, h, .08, stone)
                wall.panel(-x, z+.14, w-.37, h-.28, shade, .117)
                wall.panel(-x, z+.2, w-.51, h-.4, stone, .155)
            block(x, 43.15, w, .38, .19, cream)
    for z in (12.57, 37.31):
        band(z, .28, .13, stone)
        band(z+.28, .18, .43, cream)
    band(43.6, .66, .15, stone)
    band(44.26, .23, .46, cream)
    band(44.49, .9, .23, shade)
    for j in range(24):
        block((j-11.5)*.93, 44.49, .35, .9, 1.05, stone)
    band(45.39, .27, 1.21, cream)
    band(45.66, .38, 1.36, stone)
    band(46.04, .14, 1.42, cream)
    if m.detail:
        for j in range(48):
            x = (j-23.5)*.46
            wall.panel(-x, 37.54, .19, .2, cream, .32)
            wall.panel(-x, 40.44, .14, .48, stone, .045)
            wall.panel(-x, 44.05, .2, .21, cream, .21)


def back(m):
    wall = m.wall((0, -F), (1, -F))
    for k in range(12):
        z = (1, 5.7, 9.76)[k] if k<3 else 13.18+(k-3)*3.48
        for j in range(10):
            x = (j-4.5)*2.13
            if m.detail:
                wall.panel(x, z-.09, 1.59, 2.32, iron, .04)
                wall.panel(x, z-.15, 1.67, .15, shade, .12)
            wall.panel(x, z, 1.41, 2.13, room_window("51616b", x, -F, z), .085)
            if m.detail:
                wall.panel(x, z+.95, 1.44, .085, iron, .13)
    wall.box(0, 45.83, 2*W, .28, .43, party, -.14)
    for s in (-1, 1):
        m.box(s*(W-.14), -.02, 45.83, .28, 26.07, .43, party, top=shade)


def plant(m):
    # Two widths of the long eastern stair and lift housing.
    m.prism([(6.99,-9.59),(11.04,-9.59),(11.04,7.37),(8.56,7.37),
             (8.56,-.71),(6.99,-.71)],45.83,49.1,party,cap=slate)
    for y in (-7,-4,2,5):
        m.box(9.85,y,49.1,1.13,1.34,.23,iron)
    for x in (-4.45,.85):
        for y in (-3.25,3.4):
            m.box(x,y,45.83,4.16,2.27,.41,slate)
            for s in (-1,1):
                a,b = y+s*1.09,y
                left,right = x+2*s,x-2*s
                m.quad((left,a,46.24),(right,a,46.24),(right,b,46.85),(left,b,46.85),
                       glass("abbcbd"))
                m.tri((x+2*s,y-1.09,46.24),(x+2*s,y+1.09,46.24),(x+2*s,y,46.85),slate)
                if m.detail:
                    for j in range(-3,4):
                        u = x+j*.63
                        m.quad((u+.043*s,a,46.28),(u-.043*s,a,46.28),
                               (u-.043*s,b,46.89),(u+.043*s,b,46.89),slate)
    for j in range(6):
        x,y = -3.9+j%3*1.68,-10.85+j//3*1.72
        m.box(x,y,45.83,1.29,1.35,.92,"b5b0a6")
        if m.detail:
            m.column(x,y,46.75,.46,.09,iron,10)
    for j in range(5):
        m.box(6,-8.85+j*1.62,45.83,1.02,1.14,.7,"ccc4b8")
    for x,y,r in ((-8.55,-10.48,2.09),(-7.36,-6.51,1.67)):
        n = 16 if m.detail else 10
        for dx in (-.55,.55):
            for dy in (-.55,.55):
                m.box(x+dx*r,y+dy*r,45.83,.25,.25,1.85,iron)
        m.box(x,y,47.68,1.6*r,1.6*r,.24,slate)
        m.column(x,y,47.92,r,4.16,"a07d60",n,cap=False)
        m.cap(circle(x,y,r,n),47.92,iron)
        m.column(x,y,52.08,r,.89,"c4a688",n,upper=.13)
        if m.detail:
            for j in range(5):
                m.column(x,y,48.05+j*.97,r+.05,.078,iron,n)
