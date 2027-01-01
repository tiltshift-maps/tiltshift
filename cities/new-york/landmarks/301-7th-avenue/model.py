"""Seventh and West 27th. Local north runs uptown along the avenue."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="305 Seventh Avenue", at=[-73.99336859, 40.74665494],
             angle=-28.98, group="building", view=[0, 0, 39, 18.2, 59, 70],
             detail=95, replace=[[0, 0, 4, 4]])

stone = ashlar("dfd4bf")
buff = brick("a5937c")
trim = "e8ddc6"
iron = metal("38404a")
shadow = "363238"
roof = "797977"
west, south = -15.61, -11.64
# Shared vertices of survey commands 275 and 277
back = [(16.81, 4.18), (16.83, 9.05), (16.05, 9.04), (8.19, 9.05),
        (8.20, 11.48), (-10.19, 11.52)]
plan = [(west, south), (16.84, south)] + back + [(-12.9, 11.51), (west, 11.54)]


def sash(m, wall, x, z, width, h, panes, row, base=False):
    # One occupancy decision per double or single sash. The steel meeting
    # rails and the deep header shadow are reserved for the close mesh.
    pitch = width / panes
    # Keep the dark reveal in both meshes so brick does not flash between panes.
    wall.panel(x, z-.11, width+.22, h+.31, shadow, .045)
    if m.detail:
        wall.box(x, z-.13, width+.32, .24, .11, iron, .115)
    else:
        # A shared meeting rail keeps the contrast of each bank at distance.
        wall.panel(x, z+h*.59, width-.12, .072, iron, .16)
    for i in range(panes):
        s = x + (i-(panes-1)/2)*pitch
        color = ("465668", "526376", "495667")[(i+row*2+int(x)) % 3]
        pane = room_window(color, *wall.pt(s, z))
        wall.panel(s, z, pitch-.14, h, pane, .10)
        if m.detail:
            wall.panel(s, z+h*.59, pitch-.12, .072, iron, .16)
            if base:
                wall.panel(s, z+h*.23, pitch-.12, .065, iron, .16)
            if i and not base:
                wall.panel(s-pitch/2, z, .105, h, iron, .14)


def front(m, wall, widths, avenue):
    scale = wall.length/sum(widths)
    start = 0
    for j, width in enumerate(widths):
        span = width*scale
        x = start+span/2
        count = 4 if avenue and j == 1 else (2 if not avenue and j == 4 else 3)
        lobby = avenue and not j
        # Dark framed storefronts and a lower canopy at the uptown lobby.
        wall.panel(x, .18, span-1.1, 5.12, iron, .06)
        for i in range(3):
            s = x + (i-1)*(span-1.35)/3
            wall.panel(s, .38, (span-1.35)/3-.10, 3.64, glass("395060"), .14)
            if m.detail:
                wall.panel(s, 2.91, (span-1.35)/3, .12, iron, .2)
        wall.panel(x, 4.12, span-1.24, 1.08, metal("242d43"), .18)
        if lobby:
            wall.box(x, 3.46, span-1, 1.88, .36, metal("253556"), .89)
            for dx in (-.68, .68):
                wall.box(x+dx, .08, 1.3, .3, 3.35, metal("927652"), .21)
                wall.panel(x+dx, .28, 1.14, 2.85, glass("263543"), .4)
        for level in range(2):
            sash(m, wall, x, 6.0+level*4.24, span-1.44, 2.95, count+1, level, True)
        for k in range(14):
            sash(m, wall, x, 14.65+k*3.46, span-1.55, 2.28, count, k)
        if j:
            wall.box(start, .04, 1.18, .37, 9.42, stone, .15)
            wall.box(start, 10, .87, .25, 3.24, metal("745545"), .1)
            if m.detail:
                for dx in (-.25, 0, .25):
                    wall.panel(start+dx, 10.25, .08, 2.72, "bb9269", .28)
                wall.box(start, 8.92, 1.48, .61, .42, trim, .22)
            wall.box(start, 14, 1.19, .23, 45.9, buff, .10)
            if avenue or j in (2, 3):
                wall.box(start, 57.4, .6, .46, 1.86, stone, .2)
                wall.box(start, 58.4, 1.02, .55, .68, trim, .22)
        start += span
    for z, h, depth in [(5.47,.24,.22), (9.35,.5,.48), (13.46,.46,.41),
                        (59.35,.52,.27), (62.69,.54,.31)]:
        wall.box(wall.length/2, z, wall.length, depth+.05, h, trim, depth/2)
        if m.detail:
            wall.box(wall.length/2, z-.1, wall.length, depth, .1, "786957", depth/2)


def build(m):
    m.prism(plan, 0, 14, stone, cap=False)
    m.prism(plan, 14, 63.3, buff, roof)
    front(m, m.wall(plan[-1], plan[0]), [7, 9, 7], True)
    front(m, m.wall(*plan[:2]), [7.2, 6, 6.4, 6.5, 5], False)

    # Three receding loft tiers with alternating central projections.
    tiers = [
        (63.3, 67.8, [(-11.57,-8.68), (-7.53,-8.68), (-7.53,south),
                      (9.17,south), (9.17,-8.84), (16.84,-8.84)] + back +
         [(-11.75,11.51), (-11.75,4.04), (west,4.04), (west,-5.61), (-11.57,-5.61)]),
        (67.8, 70.9, [(-11.57,-8.68), (-2.82,-8.68), (-2.82,south),
                      (4.49,south), (4.49,-8.84), (16.84,-8.84)] + back +
         [(-11.75,11.51), (-11.75,4.04), (west,4.04), (west,-5.61), (-11.57,-5.61)]),
        (70.9, 77.8, [(-11.57,-8.68), (-2.82,-8.68), (-2.82,-10.7),
                      (4.49,-10.7), (4.49,-8.84), (16.84,-8.84)] + back +
         [(-11.75,11.51), (-11.75,4.04), (-13.62,4.04), (-13.62,-5.61), (-11.57,-5.61)])
    ]
    for bottom, top, ring in tiers:
        m.prism(ring, bottom, top, buff, roof)
        for i in (0, 2, 4, -5, -3, -1):
            wall = m.wall(ring[i], ring[i+1])
            n = max(1, round(wall.length/2.15))
            for k in range(2 if top == 77.8 else 1):
                sash(m, wall, wall.length/2, bottom+.43+3.32*k,
                     wall.length-min(2.1,wall.length*.36), 2.05, n, k)
            wall.box(wall.length/2, top-.42, wall.length, .39, .38, stone, .17)
    # Eastern side exposed above the adjoining twelve-storey building.
    side = m.wall(plan[1], plan[2])
    for k in range(9):
        for s in (6.3, 10.6, 13.85):
            sash(m, side, s, 49.25+3.46*k, 1.65, 2.12, 1, k)

    # Roof houses. Follow the survey jogs around the tall rear core.
    for top, ring in [
        (81.1, [(-2.48,-5.36),(9.89,-5.37),(9.91,1.29),(1.77,1.28),
                (1.8,7.16),(3.93,7.19),(3.89,9.45),(5.73,9.48),(5.75,9.06),
                (8.19,9.05),(8.2,11.48),(-.2,11.5),(-.2,6.26),(.56,4.75),(.53,1.59),(-2.46,1.58)]),
        (82.8, [(-9.68,11.51),(-9.66,6.45),(-9.08,6.42),(-9.1,2.47),
                (-2.39,2.47),(-2.38,6.2),(-.2,6.26),(-.2,11.5)]),
        (83.5, [(12.32,1.33),(9.91,1.29),(9.89,-5.37),(11.73,-5.35),
                (11.73,-7.92),(16.81,-7.88),(16.81,1.33)]),
        (81.1, [(12.32,1.33),(16.81,1.33),(16.81,3.9),(12.32,3.91)]),
        (87.9, [(5.73,9.48),(3.89,9.45),(3.93,7.19),(1.8,7.16),
                (1.77,1.28),(12.32,1.33),(12.33,9.05),(5.75,9.06)])
    ]:
        m.prism(ring,77.8,top,brick("988672"),"93908a")
        if m.detail:
            for w in m.walls(ring):
                if w.length > 4:
                    w.panel(w.length/2,top-.3,w.length,.21,"c4b7a3",.06)
    for i in range(3):
        x = 6.3+i*1.49
        m.box(x,-4.22,81.1,1.25,1.86,1.14,metal("b2ae9f"))
        m.column(x,-4.22,82.24,.49,.14,iron,8)
