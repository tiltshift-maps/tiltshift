from art import brick, glass, metal, room_window

PLACE = dict(name="47–49 Mercer Street", at=[-74.00133381, 40.7217686],
             angle=57.22192, group="building", replace=[[0, 0, 5, 6]],
             frame=320, view=[0, -14.4, 14.7, 19.89, 17, -68])

IRON, LIP, SHADE = "e4dfd3", "faf5e9", "b7b4ae"
SLATE, ZINC = metal("474951"), metal("858785")
FRONT = -14.561
BAYS = [-5.6, -3.36, -1.12, 1.12, 3.36, 5.6]


def build(m):
    fine = m.detail
    box = m.box
    masonry = brick("925e50")
    deck = "bcab96"

    # Linear interpolation on the two long shared survey edges.
    def left(y):
        return -7.5914 + .0069 * (y - FRONT) / 29.122

    def right(y):
        return left(y) + 15.1752

    def strip(a, b, z, h, paint, cap):
        m.prism([(left(a), a), (right(a), a), (right(b), b), (left(b), b)],
                z, h, paint, cap=cap)

    strip(FRONT, FRONT + .27, 0, 28.7, IRON, deck)
    strip(FRONT + .27, 11.28, 0, 28.7, masonry, deck)
    strip(11.28, 14.561, 0, 2, "897870", "766d65")
    m.prism([(left(11.28),11.28),(3.57,11.28),(3.58,11.7),(left(11.7),11.7)], 2,28.7,masonry,cap=deck)

    def fascia(x, z, width, height, projection, paint):
        assert min(width, height, projection) > 0
        box(x, FRONT - projection/2, z, width, projection, height, paint)

    def pane(x, y, z, w, h, paint):
        assert min(w, h) > 0
        m.quad((x-w/2, y, z), (x+w/2, y, z),
               (x+w/2, y, z+h), (x-w/2, y, z+h), paint)

    # Six diminishing orders with a heavier first-floor entablature.
    for floor, (base, head) in enumerate([(0.4, 5.14), (6, 10.29), (11.2, 15.04),
                                           (15.94, 19.46), (20.35, 23.23), (24.06, 26.65)]):
        shop = floor == 0
        fascia(0, base-.31, 15.12, .31, .53 if floor == 1 else .38, IRON)
        if fine:
            fascia(0, base-.1, 15.16, .105, .57, LIP)
            fascia(0, base-.4, 15.09, .09, .28, SHADE)
            for side in (-1, 1):
                x = side*7.19
                for k in range(8):
                    step = (head-base+.45)/8
                    fascia(x, base+k*step, .72, step-.048, .275, IRON)
                fascia(x, base-.55, .73, .48, .47, SHADE)
                fascia(x, base-.46, .77, .3, .61, LIP)
        for j, x in enumerate(BAYS):
            door = shop and j in (0, 5)
            sill = base + (.82 if shop and not door else .08)
            h = head-sill
            color = ("425461", "526676", "394756")[(floor*2+j*j+j//2)%3]
            pane(x, FRONT-.05, sill, 1.79, h, room_window(color, x, FRONT, sill))
            if shop and not door:
                fascia(x, base, 1.86, .8, .16, SHADE)
                fascia(x, base+.1, 1.65, .58, .2, IRON)
            if fine or shop:
                box(x, FRONT-.092, sill, .055, .106, h, IRON)
                box(x, FRONT-.095, sill+h*(.62 if shop else .46), 1.81, .16, .085, LIP)
            if door:
                fascia(x, base, 1.87, .14, .19, ZINC)
                if fine:
                    for u in (-.14, .14):
                        box(x+u, FRONT-.15, 1.35, .045, .22, .42, SLATE)
            if fine:
                # Rounded shoulders on the lintels, with a second bead above.
                for dz, reach, tint in [(0, .215, IRON), (.19, .27, LIP)]:
                    fascia(x, head+dz, 1.66, .12, reach, tint)
                    for side in (-1, 1):
                        m.beam((x+side*.81, FRONT-reach+.04, head+dz+.05),
                               (x+side*.99, FRONT-reach+.04, head+dz-.13),
                               .082, tint, 6)
        for j in range(7):
            x = (j-3)*2.24
            y = FRONT-.16
            r = .225 if shop else .175
            if fine:
                m.lathe(x, y, [(r+.08, base), (r+.08, base+.14), (r, base+.23),
                               (r-.03, head-.34), (r+.018, head-.29),
                               (r+.018, head-.11), (r+.1, head+.02)], LIP, 10)
                fascia(x, head, .57, .1, .42, IRON)
            else:
                m.column(x, y, base, r, head-base, LIP, 6)

    fascia(0, 0, 15.14, .16, .93, SLATE)
    for x in (-5.6, 5.6):
        fascia(x, 0, 2.12, .155, 1.32, ZINC)
    if fine:
        for j in range(32):
            fascia((j-15.5)*.44, 5.43, .17, .2, .49, IRON)

    # Broken cornice and central peaked crown.
    fascia(0, 29.22, .19, .45, .65, LIP)
    fascia(0, 27.03, 15.14, .14, .33, SHADE)
    for side in (-1, 1):
        fascia(side*4.93, 28.27, 5.29, .43, .78, IRON)
        fascia(side*4.93, 28.58, 5.3, .18, .91, LIP)
        for x in (2.32, 4.52, 7.23):
            fascia(side*x, 27.34, .36, .94, .52, SHADE)
            fascia(side*x, 27.71, .44, .5, .69, LIP)
        for y in (FRONT-.24, FRONT+.18):
            m.tri((0, y, 29.52), (side*2.48, y, 28.31), (0, y, 28.31), IRON)
        m.beam((0, FRONT-.38, 29.44), (side*2.49, FRONT-.38, 28.36), .29, IRON, 8)
        if fine:
            m.beam((0, FRONT-.64, 29.59), (side*2.46, FRONT-.64, 28.52), .105, LIP, 6)
            for j in range(16):
                x = .23+j*.46
                fascia(side*x, 28.02+max(0,2.48-x)*.44, .15, .27, .72, IRON)

    # Party-wall exposures and inferred rear loft sash.
    for x in BAYS:
        y = 11.741 if x < 3.58 else 11.315
        for z in (6.6, 11.7, 16.4, 20.8, 24.7):
            pane(x, y, z, 1.38, 2.36, room_window("394149", x, y, z))
            if fine:
                box(x, y, z-.13, 1.62, .32, .13, SHADE)
                box(x, y, z+1.1, 1.42, .12, .08, SHADE)
    for z in (21, 25):
        x = -7.63
        m.quad((x,-10,z),(x,-11.5,z),(x,-11.5,z+2.3),(x,-10,z+2.3),
               room_window("445766", x, -11, z))
        box(x,-10.75,z-.13,.28,1.7,.13,SHADE)
        if fine:
            for h in (.76,1.52):
                box(x,-10.75,z+h,.15,1.52,.07,IRON)
            box(x,-10.75,z,.15,.07,2.3,IRON)

    roof = [(1.09,-8.54),(right(-8.54),-8.54),(right(11.28),11.28),
            (2.44,11.28),(2.44,7.49),(5.64,7.49),(5.64,5.17),
            (4.38,5.17),(4.38,1.92),(-.31,1.92),(-.31,-4.98),(1.09,-4.98)]
    m.prism(roof,28.7,31.7,"a49b8e",cap="726e6b")
    for x in (2,3.6,5.2,6.7):
        pane(x,-8.59,28.88,1.29,2.39,room_window("455461",x,-8.59,29))
    for y in (-4,-2.4,-.8,.8):
        m.quad((-.35,y-.65,28.87),(-.35,y+.65,28.87),(-.35,y+.65,31.3),
               (-.35,y-.65,31.3),room_window("445460",-.35,y,29))
    for x,y,w,d in [(-7.46,-1.5,.22,25.95),(0,-14.38,15.1,.24),(7.44,-11.5,.22,5.83),
                    (-2.55,11.54,9.78,.2)]:
        box(x,y,28.7,w,d,.64,IRON)
    for x,y,w,d in [(0,-11.67,9.2,.82),(-4.8,5.75,2.2,4.1)]:
        box(x,y,28.7,w,d,.47,"796555",top="657349")
    if fine:
        for j in range(9):
            m.ellipsoid(j-4,-11.67,29.21,.47,.36,.27,"747c4f",7,4)
        for j in range(11):
            box(-3.86,j*1.9-9,28.7,6.76,.055,.032,"90877c")
    for x,y,z in [(1,0,31.7),(3,0,31.7),(5.47,-3,31.7),(6.55,6.2,31.7),
                  (1.2,9,28.7),(.95,7,28.7)]:
        box(x,y,z,1.34,1.54,.76,ZINC,top="c3c2b8")
        if fine:
            m.column(x,y,z+.76,.49,.09,SLATE,10)
    # Tank on a continuous bearing curb with metal hoops and pitched lid.
    x,y = 5.6,-6.38
    n = 16 if fine else 10
    m.column(x,y,31.7,1.36,.45,SLATE,n)
    m.column(x,y,32.15,1.28,2.56,"98816b",n)
    if fine:
        for z in (32.23,33,33.76,34.52):
            m.column(x,y,z,1.32,.072,SLATE,n)
    m.column(x,y,34.71,1.36,.59,ZINC,n,upper=0)
