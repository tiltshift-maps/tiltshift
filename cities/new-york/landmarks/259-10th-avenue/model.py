from art import glass, metal, room_window, turf

PLACE = dict(name="Avenues New York", group="building",
             at=[-74.00332238, 40.74942506], angle=-28.90746,
             replace=[[0, 0, 6, 6]], view=[0, 0, 21, 18.57, 54, -29])

# The four corners retain the slight shear of the photogrammetric outline.
PLAN = [(-15.001, -29.932), (14.993, -29.932),
        (15.002, 29.933), (-14.993, 29.933)]
CAST = "d1ba96"
EDGE = "decaab"
STEEL = metal("444745")
ROOF = "989589"


def facade(m, wall, side):
    length = wall.length
    count = 8 if side % 2 else 3
    end = 5.1
    step = (length - end*2) / count
    # The deck sits behind a shallow castellated parapet.
    wall.box(length/2, 38.2, length-.18, .28, .86, CAST, -.14)
    for t in (end/2, length-end/2):
        wall.box(t, 0, end, .22, 39.38, CAST, .025)
        wall.box(t, 38.2, end-.12, .22, 1.18, CAST, -.195)
        wall.panel(t, .26, 1.55, 2.25, glass("485054"), .17)
        wall.panel(t, 3, 1.55, 1.32, glass("526067"), .17)
        if m.detail:
            wall.box(t, 4.61, 4.15, .22, .21, EDGE, .19)
            for dx in (-2, 2):
                wall.box(t+dx, .24, .18, .18, 4.4, EDGE, .18)
    for i in range(count+1):
        s = end+i*step
        wall.box(s, 0, 1.26, .36, 39.31, CAST, .06)
        if m.detail:
            wall.box(s, 0, 1.44, .46, .44, "ad9e88", .05)

    # Continuous dock hood. Keep the back wall clear of the elevated park.
    if side != 3:
        wall.box(length/2, 4.74, count*step+.6, 2.04, .24, "918574", .98)
        wall.box(length/2, 4.93, count*step+.65, 2.13, .1, STEEL, 1)
        if m.detail:
            wall.box(length/2, 4.78, count*step+.66, .09, .12, EDGE, 2.03)

    for i in range(count):
        s = end+(i+.5)*step
        entry = side == 1 and i == 3
        width = step-1.31
        wall.panel(s, .08, width, 4.6, metal("846443") if entry else "514d44")
        if side == 1:
            for j in (-1, 0, 1):
                u = s+j*width/3
                wall.panel(u, .2, width/3-.15, 3.98, glass("344952"), .085)
                if m.detail:
                    wall.panel(u, 2.67, width/3-.12, .13, STEEL, .13)
                    if entry:
                        wall.box(u+.43, .83, .06, .1, 1.19, "c99956", .15)
            if entry and m.detail:
                for sign in (-1, 1):
                    wall.box(s+sign*(width/2+.42), 2.5, .29, .26, .85, "e5c081", .33)
        else:
            wall.panel(s, .14, width-.32, 3.33, "898375", .07)
            wall.panel(s, 3.6, width-.32, .81, glass("495253"), .08)
            if m.detail:
                wall.panel(s-.94, .16, 1.38, 2.68, STEEL, .13)
        if m.detail:
            for dx in (-.85, .85):
                wall.box(s+dx, 5.04, .18, .14, 32.3, EDGE, .03)
            for dx in (-1.67, 0, 1.67):
                wall.box(s+dx, 37.7, .25, .74, .24, "b39a77", .29)
                wall.box(s+dx, 37.91, .32, .81, .08, EDGE, .31)

    for level in range(9):
        z = 5.7+level*3.58
        h = 2.74 if level < 8 else 2.99
        for i in range(-1, count+1):
            corner = i in (-1, count)
            s = (end/2 if i < 0 else length-end/2) if corner else end+(i+.5)*step
            color = ("526470", "465966", "52626a")[(level+2*i+side)%3]
            pane = room_window(color, *wall.pt(s, z))
            for j in ((0,) if corner else (-1, 0, 1)):
                u = s+1.61*j
                w = 1.39 if corner else (1.23 if j else 1.48)
                out = .23 if corner else .08
                if m.detail:
                    wall.panel(u, z-.07, w+.16, h+.17, "534d42", out-.045)
                wall.panel(u, z, w, h, pane, out)
                if m.detail:
                    for ratio in (.33, .67):
                        wall.panel(u, z+ratio*h, w, .065, STEEL, out+.045)
                    wall.panel(u, z, .052, h, STEEL, out+.05)
                    wall.panel(u, z-.07, w+.18, .074, EDGE, out+.05)
            if m.detail and not corner and level < 8:
                wall.panel(s, z+3.11, .31, .14, "736557", .065)


