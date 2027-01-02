"""Selldorf's West 22nd Street gallery. Local +Y faces the street."""
from art import ashlar, clear_glass, glass, metal, room_window, standing_seam

PLACE = dict(name="Hauser & Wirth New York, 22nd Street",
             at=[-74.0067289, 40.74765402], angle=-29, group="building",
             view=[0, 7, 15, 19.63, 39, -161], frame=454,
             detail=52, replace=[[0, 0, 3, 3]])

W, E, FRONT = -11.54, 11.63, 15.22
BACK, DECK = -8.2, 6.55
BLOCK = ashlar("817b76")
ZINC = metal("777575")
IRON = metal("353439")
COPING = metal("aba6a0")


def build(m):
    # Full site on the first floor, then a skylit rear terrace.
    m.prism([(W, -15.27), (E, -15.24), (E, 14.8), (W, 14.8)],
            0, DECK, BLOCK, cap="bbb8b2")
    m.box(.045, 3.3, DECK, E-W, 23, 30.6-DECK, BLOCK,
          top="d6d3c9", bottom=False)
    front = m.wall((E, FRONT), (W, FRONT))

    # Stations increase from the loading end to the western party wall.
    # Build the masonry between openings, leaving real deep reveals.
    def course(a, b, z, h):
        assert b > a and h > 0
        front.box((a+b)/2, z, b-a, .42, h, BLOCK, -.21)

    def row(z, h, holes):
        edge = 0
        for a, b in holes:
            course(edge, a, z, h)
            edge = b
        course(edge, E-W, z, h)

    def glazing(a, b, z, h, count=1):
        width = b-a
        step = (width-.12)/count
        assert step > .11 and h > .22
        front.panel((a+b)/2, z, width, h, IRON, -.37)
        for i in range(count):
            s = a+.06+(i+.5)*step
            pane = room_window("365474" if z > 12 else "50616a", *front.pt(s, z))
            front.panel(s, z+.10, step-.09, h-.20, pane, -.32)
            if i and m.detail:
                front.box(s-step/2, z+.05, .078, .17, h-.10, IRON, -.30)
        if z:
            front.box((a+b)/2, z, width, .61, .085, IRON, -.11)
        if m.detail:
            front.box((a+b)/2, z+h-.09, width, .29, .09, IRON, -.26)
            for s in (a+.04, b-.04):
                front.box(s, z+.1, .08, .27, h-.19, IRON, -.27)

    row(0, 3.7, [(.8, 2.05), (3.1, 20), (21.1, 22.38)])
    row(3.7, 1.3, [(3.1, 20)])
    for s in (1.425, 21.74):
        front.panel(s, 0, 1.27 if s > 20 else 1.24, 3.7, IRON, -.35)
        front.panel(s, .06, 1.13, 3.52, metal("565052"), -.30)
        if m.detail:
            front.box(s-.42, .95, .05, .18, .32, IRON, -.25)
    glazing(13.65, 20, 0, 5, 4)
    glazing(8.45, 10.72, 0, 3.76, 2)
    front.panel(4.78, 0, 3.36, 3.76, metal("554f50"), -.33)
    for a, b, z, h in [(3.1, 13.65, 3.76, 1.24), (6.46, 8.45, 0, 3.76),
                       (10.72, 13.65, 0, 3.76)]:
        front.box((a+b)/2, z, b-a, .32, h, ZINC, -.25)
        if m.detail:
            for i in range(1, round(h/.55)):
                front.panel((a+b)/2, z+i*.55, b-a, .055, metal("535052"), -.045)
    if m.detail:
        for s in (9.42, 9.75):
            front.box(s, .86, .05, .24, 1.3, COPING, -.22)
        for i in range(1, 12):
            front.panel(4.78, i*.31, 3.34, .05, IRON, -.29)

    course(0, E-W, 5, 3)
    row(8, 1.42, [(8.5, 20)])
    row(9.42, 2.45, [(3.1, 4.55), (8.5, 20)])
    glazing(3.1, 4.55, 9.42, 2.45)
    glazing(8.5, 20, 8, 3.87, 7)
    front.panel(14.25, 8.08, 11.5, 1.04, clear_glass("afc8d1"), -.04)
    if m.detail:
        for i in range(1, 6):
            front.panel(8.5+i*11.5/6, 8.08, .035, 1.04, COPING, -.01)

    bays = [(s, s+1.45) for s in (3.1, 8.5, 11.01, 13.52, 16.03, 18.55)]
    edge = 11.87
    for z, h, openings in [(14.35, 2.65, bays), (19.6, 2.65, bays),
                           (24.3, 3.22, [(16.82, 20)])]:
        course(0, E-W, edge, z-edge)
        row(z, h, openings)
        for a, b in openings:
            glazing(a, b, z, h)
        edge = z+h
    course(0, E-W, edge, 30.6-edge)
    rear = m.wall((W, BACK), (E, BACK))
    for z in (8.2, 14.35, 19.6):
        for s in (4, 6.7, 9.4, 12.1, 14.8, 19.2):
            rear.panel(s, z, 1.78, 2.66, IRON)
            rear.panel(s, z+.1, 1.58, 2.46, room_window("415c6c", *rear.pt(s, z)), .09)
            if m.detail:
                rear.box(s, z, 1.86, .27, .09, ZINC)

    # Rear light and low perimeter curb.
    m.box(.04, -15.11, DECK, 23.08, .22, .49, ZINC)
    for x in (-11.4, 11.49):
        m.box(x, -11.6, DECK, .2, 6.8, .49, ZINC)
    hatch(m, -2, -11.48, DECK, 10, 3.4, 6)
    m.box(.045, 15.09, 30.6, E-W, .52, .22, COPING)
    m.box(.045, -8.03, 30.6, E-W, .34, .53, COPING)
    for x in (-11.38, 11.47):
        m.box(x, 3.48, 30.6, .32, 22.7, .53, COPING)
    # Two roof zones, a high lantern and the eastern plant enclosure.
    m.box(-5.78, 3.62, 30.6, 8.72, 17.5, .66, glass("4c6270"))
    m.box(-5.78, 3.62, 31.26, 9, 17.78, .31, ZINC, top="eee9db")
    if m.detail:
        for side in (-10.14, -1.42):
            for i in range(11):
                m.box(side, -4.7+i*1.66, 30.6, .11, .095, .66, ZINC)
    hatch(m, -4.96, 7.63, 31.57, 3.94, 6.5, 2)
    m.box(5.56, 3.32, 30.6, 10.62, 20.6, .21, IRON)
    for y in (-5.26, 11.92):
        m.box(5.56, y, 30.81, 10.15, 3.23, 1.65, standing_seam("aaaca4"))
    m.box(1.45, 1.29, 30.81, 1.75, 8.85, 1.1, ZINC, top="596165")
    for x in (5.1, 8.6):
        m.box(x, -.52, 30.81, 2.45, 5.3, 1.24, metal("bcbab1"))
        for y in (-1.83, .74):
            m.column(x, y, 32.05, .85, .14, IRON, 12)
            if m.detail:
                for i in range(5):
                    m.box(x, y+.25*(i-2), 32.19, 1.28, .09, .06, ZINC)
    if m.detail:
        for i in range(22):
            m.box(1.45, -2.8+i*.39, 31.91, 1.73, .09, .08, COPING)

    x, y = 7.48, 6.27
    n = 24 if m.detail else 12
    m.column(x, y, 30.81, 2.13, 1.08, IRON, n)
    m.column(x, y, 31.89, 2.13, 4.47, "997556", n)
    m.column(x, y, 36.36, 2.13, .89, metal("947863"), n, upper=.12)
    if m.detail:
        for i in range(7):
            z = 32.04+i*.68
            m.lathe(x, y, [(2.13, z), (2.18, z+.03), (2.18, z+.08), (2.13, z+.11)], IRON, n)


def hatch(m, x, y, z, w, d, panes):
    m.box(x, y, z, w, d, .37, ZINC)
    m.box(x, y, z+.37, w-.24, d-.24, .13, glass("7398b7"))
    for i in range(1, panes):
        m.box(x-w/2+i*w/panes, y, z+.5, .09, d-.24, .065, COPING)
    if m.detail:
        for end in (-1, 1):
            m.box(x, y+end*(d/2-.09), z+.37, w, .14, .2, COPING)
