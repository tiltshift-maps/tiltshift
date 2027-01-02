"""17 East 17th. Local negative Y faces the street."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="17 East 17th Street", group="building",
             at=[-73.99097606, 40.73759658], angle=-28.9,
             view=[0, -9.9, 18.6, 21.04, 42, -3], frame=340,
             replace=[[0, 0, 1, 1]])

F = -9.984
IRON = metal("393536")
TRIM = "d5c9b5"
BUFF = ashlar("cfc5b7")
FIELD = brick("95857c")
EDGE = brick("a29389")
CAP = metal("676763")


def build(m):
    box = m.box

    # Interpolate the batch walls between the surveyed front and rear lines.
    def ends(y):
        return (-3.607 + y*.00042, 3.6095 - y*.001)

    def ring(a, b):
        l, r = ends(a)
        p, q = ends(b)
        return [(l, a), (r, a), (q, b), (p, b)]

    m.prism(ring(F, -F), 0, 25.7, brick("96786a"), cap="b09d8a")
    m.prism(ring(-5.18, -F), 25.7, 28.9, brick("897973"), cap="938379")
    box(-2.245, -1.16, 28.9, 2.70, 8.04, 1.30, "817776", top="b8ae9f",
        bottom=False)

    def band(x, z, w, h, d, paint, start=0):
        box(x, F-start-d/2, z, w, d, h, paint)

    def pane(x, y, z, w, h, paint):
        a, b = x-w/2, x+w/2
        if y > 0:
            a, b = b, a
        m.quad((a,y,z), (b,y,z), (b,y,z+h), (a,y,z+h), paint)

    # Pale two-storey surround, separate lobby on the left.
    band(0, 0, 7.19, 8.06, .046, BUFF)
    for x in (-3.27, 3.27):
        band(x, 0, .60, 8.06, .16, TRIM, .046)
        if m.detail:
            band(x, 0, .64, .7, .19, "83776d", .046)
            band(x, .76, .39, 6.92, .05, BUFF, .206)
    band(0, 8.06, 7.2, .19, .33, TRIM)
    band(0, 0, 5.94, 3.88, .04, IRON, .046)
    for i, (x, w) in enumerate([(-2.32, 1.12), (-1.07, 1.18), (.58, 1.97), (2.28, 1.2)]):
        pane(x, F-.109, .18, w, 2.81, room_window("465556", x, F, .18))
        pane(x, F-.109, 3.09, w, .66, glass("5d6664"))
        if m.detail:
            band(x, .03, w, .14, .09, CAP, .086)
            if i < 2:
                band(x+.41, .84, .056, .78, .12, metal("bfab85"), .109)
    band(-1.69, 0, .11, 3.88, .11, TRIM, .086)
    band(.63, 3.88, 4.60, .55, .18, "49433f", .046)
    if m.detail:
        band(.63, 4.43, 4.65, .075, .26, CAP, .046)

    # Low peaked lintel. Four small facets ease the outer corners.
    def arch(points, sill, offset, paint):
        for (a,h), (b,k) in zip(points, points[1:]):
            y = F-offset
            m.quad((a,y,sill), (b,y,sill), (b,y,k), (a,y,h), paint)

    arch([(-2.97,6.84),(-2.89,7.11),(-2.69,7.23),(0,7.55),
          (2.69,7.23),(2.89,7.11),(2.97,6.84)], 4.83, .101, IRON)
    for x in (-1, 1):
        pts = [(1.34,7.24),(2.63,7.08),(2.79,6.99),(2.83,6.81)]
        arch(sorted((x*a,h) for a,h in pts), 5, .128,
             room_window("597179", x*2, F, 5))
    arch([(-1.18,7.25),(0,7.39),(1.18,7.25)], 5, .128,
         room_window("536771", 0, F, 5))
    band(0, 4.76, 5.94, .09, .18, CAP, .046)

    # Recessed loft lights between continuous stepped jambs.
    band(0, 8.25, 7.18, 17.45, .045, FIELD)
    for side in (-1, 1):
        x = side*3.08
        band(x, 8.25, .89, 18.16, .21, EDGE, .045)
        band(x, 26.41, .96, .14, .35, CAP)
        if m.detail:
            band(side*2.76, 8.25, .115, 17.97, .07, FIELD, .255)
            for z in (11.33, 23.97):
                band(x, z, .32, .32, .06, "bca886", .255)
                band(x, z+.075, .17, .17, .05, "7e6651", .315)
    for row in range(5):
        z = 8.56 + 3.23*row
        h = 2.27 if row == 0 else 2.15
        band(0, z, 5.18, h, .06, IRON, .045)
        for j in range(4):
            x = (j-1.5)*1.27
            pane(x, F-.132, z+.09, 1.125, h-.21,
                 room_window(("506674", "607683", "495e6a")[(j+row)%3], x, F, z))
        band(0, z-.102, 5.26, .102, .226, "796d64", .045)
        if m.detail:
            for x in (-1.27, 0, 1.27):
                band(x, z, .086, h, .066, IRON, .105)
            band(0, z+h, 5.2, .12, .146, "68594f", .045)
            if row < 4:
                band(0, z+h+.22, 4.92, .40, .025, brick("89796f"), .045)
                for x in (-2.36, 2.36):
                    band(x, z+h+.33, .18, .18, .037, "b59b77", .07)

    # Raised gable, sloping metal coping and central masonry pendant.
    for side in (-1, 1):
        a, b = sorted((0, side*2.635))
        za, zb = [27.20-.41*abs(x) for x in (a,b)]
        y, t = F-.16, F+.23
        m.quad((a,y,25.7),(b,y,25.7),(b,y,zb),(a,y,za), FIELD)
        m.quad((b,t,25.7),(a,t,25.7),(a,t,za),(b,t,zb), FIELD)
        m.quad((a,y,za),(b,y,zb),(b,t,zb),(a,t,za), CAP)
        m.quad((a,y-.035,za-.14),(b,y-.035,zb-.14),
               (b,y-.035,zb),(a,y-.035,za), CAP)
    band(0, 27.03, 1.55, .23, .52, CAP, -.25)
    if m.detail:
        band(0, 24.48, .39, 2.54, .079, EDGE, .16)
        for i,w in enumerate((.26,.54,.84,.64,.41)):
            band(0, 24.34+i*.15, w, .14, .09, "706358", .239)
        band(0, 25.37, .68, .13, .1, "786959", .239)

    # Rear bedroom windows and terrace doors.
    for i in range(8):
        z = 1.02 + i*3.53
        for x in (-2.19, 0, 2.19):
            pane(x, -F+.036, z, 1.68, 2.22, IRON)
            pane(x, -F+.065, z+.096, 1.5, 2, room_window("50636b", x, -F, z))
            if m.detail:
                box(x, -F+.08, z-.1, 1.83, .16, .10, "aa9986")
                box(x, -F+.057, z+.1, .076, .114, 2, IRON)
    for x in (-2.46, -.82, .82, 2.46):
        pane(x, -5.22, 25.79, 1.54, 2.75, room_window("516974", x, -5.18, 25.79))

    for x in (-3.47, 3.47):
        box(x, -7.58, 25.7, .21, 4.80, .72, EDGE)
        box(x, 2.42, 28.9, .18, 15.12, .48, CAP)
    box(0, 9.85, 28.9, 6.76, .19, .48, CAP)
    # Timber deck, pool surround and glazed roof opening.
    box(0, 6.22, 28.9, 6.55, 6.52, .12, "a38b75")
    box(.64, 7.24, 29.02, 4.73, 3.42, .38, TRIM)
    box(.64, 7.24, 29.40, 4.32, 3.04, .035, glass("508da4"))
    box(1.72, 3.94, 29.02, 2.39, 1.65, .23, IRON)
    box(1.72, 3.94, 29.25, 2.24, 1.51, .04, glass("658393"))
    if m.detail:
        for x in (1.15, 1.72, 2.29):
            box(x, 3.94, 29.29, .064, 1.51, .06, CAP)
        for i in range(6):
            box(-.44, -4.73+i*.52, 28.9, .88, .50, (i+1)*.195, "b8aea2")
        for i in range(9):
            box(.05, -5.87-i*.40, 25.7, 6.56, .035, .025, "887562")
