"""The narrow park front and long return of 17 Union Square West."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="17 Union Square West", group="building",
             at=[-73.99145619, 40.73617149], angle=-28.66,
             view=[3, -1, 23, 19.05, 60, -36], replace=[[0, 0, 8, 5]])

W, E, S, N = -21.05, 21.59, -7.66, 6.92
stone = ashlar("e0d9ca")
trim = "f3ead7"
shade = "b5aa99"
iron = metal("343940")
copper = metal("4b7269")
back = brick("ad9682")


def frontage(m, wall, count, park):
    span = wall.length
    pitch = (span - .5) / count
    # String courses, attic sill and overhanging green cornice
    for z, depth, h, paint in [
        (4.6, .2, .23, iron), (8.48, .34, .25, trim),
        (11.97, .25, .14, shade), (12.12, .46, .23, trim),
        (36.37, .25, .17, shade), (36.55, .43, .26, trim),
        (43.76, .32, .22, trim), (44.28, .58, .34, iron),
        (44.62, .87, .35, copper), (44.97, .73, .18, "79978a")
    ]:
        reach = depth if not park else -depth
        wall.box((span + reach)/2, z, span+depth, depth, h, paint, depth/2)

    for j in range(count+1):
        s = .25 + pitch*j
        w = .5 if j in (0, count) else .82
        wall.box(s, 0, w, .18, 8.48, stone, .09)
        wall.box(s, 12.35, w, .15, 24.02, stone, .075)
        wall.box(s, 36.81, w, .2, 6.95, stone, .1)
        if m.detail:
            for k in range(1, 10):
                wall.panel(s, k*.45, w, .045, shade, .215)
            for z in (4.52, 8.06, 35.84, 42.98):
                wall.box(s, z, w, .32, .26, trim, .16)
                wall.box(s, z-.67, .37, .26, .67, shade, .13)
                wall.box(s, z-.56, .24, .33, .6, trim, .165)
            wall.box(s, 9.2, .34, .25, .62, trim, .13)

    for i in range(count):
        s = .25 + (i+.5)*pitch
        width = pitch-.82
        door = i == 1
        blind = not park and i in (0, count-3)
        wall.panel(s, .05, width, 8.38, iron)
        if not blind:
            wall.panel(s, .09 if door else .4, width-.24,
                       3.06 if door else 2.75, glass("436174"), .08)
        wall.panel(s, 3.18, width, 1.23, "283f61" if not blind else iron, .09)
        if door:
            wall.box(s, 3.13, width+.2, .95, .23, iron, .5)
            for dx in (-1, 0, 1):
                wall.panel(s+dx, .1, .09, 3, iron, .15)
        wall.panel(s, 4.94, width-.27, 3.17,
                   room_window("465969", *wall.pt(s, 4.94)), .09)
        if m.detail:
            for dx in (-1, 1):
                wall.panel(s+dx*width*.29, 4.94, .085, 3.17, iron, .14)
            wall.panel(s, 7.46, width, .11, iron, .14)
            for k in range(6):
                wall.box(s+(k-2.5)*pitch/6, 44, .23, .48, .28, trim, .24)

        # Piano nobile, seven shaft floors, then a double attic.
        for level in range(10):
            z = 9.06 + 3.48*level
            h = 2.5 if level < 9 else 2.84
            for k in (-1, 0, 1):
                x = s + k*width/3
                pane = width/3-.33
                paint = room_window("435468", *wall.pt(x, z))
                if level == 9:
                    if m.detail:
                        wall.arch(x, z-.07, pane+.16, h+.15, iron, .04, 6)
                    wall.arch(x, z, pane, h, paint, .095, 5)
                else:
                    if m.detail:
                        wall.panel(x, z-.07, pane+.14, h+.14, iron, .045)
                    wall.panel(x, z, pane, h, paint, .095)
                if m.detail:
                    wall.panel(x, z+1.32, pane, .075, iron, .145)
                    if level > 1:
                        wall.panel(x, z-.71, pane, .49, shade, .04)
                        wall.panel(x, z-.64, pane-.14, .37, "d1c7b5", .08)
            if m.detail:
                wall.box(s, z-.16, width, .18, .11, trim, .09)


def build(m):
    # Northwest pocket is a storey lower under the tank.
    ring = [(W,S), (E,S), (E,N), (-15.67,N), (-15.67,4.44), (W,4.44)]
    m.cap(ring, 45.4, "bdb9ae")
    for i, (a, b) in enumerate(zip(ring, ring[1:] + ring[:1])):
        m.quad((*a, 0), (*b, 0), (*b, 45.4), (*a, 45.4), stone if i < 2 else back)
    m.box((W-15.67)/2, 5.68, 0, 5.38, 2.48, 42, back)
    south = m.wall((W,S), (E,S))
    east = m.wall((E,S), (E,N))
    for wall, count, park in [(south, 9, False), (east, 3, True)]:
        frontage(m, wall, count, park)

    # The party walls open onto a court between the two adjoining blocks.
    court = m.wall((2.64,N), (-15.67,N))
    rear = m.wall((W,4.44), (W,S))
    for wall, bays, start in [(court, 9, 1), (rear, 5, 8)]:
        for j in range(bays):
            x = (j+.5)*wall.length/bays
            for k in range(start, 10):
                z = 9.06 + k*3.48
                wall.panel(x, z, 1.07, 2.15, room_window("4a5357", *wall.pt(x,z)))
                if m.detail:
                    wall.panel(x, z+1.13, 1.07, .1, iron, .09)

    # Two dogleg penthouses and the smaller west housing.
    for outline, height, roof in [
        ([(-3.84,-1.59),(11.44,-1.59),(11.44,.99),(16.41,.99),
          (16.41,N),(-3.84,N)], 48.6, "d2d1c7"),
        ([(W,S),(-18.4,S),(-18.4,-2.95),(-16.74,-2.95),
          (-16.74,-.26),(W,-.26)], 49.5, "cbc6bb"),
        ([(-15.67,1.17),(-5.19,1.17),(-5.19,N),(-15.67,N)], 49.3, "dedbd0")
    ]:
        m.prism(outline, 45.4, height, back, cap=roof)
    m.box(-11.4,-2.95,45.4,8.9,3.95,2.6,stone)
    m.column(-18.21, 4.89, 42, 1.12, 2.5, iron, 10)
    m.column(-18.21, 4.89, 44.5, 1.58, 4.2, "997555", 12)
    m.column(-18.21, 4.89, 48.7, 1.68, .8, metal("8a7864"), 12, upper=.14)
    if m.detail:
        for z in (44.9,46.3,47.95):
            m.column(-18.21,4.89,z,1.61,.09,iron,12)
        for x in (2.6,6.3):
            m.box(x,3.7,48.6,2.03,1.48,.27,iron)
            m.box(x,3.7,48.87,1.74,1.19,.12,glass("889ca2"))
        for x in (12.8,15):
            m.box(x,5.35,48.6,1.91,2.2,.42,metal("928980"))
            m.column(x,5.35,49.02,.78,.1,iron,10)
        for x in (17.85,19.55):
            for y in (-3.65,-1.5,.65):
                m.box(x,y,45.4,1.39,1.78,1.04,metal("948f85"))
                m.column(x,y,46.44,.55,.08,iron,8)
        for x in (-13,-10,-7):
            m.box(x,-3,48,1.85,1.5,.47,metal("b8b5aa"))
