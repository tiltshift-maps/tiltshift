"""The Addison, seen from Schermerhorn Street."""
from art import brick, glass, metal, room_window, leaf, pavers

PLACE = dict(name="The Addison", at=[-73.98497628, 40.68894322], angle=-26.65,
             group="building", frame=370, view=[0, 1, 43, 18.42, 54, 52],
             replace=[[0, 0, 4, 4]],
             buildingCut=[[(-16.307, 7.45), (-15.70, 7.45),
                           (-15.70, 24.07), (-16.31, 24.07)]])

terra = brick("bc6650")
side = brick("ce7759")
aluminum = metal("bcc4c1")
iron = metal("36414b")
roof = "b6a999"
shadow = "4a555a"


def elevation(m, w, rows, top, base, *, north=False, court=False):
    # Three narrow punched stacks alternate with paired window walls.
    step = (top - .66 - base) / rows
    pitch = (w.length - 2.9) / 8
    for i in range(9):
        small = i % 3 == 1
        x = 1.45 + i*pitch
        width = 1.38 if small else 2.53 if i in (0, 8) else 2.24
        if not small:
            w.panel(x, base, width+.18, rows*step, shadow, .035)
            for sign in (-1, 1):
                w.panel(x+sign*(width+.09)/2, base, .09, rows*step, aluminum, .08)
        for f in range(rows):
            z = base + step*f
            if court and z < 6.4:
                continue
            sill = z + (.77 if small else .58)
            h = step - (1.02 if small else .78)
            tint = room_window("628294" if small else "527285", *w.pt(x, sill))
            w.panel(x, sill, width, h, tint, .092)
            if m.detail:
                if small:
                    w.panel(x, sill-.105, width+.22, .11, aluminum, .13)
                else:
                    w.panel(x, z+.065, width, .46, metal("788181"), .085)
                    w.panel(x+.18, sill, .073, h, aluminum, .145)
                    w.panel(x, sill+.68, width, .062, aluminum, .15)
                    w.panel(x-.47, z+.10, .99, .34, iron, .127)
    for f in range(rows+1):
        z = base+f*step
        if court and z < 6.4:
            continue
        w.panel(w.length/2, z-.055, w.length, .11, aluminum, .175)
    if north:
        w.box(w.length/2, base+14*step-.12, w.length, .32, .24, aluminum, .11)
    w.box(w.length/2, top-.14, w.length, .24, .14, aluminum, .055)


def storefront(m, w, tall, height):
    count = 8 if tall else 9
    pitch = w.length/count
    w.panel(w.length/2, .03, w.length, 1.45, "514c4a")
    for j in range(count):
        x = (j+.5)*pitch
        width = pitch-.61
        w.panel(x, .06, width, height-.24, iron, .07)
        w.panel(x, .18, width-.24, height-1.12, glass("405e69"), .115)
        if m.detail:
            w.panel(x, .18, .095, height-1.12, iron, .16)
            w.panel(x, 2.67, width, .115, iron, .17)
            if tall:
                w.panel(x, height-.84, width-.22, .52, metal("777977"), .12)
    if not tall:
        x = w.length/2
        w.box(x, 3.18, 10.64, 1.91, .34, iron, .92)
        if m.detail:
            for i in range(7):
                w.box(x+(i-3)*1.65, 3.08, .09, 1.86, .48, metal("62707b"), .98)
            for dx in (-1, 1):
                w.box(x+dx*1.75, 2, .35, .23, .52, aluminum, .14)
                m.column(*w.xy(x+dx*1.91, .65), 0, .34, .64, iron, 8)
                m.column(*w.xy(x+dx*1.91, .65), .64, .45, .41, leaf("678048"), 8)