def roof(m):
    # CityGML upper faces in the avenue grid, trimmed to the current outline.
    gym = [(-14.44, 5.11), (-10.68, 5.11), (-10.68, 6.89),
           (4.83, 6.89), (4.83, 4.52), (12.7, 4.52),
           (12.7, 23.96), (-14.44, 23.96)]
    m.prism(gym, 38.2, 44.2, CAST, cap="c4c0b3")
    for wall in m.walls(gym):
        if wall.length > 15:
            for i in range(3):
                t = wall.length*(.25+.25*i)
                for j in (-1, 0, 1):
                    wall.panel(t+j*1.52, 39.7, 1.31, 2.94, glass("4c616d"))
                    if m.detail:
                        wall.panel(t+j*1.52, 41.22, 1.31, .09, STEEL, .09)
        if m.detail:
            wall.box(wall.length/2, 44.2, wall.length, .21, .25, EDGE)
    if m.detail:
        for i in range(12):
            m.box(-13.4+2.2*i, 15.44, 44.2, .067, 16.55, .055, "a49f91")
    m.box(-11.15, -27.55, 38.2, 6.62, 4.5, 3.1, CAST, top=ROOF)
    m.box(10.51, 25.42, 38.2, 6.7, 2.91, 3.9, CAST, top=ROOF)
    m.box(.98, -13.29, 38.2, 7.61, 8.8, 6.7, "ac9e8a", top=ROOF)
    court = [(-10.73, -21.04), (-2.83, -21.04), (-2.83, -8.89),
             (4.83, -8.89), (4.83, 6.89), (-10.73, 6.89)]
    m.prism(court, 38.2, 43.8, CAST, cap="696964")
    for wall in m.walls(court):
        wall.box(wall.length/2, 43.8, wall.length, .6, 4.85 if m.detail else 5, "c4b597", -.3)
        if m.detail:
            wall.box(wall.length/2, 48.65, wall.length+.03, .65, .15, EDGE, -.3)
    for y in (-13.69, .55):
        m.box(-7.13, y, 43.8, 3.65, 9.8, 2.6, "c3c4bc")
        if m.detail:
            for x in (-8, -6.3):
                for i in range(6):
                    m.column(x, y-4+i*1.6, 46.4, .63, .16, STEEL, 8)
    m.box(1, -.86, 43.8, 4.52, 12.13, 2.15, "dedac7")
    for x in (-1.2, 1, 3.2):
        m.box(x, -13.3, 44.9, 1.59, 5.28, 1.5, "cecbbc")
        if m.detail:
            for y in (-15, -13.3, -11.6):
                m.column(x, y, 46.4, .56, .11, STEEL, 8)
    m.box(8.92, -8.72, 38.2, 7.96, 26.35, .14, turf("657c52"))
    m.column(9, -7, 38.34, .11, 2.8, STEEL, 6)
    m.column(9, -7, 41.14, 2.88, .91, "eee1bc", 8, upper=.18)
    if m.detail:
        for y in (-26, -24):
            for x in (-5, -2.6, -.2, 2.2):
                m.box(x, y, 38.2, 1.88, 1.58, 1.66, "b2aea1")
                m.column(x, y, 39.86, .6, .12, STEEL, 8)


def build(m):
    m.prism(PLAN, 0, 38.2, "c4ab87", cap="797974")
    for side, wall in enumerate(m.walls(PLAN)):
        facade(m, wall, side)
    roof(m)
