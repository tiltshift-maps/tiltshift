"""East 14th at University Place. Coordinates in city metres about the centroid."""
from art import glass, metal, window

PLACE = dict(name="38 East 14th Street", group="building",
             at=[-73.99173792, 40.73489722], angle=0,
             replace=[[0, 0, 1.6, 1.6]], frame=420, view=[3.5, 7.5, 4.1, 20.10, 55, 179])

# Counterclockwise from the DSW entrance. Intermediate survey points collinear.
A = (12.0595, 11.2739)
B = (4.5152, 15.4794)
C = (-12.3803, -9.7502)
D = (-3.0286, -15.1007)
CREAM, STONE, BASE = "e6c9a6", "f4dbba", "efdfca"
JOINT, BRONZE, BLACK = "b28e72", metal("655449"), metal("332f31")


def display(w, x, z, width, height, count, occupied, fine, doors=False):
    """Individual display lights, with bronze recessed frame and outer lip."""
    pitch = width / count
    assert pitch > .32 and height > .65
    w.panel(x, z-.09, width+.18, height+.18, JOINT, .026)
    w.box(x, z, width, .095, height, BLACK, .05)
    for i in range(count):
        s = x-width/2+pitch*(i+.5)
        tint = ("527282", "466575", "587681", "486272")[i % 4]
        pane = window(tint) if i in occupied else glass(tint)
        w.panel(s, z+.09, pitch-.065, height-.18, pane, .13)
        if fine:
            w.panel(s, z+height-.47, pitch-.065, .36,
                    "bda477" if i in occupied else "869699", .16)
            if doors and i in (2, 3):
                w.box(s, z+.08, pitch-.06, .07, .14, BRONZE, .145)
                w.box(s+(.36 if i == 2 else -.36), z+.74, .055, .12, .88, STONE, .18)
            if i:
                w.box(s-pitch/2, z+.025, .048, .10, height-.05, BRONZE, .12)
    if z > .4:
        w.box(x, z-.12, width+.28, .32, .115, STONE, .102)
    if fine:
        for sign in (-1, 1):
            w.box(x+sign*(width/2+.075), z, .13, .19, height, STONE, .063)
        w.box(x, z+height, width+.29, .23, .115, STONE, .08)


def build(m):
    fine = m.detail
    front, side = m.wall(A, B), m.wall(B, C)
    m.prism([A, B, C, D], 0, 8.62, CREAM, "958b82")
    for w, piers in [(front, [.38, front.length-.38]),
                     (side, [.38, 6.95, 12.15, 18.72, 25.03, side.length-.38])]:
        mid = w.length/2
        w.box(mid, 0, w.length-.06, .12, .86, BASE, .015)
        for z, height, depth, paint in [(7.80,.32,.19,STONE), (8.12,.32,.32,CREAM),
                                         (8.44,.18,.48,BASE)]:
            w.box(mid, z, w.length-.08, depth, height, paint, depth/2-.04)
        if fine:
            for z in (.87, 3.13, 3.91):
                w.panel(mid, z, w.length-.12, .038, JOINT, .018)
            w.box(mid, .89, w.length-.09, .16, .075, STONE, .04)
            for z in (7.8, 8.12, 8.44):
                w.panel(mid, z, w.length-.12, .045, JOINT, .46 if z == 8.44 else (.31 if z == 8.12 else .18))
        for s in piers:
            w.box(s, .04, .61, .20, 7.76, STONE, .045)
            w.box(s, 0, .67, .25, .91, BASE, .07)
            if fine:
                for j in range(1, 11):
                    w.panel(s, .91+.65*j, .61, .038, JOINT, .17)
                w.box(s, 7.65, .71, .29, .15, BASE, .09)

    x = front.length/2
    display(front, x, 4.49, 6.05, 2.45, 4, (), fine)
    display(front, x, .04, 7.10, 2.99, 6, (1, 4), fine, True)
    front.box(x, 3.28, 3.83, .37, .99, BRONZE, .15)
    front.panel(x, 3.33, 3.72, .89, BASE, .365)
    if fine:
        front.box(x, 3.08, 7.14, .32, .095, STONE, .12)
        for sign in (-1, 1):
            front.box(x+sign*1.17, .03, .105, .18, 2.95, BLACK, .125)

    for j, (s, span, n) in enumerate([(3.61,5.02,4), (9.58,2.68,2),
                                      (15.42,4.93,4), (21.88,4.66,4), (27.53,3.22,3)]):
        display(side, s, 4.49, span, 2.45, n, (1,) if j in (0,3) else (), fine)
    for s, span, sill, n in [(1.71,1.67,.08,2), (9.56,3.03,.77,3), (13.79,1.42,.22,1)]:
        display(side, s, sill, span, 3.04-sill, n, (0,) if n == 3 else (), fine)
        side.box(s, 2.98, span+.33, .69, .34, BLACK, .31)
        if fine:
            side.box(s, 2.96, span+.37, .13, .11, BRONZE, .63)
    side.box(13.79, 0, 1.72, .64, .21, BASE, .29)
    for s in (17, 18):
        side.panel(s, .12, .62, .39, BLACK, .115)

    # Thin coping on the two interior boundaries, inside the party lines.
    for w in (m.wall(C, D), m.wall(D, A)):
        w.box(w.length/2, 8.62, w.length-.32, .20, .18, BASE, -.11)
    for w in (front, side):
        w.box(w.length/2, 8.62, w.length-.26, .38, .18, STONE, .04)

    # Long cabinet and a lower gridded service area behind it.
    def roof(s, inset, z, length, width, height, color):
        side.box(s, z, length, width, height, color, -inset)

    roof(11.8, 2.42, 8.62, 4.28, 1.74, .22, "655e56")
    roof(11.8, 2.42, 8.84, 3.97, 1.47, .78, metal("bab9ac"))
    roof(11.8, 2.42, 9.62, 4.09, 1.58, .11, "ded8c7")
    roof(11.55, 2.42, 9.73, 1.61, 1.20, .04, BLACK)
    roof(24.4, 4.89, 8.62, 8.26, 8.48, .12, "585353")
    for i in range(3):
        for j in range(4):
            roof(21.75+i*2.65, 1.84+j*2.03, 8.74, 2.55, 1.94, .06, "827e78")
    roof(24.4, 4.2, 8.80, 1.96, 2.38, .35, BRONZE)
    roof(24.4, 4.2, 9.15, 2.02, 2.43, .12, "d3cfc1")
    if fine:
        for j in range(7):
            roof(10.89+.22*j, 2.42, 9.77, .079, 1.17, .05, metal("95938a"))
        roof(24.4, 4.2, 9.27, 1.79, 2.19, .04, glass("95adb2"))
        roof(24.4, 4.2, 9.31, 1.81, .085, .055, BASE)
