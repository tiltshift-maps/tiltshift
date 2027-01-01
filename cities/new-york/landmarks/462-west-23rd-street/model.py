"""Gerardus Boyce House. Local north faces West 23rd Street."""
from math import sin, cos, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="Gerardus Boyce House", at=[-74.00382773261, 40.747307793495],
             angle=-29.063145, group="building", replace=[[0, 0, 2, 2]],
             view=[0, 5, 11.6, 20.32, 38, -170], frame=365, detail=54)

iron = metal("302c30")
sash = "302628"
stone = "ac7660"
trim = "c48c70"
shade = "835548"
deck = "ae9579"


def build(m):
    box = m.box
    # Simplify the collinear vertices and retain the slight skew.
    ring = [(-3.363, -8.599), (3.361, -8.599), (3.363, 8.599), (-3.361, 8.599)]
    m.prism(ring, 0, 19.6, brick("936451"), cap=deck)
    box(0, 5.80, 19.6, 6.72, 5.59, .30, deck, bottom=False)
    box(0, 8.61, 0, 6.72, .06, 18.32, stone)
    box(0, 8.61, 18.32, 6.72, .06, 1.58, iron)

    def front(x, z, w, h, out, paint):
        box(x, 8.63+out/2, z, w, out, h, paint)

    # Architraves built as nested curved ribbons with returned upper edges.
    def opening(x, z, width, height, rise, former=False, base=False):
        r = width/2
        spring = z+height-rise
        pane = room_window("557181", x, 8.6, z)
        front(x, z, width+.11, spring-z, .086, sash)
        front(x, z+.07, width, spring-z-.07, .122, pane)
        count = (12 if former else 6) if m.detail else 4
        arc = [(cos(i*pi/count), sin(i*pi/count)) for i in range(count+1)]

        def band(inner, outer, depth, paint, cap=False):
            def p(i, d):
                a, b = arc[i]
                return x+(r+d)*a, 8.63+depth, spring+(rise+d)*b
            for i in range(count):
                a, b = p(i, outer), p(i+1, outer)
                m.quad(a, p(i, inner), p(i+1, inner), b, paint)
                if cap:
                    m.quad(a, b, (b[0], 8.63, b[2]), (a[0], 8.63, a[2]), trim)

        for i in range(count):
            a, b = arc[i], arc[i+1]
            m.tri((x, 8.752, spring), (x+r*b[0], 8.752, spring+rise*b[1]),
                  (x+r*a[0], 8.752, spring+rise*a[1]), pane)
        band(0, .06, .13, sash)
        if not base:
            band(.06, .21, .18, trim, True)
            if m.detail:
                band(.08, .114, .214, shade)
                band(.17, .24, .266, stone, True)
                if former:
                    front(x, spring+rise+.02, .17, .29, .30, trim)
            for side in [-1, 1]:
                u = x+side*(r+.13)
                front(u, z, .15, spring-z, .18, trim)
                if m.detail:
                    front(u+side*.058, z, .042, spring-z, .212, stone)
                    if former:
                        front(u, spring-.09, .27, .11, .29, trim)
                    if z > 7:
                        front(u, z-.25, .17, .17, .2, shade)
        if z > 7 or base:
            front(x, z-.11, width+.50, .13, .268, trim)
        if m.detail:
            divisions = 3 if height > 3 else 2
            for i in range(1, divisions):
                front(x, z+height*i/divisions, width, .069, .168, sash)
            front(x, z+.07, .036, height-.07, .147, sash)
            if base:
                for j in range(-3, 4):
                    front(x+j*.14, z, .032, height-.045, .215, iron)

    # Rusticated garden level, lowered entrance to the viewer's left.
    if m.detail:
        for i in range(1, 7):
            front(0, i*.41, 6.7, .025, .038, shade)
    front(0, 2.81, 6.72, .16, .23, trim)
    front(2.12, .04, 1.72, 2.74, .134, trim)
    front(2.12, .04, 1.38, 2.56, .176, sash)
    front(2.12, 2.28, 1.2, .24, .21, glass("697987"))
    if m.detail:
        front(2.12, .24, 1.08, 1.86, .208, "453337")
        front(1.67, .96, .058, .29, .264, metal("c39d60"))
    for x in [-2.12, 0]:
        opening(x, .56, 1.08, 1.73, .14, base=True)
    for x in [-2.12, 0, 2.12]:
        special = x > 0
        opening(x, 3.12, 1.34 if special else 1.12, 3.64, .67 if special else .23, special)
        for z, h in [(8, 2.32), (11.52, 2.14), (14.99, 1.77)]:
            opening(x, z, 1.08, h, .17)

    box(0, 8.99, 2.968, 6.64, .76, .15, iron)
    box(0, 9.33, 3.92, 6.6, .08, .076, iron)
    for j in range(-15, 16, 1 if m.detail else 3):
        x = j*.216
        box(x, 9.33, 3.118, .047, .05, .802, iron)
        if m.detail:
            box(x, 9.33, 3.68, .081, .085, .107, iron)
            if j % 3 == 0:
                box(x, 8.92, 2.79, .104, .52, .18, iron)

    # Paired cast brackets, frieze and projecting crown.
    for z, h, out in [(17.79, .13, .18), (17.92, .64, .10), (18.56, .23, .39),
                      (18.79, .15, .58), (18.94, .17, .71), (19.11, .79, .14)]:
        front(0, z, 6.72, h, out, iron)
    for j in range(-3, 4):
        for dx in [-.16, .16]:
            x = j*1.02+dx
            front(x, 17.68, .14, .88, .34, iron)
            if m.detail:
                front(x, 18.24, .19, .32, .51, metal("4a4141"))
                front(x, 17.61, .18, .2, .25, iron)
                front(x, 18.42, .22, .14, .59, iron)
    if m.detail:
        for j in range(-14, 15):
            front(j*.226, 18.68, .105, .18, .54, "524448")

    # Narrow private areaway with a break in the iron fence opposite the door.
    for x, w in [(-.97, 4.69), (3.08, .51)]:
        box(x, 10.13, 0, w, .22, .36, shade)
        box(x, 10.13, 1.24, w, .068, .065, iron)
        n = round(w/(.16 if m.detail else .44))
        for j in range(n+1):
            box(x+(w-.043)*(j/n-.5), 10.13, .36, .043, .046, .88, iron)
        box(x, 9.67, 0, w, .62, 1.43, "435637")

    # Garden glazing and sunroom. Keep the room selection independent of LOD.
    def lights(y, z, h, n, span):
        for j in range(n):
            x = (j-(n-1)/2)*6/n
            box(x, y, z, span, .12, h, sash)
            box(x, y+(.058 if y > 0 else -.058), z+.09, span-.16, .094,
                h-.18, room_window("506a78", x, y, z))
            if m.detail:
                box(x, y, z+h*.58, span, .28, .075, iron)
    lights(-8.63, .28, 6.77, 5, 1.2)
    for z in [7.88, 11.45, 14.87]:
        lights(-8.63, z, 2.32, 3, 1.28)
    box(0, -1.18, 19.6, 6.70, 8.38, 2.77, "827668")
    box(0, -1.18, 22.37, 6.72, 8.42, .12, "cbb699")
    for y in [3.04, -5.40]:
        lights(y, 19.96, 2.30, 4, 1.5)
    box(1.09, .25, 22.49, 2.73, 3.05, .055, iron)
    box(1.09, .25, 22.543, 2.53, 2.86, .034, glass("344754"))
    if m.detail:
        box(1.09, .25, 22.54, .07, 2.91, .06, metal("837a6b"))
        box(-2.26, 1.98, 22.49, 1.04, .72, .10, "aa9e8c")
        for x in [-2.5, -2.03]:
            m.column(x, 1.98, 22.59, .18, .01, iron, 8)
    for y, z in [(8.32, 19.9), (-8.32, 19.6)]:
        box(0, y, z, 6.69, .24, .32, "887667")
        box(0, y, z+.94, 6.69, .067, .06, iron)
        for i in range(-5, 6):
            box(i*.66, y, z+.32, .045, .054, .62, iron)
        for side in [-1, 1]:
            box(side*2.92, y-(1.48 if y > 0 else -.93), z, .65, 1.51, .48, "65584c")
            box(side*2.92, y-(1.48 if y > 0 else -.93), z+.48, .61, 1.47, .57, "486040")
