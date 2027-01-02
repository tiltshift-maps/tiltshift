"""West 26th loft. Local +Y faces the street, +X towards Broadway."""
from math import sin, cos, pi
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="22 West 26th Street", at=[-73.99013932, 40.74402167],
             group="building", angle=-28.64789, replace=[[0, 0, 1, 1]],
             view=[0, 6, 25, 19.01, 35, -172], frame=320)

stone = ashlar("e7d7be")
limestone = "f2e5ce"
sill = "beaa90"
iron = metal("393741")
edge = metal("635959")
zinc = metal("808484")
clay = brick("996953")


def build(m):
    # Photogrammetric corners rounded to centimetres, including the party line break.
    plan = [(-7.325, -13.19), (7.326, -13.19), (7.326, -8.077),
            (7.324, 13.192), (-7.327, 13.19)]
    m.prism(plan, 0, 47.72, clay, "94897e")
    front = m.wall((0, 13.19), (-1, 13.19))
    rear = m.wall((0, -13.19), (1, -13.19))
    west = m.wall((-7.326, 0), (-7.326, -1))
    east = m.wall((7.325, 0), (7.325, 1))
    p = front.panel

    def relief(x, z, w, h, depth, tint):
        assert min(w, h, depth) > 0
        front.box(x, z, w, depth, h, tint, depth/2)

    def light(wall, x, z, w, h, out, arch=False):
        assert w > .18 and h > (w/2 if arch else .18)
        tint = room_window(("66808a", "516975", "788c91")[round(x*3+z)%3],
                           *wall.pt(x, z))
        pane = wall.arch if arch else wall.panel
        if m.detail or wall is front:
            pane(x, z-.08, w+.16, h+.16, iron, out)
        pane(x, z, w, h, tint, out+.035)
        if m.detail or wall is front:
            wall.panel(x, z+h*.49, w, .074, iron, out+.065)

    relief(0, 0, 14.64, 47.6, .07, stone)
    # Deep two-storey shop surround. Lobby at the viewer's left.
    relief(0, .05, 12.42, 8.47, .13, iron)
    for j in range(10):
        light(front, (j-4.5)*1.19, 5.06, 1.045, 3.18, .16)
    for x in (-3.6, 3.6):
        relief(x, 4.78, .33, 3.56, .32, edge)
        relief(x, 8.06, .52, .35, .38, iron)
    for x in (-5.98, 5.98):
        relief(x, 0, .35, 4.64, .27, edge)
    for j in range(5):
        light(front, -2.75+1.87*j, .52, 1.67, 3.15, .17)
    for x in (-5.23, -4.31):
        light(front, x, .34, .72, 2.22, .175)
        relief(x, .04, .84, .28, .24, zinc)
        if m.detail:
            relief(x, 1.06, .05, .49, .31, sill)
    relief(0, 3.84, 12.35, .87, .26, iron)
    relief(0, 4.71, 12.48, .15, .4, edge)
    # Barrel canopy, with a solid curved valance.
    curve = [(4.77+1.22*cos(i*pi/10), 3.24+.55*sin(i*pi/10)) for i in range(11)]
    for (a, u), (b, v) in zip(curve, curve[1:]):
        m.quad((a, 13.31, u), (a, 15.48, u), (b, 15.48, v), (b, 13.31, v), iron)
        m.quad((a, 15.48, 2.92), (b, 15.48, 2.92), (b, 15.48, v), (a, 15.48, u), iron)
    for x in (3.55, 5.99):
        m.box(x, 14.4, 2.92, .05, 2.16, .32, iron)
    for z, h, depth, color in [(8.45,.19,.39,limestone), (9.6,.26,.56,sill),
                                (9.86,.14,.66,limestone), (13.45,.24,.38,sill),
                                (39.32,.27,.46,limestone), (47.01,.36,.47,iron),
                                (47.37,.28,1.04,edge), (47.65,.24,1.21,iron)]:
        relief(0, z, 14.64, h, depth, color)
    for z, count, color, depth in [(9.24,22,sill,.46), (46.79,17,iron,.87)]:
        for j in range(count):
            relief(((j+.5)/count-.5)*14.4, z, .28, .56, depth, color)

    # Five punched openings below the shaft and a two-floor arcade above.
    for j in range(-2, 3):
        x = j*2.7
        for z, h in [(10.13,2.71), (40.07,2.47), (43.56,3.0)]:
            if z > 43:
                front.arch(x, z-.14, 2.23, h+.43, sill, .118)
                front.arch(x, z-.09, 2.07, h+.26, limestone, .152)
                relief(x, 46.48, .28, .45, .34, limestone)
            elif m.detail:
                relief(x, z-.11, 2.06, h+.34, .135, limestone)
            light(front, x, z, 1.64, h, .19, z > 43)
            relief(x, z-.17, 1.98, .14, .32, sill)
        if m.detail:
            relief(x, 42.91, 1.58, .29, .19, limestone)
    for j in range(6):
        x = (j-2.5)*2.7
        relief(x, 39.59, .54, 5.99, .21, limestone)
        relief(x, 45.49, .81, .25, .35, stone)

    relief(0, 14.02, 7.06, 24.79, .132, iron)
    for i in range(7):
        z = 14.17+i*3.7
        for side in (-1, 1):
            x = side*5.43
            light(front, x, z+.14, 1.52, 2.36, .151)
            relief(x, z-.04, 1.88, .16, .32, sill)
            if i%2:
                relief(x, z-.31, 3.69, .23, .26, limestone)
            if m.detail:
                for j in range(7):
                    for d in (-1, 1):
                        p(x+d*1.36, z+j*.52, .92, .039, sill, .105)
        for j in range(4):
            x = (j-1.5)*1.73
            light(front, x, z, 1.51, 2.72, .17)
            if m.detail and i:
                for k in range(5):
                    t = x+(k-2)*.31
                    p(t, z, .043, .37, iron, .331)
                    for sign in (-1, 1):
                        m.quad(front.pt(t, z+.13, .35), front.pt(t+sign*.14, z+.27, .35),
                               front.pt(t+sign*.14, z+.33, .35), front.pt(t, z+.19, .35), edge)
        for x in (-1.73, 0, 1.73):
            relief(x, z-.07, .164, 2.97, .32, edge)
        relief(0, z-.15, 7.06, .16, .385, iron if i else sill)
        if i:
            p(0, z+.34, 6.94, .072, iron, .36)
            if m.detail:
                relief(0, z-.72, 7, .085, .29, edge)
    if m.detail:
        for j in range(15):
            x = (j-7)*.46
            relief(x, 38.82-.034*x*x, .437, .43, .235, limestone)
        relief(0, 38.81, .73, .61, .5, sill)

    # Service faces. Keep the common wall blank through the adjoining roof.
    for i in range(11):
        z = 5.86+i*3.73
        for wall, bays in [(west, (-9.7, -1.1, 7.5, 10.5) if i>=4 else (1.1,)),
                           (east, (-10.3, -6.9, 1.4, 9.5) if i>=4 else (-10.3,)),
                           (rear, (-5.59,-3.49,-1.39,1.39,3.49,5.59))]:
            for x in bays:
                light(wall, x, z, 1.32 if wall is rear else 1.04, 2.03, .042)
                if m.detail:
                    wall.box(x, z-.17, 1.58, .18, .125, sill, .09)
    roof(m)