def build(m):
    # Survey in block axes. The south slab steps back around the core.
    a, b = (-16.301, -24.99), (15.239, -24.949)
    c, d = (15.432, 5.315), (17.712, 5.299)
    e, f = (17.832, 24.071), (-16.31, 24.085)
    north = [(-16.307, 7.54), (17.727, 7.54), e, f]
    south = [a, (14.32, -24.95), (14.32, -10.93), (6.78, -10.93),
             (6.78, -12.28), (-8.70, -12.28), (-8.70, -10.81), (-16.304, -10.81)]
    # Continuous low link with an open planted deck.
    m.prism([a, b, c, d, e, f], 0, 6.5, terra, pavers("958779"))
    for ring, top, base, rows, tall in ((north, 79.1, 5.45, 25, True),
                                        (south, 44.9, 4.2, 14, False)):
        m.prism(ring, 6.5, top, terra, roof)
        walls = m.walls(ring)
        street = walls[2 if tall else 0]
        elevation(m, street, rows, top, base, north=tall)
        storefront(m, street, tall, base)
        if tall:
            elevation(m, walls[0], rows, top, base, north=True, court=True)
        else:
            for k in (2, 4, 6):
                w = walls[k]
                for j in range(2 if k != 4 else 4):
                    x = (j+.5)*w.length/(2 if k != 4 else 4)
                    w.panel(x, 6.52, 2.33, 37.68, shadow, .06)
                    for row in range(1, rows):
                        z = base+row*2.86+.57
                        w.panel(x, z, 2.17, 2.1, room_window("5a7889", *w.pt(x, z)), .11)
        for w in (walls[1], walls[-1]):
            w.panel(w.length/2, 6.53, w.length-5.92, top-6.56, side, .055)
            for x in (1.49, w.length-1.49):
                w.panel(x, 6.52, 2.96, top-6.54, brick("a95b4a"), .04)
                for j in range(1, rows):
                    z = base+j*(top-.66-base)/rows
                    w.panel(x, z, 2.96, .11, aluminum, .09)
                    if tall or w is walls[1]:
                        edge = .38 if x < 2 else w.length-.38
                        w.panel(edge, z+.16, .68, 2.57, glass("486475"), .108)
                        if m.detail:
                            w.panel(edge, z+1.23, .68, .075, aluminum, .16)
            if tall:
                for j in range(7, 14):
                    z = base+j*2.92+.65
                    w.panel(w.length*.61, z, .88, 1.86, room_window("54717d", *w.pt(10, z)), .11)
        for w in walls:
            w.box(w.length/2, top, w.length, .17, .33, terra, -.1)
    # Joint flashing taper to the existing 211 Schermerhorn mesh.
    m.prism([a, (-16.306, 7.24), (-16.346, 7.24), (-16.598, -24.99)], 0, 6.48, terra)
    m.prism([(-16.598, -24.99), a, south[-1], (-16.488, -10.81)], 6.48, 44.88, side)
    m.prism([(-6.66, -12.30), (-6.62, -17.39), (1.62, -17.37),
             (1.65, -15.19), (7.32, -15.21), (7.32, -12.30)], 44.9, 50.7, terra, "817c77")
    m.prism([(-2.28, 12.69), (3.59, 12.70), (3.64, 16.64), (3.36, 16.64),
             (3.36, 19.3), (-2.23, 19.29)], 79.1, 85, terra, "888581")
    for x, y, width, h in ((-10.5, 16.09, 5, 2.8), (11.68, 15.72, 4.46, 2.6)):
        m.box(x, y, 79.1, width, 3.04, h, iron, top="969590")
        if m.detail:
            for i in (-1, 1):
                m.column(x+i, y, 79.1+h, .79, .12, shadow, 10)
    for x in (-12, 12):
        m.box(x, -2, 6.5, 2.3, 12, .52, "73665a")
        m.box(x, -2, 7.02, 2, 11.65, .72, leaf("566949"))
    if m.detail:
        for x in (-12, -8, -5, 1, 5, 9):
            m.column(x, -20.5, 44.9, .38, .96, aluminum, 8)
        for x in (-9, -5, 5, 9):
            m.box(x, 20, 79.1, 1.55, 1.2, .94, aluminum)
            m.box(x, -4, 6.5, 2.1, 1.2, .44, "ad8967")
