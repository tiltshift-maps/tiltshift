from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="212 Fifth Avenue", group="building",
             at=[-73.98868421, 40.74347978], angle=-28.26,
             replace=[[0, 0, 4, 4]], view=[0, 0, 42, 18.35, 59, -76])

# From the south party line around Fifth, W 26th and the clipped Broadway end.
outline = [(-19.201, -8.901), (22.196, -8.897), (22.195, 8.559),
           (-22.521, 8.554), (-24.650, 6.309)]
stone = ashlar("e4d4bd")
buff = brick("c4ae96")
cream = "f2e1c6"
sill = "ab927a"
shadow = "786659"
bronze = metal("423e3b")
slate = metal("687077")


def frontage(m, wall, divisions, entrance=False):
    L = wall.length
    pitch = (L-1.1)/sum(n+.43 for n in divisions)
    edge = .55
    piers = [edge]
    for index, count in enumerate(divisions):
        span = pitch*(count+.43)
        s = edge+span/2
        edge += span
        piers.append(edge)
        w = span-1.14
        door = entrance and index == 0
        if door:
            wall.arch(s, .08, w+.56, 5.06, shadow, .06)
            wall.arch(s, .1, w, 4.74, bronze, .12)
            for sign in (-1, 1):
                wall.panel(s+sign*w*.21, .22, w*.37, 2.7, glass("695e4b"), .19)
                if m.detail:
                    wall.box(s+sign*(w/2+.25), 0, .28, .44, 3.5, cream, .2)
                    wall.box(s+sign*.14, .85, .06, .16, 1.25, sill, .23)
            wall.box(s, 3, w+.45, 1.14, .18, bronze, .55)
        else:
            wall.panel(s, .25, w+.22, 4.65, bronze)
            for j in range(count):
                x = s+w*((j+.5)/count-.5)
                wall.panel(x, .42, w/count-.1, 4.28, glass("42535a"), .11)
            wall.panel(s, 3.35, w+.1, .14, bronze, .18)
        for i in range(1, 21):
            z = 5.4+(i-1)*3.65
            h = 2.62 if i < 3 or i >= 18 else 2.38
            pane = room_window("465965", *wall.pt(s, z))
            if i == 20:
                for j in range(count):
                    x = s+w*((j+.5)/count-.5)
                    wall.arch(x, z, w/count-.04, h+.63, shadow, .05, 6)
                    wall.arch(x, z, w/count-.24, h+.4, pane, .13, 6)
            else:
                if m.detail:
                    wall.panel(s, z-.06, w+.18, h+.22, bronze, .045)
                wall.panel(s, z, w, h, pane, .11)
                for j in range(1, count):
                    wall.panel(s+w*(j/count-.5), z, .18, h, bronze, .18)
            if m.detail:
                wall.panel(s, z+h*.64, w, .085, bronze, .22)
                wall.box(s, z-.24, w+.32, .38, .21, sill, .16)
                if i in (1, 2, 3, 4, 16, 17, 20):
                    for j in range(count+1):
                        wall.box(s+w*(j/count-.5), z-.42, .23, .42, .29, cream, .17)
        if m.detail:
            wall.panel(s, 78.94, w, .55, sill, .08)
            for j in range(count):
                wall.panel(s+w*((j+.5)/count-.5), 79, .57, .43, stone, .15)

    for s in piers:
        wall.box(s, 0, .91, .42, 12.2, stone, .09)
        wall.box(s, 12.2, .8, .44, 67.8, stone, .12)
        if m.detail:
            wall.box(s, 19.85, .42, .32, 40.1, buff, .32)
            for z in (11.45, 19, 59.4, 66.65, 77.75):
                wall.box(s, z, 1.1, .72, .5, cream, .22)
                wall.box(s, z-.46, .56, .67, .46, sill, .23)
            for z in (12.55, 60.6, 68.1):
                wall.panel(s, z, .26, 5.72, sill, .39)
            wall.box(s, 79.5, .87, .76, 1.32, stone, .08)
    for z, h, d in [(4.95,.28,.37),(11.96,.4,.58),(19.43,.38,.52),
                    (59.8,.38,.52),(67.14,.41,.63),(78.22,.49,.69),(79.9,.6,.51)]:
        wall.box(L/2, z, L, d+.15, h, stone, d/2)
        if m.detail:
            wall.box(L/2, z-.13, L, d, .13, shadow, d/2)


def build(m):
    m.prism(outline, 0, 19.7, stone, cap=False)
    m.prism(outline, 19.7, 60, buff, cap=False)
    m.prism(outline, 60, 80.5, ashlar("d5c1a8"), cap="b9ad9d")
    south, fifth, north, bevel, broadway = m.walls(outline)
    frontage(m, fifth, [2,3,2], True)
    frontage(m, north, [2,3,3,3,3,3,3,2])
    frontage(m, bevel, [1])
    frontage(m, broadway, [2,3,2])

    # The upper south face clears 210 Fifth. Leave the lower party wall plain.
    south.panel(20.7, .1, 41.34, 79.7, brick("b59f89"), .04)
    if m.detail:
        for s in (3.2, 5.4, 36, 38.1):
            south.box(s, 48, .38, .23, 31.8, buff, .13)
        for z in (60, 67.1, 78.2):
            south.box(20.7, z, 41.3, .33, .25, sill, .11)
    for s in (1.6, 7, 14.6, 24.8, 34.2, 39.7):
        for i in range(13, 21):
            z = 5.4+(i-1)*3.65
            south.panel(s, z, 1.9, 2.44, room_window("52616a", *south.pt(s,z)), .11)
            if m.detail:
                south.panel(s, z-.18, 2.22, .21, sill, .16)
                south.panel(s, z, .12, 2.44, bronze, .18)
                south.panel(s, z+1.42, 1.9, .09, bronze, .2)
    # Register the CityGML steps to the contemporary south and east walls.
    def tier(x1, x2, y1, y2, top, color):
        m.box((x1+x2)/2, (y1+y2)/2, 80.5, x2-x1, y2-y1, top-80.5,
              color, top="9c9690", bottom=False)

    tier(-16.15,-11.15,-8.88,-5.46,83.9,stone)
    tier(-11.15,3.54,-8.88,-3.26,86.2,buff)
    tier(-11.15,-4.68,-3.26,1.2,84.4,slate)
    tier(-4.68,8.57,-3.26,1.2,90.5,stone)
    tier(3.54,8.57,-8.88,-3.26,90.5,stone)
    tier(8.57,14.69,-8.88,1.2,84.1,slate)
    tier(14.69,19.7,-8.88,-4.44,84.1,buff)
    for x in range(-10,15,2):
        for j in range(3 if -4 <= x <= 8 else 1):
            z = 81+j*3.07
            m.wall((15,1.2),(-11,1.2)).panel(15-x,z,1.67,2.1,
                                               room_window("576670",x,1.2,z),.08)
    m.box(6,-6,90.5,4.9,5.2,.24,slate)
    m.box(-15,4.6,80.5,8,4,.35,"ece5d9")
    m.box(2,5,80.5,12,3.8,.28,glass("a6babe"))
    if m.detail:
        for x in (-6,-3,0):
            m.box(x,-6,86.2,2.3,3,1.17,slate)
            for y in (-6.68,-5.32):
                m.column(x,y,87.37,.56,.12,bronze,8)
        for x in range(-4,9,2):
            m.box(x,5,80.78,.12,3.8,.12,cream)
        for x in (-19,18):
            m.box(x,5,80.5,1,4,.64,"665c48")
            m.box(x,5,81.14,.92,3.8,.48,"687148")
