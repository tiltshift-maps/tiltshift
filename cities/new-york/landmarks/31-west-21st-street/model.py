from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="31 West 21st Street", at=[-73.99210597, 40.74117031],
             group="building", angle=-28.992, replace=[[0, 0, 4, 5]],
             view=[0, -14.6, 25, 19.93, 22, 26], frame=320)

# Local south is West 21st Street. Follow the batch wall of 35 on the left.
F = -13.505
LOT = [(-8.323, F), (8.306, F), (8.315, 9.725), (8.316, 13.512),
       (-8.25, 13.518), (-8.322, -13.186)]
PH = [(-4.28, -6.53), (4.78, -6.51), (4.77, -8.30), (8.308, -8.27),
      (8.314, 9.30), (1.03, 9.27), (1.08, 5.58), (-4.63, 5.56),
      (-4.62, -3.86), (-4.26, -3.88)]


def build(m):
    stone, pale, shadow = ashlar("d8c9b4"), "efe2cc", "a89480"
    iron, green, rim = metal("303934"), metal("558579"), metal("91af96")
    fine = m.detail
    box = m.box
    m.prism(LOT, 0, 42.7, brick("b39377"), "a58f7c")
    face = m.wall((0, F), (1, F))

    def band(z, h, depth, paint, x=0, w=16.53):
        face.box(x, z, w, depth+.04, h, paint, depth/2-.02)

    for z, height, paint in [(0, 13.25, stone), (13.25, 21.96, brick("ad503b")),
                             (35.21, 7.49, stone)]:
        face.panel(0, z, 16.6, height, paint, .024)

    # Narrow vertical axes through the doors and two Chicago window groups.
    singles = (-7.02, 0, 7.02)
    bays = (-3.51, 3.51)
    for x in singles:
        band(0, 3.62, .115, pale, x, 2.42)
        wood = "714634" if x == 7.02 else iron
        face.panel(x, .04, 1.53, 3.54, wood, .14)
        face.panel(x, 2.93, 1.32, .48, glass("806b51"), .165)
        for side in [-1, 1]:
            face.panel(x+side*.34, .32, .52, 2.39, glass("3b4749"), .165)
            if fine:
                face.panel(x+side*.10, .89, .045, .65, pale, .19)
                band(3.02, .65, .36, stone, x+side*.99, .26)
                band(3.44, .17, .51, shadow, x+side*.99, .33)
                box(x+side*.99, F-.17, 2.14, .11, .19, .23, iron)
                m.ellipsoid(x+side*.99, F-.24, 2.36, .115, .115, .13, pale, 8, 4)
        band(3.62, .32, .52, stone, x, 2.49)
        band(3.94, .11, .62, pale, x, 2.54)
        band(4.05, .28, .32, pale, x, 2.32)
        if fine:
            for dx, r in [(-.98, .14), (-.23, .17), (0, .25), (.23, .17), (.98, .14)]:
                m.ellipsoid(x+dx, F-.33, 4.31, r, .105, r, stone, 8, 4)
    for x in bays:
        band(.04, 4.31, .127, iron, x, 4.59)
        face.panel(x, .38, 4.32, 2.89, glass("34434a"), .15)
        if fine:
            face.panel(x, 3.58, 4.18, .55, metal("485053"), .15)
            face.panel(x, 3.65, 4.03, .41, iron, .18)
            for dx in (-1.56, 1.56):
                face.panel(x+dx, .38, .09, 2.89, iron, .175)

    for z, h, d, color in [(7.96, .16, .26, shadow), (8.12, .65, .18, stone),
                           (8.77, .22, .31, pale), (13.04, .21, .29, pale),
                           (35.05, .23, .30, pale), (42.47, .23, .19, pale)]:
        band(z, h, d, color)
    if fine:
        for x in (-7.98, -6.06, -1, 1, 6.06, 7.98):
            for j in range(7):
                band(4.43+j*.50, .455, .15, pale, x, .57)
            band(8.12, .65, .27, pale, x, .39)
            for dx in (-.095, .095):
                face.panel(x+dx, 8.21, .05, .47, shadow, .293)
        for x in (*singles, *bays, -4.87, 4.87, -2.15, 2.15):
            m.ellipsoid(x, F-.19, 8.45, .16, .085, .16, pale, 8, 4)
        for i in range(44):
            face.panel(-8.05+i*.375, 8.82, .24, .11, shadow, .33)

    def sash(wall, s, z, width, height, tint, trim, divided=False):
        assert width > .19 and height > .2
        wall.panel(s, z, width, height, trim, .048)
        wall.panel(s, z+.09, width-.16, height-.18, tint, .072)
        if fine:
            wall.panel(s, z+height*.57, width-.16, .074, trim, .094)
            if divided:
                for dx in (-1.08, 1.08):
                    wall.panel(s+dx, z+.08, .12, height-.16, trim, .108)

    # Six projecting stories with individually angled lights and raised spandrels.
    for x in bays:
        bow = [(x-2.19, F), (x-1.14, F-.67), (x+1.14, F-.67), (x+2.19, F)]
        m.prism(bow, 13.31, 34.97, green, bottom=True)
        for j in range(6):
            z = 13.62+3.66*j
            tint = room_window("54747b", x, F, z)
            for a, b in zip(bow, bow[1:]):
                wall = m.wall(a, b)
                w = wall.length
                sash(wall, w/2, z, w-.09, 2.72, tint, rim)
                if fine and j:
                    wall.panel(w/2, z-.72, w-.22, .51, rim, .033)
                    wall.panel(w/2, z-.65, w-.36, .37, green, .06)
            if fine:
                m.prism([(u, v-.113) for u, v in bow]+[(x+2.19,F+.01),(x-2.19,F+.01)],
                        z-.14, z-.03, rim, bottom=True)
        band(34.8, .24, .85, pale, x, 4.59)
        band(38.22, 1.01, .09, green, x, 4.35)

    rear = m.wall((8.316, 13.512), (-8.25, 13.518))
    for i in range(10):
        z = [4.5, 9.35][i] if i < 2 else 13.62+(i-2)*3.66
        h = 3.35 if i == 0 else 2.72
        for x in singles:
            sash(face, x, z, 1.36, h, room_window("425663", x, F, z), iron)
            if fine:
                band(z-.13, .12, .19, pale, x, 1.51)
                if i in (1, 7, 8):
                    band(z+h, .22, .14, stone, x, 1.65)
                    band(z+h-.05, .41, .21, pale, x, .33)
        if i in (0, 1, 8, 9):
            for x in bays:
                sash(face, x, z, 4.35, h, room_window("57747e", x, F, z), green, True)
                if fine and i == 1:
                    band(12.06, .65, .15, pale, x, .48)
        for s in (1.3, 3.2, 5.1, 7.36, 9.2, 11.46, 13.36, 15.26):
            sash(rear, s, z, 1.27, h-.26, room_window("465967", *rear.pt(s, z)), iron)
            if fine:
                rear.box(s, z-.13, 1.44, .19, .13, stone, .06)

    # Setback duplex, light roof, skylight row and screened terrace edges.
    m.prism(PH, 42.7, 46.47, metal("746c60"), "dddacf")
    for j in (0, 2, 4, 6, 7):
        wall = m.wall(PH[j], PH[j+1])
        n = int(wall.length/1.43)
        step = wall.length/n
        for k in range(n):
            s = step*(k+.5)
            sash(wall, s, 42.91, step-.12, 2.93,
                 room_window("536972", *wall.pt(s, 42.91)), iron)
    for y in (-2.24, -.93, .38, 1.69):
        box(.13, y, 46.47, 1.13, 1.23, .13, iron, top=glass("829497"))
        if fine:
            box(.13, y, 46.51, .07, 1.14, .06, rim)
    for x, y, w, d in [(0,-13.34,16.49,.23), (0,13.33,16.45,.24),
                       (-8.08,0,.23,26.4), (8.14,-10.77,.22,4.94),
                       (8.14,11.26,.22,3.84)]:
        box(x, y, 42.7, w, d, .79, shadow, top=pale)
    for x,y,w,d in [(0,-12.89,15.45,.6),(-7.56,0,.71,24.9),(0,12.85,15.52,.6)]:
        box(x,y,42.7,w,d,.91,"536144")
    for x in (-5.24,-3.84,-2.44):
        box(x,10,42.7,1.23,1.68,.77,"aaa598",top="cdc9bd")
        if fine:
            m.column(x,10,43.47,.44,.08,iron,10)
    if fine:
        for i in range(9):
            box(-2, -11.96+i*.59, 42.7, 9.28, .54, .045, "8e7360")
