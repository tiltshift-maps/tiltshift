"""Livingston Street shop and upper studio. Local south is the storefront."""
from art import brick, metal, glass, window

PLACE = dict(name="293 Livingston Street", at=[-73.98182462, 40.68842983],
             angle=-26.97, group="building", replace=[[0, 0, 2, 2]],
             frame=420, view=[0, -18.4, 4.05, 21.38, 56, -18])

F = -18.945
W = 3.143


def build(m):
    buff = brick("b88a69")
    red = brick("985744")
    coping = "c6ad94"
    frame = metal("dfc9a8")
    steel = metal("adb0aa")
    iron = metal("504743")

    # Full-depth single floor, with the upper studio stopping at the roof step.
    def block(start, end, z, top, paint, roof):
        m.box(0, (start+end)/2, z, 2*W, end-start, top-z, paint,
              top=roof, bottom=False)

    block(F, -F, 0, 4.96, buff, "aba69c")
    block(F, 5.64, 4.96, 7.7, buff, "ded9cb")
    block(F, F+.29, 7.7, 8.23, buff, coping)
    block(F, F+.31, 8.23, 8.3, coping, coping)
    block(-F-.2, -F, 4.96, 5.2, red, coping)
    for sign in (-1, 1):
        for a, b, h, top in ((F+.29, 5.64, 7.7, 8.04),
                              (5.64, -F-.2, 4.96, 5.2)):
            m.box(sign*(W-.095), (a+b)/2, h, .19, b-a, top-h,
                  red, top=coping, bottom=False)

    # Low roof flashings, rear plant and a short vent line along the east edge.
    m.box(0, 5.85, 4.96, 5.62, .42, .29, metal("88877e"))
    for x, y in [(-1.65, 16.8), (1.26, 17.3)]:
        m.box(x, y, 4.96, 1.52, 1.96, .16, iron)
        m.box(x, y, 5.12, 1.37, 1.82, .82, metal("969b96"), top="c6c6bb")
        if m.detail:
            m.column(x, y, 5.94, .51, .07, iron, 12)
            for i in range(-3, 4):
                m.box(x+i*.12, y, 6.01, .045, .95-abs(i)*.09, .035, steel)
    for y in (-14.8, -13.35, -12.1):
        m.column(2.38, y, 7.7, .135, .38, iron, 8)
        m.column(2.38, y, 8.08, .19, .09, steel, 8)
    if m.detail:
        for y in (-11, -7, -3, 1, 4):
            m.box(0, y, 7.7, 5.84, .052, .026, "bfbcb1")

    def front(x, z, width, height, paint, out, depth=.07):
        assert min(width, height, depth) > 0
        m.box(x, F-out+depth/2, z, width, depth, height, paint)

    # Upper ribbon with two picture lights between narrow operable sashes.
    front(0, 4.42, 5.22, 1.98, iron, .055)
    front(0, 6.4, 5.29, .16, coping, .14, .15)
    for s in (-1, 1):
        front(2.51*s, 4.47, .17, 1.93, coping, .135, .14)
    edges = [-2.39, -1.56, .03, 1.55, 2.39]
    for i, (a, b) in enumerate(zip(edges, edges[1:])):
        x = (a+b)/2
        pane = window("688695") if i == 1 else glass("4e7183")
        front(x, 4.6, b-a-.06, 1.73, pane, .095)
        if i in (0, 3):
            for z in ([5.02, 5.45, 5.88] if m.detail else [5.45]):
                front(x, z, b-a-.055, .055, frame, .148)
    for x in edges:
        front(x, 4.55, .065, 1.85, frame, .154, .11)
    for z in (4.51, 6.33):
        front(0, z, 4.86, .07, frame, .17, .08)
    for z, w in [(6.57, 5.35), (7.63, 6.22)]:
        front(0, z, w, .42, red, .035, .06)
        if m.detail:
            for i in range(-8, 9):
                front(i*.29, z+.08*(1+(i*7)%4), .24, .065,
                      buff, .067, .05)
    if m.detail:
        for z in (6.41, 6.47, 6.53):
            front(0, z, 5.3, .032, frame, .19, .07)
        for s in (-1, 1):
            front(s*2.47, 4.57, .045, 1.82, frame, .19)

    # Separate stair door at left, shop double doors right of centre.
    front(0, .02, 5.97, 4.22, iron, .045)
    edges = [-2.6, -1.64, -.32, .63, 1.58, 2.68]
    for i, (a, b) in enumerate(zip(edges, edges[1:])):
        pane = window("53727b") if i == 4 else glass("304c54")
        front((a+b)/2, .14, b-a-.074, 2.55, pane, .092)
    for x in edges:
        front(x, .07, .075, 2.72, steel, .153, .12)
    for z in (.055, 2.69):
        front(.04, z, 5.38, .086, steel, .172, .09)
    for s in (-1, 1):
        front(s*2.84, .02, .235, 3.85, metal("8b837e"), .19, .19)
        if m.detail:
            front(s*2.83, .06, .037, 2.74, "a44232", .225)
    front(0, 2.78, 5.58, 1.21, metal("92877c"), .207, .18)
    if m.detail:
        for i in range(13):
            front(0, 2.8+i*.086, 5.54, .037, steel, .242)
        for x in (-1.8, .53, .73):
            front(x, 1.08, .04, .36, steel, .213, .15)
        front(-2.12, 2.46, .88, .055, steel, .16, .09)

    # Folded yellow fabric with closed tapered cheeks and a straight valance.
    y = F-1.04
    for s in (-1, 1):
        x = s*3.09
        m.quad((x,y,3.74), (x,F,3.74), (x,F,4.59), (x,y,4.03), "dda022")
    m.quad((-3.09,y,4.03), (3.09,y,4.03), (3.09,F,4.59),
           (-3.09,F,4.59), "ffca16")
    front(0, 3.74, 6.18, .29, "f5b614", 1.04, .08)
    m.quad((-3.09,F,3.74), (3.09,F,3.74), (3.09,y+.08,3.74),
           (-3.09,y+.08,3.74), "b98121")
