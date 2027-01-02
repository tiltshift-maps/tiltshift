"""Office loft on the north side of West 29th. Local +y is into the lot."""
from math import cos, sin, pi
from art import ashlar, brick, metal, glass, room_window

PLACE = dict(name="39 West 29th Street", at=[-73.98914483, 40.74651752],
             angle=-28.98, group="building", replace=[[0, 0, 2, 2]],
             view=[0, -10, 26.4, 19.08, 57, 25])

buff = ashlar("d2bfa7")
cream = ashlar("f2e1c5")
shade = "a58e77"
iron = metal("38373a")
sash = "312d2c"
lead = metal("777b79")
roof = "555459"
front = 13.023
half = 7.407


def build(m):
    # The easterly hotel has a slightly skewed skin up to podium level.
    lower = [(-half, -front), (7.34, -front), (7.285, front), (-half, front)]
    m.prism(lower, 0, 17, brick("997964"), cap=False)
    m.box(0, 0, 17, 2*half, 2*front, 29.2, brick("997964"), top=roof)
    street = m.wall((-half, -front), (half, -front))
    rear = m.wall((half, front), (-half, front))
    west = m.wall((-half, front), (-half, -front))
    east = m.wall((half, -front), (half, front))

    def ledge(x, z, w, h, reach, paint):
        street.box(x+half, z, w, reach+.02, h, paint, reach/2-.01)

    def bay(wall, s, z, w, h, out=.04, split=True, tint="526473"):
        pane = room_window(tint, *wall.pt(s, z))
        wall.panel(s, z, w, h, sash, out)
        wall.panel(s, z+.09, w-.18, h-.18, pane, out+.04)
        if m.detail and split:
            wall.panel(s, z+h*.51, w-.14, .075, iron, out+.075)
            wall.box(s, z-.09, w+.16, out+.22, .095, buff, out/2+.09)
        return pane

    # A three-storey stone frame, dark metal retail infill and two side doors.
    street.panel(half-.04, 0, 14.7, 13.42, buff, .035)
    street.panel(half, 13.42, 14.81, 24.88, brick("85614c"), .035)
    street.panel(half, 38.3, 14.81, 7.9, cream, .035)
    for x in (-5.91, 5.91):
        ledge(x, .02, 2.13, 4.39, .09, iron)
        for dx in (-.46, .46):
            street.panel(half+x+dx, .19, .84, 2.65, glass("36434b"), .13)
            if m.detail:
                ledge(x+dx*.35, 1, .05, .61, .22, buff)
        ledge(x, 2.93, 1.95, 1.34, .15, sash)
        ledge(x, 4.44, 2.49, .26, .34, cream)
        if m.detail:
            for dx in (-.91, .91):
                ledge(x+dx, 4.7, .32, .38, .29, shade)
                ledge(x+dx, 5.08, .43, .18, .35, cream)
    ledge(0, 0, 9.33, 5.03, .105, iron)
    for j in range(6):
        street.panel(half+(j-2.5)*1.51, .23, 1.4, 2.97,
                     room_window("43535b", j, -13, 1), .15)
    ledge(0, 3.29, 9.44, 1.68, .235, metal("493e39"))
    if m.detail:
        for j in range(-24, 25):
            ledge(j*.185, 3.34, .036, 1.58, .28, iron)

    for z, h, reach, paint in [(5.03, .18, .28, cream), (9.03, .19, .33, shade),
                               (9.22, .27, .46, cream), (13.16, .26, .36, cream),
                               (38.12, .27, .46, buff), (38.39, .17, .64, cream),
                               (45.09, .21, .27, shade), (45.65, .24, .61, buff),
                               (45.89, .32, .82, cream), (46.21, .36, .38, buff)]:
        ledge(0, z, 14.64, h, reach, paint)

    axes = [-5.94, -3.05, 0, 3.05, 5.94]
    for j, x in enumerate(axes):
        single = j in (0, 4)
        for level in range(9):
            z = [5.35, 10.04][level] if level < 2 else 14.06+(level-2)*3.55
            h = [3.55, 2.72][level] if level < 2 else 2.48
            span = 1.31 if single else (2.8 if level == 0 else 2.34)
            for dx in ([0] if single else [-span/4, span/4]):
                bay(street, half+x+dx, z, span if single else span/2, h, .105)
            if level == 0:
                ledge(x, 8.12, span, .115, .24, iron)
            if m.detail and level == 1:
                ledge(x, 12.79, span+.23, .13, .21, shade)
                ledge(x, 12.79, .31, .34, .25, cream)
            if m.detail and (j, level) in [(1, 1), (3, 2), (0, 5), (2, 6), (4, 4)]:
                ledge(x, z+.1, .77, .45, .56, lead)
                street.panel(x+half, z+.17, .63, .28, iron, .59)
        if single:
            ledge(x, 5.29, 1.89, .12, .49, buff)
            ledge(x, 6.18, 1.75, .08, .39, iron)
            for k in range(-3, 4, 1 if m.detail else 3):
                street.box(half+x+k*.27, 5.41, .046, .06, .77, iron, .35)

        # Two floors joined by an arched surround with a recessed spandrel.
        bay(street, half+x, 38.98, 1.91, 2.42, .11)
        ledge(x, 41.42, 2.08, .41, .225, shade)
        ledge(x, 41.83, 2.16, .13, .33, cream)
        pane = bay(street, half+x, 42.06, 1.91, 1.78, .11, False)
        def arc(r, a, out):
            return street.pt(half+x+r*cos(a), 43.74+r*sin(a), out)
        n = 12 if m.detail else 6
        for k in range(n):
            a, b = k*pi/n, (k+1)*pi/n
            m.tri(arc(.865, a, .16), arc(.865, b, .16),
                   street.pt(half+x, 43.73, .16), pane)
            for ri, ro, depth, col in [(.865, .98, .19, iron), (.98, 1.2, .25, buff)]:
                m.quad(arc(ri, a, depth), arc(ro, a, depth),
                       arc(ro, b, depth), arc(ri, b, depth), col)
        ledge(x, 44.69, .3, .38, .34, cream)
        if m.detail:
            ledge(x, 42.1, .065, 2.46, .205, iron)
            ledge(x, 43.69, 1.86, .08, .22, iron)
            for dx in (-1.09, 1.09):
                ledge(x+dx, 38.8, .2, 4.94, .24, buff)
                ledge(x+dx, 43.58, .38, .16, .34, cream)
    for x in (-4.54, -1.525, 1.525, 4.54):
        ledge(x, 5.24, .22, 3.74, .24, iron)
        ledge(x, 9.51, .46, 3.64, .2, cream)
        if m.detail:
            for dx in (-.13, 0, .13):
                ledge(x+dx, 9.82, .048, 3.03, .23, shade)
    for k in range(-13, 14, 1 if m.detail else 2):
        ledge(k*.53, 45.32, .24, .33, .48, cream)

    for level in range(11):
        z = [5.85, 10.12][level] if level < 2 else 14.06+(level-2)*3.55
        for k in range(7):
            bay(rear, half+(k-3)*2.02, z, 1.28, 2.28)
        if level >= 4:
            for s in (3.3, 5.03, 12.55, 20.3):
                bay(east, s, z, 1.04, 2.14)
            if level >= 8:
                for s in (4.4, 6.22, 16.9):
                    bay(west, s, z, 1.03, 2.08)

    # Dark roof membrane and the three raised service volumes.
    for x in (-7.29, 7.29):
        m.box(x, 0, 46.2, .22, 26.04, .52, shade, top=buff)
    m.box(0, 12.9, 46.2, 14.35, .23, .52, shade, top=buff)
    for x, y, w, d, h in [(-5.27, -2.71, 4.07, 10.68, 4.6),
                          (5.14, -3.46, 4.4, 4.9, 4.1),
                          (2.11, 6.15, 10.46, 4.11, 4.5),
                          (5.92, 10.6025, 2.84, 4.795, 4.5)]:
        m.box(x, y, 46.2, w, d, h, brick("775442"), top="656264")
        if m.detail:
            m.box(x, y, 46.2+h-.24, w+.1, d+.1, .15, lead)
            for j in range(5):
                m.box(x, y-d/2, 47.8+j*.18, 1.53, .12, .1, iron)
    m.box(-.18, -4.1, 46.2, 2.76, 5.48, .39, lead)
    m.box(-.18, -4.1, 46.59, 2.57, 5.29, .12, glass("81949b"))
    for j in range(-2, 3):
        m.box(-.18, -4.1+j*1.02, 46.71, 2.61, .07, .08, iron)
    for x in (-.84, 3.08):
        n = 20 if m.detail else 10
        m.box(x, 6.13, 50.7, 3.42, 3.42, .48, iron)
        m.column(x, 6.13, 51.18, 1.64, 3.57, "967054", n, cap=False)
        for z in ([51.18, 51.83, 52.58, 53.31, 54.02, 54.64] if m.detail else [51.18, 54.64]):
            m.column(x, 6.13, z, 1.69, .11, iron, n, cap=False)
        m.column(x, 6.13, 54.75, 1.64, .8, "a58870", n, upper=.12)
