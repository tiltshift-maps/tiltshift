"""328 Bleecker at Christopher, southwest corner."""
from art import brick, glass, metal, room_window, window

PLACE = dict(name="328 Bleecker Street", at=[-74.004406, 40.73327714],
             angle=0, group="building", view=[2, 2, 6.8, 20.48, 56, -148],
             detail=54, replace=[[0, 0, 2, 2]])

A, B = (10.8147, .2489), (8.3622, 5.8135)
C, D = (-10.1572, 2.0648), (-6.0755, -7.1964)
iron = metal("382e30")
umber = "70473d"
sash = "412f2c"
shop = "28252a"


def build(m):
    m.prism([A, B, C, D], 0, 14.46, brick("ad5042"), cap="736d69")
    east, north = m.wall(A, B), m.wall(B, C)

    # A single folded fascia follows both streets, including the obtuse corner.
    def wrap(z, h, d, paint, back=-.035):
        p = east.length
        ring = [east.xy(.04, back), east.xy(.04, d), east.xy(p+.80*d, d),
                north.xy(north.length-.05, d), north.xy(north.length-.05, back),
                east.xy(p+.80*back, back)]
        m.prism(ring, z, z+h, paint, bottom=True)

    wrap(3.80, .22, .18, shop)
    wrap(4.02, .08, .26, iron)
    wrap(13.78, .37, .085, umber)
    wrap(14.15, .13, .22, iron)
    wrap(14.28, .28, .39, "593b34")
    wrap(14.56, .085, .43, metal("977665"))
    if m.detail:
        wrap(14.38, .06, .425, umber, .32)
        wrap(13.76, .06, .14, iron, .025)

    # Painted wood aprons, deep transoms and two separate shopfronts.
    def storefront(w, start, end, panels, paint):
        w.box((start+end)/2, 0, end-start, .14, 3.8, paint, .055)
        for i, (left, right, door, light) in enumerate(panels):
            x, width = (left+right)/2, right-left
            bottom = .43 if door else .91
            pane = window("907b61") if light else glass("425259")
            w.panel(x, bottom, width, 2.95-bottom, pane, .149)
            w.panel(x, 3.04, width, .47, glass("61594d"), .15)
            if door:
                for j in (-1, 1):
                    w.box(x+j*width*.5, 0, .086, .095, 3.54, iron, .158)
                if m.detail:
                    w.box(x+width*.32, .95, .045, .12, .49, metal("bc9763"), .20)
            else:
                w.box(x, .79, width+.07, .16, .11, paint, .17)
                if m.detail:
                    w.panel(x, .19, width-.12, .47, "423538", .144)
            if m.detail:
                w.box(x, 2.95, width+.04, .083, .09, iron, .148)
                w.box(x, 3.53, width+.04, .10, .06, paint, .15)
        w.box((start+end)/2, .03, end-start, .135, .11, iron, .15)

    storefront(east, .02, 6.08, [(.12, 1.41, False, False),
               (1.67, 2.55, True, False), (2.68, 3.56, True, False),
               (3.76, 6., False, True)], shop)
    storefront(north, 0, 10.86, [(.09, 1.94, False, True),
               (5.46, 6.84, False, False), (9.25, 10.48, True, False)], shop)
    storefront(north, 10.86, 18.86, [(11.18, 13.66, False, False),
               (13.94, 14.99, True, False), (15.2, 16.85, False, False),
               (17.36, 18.52, True, False)], "68483b")
    if m.detail:
        for x in (2.13, 5.23, 7.1, 9.04, 10.73, 17.1, 18.72):
            north.box(x, .15, .13, .13, 3.63, iron, .16)

    def awning(w, a, b):
        cloth = "252735"
        def slope(x):
            return w.pt(x, 3.16, 1.05), w.pt(x, 3.83, .105)
        l, u = slope(a)
        r, v = slope(b)
        m.quad(l, r, v, u, cloth)
        m.quad(u, v, r, l, cloth)
        w.box((a+b)/2, 2.87, b-a, .06, .31, cloth, 1.04)
        if m.detail:
            w.panel((a+b)/2, 2.89, b-a, .032, "bdb7aa", 1.085)
            for s in (a+.05, b-.05):
                m.beam(w.pt(s, 3.13, .12), w.pt(s, 3.13, 1.05), .027, iron)

    awning(east, .06, 6.08)
    awning(north, 0, 5.27)
    awning(north, 5.34, 10.81)

    for wall, bays in ((east, [1.02, 3.1, 5.12]),
                       (north, [1.05, 3.51, 5.94, 8.33, 10.67, 12.99, 15.31, 17.68])):
        for level, (z, h) in enumerate(((4.53, 2.55), (8.05, 2.14), (11.23, 2.04))):
            for i, s in enumerate(bays):
                pane = room_window(("55626a", "635d5a", "495762")[i % 3], *wall.pt(s, z))
                wall.panel(s, z-.04, 1.18, h+.09, sash, .027)
                wall.panel(s, z, .984, h, pane, .055)
                wall.panel(s, z+h*(.68 if level == 0 else .5), 1, .075, sash, .083)
                wall.box(s, z-.14, 1.29, .22, .14, umber, .072)
                wall.box(s, z+h+.03, 1.36, .16, .19, "784f42", .047)
                if m.detail:
                    wall.box(s, z+h+.22, 1.46, .21, .061, umber, .077)
                    for dx in (-.54, .54):
                        wall.box(s+dx, z, .085, .121, h, sash, .045)
                    if level:
                        for dx in (-.164, .164):
                            wall.panel(s+dx, z, .033, h, sash, .073)
                        for k in (.25, .75):
                            wall.panel(s, z+k*h, .99, .032, sash, .078)
                if not level and (wall is north or i):
                    wall.box(s, z-.11, .96, .31, .20, "643f35", .245)
                    if m.detail:
                        wall.box(s, z+.09, .86, .21, .105, "526144", .24)
                        wall.box(s, z+.38, 1.01, .045, .044, iron, .33)
                        for k in range(7):
                            wall.box(s+(k-3)*.16, z+.08, .034, .048, .31, iron, .33)
        if m.detail:
            for s in ([2.09, 4.09, 5.91] if wall is east else [.25, 2.24, 6.96, 11.89]):
                wall.box(s, 4.54, .32, .26, .47, metal("80433e"), .12)

    for s, z in [(5.94, 11.22), (12.99, 8.03), (7.1, 4.89), (2.33, 5.23)]:
        north.box(s, z, .73, .46, .39, metal("9e9081"), .21)
        north.panel(s, z+.04, .64, .3, iron, .459)

    # Only the landing ends on this side of the Bleecker party wall.
    for z in (4.27, 7.83, 11.02):
        east.box(.92, z, 1.78, 1.13, .114, iron, .54)
        for s in (.08, 1.75):
            m.beam(east.pt(s, z-.51), east.pt(s, z+.02, .97), .045, iron, 4)
        for k in range(5 if m.detail else 2):
            x = .07+1.7*k/(4 if m.detail else 1)
            east.box(x, z+.1, .045, .044, .94, iron, 1.06)
        east.box(1.77, z+.1, .045, .044, .94, iron, .14)
        east.box(.92, z+1, 1.76, .055, .055, iron, 1.06)
        east.box(1.77, z+1, .054, .94, .055, iron, .60)
        if m.detail:
            for k in range(10):
                east.box(.14+.17*k, z+.104, .034, 1.02, .031, metal("675454"), .53)

    # Low perimeter upstands, pale end flashing and modest vent boxes.
    for w in (m.wall(C, D), m.wall(D, A)):
        w.box(w.length/2, 14.44, w.length-.3, .19, .32, "94776a", -.14)
    for s in (1.16, 16.49):
        north.box(s, 14.455, 1.55, 4.85, .065, "b3aca1", -2.96)
    for s, d in ((2.32, 4.82), (7.55, 6.81), (15.12, 7.42)):
        north.box(s, 14.45, .95, .83, .43, metal("958d83"), -d)
        north.box(s, 14.88, 1.06, .92, .11, "b4afa4", -d)
        m.column(*north.xy(s, -d), 14.985, .27, .043, iron, 10)
