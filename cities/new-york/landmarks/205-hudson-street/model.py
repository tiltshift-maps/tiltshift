"""205 Hudson, viewed from the Canal crossing."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="205 Hudson Street", at=[-74.00844102, 40.72363636],
             group="building", angle=-7.48148, view=[1, 1, 26, 18.87, 57, -120],
             replace=[[0, 0, 4, 4]],
             buildingCut=[ [(-22.3306, -23.402), (-22.02, -23.402),
                            (-22.02, 29.55), (-22.3339, 29.55)] ])

PLAN = [(-22.331, -23.403), (27.951, -23.403), (27.95, -1.106),
        (21.855, 9.805), (-6.031, 30.427), (-22.334, 30.426)]
LOFT = brick("997464")
RIB = brick("79594e")
STONE = ashlar("d6c1a4")
LIGHT = "edd7b4"
IRON = metal("36464b")
SLATE = metal("60696c")


def portal(m, wall, s):
    # A pointed fanlight with concentric stone archivolts.
    for half, depth, paint in [(2.36, .06, "ad9278"), (2.2, .09, LIGHT),
                               (2.05, .12, "967e6c"), (1.93, .15, glass("47616b"))]:
        wall.panel(s, .02, 2*half, 6.1, paint, depth)
        path = [(-1, 0), (-.92, .38), (-.65, .7), (0, 1.09),
                (.65, .7), (.92, .38), (1, 0)]
        for (a, b), (c, d) in zip(path, path[1:]):
            m.tri(wall.pt(s, 6.12, depth), wall.pt(s+c*half, 6.12+d*half, depth),
                  wall.pt(s+a*half, 6.12+b*half, depth), paint)
    wall.panel(s, 0, 3.87, 6.02, "37383c", .18)
    wall.panel(s, 0, 3.22, 3.21, glass("1d3039"), .21)
    for x in [-.68, .68]:
        wall.panel(s+x, 6.12, .08, 1.66, IRON, .19)
    wall.panel(s, 6.02, 3.92, .12, LIGHT, .22)
    if m.detail:
        for x in [-.84, .84]:
            wall.panel(s+x, .14, 1.46, 2.85, glass("405158"), .24)
            wall.panel(s+x*.25, 1, .07, 1.08, LIGHT, .27)


def facade(m, w, face, widths):
    west = face == 5
    corner = face == 2
    span = w.length
    center = span/2
    # A dropped southwest bay interrupts both the south and the rear wall.
    cut = 6.22 if face == 0 else 3.53 if west else 0
    mid = center + (-cut if west else cut)/2
    crown = 52.65 if corner else 50.38
    w.box(mid, 49.3, span-cut, .42, crown-49.3, LOFT, -.21)
    w.box(mid, crown, span-cut, .52, .2, LIGHT, -.21)
    if not west:
        w.box(center, 8.92, span-.1, .55, .48, STONE, .1)
        w.panel(center, 8.76, span, .15, "97795e", .1)
        w.panel(mid, 44.96, span-cut, .69, STONE, .04)
        if m.detail:
            w.panel(mid, 44.62, span-cut, .18, LIGHT, .06)
            w.panel(mid, 49.04, span-cut, .25, STONE, .05)

    unit = span/sum(widths)
    edge = 0
    for i, weight in enumerate(widths):
        pitch = unit*weight
        s = edge + pitch/2
        low = (face == 0 and i == 0) or (west and i == len(widths)-1)
        narrow = weight < .6 or corner
        width = pitch-(1.35 if corner else .98 if narrow else 1.42)
        entry = face == 3 and i == 2
        dock = face == 0 and i in (3, 4)
        if entry:
            portal(m, w, s)
        elif not west:
            if dock:
                w.panel(s, 0, width, 4.47, SLATE, .05)
                if m.detail:
                    for j in range(1, 11):
                        w.panel(s, .39*j, width, .05, IRON, .08)
            else:
                door = (face, i) in [(0, 1), (1, 1), (3, 4)]
                w.panel(s, 0 if door else .55, width, 4.45 if door else 3.9,
                        room_window("405663", *w.pt(s, .55)), .06)
                if door:
                    w.box(s, 3.7, width+.36, 1.6, .23, IRON, .68)
                if m.detail:
                    w.panel(s, 3.25, width, .11, IRON, .1)
                    for x in (-.22, .22):
                        w.panel(s+x*width, .55, .1, 3.9, IRON, .11)
                if face == 3 and i >= 4:
                    w.box(s, 3.37, width+.09, .88, .84, "323339", .39)
        for floor in range(4 if west else 1, 9 if low else 12):
            if entry and floor == 1:
                continue
            z = 5.43 if floor == 1 else 9.88+(floor-2)*3.94
            h = 3.02 if floor == 1 else 2.76
            panes = 2 if narrow else 5
            if floor == 11 and not narrow and not west:
                panes = 3
            tint = room_window("546e7a" if floor > 1 else "75848a", *w.pt(s, z))
            w.panel(s, z, width, h, tint, .075)
            if not west:
                w.panel(s, z+h, width+.11, .29, STONE, .09)
            if m.detail:
                for k in range(1, panes):
                    x = s+width*(k/panes-.5)
                    w.panel(x, z, .31 if floor == 11 and not narrow else .088, h,
                            RIB if floor == 11 and not narrow else IRON, .12)
                for dz in (.98, 1.96):
                    w.panel(s, z+dz, width, .078, IRON, .145)
                w.panel(s, z-.095, width+.09, .095, "b99c80", .115)
        edge += pitch
        if west or (corner and i == 2):
            continue
        # Vertical bundles step out once more at the roofline.
        x = edge if i < len(widths)-1 else span-.52
        top = (crown+.38 if not corner else crown-.66) if not low else 37.1
        w.box(x, 9.4, .78, .46, top-9.4, RIB, .14)
        w.box(x, top, .82, .5, .24, LIGHT, .14)
        if m.detail:
            w.box(x, 8.37, .52, .54, 1.55, STONE, .22)
            w.box(x, 9.92, .31, .18, top-10.24, LOFT, .39)
            w.panel(x, min(top-1.5, 44.12), .32, 1.36, STONE, .5)
            for j in range(6 if low else 9):
                w.panel(x, 12.65+j*3.94, .77, .27, "bc987e", .51)
    if corner:
        w.panel(center, 50.64, span-.1, .31, STONE, .06)
        for x in (1.03, span-1.03):
            w.box(x, 0, 1.21, .64, 9.4, STONE, .24)
            w.box(x, 9.4, 1.13, .83, 42.15, RIB, .33)
            w.box(x, 51.55, 1.16, .86, .35, LIGHT, .33)
            if m.detail:
                w.box(x, 10, .36, .25, 40.34, LOFT, .78)
                w.panel(x, 44.1, .38, 1.68, LIGHT, .93)


def roof(m):
    # CityGML service rooms and the glazed span over the event floor.
    m.box(-.48, -13.69, 49.3, 11.9, 6.86, 4, RIB, top=SLATE, bottom=False)
    m.box(1.51, -.05, 49.3, 23.5, 5.7, 4.1, "918b80", top=SLATE, bottom=False)
    m.box(11.28, 4.67, 49.3, 3.94, 3.54, 4.1, SLATE, bottom=False)
    m.box(-.5, 10.49, 49.3, 19.5, 12.94, 3.34, IRON, top=glass("34495b"), bottom=False)
    for j in range(13):
        m.box(-10.1+j*1.6, 10.49, 52.64, .13, 12.98, .12, SLATE, bottom=False)
    room = [(-10.24,-9.8),(5.4,-9.8),(5.4,-3.01),(-.35,-3.01),
            (-.35,-6.64),(-3.47,-6.64),(-3.47,-2.94),(-10.24,-2.94)]
    m.prism(room, 49.3, 58.2, brick("967768"), "9d9b91")
    for x in (-7, 2.74):
        m.box(x, -6.6, 58.2, 4.52, 4.68, .45, SLATE, bottom=False)
        for y in (-7.69, -5.5):
            m.column(x, y, 58.65, .96, .27, "afb6b3", 12, cap=IRON)
    # Solid drum and projecting tray support the entire tank floor.
    m.column(-.5, -13.65, 53.3, 2.61, 2.42, IRON, 16, cap=False)
    m.column(-.5, -13.65, 55.72, 2.61, .44, SLATE, 16, upper=3.04)
    m.column(-.5, -13.65, 56.16, 2.89, 5.22, "976a49", 16, cap=False)
    m.column(-.5, -13.65, 61.38, 2.89, 1.23, "c1936e", 16, upper=.09)
    for dz in (.16, 1.65, 3.14, 4.85):
        m.column(-.5, -13.65, 56.16+dz, 2.925, .102, IRON, 16, cap=False)
    for x, y, width, depth in [(17,-17,8,4), (23,-19,4,6), (-17,-18,3,3)]:
        m.box(x, y, 49.3, width, depth, 1.65, SLATE, top="b5b4aa", bottom=False)
        if m.detail:
            for j in range(int(width/2)):
                m.column(x-width/2+1+2*j, y, 50.95, .76, .15, "8e9696", 10, cap=IRON)
    if m.detail:
        for x in (-16, -13):
            for y in (1, 9, 18):
                m.box(x, y, 49.3, 1.12, 1.65, .63, SLATE, bottom=False)
        for x in (-9, -6, -3, 0, 3):
            m.box(x, 17.83, 49.3, 1.05, 1, .94, "807a72", bottom=False)


def build(m):
    m.prism(PLAN, 0, .54, "8e7e70", False)
    m.prism(PLAN, .54, 9.4, STONE, False)
    m.prism(PLAN, 9.4, 37.1, LOFT, False)
    upper = [(-16.11, -23.403)] + PLAN[1:] + [(-22.331, -19.873), (-16.11, -19.873)]
    m.cap([PLAN[0], upper[0], upper[-1], upper[-2]], 37.1, SLATE)
    m.prism(upper, 37.1, 49.3, LOFT, "c2af97")
    for w, face, bays in zip(m.walls(PLAN), range(6), [
            [1]*8, [1,1,1,.42], [1]*3, [1,1,1,1,1,.42], [1,1,1], [1]*8+[.56]]):
        facade(m, w, face, bays)
    roof(m)
