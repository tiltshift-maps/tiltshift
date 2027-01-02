"""1179 Broadway. Local east/north metres, starting at the south rear corner."""
from art import brick, glass, metal, room_window

SW = (-14.188, -1.7477)
SE = (11.3675, -5.2748)
NE = (12.396, 2.1757)
JOIN = (-8.0834, 5.0021)
NW = (-10.3946, 5.3211)
PLAN = [SW, SE, NE, JOIN, NW, (-11.0066, .887), (-12.6751, 1.1172)]

# The adjoining generated tower is shifted south. Keep our full surveyed
# width for the future custom neighbor and trim only inside this outline.
PLACE = dict(name="1179 Broadway", at=[-73.98903601, 40.74517193],
             group="building", frame=320, view=[10, -1.7, 7.4, 21.04, 33, -76],
             replace=[[0, 0, 2, 2]],
             buildingCut=[[(-10.3926, 5.3191), (-10.61, 3.74), (-9.76, 5.23)]])

IRON = metal("393739")
TRIM = metal("71675e")
SAND = "b99d87"
EDGE = "dbc5ae"


def build(m):
    m.prism(PLAN, 0, 14.5, brick("96715e"), cap="807d77")
    f = m.wall(SE, NE)
    c = f.length / 2
    # Warm stucco skin and three broad, dark sash openings.
    f.panel(c, 0, f.length, 14.5, SAND, .028)
    for row, z in enumerate((4.45, 7.82, 11.19)):
        f.box(c, z, 6.32, .16, 2.30, IRON)
        for i in range(5):
            x = c + (i-2)*1.23
            tint = room_window(("44545a", "566469", "384750")[(row+i)%3],
                               *f.pt(x, z))
            f.panel(x, z+.07, 1.16, 2.16, tint, .11)
            if m.detail:
                f.box(x, z+1.82, 1.18, .09, .065, IRON, .105)
                if i < 4:
                    f.box(x+.615, z+.03, .056, .09, 2.24, TRIM, .10)
        f.box(c, z-.10, 6.43, .27, .10, EDGE, .06)
        if m.detail:
            # Combed render between window heads and the next projecting sill.
            for i in range(49):
                f.panel(c+(i-24)*.127, z+2.33, .034, .83 if row<2 else .69,
                        "977e6b", .055)
    # Separate office stair at the south end. Two shops behind a gate hood.
    f.box(.69, 0, 1.10, .15, 2.76, IRON)
    f.panel(.69, .19, .92, 2.45, glass("344049"), .11)
    f.box(.69, 1.01, 1.04, .10, .07, TRIM, .11)
    for j, x in enumerate((2.93, 5.89)):
        f.box(x, 0, 2.88, .18, 3.39, IRON)
        sign = metal("63544c" if j == 0 else "34434b")
        f.box(x, 3.39, 2.92, .53, .57, sign, .19)
        for k in range(3):
            s = x + (k-1)*.93
            door = k == 2*j
            lower = .09 if door else .29
            f.panel(s, lower, .86, 3.28-lower,
                    room_window("465860", *f.pt(s, lower)), .12)
            if m.detail:
                f.box(s, 2.56, .91, .08, .075, TRIM, .11)
                if door:
                    f.box(s+.30, .83, .052, .12, .58, EDGE, .16)
                else:
                    f.panel(s, .03, .91, .21, TRIM, .13)
    f.box(c, 3.97, 7.47, .32, .13, TRIM, .11)
    # The flank rises above the two-storey neighbor. Leave it blind.
    side = m.wall(SW, SE)
    side.panel(side.length-3.72, 7.45, 7.4, 7, "ad9482", .035)
    if m.detail:
        for x in (4.1, 12.6, 18.1):
            side.box(x, 7.44, .16, .14, 7.01, "806553", .03)

    # Shallow parapet peak and plain center boss, with a separate iron rail.
    f.box(c, 14.5, 7.48, .33, .28, SAND, -.08)
    f.box(c, 14.78, 7.50, .44, .09, EDGE, -.08)
    a, b, d = (c-2.23, 14.87), (c+2.23, 14.87), (c, 15.24)
    for u, v, w in ((a,b,d), (b,a,d)):
        out = .075 if u == a else -.23
        m.tri(f.pt(*u,out), f.pt(*v,out), f.pt(*w,out), SAND)
    for u, v in ((b,d), (d,a)):
        m.quad(f.pt(*u,.075), f.pt(*v,.075), f.pt(*v,-.23), f.pt(*u,-.23), EDGE)
    f.box(c, 14.85, .46, .26, .47, EDGE, .06)
    for z in (15.11, 15.60):
        f.box(c, z, 7.11, .065, .06, IRON, -.46)
    n = 30 if m.detail else 10
    for i in range(n+1):
        f.box(c+7.04*(i/n-.5), 14.5, .045, .045, 1.13, IRON, -.46)
    for i, p in enumerate(PLAN[2:]+PLAN[:1]):
        wall = m.wall(p, PLAN[(i+3)%len(PLAN)])
        wall.box(wall.length/2, 14.5, wall.length, .18, .24, "ab9480", -.10)

    # Low back access housing and compact paired condenser cabinets.
    side.box(5.6, 14.5, 3.4, 2.34, 1.91, brick("916c57"), -4.97)
    side.box(5.6, 16.41, 3.58, 2.51, .13, TRIM, -4.97)
    side.box(5.6, 14.5, .92, .12, 1.78, IRON, -3.79)
    for x in (11.1, 13.1):
        side.box(x, 14.5, 1.65, 1.52, .18, IRON, -4.75)
        side.box(x, 14.68, 1.45, 1.31, .89, metal("bbb7ae"), -4.75)
        m.column(*side.xy(x,-4.75), 15.57, .49, .08, IRON, 12)
        if m.detail:
            for i in range(5):
                side.box(x, 14.79+i*.135, 1.22, .08, .06, TRIM, -4.09)
