"""Southern half of the paired Greene Street iron front."""
from art import brick, glass, metal, room_window

PLACE = dict(name="37–39 Greene Street", group="building",
             at=[-74.00219828, 40.72198541], angle=56.89627,
             view=[0, -12.5, 13, 20.32, 35, -51], frame=335, replace=[[0, 0, 2, 2]])

PLAN = [(-6.264, -12.816), (6.259, -12.816), (6.265, 12.816), (-6.258, 12.816)]
IRON = metal("5d805f")
EDGE = metal("88a183")
SHADE = "375646"
SASH = metal("193c38")
RAIL = metal("486453")
BRICK = brick("9b6555")
BAYS = [-4.22, -1.98, .26, 2.50, 4.74]
LEVELS = [0, 5.92, 10.97, 15.35, 19.38, 23.03, 26.37]


def panel(m, x, y, z, w, h, paint):
    assert w > 0 and h > 0
    a, b = x-w/2, x+w/2
    m.quad((a, y, z), (b, y, z), (b, y, z+h), (a, y, z+h), paint)


def escape(m):
    # Rounded ends on a narrow gallery with the hanging ladder to its right.
    outline = [(-4.21, -13.19), (-4.21, -13.68), (-4, -14.06),
               (-3.65, -14.19), (.22, -14.19), (.59, -14.06),
               (.79, -13.68), (.79, -13.19)]
    for z in LEVELS[1:-1]:
        m.prism(outline, z+.06, z+.17, RAIL, bottom=True)
        m.rail([(x, y, z+1.16) for x, y in outline], .046, EDGE, 4)
        for a, b in zip(outline, outline[1:]):
            n = (21 if m.detail else 4) if b[0]-a[0] > 3 else 1
            for i in range(n):
                x, y = [p+(q-p)*i/n for p, q in zip(a, b)]
                if m.detail:
                    m.box(x, y, z+.16, .045, .045, 1.01, RAIL)
                else:
                    panel(m, x, y, z+.16, .065, 1.01, RAIL)
        m.box(.79, -13.19, z+.16, .05, .05, 1.01, RAIL)
        if m.detail:
            m.rail([(x, y, z+.39) for x, y in outline], .024, IRON, 4)
            for x in (-3.4, -2.3, -1.2, -.1):
                m.beam((x, -13.12, z-.52), (x, -14.09, z+.08), .05, SHADE, 4)
    for x in (-1.65, -1.09):
        m.box(x, -14.215, 4.62, .06, .09, 19.6, EDGE)
    for k in range(55 if m.detail else 28):
        if m.detail:
            m.box(-1.37, -14.23, 4.75+k*.35, .56, .05, .042, RAIL)
        else:
            panel(m, -1.37, -14.23, 4.75+k*.70, .56, .05, RAIL)


