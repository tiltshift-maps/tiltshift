"""Radio Wave Building. Local +y runs from 27th Street into the block."""
from art import brick, glass, metal, room_window

PLACE = dict(name="Radio Wave Building", at=[-73.99020609, 40.74533538],
             group="building", angle=-28.985, view=[0, -9, 26, 19.56, 41, 50], frame=320,
             replace=[[0, 0, 2, 2]],
             buildingCut=[[-14.91, -7.08, .85, 11.40], [-14.91, 8.65, .85, 11.45]])

F = -12.788
plan = [(-15.34, F), (14.95, F), (14.95, 14.385), (3.74, 14.385),
        (3.74, 6.607), (-4.23, 6.607), (-4.23, 14.385), (-15.34, 14.385),
        (-15.34, 2.914), (-12.92, 2.914), (-12.92, -1.36), (-15.34, -1.36)]
stone, ivory, shade = 'cbbca7', 'eadcc3', '998575'
iron, bronze = metal('383638'), metal('85674e')
red, attic = brick('a44e39'), brick('ad6651')
roof = 'dad6c9'
# sill and light height, starting above the double-height entrance
rows = [(7.45, 2.85), (11.23, 3.03), (15.38, 2.82), (19.02, 2.66),
        (22.96, 2.56), (26.53, 2.56), (30.26, 2.00), (33.98, 2.39), (37.47, 2.23)]


