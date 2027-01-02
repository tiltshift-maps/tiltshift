"""The two-depth shop between the West 27th Street galleries."""
from art import brick, glass, metal, window

PLACE = dict(name="513 West 27th Street", group="building",
             at=[-74.0030168, 40.75075627], angle=-28.4,
             replace=[[0, 0, 1, 1]], view=[0, -12.7, 5.5, 21.48, 34, 39],
             frame=320)

buff = brick("d8bf92")
common = brick("976453")
steel = metal("393738")
zinc = metal("aaa69b")
roof = "534e51"
trim = metal("a49c86")


def build(m):
    # Side lines interpolate the two neighboring tile commands. The inset
    # behind the buff face provides the window reveals.
    a, b = (-3.495, -14.95), (3.605, -14.969)
    c, d = (3.58, -.47), (-3.566, -.47)
    e, f = (3.554, 14.545), (-3.637, 14.726)
    w = m.wall(a, b)
    L = w.length
    m.prism([w.xy(0, -.18), w.xy(L, -.18), c, d], 0, 8.15, common, roof)
    m.prism([d, c, e, f], 0, 4.60, common, roof)

    def face(x, z, width, height, color, depth=.18, front=0):
        assert min(width, height, depth) > 0
        w.box(x, z, width, depth, height, color, front-depth/2)

    # Three street openings. The garage has four lights across each leaf.
    for x1, x2, h in [(0, .34, 3.48), (3.92, 4.12, 3.48),
                      (5.21, 5.69, 3.48), (6.65, L, 3.48)]:
        face((x1+x2)/2, 0, x2-x1, h, buff)
    face(4.665, 2.44, 1.09, 1.04, buff)
    face(6.17, 2.44, .96, 1.04, buff)
    face(L/2, 3.48, L, 1.48, buff)
    face(2.13, .02, 3.58, 3.46, steel, .10, -.08)
    for i in range(4):
        x = .82 + i*.87
        pane = window("887361") if i == 2 else glass("47565b")
        for j in range(6):
            face(x, .17+j*.536, .812, .47, pane, .04, -.04)
    if m.detail:
        for j in range(7):
            face(2.13, .106+j*.536, 3.5, .049, zinc, .11, .03)
        for i in range(5):
            face(.385+i*.87, .12, .037, 3.23, trim, .085, .005)
        face(2.13, 3.355, 3.54, .09, steel, .22, .045)

    # Narrow glazed restaurant door, then a separate green upstairs door.
    face(4.665, 0, 1.09, 2.44, steel, .12, -.06)
    face(4.665, .19, .91, 2.1, glass("785947"), .045, -.015)
    face(6.17, 0, .96, 2.44, "24675b", .105, -.075)
    if m.detail:
        for x in (4.33, 5.98):
            face(x, .88, .048, .44, zinc, .145, .066)
        face(6.17, .4, .42, .065, trim, .12, .045)
        face(6.17, 1.98, .73, .34, glass("617776"), .06, -.015)
        face(5.55, 1.39, .115, .23, steel, .075, .075)
        face(6.12, 2.99, 1.59, .59, "e3dcc8", .066, .066)
        face(5.395, 3.69, .095, .14, steel, .27, .27)
        face(5.395, 3.58, .26, .115, metal("c6b384"), .22, .35)

    # Projecting winter vestibule with a faceted fabric hood.
    x0, x1 = 4.01, 5.34
    cloth = "373338"
    face(4.675, 0, 1.33, .87, cloth, 1.37, 1.37)
    for x in (x0+.03, x1-.03):
        face(x, .87, .06, 1.37, glass("615751"), 1.37, 1.37)
    for x in (4.36, 4.99):
        face(x, .87, .61, 1.37, glass("655e59"), .055, 1.35)
    for x in (4.04, 4.675, 5.31):
        face(x, 0, .043, 2.25, trim, .09, 1.39)
    hood = [w.xy(x0, 1.415), w.xy(x1, 1.415), w.xy(x1), w.xy(x0)]
    m.prism(hood, 2.22, 2.58, cloth, False, bottom=True)
    for y, z, top in [(1.415, 2.58, 2.82), (1.29, 2.82, 2.97)]:
        end = 1.29 if y > 1.3 else 1.05
        m.prism([w.xy(x0, y), w.xy(x1, y), *hood[2:]], z, top, cloth,
                top == 2.97 and cloth, [w.xy(x0, end), w.xy(x1, end), *hood[2:]])

    face(2.13, 3.64, 3.92, .24, "915333", .64, .64)
    face(2.13, 3.55, 3.94, .09, steel, .65, .65)
    if m.detail:
        for x in (.33, 3.87):
            m.beam(w.pt(x, 3.85, .58), w.pt(x, 4.23), .024, steel)

    # Deep punched windows, off-white sills and soldier courses.
    edge = 0
    for i, x in enumerate((.76, 2.59, 4.39, 6.25)):
        face((edge+x-.44)/2, 4.96, x-.44-edge, 1.77, buff)
        edge = x+.44
        face(x, 4.96, .88, 1.77, steel, .055, -.125)
        pane = window("857365") if i == 1 else glass(("475460","", "67605b","53606a")[i])
        face(x, 5.03, .76, 1.64, pane, .045, -.08)
        face(x, 4.91, .98, .085, trim, .24, .075)
        face(x, 5.4, .81, .065, steel, .092, -.025)
        if m.detail:
            for j in range(2):
                face(x-.411+j*.822, 5.01, .044, 1.69, trim, .088, -.037)
            if i < 2:
                face(x, 5.014, .65, .335, zinc, .38, .29)
                for j in range(4):
                    face(x, 5.07+.065*j, .53, .031, steel, .026, .316)
    face((edge+L)/2, 4.96, L-edge, 1.77, buff)
    face(L/2, 6.73, L, 1.78, buff)
    for z in (3.94, 6.73, 8.23):
        face(L/2, z, L, .176, "c7aa7c", .026, .026)
        if m.detail:
            for j in range(71):
                face(.05+j*.1, z, .078, .176, "e0c99e", .023, .049)
    face(L/2, 8.51, L, .074, trim, .27, .05)

    # Low parapets along the step and both tar roofs.
    for ring, z, h in [([w.xy(L, -.18), c, d, w.xy(0, -.18)], 8.15, .32),
                       ([c, e, f, d], 4.6, .25)]:
        for p, q in zip(ring, ring[1:]):
            side = m.wall(p, q)
            side.box(side.length/2, z, side.length, .16, h, common, -.08)
            if m.detail:
                side.box(side.length/2, z+h, side.length, .18, .045, "bf9277", -.096)

    # Roof hatch, vent cap and a pair of package units on the lower wing.
    m.box(-1.94, -2.8, 8.15, 1.16, 2.08, .2, steel)
    m.box(-1.94, -2.8, 8.35, 1.23, 2.14, .1, "c2b8a5")
    m.column(-2.56, -12.89, 8.15, .19, .39, zinc, 8)
    m.column(-2.56, -12.89, 8.54, .31, .12, trim, 8, upper=.18)
    for x in (-1.72, .34):
        m.box(x, 4.1, 4.6, 1.38, 2.7, .28, steel)
        m.box(x, 4.1, 4.88, 1.56, 2.81, 1.12, zinc)
        for y in (3.48, 4.67):
            m.column(x, y, 6, .5, .066, steel, 12)
            if m.detail:
                m.column(x, y, 6.066, .11, .06, trim, 8)
                for j in range(-2, 3):
                    m.box(x, y+j*.145, 6.066, .93-.06*j*j, .029, .025, trim)
    m.box(2.08, 4.5, 4.60, .83, 1.77, .82, trim)
    m.box(-2.14, 11.89, 4.60, 1.31, 3.15, .54, zinc)
    if m.detail:
        for y in (10.86, 11.83, 12.8):
            m.box(-2.14, y, 5.14, 1.34, .071, .049, steel)