def front(m):
    def band(x, z, w, h, reach, paint):
        assert min(w, h, reach) > 0
        if not m.detail and reach <= .22:
            panel(m, x, -12.79-reach, z, w, h, paint)
            return
        m.box(x, -12.79-reach/2, z, w, reach, h, paint)

    panel(m, 0, -12.854, .01, 12.49, 26.34, SHADE)
    for i, (z, top) in enumerate(zip(LEVELS, LEVELS[1:])):
        # Bed mould, deep frieze and oversailing lip
        band(0, top-.64, 12.47, .52, .46, IRON)
        band(0, top-.12, 12.5, .18, .67 if i else .87, EDGE)
        if m.detail:
            band(0, top-.72, 12.44, .10, .54, EDGE)
            band(0, top-.26, 12.48, .13, .52, SHADE)
            if not i:
                for j in range(32):
                    band(-5.89+.38*j, top-.43, .14, .29, .72, IRON)
        # Full south pilaster and our share of the division with No. 41.
        for x, w in [(-5.82, .82), (6.045, .39)]:
            band(x, z+.06, w, top-z-.7, .50, IRON)
            if m.detail:
                for dz in [z+.12, z+.65, top-.92]:
                    band(x, dz, w+.03, .13, .59, EDGE)
                for j in range(5 if x < 0 else 2):
                    band(x-w/2+.125+.14*j, z+.84, .058, top-z-1.86, .546, EDGE)
        for x in (-3.1, -.86, 1.38, 3.62):
            m.column(x, -13.02, z+.05, .207, top-z-.70, IRON, 10 if m.detail else 6)
            band(x, z+.06, .48, .36, .49, IRON)
            band(x, top-.89, .48, .23, .52, EDGE)
            if m.detail:
                for dz in (z+.45, z+.57, top-.99, (top+z)/2):
                    m.column(x, -13.02, dz, .24, .082, EDGE, 10)
                for side in (-1, 1):
                    band(x+side*.17, top-.85, .112, .13, .57, IRON)
        for j, x in enumerate(BAYS):
            if i:
                sill = z+.30
                height = top-.84-sill
                tint = room_window(["547078", "48636c", "647a82"][(2*i+j)%3], x, -12.86, sill)
                band(x, sill, 1.84, height, .103, tint)
                band(x, z+.07, 1.89, .23, .35, EDGE)
                band(x, sill+height*.48, 1.87, .077, .18, SASH)
                if m.detail:
                    for side in (-1, 1):
                        band(x+side*.9, sill, .079, height, .165, SASH)
                    band(x, top-.85, 1.87, .12, .22, SHADE)
                continue
            # Raised twin doors in bays one and three. At grade on the right.
            door = j % 2 == 0
            foot = (.60 if j != 4 else .06) if door else 1.11
            band(x, .02, 1.86, 5.13, .117, SASH)
            band(x, foot+.32 if door else foot, 1.61,
                 3.62-foot-(.32 if door else 0), .15,
                 glass("34525a") if door else room_window("786657", x, -13, 1.11))
            band(x, 3.87, 1.62, 1.07, .15, glass("40575b"))
            if door and j != 4:
                band(x, foot, .086, 3.07, .21, SHADE)
                for k in range(3):
                    band(x, k*.20, 1.78, .20, 1.03-.26*k, "564b43")
                if m.detail:
                    for s in (-1, 1):
                        band(x+s*.115, 1.58, .041, .44, .245, metal("bd9c64"))
            elif not door:
                band(x, .96, 1.84, .13, .32, IRON)
                if m.detail:
                    for k in range(9):
                        band(x-.48+.12*k, .18, .07, .39, .17, SHADE)
    escape(m)


def rooftop(m):
    z = 27.432
    for x in (-6.10, 6.10):
        m.box(x, 0, z, .28, 24.96, .47, BRICK)
    m.box(0, 12.64, z, 12.46, .32, .48, BRICK)
    for x, w in [(-5.8, .81), (0, 1.21), (6, .42)]:
        m.box(x, -12.61, z, w, .38, .25, BRICK)
    m.box(0, -.5, z, 10.48, 15.55, .21, "675f53")
    for x in (-5.12, 5.12):
        m.box(x, -.5, z+.21, .24, 15.54, 1.03, "484646")
    m.box(0, 6.88, z+.21, 9.98, .78, .51, "65774c")
    # Slatted shade adjoining a pale canopy.
    for x in (-2.65, 2.65):
        for y in (-5.46, -1.77, 1.88):
            m.box(x, y, z+.21, .16, .16, 2.42, "54493e")
        m.box(x, -1.78, z+2.63, .20, 7.69, .15, "49443d")
    m.box(0, .14, z+2.78, 5.58, 3.85, .14, "ede5d6")
    for j in range(8):
        m.box(0, -5.49+j*.48, z+2.78, 5.54, .22, .105, "b6a791")
    for x, y in [(-4.45, -10), (4.42, -10), (3.92, 9.61)]:
        m.box(x, y, z, 2.34, 2.36, 1.52, "aaa79b", top="dddacc")
    for x in (-3.8, -2.25, -.70, .85):
        m.box(x, 10.69, z, 1.36, 1.65, .82, "bdbfb5")
        if m.detail:
            m.column(x, 10.69, z+.82, .51, .095, "464e4b", 10)
            m.column(x, 10.69, z+.915, .16, .07, "919991", 8)


def build(m):
    m.prism(PLAN, 0, 27.432, BRICK, cap="bcb7aa")
    front(m)
    for i, (z, top) in enumerate(zip(LEVELS, LEVELS[1:])):
        for x in (-4.68, -2.34, 0, 2.34, 4.68):
            h = top-z-1.29
            pane = room_window("425760", x, 12.856, z+.77)
            if not m.detail:
                m.quad((x+.72, 12.91, z+.77), (x-.72, 12.91, z+.77),
                       (x-.72, 12.91, z+.77+h), (x+.72, 12.91, z+.77+h), pane)
                continue
            m.box(x, 12.856, z+.77, 1.44, .135, h, pane)
            if m.detail:
                m.box(x, 12.94, z+.77+h*.50, 1.46, .092, .08, SASH)
                m.box(x, 12.91, z+.63, 1.70, .24, .14, "c4b19b")
                m.box(x, 12.88, top-.52, 1.68, .19, .22, brick("7f5044"))
    rooftop(m)
