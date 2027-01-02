"""The Livingston, looking into the narrow end of the through lot."""
from art import brick, clear_glass, glass, metal, room_window, warm

PLACE = dict(name="The Livingston", at=[-73.98188934, 40.68848601],
             group="building", angle=-26.97, replace=[[0, 0, 2, 2]],
             view=[1, -6, 31.9, 19.02, 56, 11])

STEEL = metal("30353c")
EDGE = metal("838b90")
BLOCK = brick("656975")
CEMENT = "85868a"
SOFFIT = "c7c2b6"
FRONT = -12.8
EAST = 4.57
DECK = 4.05
STEP = 2.73
ROOF = DECK + 21 * STEP


def build(m):
    def opening(w, s, z, width, height, flip=1, lobby=False):
        assert width > .32 and height > .48
        pane = warm("b99866") if lobby else room_window("56738c", *w.pt(s, z))
        if m.detail:
            w.panel(s, z, width, height, STEEL, .034)
            w.panel(s, z+.075, width-.15, height-.15, pane, .067)
            w.panel(s, z, .072, height, STEEL, .092)
            w.panel(s+flip*width*.24, z+.48, width*.47, .058, STEEL, .094)
            w.box(s, z-.045, width+.12, .145, .062, EDGE, .055)
            w.box(s, z+height, width+.09, .135, .055, STEEL, .05)
        else:
            w.panel(s, z+.075, width-.15, height-.15, pane, .055)

    def guard(a, b, z):
        w = m.wall(a, b)
        span = w.length
        assert span > .5
        w.panel(span/2, z+.04, span, .95, clear_glass("91aebb"), 0)
        if m.detail:
            w.box(span/2, z+.975, span, .058, .055, EDGE)
            for i in range(3):
                w.box(.04+(span-.08)*i/2, z, .048, .052, 1, EDGE)
        else:
            w.panel(span/2, z+.95, span, .07, EDGE, .02)
            for s in (.04, span-.04):
                w.panel(s, z, .075, 1, EDGE, .03)

    # Livingston wing and wider Grove Place head. Allow the Hanover parapet
    # to pass through its own narrow slot just above the second storey.
    def plan(recess, notch=False):
        x, y, back = (-1.38, 2.96, -7.16) if notch else (-1.575, 2.769, -7.36)
        corner = [(1.87, FRONT), (1.87, FRONT+1.76)] if recess else []
        return [(x, FRONT), *corner, (EAST, FRONT+1.76*recess),
                (EAST, 15.87), (-.78, 15.87), (-.78, 14.48),
                (-3.44, 14.48), (-3.44, 15.87), (back, 15.87),
                (back-.211, y-.047), (x, y)]

    m.prism(plan(False), -.45, DECK, BLOCK)
    facade = m.wall((-1.575, FRONT), (EAST, FRONT))
    lobby = m.wall((EAST, 15.87), (-7.36, 15.87))
    for s in (1.29, 3.85, 9.9):
        opening(lobby, s, .28, 2.23, 3.1)
    m.box(-2.11, 14.45, 0, 2.32, .18, 3.4, STEEL)
    opening(facade, 3.08, .04, 3.35, 2.98, lobby=True)
    facade.box(3.08, 3.14, 3.75, .41, .13, STEEL, .15)
    if m.detail:
        facade.panel(3.08, 2.29, 3.36, .11, STEEL, .125)
        for s in (2.06, 4.1):
            facade.panel(s, .04, .105, 2.98, STEEL, .126)

    # Open, sloping steel-and-glass porte cochere with a bare sign frame.
    for x in (-1.425, 4.42):
        m.box(x, -17.41, -.32, .3, 9.22, 4.1, STEEL)
        m.box(x, -21.86, 3.78, .29, .32, 1.55, STEEL)
    for z in (4.4, 5.21):
        m.box(1.5, -21.86, z, 5.62, .12, .09, STEEL)
    m.quad((-1.56, -22, 4.32), (4.56, -22, 3.84),
           (4.56, FRONT, 3.84), (-1.56, FRONT, 4.32), glass("425363"))
    for i in range(6 if m.detail else 2):
        y = -21.91 + i*(1.8 if m.detail else 9)
        m.box(1.5, y, 3.57, 5.69, .18, .21, STEEL)
        m.beam((-1.48, y, 4.32), (4.47, y, 3.85), .09, STEEL, 4)
        if m.detail:
            for x in (-.65, 1.5, 3.65):
                m.column(x, y, 3.52, .067, .06, warm("ffe4b7"), 6)
    m.box(-1.47, -17.41, 3.77, .21, 9.21, .57, STEEL)
    m.box(4.46, -17.41, 3.77, .2, 9.21, .12, STEEL)
    for x in (-.91, 3.4):
        m.box(x, -21.42, 0, .72, .9, .72, "d4cfc3")
        m.box(x, -21.42, .72, .64, .78, .4, "566843")
    m.light(1.5, -20, 2.8, 4, "ffd495")

    terrace = m.wall((1.87, FRONT+1.76), (EAST, FRONT+1.76))
    inset = m.wall((-.78, 14.48), (-3.44, 14.48))
    for i in range(21):
        z = DECK + i*STEP
        cut = i % 3 != 0
        # The two open floors between every enclosed projecting bay.
        m.prism(plan(False), z, z+.18, BLOCK, cap=SOFFIT, bottom=cut)
        lo, hi = z+.18, z+STEP
        at_coping = lo < 7.9 < hi
        if at_coping:
            m.prism(plan(cut), lo, 7.9, CEMENT)
            m.prism(plan(cut, True), 7.9, 8.31, CEMENT, cap=False)
            lo = 8.31
        m.prism(plan(cut), lo, hi, CEMENT, cap=False, bottom=at_coping)
        margin = .20 if at_coping else 0
        facade.panel(1.72+margin/2, z+.18, 3.44-margin, STEP-.18, BLOCK, .015)
        opening(facade, 1.99, z+.35, 1.73, 2.17, -1)
        if cut:
            opening(terrace, 1.32, z+.21, 2.18, 2.27)
            m.column(4.32, FRONT+.24, z+.18, .157, STEP-.18,
                     SOFFIT, 10 if m.detail else 5, cap=False)
            guard((1.87, FRONT+.105), (4.4, FRONT+.105), z+.18)
            guard((4.42, FRONT+.105), (4.42, FRONT+1.76), z+.18)
        else:
            facade.panel(4.785, z+.18, 2.69, STEP-.18, BLOCK, .015)
            opening(facade, 4.64, z+.35, 1.74, 2.17)
        for s in (1.4, 3.93, 9.16, 10.89):
            opening(lobby, s, z+.39, 1.39, 2.12)
        opening(inset, 1.33, z+.21, 2.19, 2.28)
        m.box(-2.11, 15.17, z, 2.66, 1.4, .18, SOFFIT)
        guard((-3.44, 15.77), (-.78, 15.77), z+.18)
        if m.detail:
            side = m.wall((EAST, FRONT+1.76), (EAST, 15.87))
            for s in (5.8, 12.48, 19.35):
                side.panel(s, z+.18, .043, STEP-.18, "656971")

    m.prism(plan(False), ROOF, ROOF+.38, BLOCK, cap="989b99", bottom=True)
    m.box(.15, FRONT-.19, ROOF+.03, 3.46, .62, .84, STEEL)
    # Open plant well, truss ties, air handlers and the lower Grove wing.
    base = ROOF+.38
    for x in (-1.4, 4.39):
        m.box(x, -.45, base, .24, 12.6, 65.53-base, metal("656e76"))
        if m.detail:
            for j in range(12):
                m.box(x, -6.2+j*1.04, base, .31, .075, 65.49-base, EDGE)
    for y in (-6.62, 5.72):
        m.box(1.49, y, base, 5.56, .23, 65.53-base, EDGE)
        if m.detail:
            for j in range(9):
                m.box(1.5, y, base+.27+j*.37, 5.45, .32, .12, STEEL)
    for y in (-4.98, 4.08):
        for sign in (-1, 1):
            m.beam((-1.4, y+sign*1.52, 65.31), (4.39, y-sign*1.52, 65.31), .086, EDGE, 4)
    for x, y, w, d, h in [(1.49, -.9, 3.95, 4.61, 3.1),
                          (-4.1, 5.4, 4.7, 4.3, 1.8), (2, 10.8, 2.4, 6, 1.2)]:
        m.box(x, y, base, w, d, h, "757979", top="b6b9b5")
        for j in (-1, 1):
            m.column(x, y+j*d*.24, base+h, .79, .19, STEEL, 12 if m.detail else 6)
            if m.detail:
                for r in (.59, .41, .22):
                    m.column(x, y+j*d*.24, base+h+.18, r, .04+(.79-r)*.15, EDGE, 12)