def roof(m):
    box = m.box
    z = 47.72
    # Stepped east service house, registered to the corrected party wall.
    house = [(2.49,-2.43),(7.32,-2.43),(7.32,8.96),(4.46,8.96),
             (4.46,4.27),(4.83,4.27),(4.83,.98),(5.56,.98),(5.56,.09),(2.49,.09)]
    m.prism(house, z, 49.6, brick("896250"), "626568")
    box(5.86, 6.34, 49.6, 2.24, 4.43, .21, zinc)
    for y in (-13.04,13.04):
        box(0, y, z, 14.63, .26, .73, edge)
    for x in (-7.17,7.17):
        box(x, 0, z, .26, 25.82, .73, edge)
    box(-1.06, 1, z, 11.38, 23.6, .09, "baa086")
    for x,y,w,d in [(1.6,4.1,1.84,3.94),(-.35,10.3,1.3,2.16),(-2.41,-7.24,1.35,2.04)]:
        box(x,y,z+.09,w,d,.38,edge)
        box(x,y,z+.47,w-.21,d-.19,.12,glass("799198"))
        if m.detail:
            box(x,y,z+.59,.08,d,.08,zinc)
    box(-4.83, .32, z+.09, 3.36, 5.65, 1.12, iron)
    box(-4.83, .32, z+1.21, 2.28, 4.22, .65, zinc)
    for y in (-.92,.32,1.56):
        m.column(-4.83,y,z+1.86,.56,.14,iron,10)
    # Tank over a full plinth with a capped taper.
    x,y = 4.64,-7.63
    box(x,y,z,3.96,3.96,1.36,edge)
    n = 18 if m.detail else 10
    m.column(x,y,49.08,1.88,3.78,"927058",n)
    if m.detail:
        for j in range(6):
            m.column(x,y,49.17+j*.69,1.914,.076,iron,n)
    m.column(x,y,52.86,2.01,.16,iron,n)
    m.column(x,y,53.02,2.01,.82,zinc,n,upper=.14)
    for x,y in [(-4.9,10.7),(3.06,10.7),(-4.92,-10.6)]:
        box(x,y,z+.09,2.67,.91,.57,"78584a")
        if not m.detail:
            box(x,y,z+.66,2.51,.84,.7,"70824d")
            continue
        for dx in (-.82,0,.82):
            m.ellipsoid(x+dx,y,z+.94,.61,.51,.59,"70824d",7,4)
