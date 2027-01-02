"""Mercer frontage runs along local X. The court opens behind the south half."""
from art import ashlar, brick, metal, glass, room_window

PLACE = dict(name="31–33 Mercer Street", group="building",
             at=[-74.00185736, 40.72116865], angle=57.1442,
             replace=[[0, 0, 2, 2]], view=[-.93, -14, 11.6, 20.17, 29, -46],
             frame=360)

F = -16.075
C = -.93
STONE = ashlar("c3a68a")
EDGE = "d5b99a"
SHADE = "856f60"
IRON = metal("817e75")
CREAM = metal("c8c7b9")
DARK = metal("433d39")
SLATE = metal("67605b")


def build(m):
    box = m.box
    fine = m.detail
    # Retain the slight divergence of the two long party walls.
    plan = [(-10.76, F), (8.897, F), (8.904, 15.278), (-1.34, 15.278),
            (-1.342, 8.851), (-10.754, 8.851)]
    m.prism(plan, 0, 21.4, brick("997363"), cap="e5ded0")
    m.prism([(-1.34, 15.278), (8.904, 15.278), (8.906, 20.592),
             (-1.339, 20.587)], 0, 3.1, brick("886956"), cap="756f69")

    def front(x, z, w, h, depth, paint, start=0):
        assert min(w, h, depth-start) > 0
        box(x, F-(depth+start)/2, z, w, depth-start, h, paint)

    def pane(x, y, z, w, h, paint, direction=-1):
        assert min(w, h) > 0
        d = -direction*w/2
        m.quad((x-d,y,z), (x+d,y,z), (x+d,y,z+h), (x-d,y,z+h), paint)

    front(C, 5.04, 19.65, 15.42, .06, STONE)
    bays = [C+i*2.69 for i in range(-3, 4)]
    floors = [(5.91, 3.18), (10.22, 2.88), (14.24, 2.53), (17.89, 1.92)]
    for row, (z, h) in enumerate(floors):
        front(C, z-.21, 19.64, .11, .125, SHADE, .06)
        for i, x in enumerate(bays):
            day = ("50606a", "46515a", "59676b")[(i+2*row) % 3]
            front(x, z-.05, 1.55, h+.14, .115, DARK, .06)
            pane(x, F-.135, z, 1.41, h, room_window(day, x, F, z))
            front(x, z-.145, 1.99, .145, .33, SHADE, .125)
            if fine:
                for side in (-1, 1):
                    front(x+side*.84, z, .21, h+.075, .185, EDGE, .06)
                    front(x+side*.79, z-.31, .22, .165, .26, EDGE, .125)
                front(x, z+h+.075, 1.89, .155, .205, EDGE, .06)
                front(x, z+h*.51, 1.51, .085, .165, DARK, .115)
                front(x, z, .045, h, .152, IRON, .115)
                if (row, i) in ((2, 0), (0, 5), (1, 4)):
                    front(x, z+.02, .69, .46, .61, CREAM, .13)
                    front(x, z+.075, .57, .345, .63, SLATE, .61)

    # Scored corner blocks and the strip beside the escape.
    for x in (-10.45, -2.275, 8.59):
        if fine:
            for i in range(34):
                front(x, 5.14+.45*i, .49, .397, .204, "cbae90", .06)
        else:
            front(x, 5.14, .49, 15.29, .18, EDGE, .06)

    for z, h, d, paint in [(20.32,.14,.29,EDGE), (20.46,.62,.35,SLATE),
                           (21.08,.24,.79,DARK), (21.32,.17,.91,IRON),
                           (21.49,.35,.26,SHADE)]:
        front(C, z, 19.64, h, d, paint)
    for i in range(28 if fine else 14):
        x = C+(i+.5)*( .7 if fine else 1.4)-9.8
        front(x, 20.71, .25, .37, .705, EDGE, .35)
        if fine:
            front(x, 20.54, .19, .17, .52, SHADE, .35)

    # Two shopfronts flank the transomed lobby. Paired door leaves at each entry.
    front(C, 4.29, 19.64, .58, .47, IRON)
    front(C, 4.87, 19.65, .17, .68, SLATE)
    if fine:
        for i in range(42):
            front(C+(i-20.5)*.46, 4.735, .14, .135, .59, CREAM, .47)
    for i, x in enumerate(bays):
        door = i in (1, 3, 5)
        sill = .46 if door else 1.18
        front(x, .01, 2.68, 4.28, .10, IRON)
        pane(x, F-.125, sill, 2.38, 3.37-sill, glass("374650"))
        pane(x, F-.125, 3.49, 2.38, .73, glass("495458"))
        front(x, 3.37, 2.42, .12, .205, DARK, .1)
        if door:
            front(x, .46, .1, 3.83, .21, DARK, .1)
            if fine:
                for s in (-1, 1):
                    front(x+s*.19, 1.34, .048, .54, .245, EDGE, .115)
        if fine and not door:
            front(x, .58, 1.98, .46, .155, SLATE, .1)
            front(x, 1.1, 2.42, .08, .24, IRON, .1)
    for i in range(8):
        x = C+(i-3.5)*2.69
        front(x, 0, .50, .79, .59, IRON)
        if i in (0, 3, 7):
            front(x, .79, .405, 3.21, .53, IRON)
        else:
            m.column(x, F-.305, .79, .217, 3.21, IRON, 10 if fine else 6, upper=.17)
        front(x, 4, .54, .29, .59, IRON)
        if fine:
            front(x, .79, .48, .105, .575, CREAM)
            front(x, 3.89, .47, .11, .56, IRON)
            for s in (-1, 1):
                front(x+s*.155, 4.09, .105, .16, .65, CREAM, .59)
    for i in (1, 3, 5):
        for j in range(3):
            front(bays[i], j*.15, 2.18, .15, 1.33-.3*j, SLATE, .1)

    # Pale open iron stairs, with narrow landings and a drop ladder at the right.
    left, right = -4.81, 1.04
    for i, (z, _) in enumerate(floors):
        b = z-.19
        front((left+right)/2, b, right-left, .135, 1.56, IRON, .09)
        front((left+right)/2, b+1.02, right-left, .075, 1.56, CREAM, 1.48)
        count = 25 if fine else 6
        for j in range(count+1):
            x = left+.04+(right-left-.08)*j/count
            front(x, b+.135, .054, .885, 1.55, CREAM, 1.49)
        for x in (left+.04, right-.04):
            front(x, b+1.02, .074, .075, 1.48, CREAM, .09)
        if i == 3:
            continue
        rise = floors[i+1][0]-z
        for d in (.63, 1.36):
            m.beam((-3.94,F-d,b+.09), (.35,F-d,b+rise+.05), .092, CREAM, 4)
            if fine:
                m.beam((-3.94,F-d,b+1), (.35,F-d,b+rise+.96), .04, CREAM, 4)
                for t in (0, .5, 1):
                    front(-3.94+4.29*t, b+.07+rise*t, .055, .91, d+.03, CREAM, d-.03)
        if fine:
            for k in range(15):
                t = (k+.5)/15
                front(-3.94+4.29*t, b+.06+rise*t, .29, .065, 1.37, IRON, .62)
    if fine:
        for x in (.42, .96):
            front(x, 4.25, .054, 6.81, 1.61, CREAM, 1.555)
        for k in range(19):
            front(.69, 4.36+k*.35, .54, .042, 1.605, CREAM, 1.56)

    # Brick returns to the rear court and the low extension.
    for x0, y, n in [(-9.23, 8.851, 3), (.21, 15.278, 3)]:
        for z, h in floors:
            for i in range(n):
                x = x0+3.17*i
                pane(x, y+.04, z, 1.42, h*.88, room_window("47555c", x, y, z), 1)
                if fine:
                    box(x,y+.09,z-.15,1.66,.21,.15,EDGE)
                    box(x,y+.06,z+h*.43,1.45,.10,.08,DARK)
    for z,h in floors:
        for y in (10.55, 13.62):
            m.quad(*[(-1.38,u,v) for u,v in [(y+.72,z),(y-.72,z),
                    (y-.72,z+h*.88),(y+.72,z+h*.88)]], room_window("50606b",-1.34,y,z))

    for x,y,w,d in [(-10.62,-3.60,.23,24.9),(8.76,-.4,.23,31.34),
                    (-5.99,8.72,9.02,.23),(-1.21,11.94,.23,6.4),
                    (3.77,15.15,9.94,.23)]:
        box(x,y,21.4,w,d,.44,"b5a695")
    box(3.83,17.91,3.1,9.92,4.95,.12,SLATE)
    for x,y,w,d in [(3.45,6.4,7.05,5.15), (5.63,-10.3,2.22,3.16),
                    (-7.7,-12.8,2.24,1.35),(-6.5,-2,1.62,1.09),(-5,4,2.1,1.89)]:
        box(x,y,21.4,w,d,.41,IRON)
        box(x,y,21.81,w-.2,d-.2,.125,glass("778787"))
        if fine:
            for j in range(1,5):
                box(x-w/2+w*j/5,y,21.935,.074,d,.065,CREAM)
    box(-2.15,-11.2,21.4,3.46,4.05,1.62,"90867c")
    box(-2.15,-11.2,23.02,3.64,4.23,.16,SLATE)
    for x,y in [(-2.83,-12),(-1.47,-12),(-2.83,-10.42),(-1.47,-10.42)]:
        box(x,y,23.18,1.12,1.23,.41,IRON)
        if fine:
            m.column(x,y,23.59,.418,.05,DARK,10)
        else:
            box(x,y,23.59,.77,.77,.05,DARK)
