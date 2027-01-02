"""Gramercy Park brick row house. Local south faces East 19th Street."""
from art import brick, metal, glass, room_window

outline = [(-3.555, -8.466), (3.551, -8.468), (3.556, 8.467), (-3.551, 8.469)]
PLACE = dict(name="137 East 19th Street", group="building",
             at=[-73.985606, 40.73684415], angle=-28.55,
             replace=[[0, 0, 1.2, 1.2]],
             view=[0, -6.4, 8.5, 20.65, 56, 19], frame=355)

iron = metal("302f34")
lead = metal("49494b")
stone = "d7c4a5"
lip = "f0ddbc"
red = brick("b56141")
deck = "85786b"


def build(m):
    box = m.box
    m.prism(outline, 0, 2.8, stone, cap=False)
    m.prism(outline, 2.8, 14.8, red, cap="696564")

    def front(x, z, w, h, depth, paint, out=0):
        assert min(w, h, depth) > 0
        box(x, -8.467-out-depth/2, z, w, depth, h, paint)

    def grille(x, z, width, height, out):
        # Inset feet bed in the sill. Outer posts carry both rails at distance.
        count = 8 if m.detail else 2
        for i in range(count+1):
            front(x+width*(i/count-.5), z, .042, height, .05, iron, out)
        for rise in (.09, height-.05):
            front(x, z+rise, width+.09, .055, .08, iron, out-.02)
        if m.detail:
            front(x, z+height-.19, width+.06, .035, .06, iron, out-.01)
            for s in (-1, 1):
                front(x+s*width/2, z+height-.05, .045, .05, out, iron)

    # Rusticated garden level with the low portal under the right-hand bay.
    front(0, 2.68, 7.09, .16, .19, lip)
    if m.detail:
        for x in (-3.08, -1.07, 1.01, 3.13):
            for i in range(6):
                front(x, .06+i*.43, .56, .40, .048, "dac9ae")
    front(2.15, .01, 1.64, 2.42, .08, "302525")
    for x in (1.29, 3.01):
        front(x, 0, .18, 2.45, .21, stone)
    front(2.15, 2.39, 2.02, .24, .33, lip)
    front(2.15, 2.58, 2.18, .12, .39, stone)
    front(2.15, 2, 1.30, .28, .045, glass("475453"), .075)
    if m.detail:
        for x in (1.83, 2.47):
            for z, h in ((.21, .55), (.87, 1.01)):
                front(x, z, .55, h, .06, "573a2e", .075)
        front(2.28, .91, .06, .27, .1, metal("c49650"), .12)

    for x in (-2.15, 0, 2.15):
        for z, h in ((.8, 1.33), (3.4, 2.82), (7.6, 2.35), (11.4, 1.85)):
            if z < 1 and x > 1:
                continue
            w = 1.18 if z < 11 else 1.11
            front(x, z, w, h, .075, iron)
            pane = room_window("526167" if x else "475660", x, -8.47, z)
            front(x, z+.07, w-.14, h-.14, .04, pane, .065)
            front(x, z-.14, w+.17, .16, .31, lip)
            front(x, z+h, w+.25, .23, .185, stone)
            if m.detail:
                front(x, z+h+.20, w+.35, .09, .25, lip)
                for dx in (-.174, .174):
                    front(x+dx, z+.05, .028, h-.1, .04, iron, .095)
                for i in range(1, 4):
                    front(x, z+h*i/4, w-.07, .042, .044, iron, .09)
            if z < 11:
                grille(x, z, w-.04, 1.28 if z < 1 else .97, .21)

        for z in (1, 3.6, 7.6, 11.4):
            h = 1.22 if z < 2 else 1.98
            box(x, 8.49, z, 1.13, .095, h, room_window("607078", x, 8.47, z))
            box(x, 8.53, z-.12, 1.33, .21, .14, stone)
            if m.detail:
                box(x, 8.55, z+h*.5, 1.16, .065, .062, lead)
                box(x, 8.55, z, .053, .065, h, lead)

    # Planted areaway and return beside the doorway.
    box(-1.14, -9.23, 0, 4.67, .42, .55, brick("67483c"))
    box(-1.14, -9.23, .55, 4.74, .48, .1, stone)
    grille(-1.14, .65, 4.53, .59, .91)
    for i in range(5):
        m.ellipsoid(-2.96+.91*i, -9.09, .87, .52, .35, .39,
                    ("546635", "728046")[i%2], 7 if m.detail else 5, 4)
    if m.detail:
        front(-3.22, .05, .11, 14.13, .14, lead)
        for i in range(7):
            front(-3.22, .83+2*i, .15, .07, .17, iron)

    # Deep black cornice and shadowed upper storey.
    for z, h, d, paint in ((13.96, .13, .22, lead), (14.09, .43, .29, iron),
                            (14.52, .12, .46, lead), (14.64, .16, .54, iron)):
        front(0, z, 7.08, h, d, paint)
    if m.detail:
        for i in range(19):
            front(-3.24+.36*i, 14.18, .115, .34, .41, lead)

    # Upper perimeter encloses the central roof garden. Lower rear strip stays open.
    box(0, -6.32, 14.8, 7.1, 4.28, 2.32, lead)
    box(0, -6.4, 17.12, 7.1, 4.52, .18, iron)
    for x in (-2.15, 0, 2.15):
        box(x, -8.50, 14.85, 1.22, .13, 1.65, room_window("40535b", x, -8.47, 14.85))
        if m.detail:
            box(x, -8.58, 15.63, 1.28, .055, .068, iron)
    for s in (-1, 1):
        box(3.38*s, 1.46, 14.8, .34, 11.28, 2.5, brick("855749"))
        box(3.38*s, 1.46, 17.3, .34, 11.28, .08, "a59887")
    box(0, 4.81, 14.8, 6.42, 4.58, 2.5, red, top="b0a490")
    box(0, -.83, 14.8, 6.42, 6.7, 1.78, deck)
    box(0, 2.47, 16.5, 3.85, .16, .61, glass("3d5051"))
    box(-1.61, .26, 16.58, 2.15, 3.72, .32, "574537")
    for i in range(3):
        m.ellipsoid(-1.6, -.95+i*1.18, 16.99, 1.01, .88, .54,
                    ("637344", "526542", "839256")[i], 8 if m.detail else 5, 4)
    box(-1.13, 5.2, 17.3, 1.64, 2.18, .14, lead)
    box(-1.13, 5.2, 17.44, 1.39, 1.94, .09, glass("677c80"))
    box(2.42, 5.54, 17.3, .94, 1.42, .52, "958e82")
    m.column(2.42, 5.54, 17.82, .34, .045, iron, 10)
    if m.detail:
        for i in range(6):
            box(1.59, -3.5+i, 16.58, 2.87, .94, .035, "a38d75")
        for i in range(3):
            box(-1.13, 4.62+i*.58, 17.53, 1.44, .05, .045, lead)
