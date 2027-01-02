"""South end of the renovated Kent row. All wall stations in metres."""
from art import brick, metal, glass, room_window

# Kent left to right, then back along the southwest party wall.
plan = [(-3.4496, 7.6238), (-8.1577, 1.8568),
        (3.4491, -7.6243), (8.1572, -1.8573)]
PLACE = dict(name="123 Kent Avenue", at=[-73.96178161, 40.72003605],
             group="building", angle=0, replace=[[0, 0, 2, 2]],
             frame=320, view=[-5.4, 4.45, 7.3, 20.82, 46, 126])

iron = metal("332f32")
edge = metal("595253")
shadow = "231f22"
stone = "b19781"


def build(m):
    front, south, back, north = m.walls(plan)
    # The shop portal returns into the middle of the display front.
    base = [plan[0], front.xy(3.74), front.xy(3.74, -.78),
            front.xy(5.20, -.78), front.xy(5.20), *plan[1:]]
    m.prism(base, 0, 3.45, "433c3b", cap=False)
    m.prism(plan, 3.45, 4.15, iron, cap=False, bottom=True)
    m.prism(plan, 4.15, 14.22, brick("a35741"), cap="484348")

    def storefront(wall, station, width, door=False):
        wall.box(station, .08, width, .12, 3.28, shadow)
        wall.panel(station, .24, width-.15, 2.24, glass("54717a"), .074)
        wall.panel(station, 2.6, width-.15, .68, glass("829599"), .074)
        if m.detail:
            wall.box(station, 2.49, width, .11, .1, edge, .065)
            wall.box(station, .05, width, .14, .16, iron, .05)
            if door:
                wall.box(station+.32, 1, .048, .1, .5, "b3966f", .11)
            else:
                wall.panel(station, .24, .068, 3.04, iron, .095)

    storefront(front, .84, 1.23, True)
    storefront(front, 2.66, 1.98)
    storefront(front, 6.22, 1.86)
    storefront(m.wall(base[2], base[3]), .73, 1.24, True)
    for i in (1, 3):
        storefront(m.wall(base[i], base[i+1]), .39, .69)
    for x in (.12, 1.55, 3.71, 5.23, 7.31):
        front.box(x, 0, .18, .25, 3.45, iron, .05)
        if m.detail:
            for z, h in ((0, .35), (.4, .06), (3.17, .06), (3.28, .17)):
                front.box(x, z, .24, .33, h, edge, .065)

    # Two continuous, stepped metal cornices meet the matching facade at 121.
    for z, h, depth, tint in [(3.36,.12,.21,edge), (3.91,.12,.32,shadow),
                              (4.03,.12,.41,edge), (13.39,.13,.18,edge),
                              (13.52,.47,.26,iron), (13.99,.12,.42,shadow),
                              (14.11,.22,.53,edge)]:
        front.box(3.72, z, 7.44, depth+.04, h, tint, depth/2-.02)
    if m.detail:
        for i in range(20):
            x = .23+.367*i
            front.box(x, 13.7, .13, .19, .29, edge, .27)
            front.box(x, 3.76, .11, .19, .15, edge, .16)
        for x in (.27, 1.55, 3.71, 5.23, 7.17):
            front.box(x, 3.48, .21, .23, .28, edge, .08)

    for level in range(3):
        z = 4.74+3.025*level
        for wall, stations in [(front, (.99, 2.81, 4.63, 6.45)),
                               (back, (1.12, 2.64, 4.8, 6.32))]:
            for x in stations:
                street = wall is front
                width = .93 if street else .86
                h = 1.92 if street else 1.7
                pane = room_window("678291", *wall.pt(x, z))
                wall.box(x, z-.09, width+.15, .13, h+.18, shadow)
                wall.panel(x, z, width, h, pane, .079)
                wall.box(x, z-.15, width+.3, .26, .11, iron if street else stone, .065)
                if m.detail:
                    wall.panel(x, z+.88, width, .075, iron, .103)
                if not street:
                    continue
                for sign in (-1, 1):
                    sx = x+sign*.696
                    wall.box(sx, z-.07, .29, .18, h+.14, iron, .035)
                    if m.detail:
                        for dz in (.04, 1.03):
                            wall.panel(sx, z+dz, .2, .82, "494243", .14)
                if m.detail:
                    wall.panel(x, z, .047, h, iron, .106)
                    # Segmented shallow lintel with a raised centre.
                    for i in range(-2, 3):
                        wall.box(x+i*.23, z+h+.1-.014*i*i, .23, .19, .14,
                                 "63433a", .045)

    # Flat membrane, coping and roof lights. Unbroken party walls below.
    for wall in (south, north, back):
        wall.box(wall.length/2, 14.22, wall.length, .16, .23, "75635b", -.08)
    for x, d, size in [(2.3, 5.4, 1.24), (4.9, 6.5, .98),
                       (2.44, 8.2, 1.09), (4.58, 9.2, 1.17)]:
        front.box(x, 14.22, size, 1.14, .31, "594f4c", -d)
        front.box(x, 14.53, size+.12, 1.26, .08, iron, -d)
        front.box(x, 14.61, size-.13, 1, .055, glass("75848b"), -d)
        if m.detail:
            front.box(x, 14.665, .055, 1, .035, edge, -d)
    for j in range(6):
        x = .66+1.22*j
        back.box(x, 14.22, .85, .76, .15, iron, -.86)
        back.box(x, 14.37, .88, .68, .66, "ccc6ba", -.86)
        m.column(*back.xy(x, -.86), 15.03, .26, .045, edge, 12 if m.detail else 6)
        if m.detail:
            for z in (14.51, 14.62, 14.73, 14.84):
                back.panel(x, z, .69, .05, edge, -.505)
