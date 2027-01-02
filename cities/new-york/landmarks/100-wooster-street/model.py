"""Wooster loft. Local +Y looks out to the street, +X toward 102."""
from art import brick, metal, glass, room_window

PLACE = dict(name="100 Wooster Street", at=[-74.00060389, 40.72436405],
             angle=57.58, group="building", view=[0, 17.6, 11, 20.65, 52, 119],
             replace=[[0, 0, 2, 2]])

# City footprint with collinear samples omitted, starting at the rear return.
PLAN = [(-4.772, -17.543), (3.739, -17.540), (3.733, 18.084),
        (-3.780, 18.081), (-3.778, 3.045), (-1.356, 3.046),
        (-1.356, .621), (-3.170, .620), (-3.169, -1.713),
        (-3.595, -1.713), (-3.593, -12.458), (-4.773, -12.458)]
IRON = metal("302d30")
FRAME = metal("533937")
RUST = "995447"
CLAY = "ba7861"
EDGE = "d69a7b"


def build(m):
    m.prism(PLAN, 0, 19.29, brick("925d4e"), cap="66646a")

    # Front relief from the backing wall. Every panel returns into its backing.
    def front(x, z, w, h, reach, tint, start=-.04):
        m.box(x, 18.08+(reach+start)/2, z, w, reach-start, h, tint)

    # Storefront with the apartment entry at left and paired shop doors.
    front(0, .02, 7.45, 4.41, .06, IRON)
    for x, w in [(2.18, 1.79), (0, 1.93), (-2.18, 1.79)]:
        pane = room_window("586466", x, 18.16, .4)
        front(x, 3.06, w, .76, .11, glass("435257"), .04)
        if x < 0:
            front(x, .45, w, 2.48, .12, pane, .04)
        else:
            for dx in (-.235*w, .235*w):
                front(x+dx, .79, .41*w, 2.06, .12, pane, .04)
                if m.detail:
                    front(x+dx, .39, .41*w, .30, .14, metal("443e3b"), .04)
            if m.detail:
                front(x-.13, 1.18, .045, .63, .20, metal("bf9573"), .08)
        front(x, 2.94, w+.04, .11, .18, IRON, .02)
    for x in (-3.42, -1.1, 1.1, 3.42):
        w = .62 if abs(x)>2 else .28
        front(x, .03, w, 3.98, .24, IRON)
        front(x, .1, w+.03, .92, .29, metal("393538"))
        if m.detail:
            for z in (1.02, 1.71, 3.47, 3.91):
                front(x, z, w+.04, .08, .34, metal("51484a"))
            for dx in ((-.18, 0, .18) if w>.4 else (0,)):
                front(x+dx, 1.86, .065, 1.55, .30, metal("4c4445"))
            front(x, 3.64, .14, .14, .33, metal("746058"))
    front(0, .01, 6.25, .25, .59, "5a5553")
    front(0, 4, 7.47, .43, .31, IRON)
    front(0, 4.43, 7.50, .17, .49, metal("50474a"))

    # Ribbed masonry jambs flank three slender turned shafts per story.
    for x in (-3.38, 3.34):
        front(x, 4.60, .72, 14.55, .20, brick("ae6955"))
        if m.detail:
            for dx in (-.21, -.07, .07, .21):
                front(x+dx, 8.84, .074, 6.09, .265, CLAY, .14)
            for z in (8.39, 14.99):
                front(x, z, .74, .36, .31, RUST)
                front(x, z+.14, .76, .075, .34, EDGE)
    for row, (base, height) in enumerate(((4.60, 4.04), (8.64, 3.68),
                                          (12.32, 3.53), (15.85, 3.44))):
        sill = base+.33
        opening = height-1.04
        front(-.02, base, 6.08, .32, .235, RUST)
        front(-.02, base+height-.71, 6.08, .70, .22, CLAY)
        front(-.02, base+.24, 6.14, .10, .325, EDGE)
        for i in range(4):
            x = (i-1.5)*1.5-.02
            front(x, sill, 1.47, opening, .085, FRAME)
            pane = room_window(("45565e", "586970", "40505a")[(i+row)%3], x, 18.19, sill)
            front(x, sill+.07, 1.32, opening-.14, .135, pane, .055)
            front(x, sill+opening*.52, 1.37, .069, .18, FRAME, .07)
            if m.detail:
                front(x, sill+opening*.79, 1.34, .035, .17, FRAME, .09)
                front(x, base+height-.54, 1.31, .32, .245, "ad6956", .18)
        for x in (-1.52, -.02, 1.48):
            m.column(x, 18.285, sill, .102, opening, RUST, 10 if m.detail else 6)
            front(x, sill+opening-.36, .29, .41, .35, RUST)
            front(x, sill-.01, .26, .37, .34, CLAY)
            if m.detail:
                for dz in (.36, .59, opening-.62, opening-.43):
                    m.column(x, 18.285, sill+dz, .142, .076, CLAY, 10)
                front(x, sill+opening-.13, .36, .14, .389, CLAY)
                front(x, base+height-.44, .14, .15, .30, EDGE)
        if m.detail:
            front(-.02, base+height-.72, 6.11, .086, .31, RUST)
    front(-.02, 19.12, 7.48, .33, .38, CLAY)
    front(-.02, 19.45, 7.49, .14, .48, EDGE)
    if m.detail:
        for i in range(24):
            front((i-11.5)*.30, 19, .144, .13, .33, "c58065")

    # Rear and court lights, kept off the long common walls.
    for side, count in ((0, 4), (5, 1), (9, 4)):
        wall = m.wall(PLAN[side], PLAN[side+1])
        for floor in range(4):
            z = 5.3+floor*3.54
            for i in range(count):
                s = wall.length*(i+.5)/count
                pane = room_window("48555a", *wall.pt(s, z))
                wall.box(s, z, 1.13, .14, 2.18, pane)
                if m.detail:
                    wall.box(s, z-.11, 1.37, .32, .12, CLAY)
                    wall.box(s, z+1.13, 1.16, .23, .065, FRAME)
                    wall.box(s, z+2.18, 1.29, .21, .17, RUST)

    # Low flashings and sparse roof plant in the shadow of the taller lofts.
    for i, a in enumerate(PLAN):
        wall = m.wall(a, PLAN[(i+1)%len(PLAN)])
        wall.box(wall.length/2, 19.27, wall.length, .15, .29, "886e65", out=-.08)
    m.box(-1.55, 6, 19.28, 2.42, 3.25, 2.06, brick("89574a"))
    m.box(-1.55, 6, 21.34, 2.58, 3.41, .15, "827f7c")
    for y in (-14, -10.7):
        m.box(.55, y, 19.28, 1.37, 1.68, .62, metal("989995"))
        if m.detail:
            m.column(.55, y, 19.9, .5, .08, IRON, 12)
            m.column(.55, y, 19.98, .17, .06, metal("838787"), 8)
    m.box(.25, 13.6, 19.28, 2.38, 1.38, .24, metal("ada69a"))
    m.box(.25, 13.6, 19.52, 2.21, 1.20, .12, glass("73848a"))
    if m.detail:
        for x in (-.31, .25, .81):
            m.box(x, 13.6, 19.61, .05, 1.25, .07, metal("bab3a7"))