def build(m):
    m.prism(plan, 0, 33.2, red, cap=False)
    m.prism(plan, 33.2, 40.7, attic, cap=roof)
    front = m.wall((0, F), (1, F))
    fine = m.detail

    def ledge(x, z, w, h, d, paint):
        front.box(x, z, w, d+.05, h, paint, (d-.05)/2)

    def light(wall, x, z, w, h, arched=False, divided=False, depth=0):
        color = room_window('526371', *wall.pt(x, z))
        method = wall.arch if arched else wall.panel
        if fine:
            method(x, z-.085, w+.20, h+.17, iron, depth+.045)
        method(x, z, w, h, color, depth+.085)
        if fine:
            wall.panel(x, z+h*.49, w+.04, .078, iron, depth+.12)
            if divided:
                wall.panel(x, z, .085, h, iron, depth+.125)

    # Rusticated frontage, broken at the portal and the shop lights.
    ledge(-.195, 0, 30.23, 14.79, .15, stone)
    if fine:
        for i in range(21):
            z = 2.91 + i*.55
            for x, w in [(-14.81, .75), (-7.77, 1.25), (-4.2, 1.65),
                         (-.195, 1.72), (3.81, 1.65), (7.38, 1.25), (14.42, .75)]:
                if z > 7 or abs(x) > 6:
                    front.panel(x, z, w, .465, 'b8aa98', .174)
    for x in (-13.03, -10.24, -6.12, 5.73, 9.85, 12.64):
        light(front, x, .26, 2.14, 5.91, True, depth=.16)
        ledge(x, 2.38, 2.47, .19, .41, iron)
        if fine:
            front.panel(x, .24, .1, 2.14, bronze, .31)
            front.panel(x, 5.45, 1.91, .64, iron, .295)
    c = -.195
    ledge(c, 0, 6.39, 6.93, .39, shade)
    for w, d, paint in [(5.88, .417, ivory), (5.21, .451, bronze), (4.91, .48, iron),
                         (4.28, .51, glass('28313a'))]:
        front.arch(c, 0, w, 3.67+w/2, paint, d, 16)
    for s in (-1, 1):
        ledge(c+2.77*s, .04, .65, 3.58, .62, stone)
        ledge(c+2.77*s, 3.62, .78, .19, .69, ivory)
        if fine:
            front.panel(c+2.77*s, .77, .4, 2.39, bronze, .65)
            front.panel(c+s*.96, .08, 1.73, 2.86, glass('485462'), .55)
            front.panel(c+s*.24, .93, .07, .87, bronze, .59)
    front.panel(c, 3, 4.27, .16, bronze, .55)
    ledge(c, 6.93, 6.83, .27, .71, ivory)

    for z, w, h, d, paint in [
            (10.81, 16.3, .26, .43, shade), (14.79, 30.27, .34, .47, ivory),
            (21.68, 16.85, .54, .12, stone), (22.22, 16.96, .16, .28, ivory),
            (29.63, 30.24, .23, .29, ivory), (32.53, 30.26, .38, .24, stone),
            (33.1, 30.25, .33, .83, ivory), (36.84, 30.22, .13, .23, shade),
            (39.81, 30.18, .27, .32, ivory)]:
        ledge(c, z, w, h, d, paint)
    if fine:
        for j in range(42):
            ledge(-14.75+.71*j, 32.69, .24, .41, .61, shade)
        for z in (15.13, 29.86, 33.43):
            ledge(c, z, 30.19, .095, .52, bronze)

    for x in (-6.18, -2.19, 1.8, 5.79):
        for i, (z, h) in enumerate(rows):
            depth = .18 if i < 2 else 0
            if i in (2, 3, 6):
                front.panel(x, z-.15, 2.22, h+.22, stone, .026)
            light(front, x, z, 1.72, h, i == 1, i != 1, depth)
            if fine:
                ledge(x, z-.19, 2.19, .16, .38, shade)
                if i == 3:
                    front.arch(x, z+h-.5, 1.77, 1.39, ivory, .069)
                    for j in (-.54, 0, .54):
                        front.panel(x+j, z+h+.18, .09, .43-abs(j)*.35, shade, .12)
                elif i >= 2 and i != 6:
                    ledge(x, z+h+.1, 2.12, .24, .22, stone)
                    ledge(x, z+h+.34, 2.3, .09, .31, ivory)

    for s in (-1, 1):
        x = c+s*11.48
        # Three sashes turn around the projecting oriel. Continuous molded
        # spandrels follow each facet, including the angled return panes.
        bow = [(x-2.68, F-.13), (x-.95, F-.91), (x+.95, F-.91), (x+2.68, F-.13)]
        ring = bow + [(x+2.68, F+.06), (x-2.68, F+.06)]
        m.prism(ring, 7.12, 33.53, stone, bottom=True)
        for j in range(3):
            wall = m.wall(bow[j], bow[j+1])
            mid = wall.length/2
            for i, (z, h) in enumerate(rows[:7]):
                light(wall, mid, z, 1.59, h)
                wall.panel(mid, z-.23, wall.length, .16, shade, .038)
                if fine:
                    wall.box(mid, z-.31, wall.length, .17, .10, ivory, .06)
                    wall.panel(.09, z-.04, .12, h+.1, bronze, .138)
                    if i < 6:
                        wall.panel(mid, z+h+.19, 1.48, .19, ivory, .047)
                        for off in (-.46, 0, .46):
                            wall.panel(mid+off, z+h+.15, .19, .24, shade, .078)
        for off in (-3.01, 3.01):
            ledge(x+off, 14.86, .25, 17.64, .19, ivory)
            if fine:
                for j in range(18):
                    front.panel(x+off, 15.37+.94*j, .46, .43, stone, .216)
        for off in (-1.32, 1.32):
            for z, h in rows[7:]:
                light(front, x+off, z, 2.02, h, divided=True)
                ledge(x+off, z+h+.12, 2.31, .24, .36, stone)
        for off in (-2.86, 0, 2.86):
            ledge(x+off, 33.56, .43, 7.64, .22, attic)
        if fine:
            for j in range(3):
                ledge(x, 6.39+j*.24, 1.28+j*.83, .24, .49+j*.17, shade)

    # Rear return, light court and short west well. Keep party faces blind.
    for edge, bays in [(2, 4), (3, 3), (4, 3), (5, 3), (6, 4), (9, 2)]:
        wall = m.wall(plan[edge], plan[edge+1])
        for z, h in rows:
            for j in range(bays):
                x = (j+.5)*wall.length/bays
                light(wall, x, z, 1.13, h*.84)
                if fine:
                    wall.panel(x, z-.22, 1.41, .12, stone, .062)
    # Re-registered survey housings. The dark square roof rises above the
    # right-hand set of paired attic windows.
    m.box(11.37, -9.198, 40.7, 7.16, 7.18, 5.9, attic, top='594f4d', bottom=False)
    for x in (9.91, 12.82):
        front.arch(x, 41.34, 2.55, 4.38, stone, .047)
        light(front, x, 41.55, 2.06, 3.86, True, depth=.06)
    ledge(11.37, 46.23, 7.14, .33, .32, shade)
    for x, y, w, d, h in [(-.59, 1.23, 6.22, 3.92, 3.5), (-6.84, 9.5, 3.12, 9.72, 3.6)]:
        m.box(x, y, 40.7, w, d, h, '89776b', top='716967', bottom=False)
        if fine:
            m.box(x, y, 40.7+h, w+.18, d+.18, .14, iron, bottom=False)
    for x, y, z, r in [(-6.84, 10.62, 44.3, 1.76), (6.45, 9.91, 40.7, 1.62)]:
        n = 14 if fine else 10
        m.column(x, y, z, r*.79, .48, iron, n, upper=r, cap=False)
        m.column(x, y, z+.48, r, 3.57, '976f51', n, cap=False)
        m.column(x, y, z+4.05, r+.04, .65, 'bf926c', n, upper=.13)
        if fine:
            for dz in (.52, 1.27, 2.04, 2.81, 3.89):
                m.column(x, y, z+dz, r+.043, .08, iron, n, cap=False)
    if fine:
        for x, y in [(-10, 3.4), (-8, 3.4), (3.82, -.12), (9.28, 7.61), (11, 7.61)]:
            m.box(x, y, 40.7, 1.38, 1.86, .67, 'aba697', bottom=False)
            m.column(x, y, 41.37, .51, .13, iron, 8)
