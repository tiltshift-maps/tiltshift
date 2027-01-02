"""Broadway loft with a three-bay metal screen between buff brick piers."""
from art import brick, glass, metal, room_window

PLACE = dict(name="441 Broadway", at=[-74.0014731, 40.72034722],
             group="building", angle=57.08916, replace=[[0, 0, 3, 4]],
             view=[0, -12, 11.4, 20.15, 52, -48], frame=320, detail=52)


def build(m):
    iron = metal("354342")
    raised = metal("576960")
    edge = metal("899687")
    shadow = "252d30"
    stone = "c2aa90"
    cream = "e4ceb0"
    common = brick("946c59")
    roof = "555256"
    box = m.box

    # Local y runs into the block. Preserve the small shear of the party lines.
    def strip(a, b):
        def x(y):
            return -.0042 + .000259 * (y + 15.1015)
        return [(x(a)-3.7016, a), (x(a)+3.7016, a),
                (x(b)+3.7016, b), (x(b)-3.7016, b)]

    m.prism(strip(-14.84, 11.3), 0, 22.52, common, cap=roof)
    m.prism(strip(11.3, 15.1015), 0, 8.1, common, cap="635f5c")
    box(0, -14.92, 0, 7.38, .22, 22.5, shadow)

    def front(x, z, w, h, depth, paint, back=-15.01):
        assert min(w, h, depth) > 0
        box(x, back-depth/2, z, w, depth, h, paint)

    for s in (-1, 1):
        x = s*3.25
        front(x, 0, .88, 5.65, .17, stone)
        front(x, 5.65, .88, 16.58, .10, brick("d6bfa2"))
        front(x, 0, .90, .62, .23, "9c8a79")
        front(x, 21.13, .76, 1.08, .28, iron)
        if m.detail:
            for dx in (-.22, 0, .22):
                front(x+dx, 21.28, .115, .86, .36, raised)
                front(x+dx, 21, .09, .28, .32, edge)
            front(x, 22.08, .83, .17, .42, edge)

    # Display plinth, flanking doors and a separate four-light transom.
    front(0, .01, 5.62, 5.41, .05, iron)
    for x, width in [(-2.17, 1.12), (0, 3.05), (2.17, 1.12)]:
        front(x, .34 if not x else .12, width, 3.1 if not x else 3.32,
              .115 if not x else .074, room_window("42616a", x, -15, 1.7))
        if x and m.detail:
            front(x+.32, 1, .055, .81, .18, "bfac88")
    for i in range(4):
        front((i-1.5)*1.38, 3.86, 1.29, .83, .09, glass("57727a"))
    front(0, 3.46, 5.75, .39, .4, metal("424149"))
    front(0, 4.73, 5.82, .75, .43, metal("393942"))
    front(0, 5.52, 7.36, .28, .39, stone)
    front(0, 5.8, 7.39, .12, .47, cream)
    if m.detail:
        for i in range(15):
            front((i-7)*.49, 5.34, .16, .18, .34, stone)
        for x in (-1.57, 1.57):
            front(x, .05, .08, 3.4, .17, iron)

    # Each opening is one room behind applied sash and a stepped iron surround.
    for x in (-2.79, -.93, .93, 2.79):
        front(x, 5.92, .14, 16.22, .19, iron)
        if m.detail:
            front(x, 5.95, .055, 16.12, .23, raised)
    for j, (z, top) in enumerate(((5.92, 9.41), (10.57, 13.61),
                                    (14.73, 17.46), (18.55, 21.19))):
        for i, x in enumerate((-1.86, 0, 1.86)):
            h = top-z
            tint = ("68818a", "506875", "839399")[(i+2*j) % 3]
            front(x, z, 1.72, h, .062, room_window(tint, x, -13.5, z))
            front(x, z+h*.73, 1.73, .055, .10, iron)
            if m.detail:
                front(x, z+h*.23, 1.73, .05, .11, iron)
                for dx in (-.43, .43):
                    front(x+dx, z, .045, h, .095, iron)
            end = (10.57, 14.73, 18.55, 22.14)[j]
            front(x, top, 1.76, end-top, .12, iron)
            front(x, top+.22, 1.48, end-top-.45, .15, raised)
            if m.detail:
                front(x, top+.29, 1.34, end-top-.59, .165, metal("48584f"))
        for level in (top, end-.13):
            front(0, level, 5.75, .13, .26, raised)
            if m.detail:
                front(0, level+.08, 5.77, .045, .29, edge)
        if m.detail:
            for x in (-2.79, -.93, .93, 2.79):
                front(x, top-.17, .23, .17, .24, iron)
                front(x, top-.095, .28, .06, .28, raised)

    # Broad bracketed crown with a toothed lower fillet.
    for z, h, d, paint in [(22.25, .17, .37, raised), (22.42, .54, .29, iron),
                           (22.96, .16, .68, raised), (23.12, .12, .76, edge),
                           (23.24, .17, .72, iron)]:
        front(0, z, 7.38, h, d+.36, paint, -14.65)
    for i in range(13):
        x = (i-6)*.56
        front(x, 22.51, .2, .45, .58, raised)
        if m.detail:
            front(x, 22.83, .25, .13, .64, edge)
    if m.detail:
        for i in range(34):
            front((i-16.5)*.21, 22.14, .10, .11, .33, raised)

    for z in (9.05, 13.15, 17.26):
        for x in (-2.29, 0, 2.29):
            box(x, 11.33, z, 1.24, .09, 2.45, room_window("485863", x, 11.2, z))
            box(x, 11.39, z-.13, 1.49, .23, .13, stone)
            if m.detail:
                box(x, 11.38, z, .07, .07, 2.45, iron)
                box(x, 11.39, z+1.29, 1.25, .09, .07, iron)
                box(x, 11.34, z+2.45, 1.5, .14, .21, stone)

    for x in (-3.59, 3.59):
        box(x, -1.98, 22.52, .18, 26.5, .35, "90837a")
        box(x, 13.2, 8.1, .18, 3.79, .27, "87776b")
    box(0, 11.17, 22.52, 6.99, .21, .36, stone)
    box(0, 15, 8.1, 6.99, .17, .25, stone)
    for x in (-1.28, 1.28):
        box(x, -1.6, 22.52, 1.95, 2.18, .29, "85817a")
        box(x, -1.6, 22.81, 1.74, 1.97, .08, glass("48616a"))
        if m.detail:
            box(x, -1.6, 22.89, .07, 2, .05, edge)
    box(-1.9, 9.4, 22.52, 2.52, 2.84, 2.14, brick("866f63"))
    box(-1.9, 9.4, 24.66, 2.69, 3, .14, "a29c92")
    for x, y in [(i*1.21, 6.98) for i in range(-2, 3)] + [(2, -10), (1, -10.6)]:
        box(x, y, 22.52, .94, .91, .19, shadow)
        box(x, y, 22.71, .84, .8, .56, "beb9a9")
        if m.detail:
            m.column(x, y, 23.27, .3, .065, iron, 10)
