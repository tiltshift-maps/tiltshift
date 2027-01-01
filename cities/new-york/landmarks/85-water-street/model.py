"""Water Street townhouse, looking north from the two stoops."""
from math import pi
from art import brick, glass, metal, window

W, D = 7.81875, 15.5316
F = -D / 2
PLACE = dict(name="85 Water Street · Almondine Bakery", group="building",
             at=[-73.99120634, 40.7034142], angle=-2.7075,
             replace=[[0, 0, 1, 1]], buildingCut=[[0, 0, 7.817, 15.53]],
             view=[0, -7, 8, 21.17, 44, 22], frame=320)

iron = metal("283339")
green = "26423f"
stone = "876255"
red = brick("b65f46")
bays = (-2.52, -.12, 2.28)


def build(m):
    # Backing wall is one reveal behind the brick face.
    m.box(0, .08, -.22, W, D-.16, 14.69, red, top="56565a", bottom=False)
    front = m.wall((0, F), (1, F))

    def course(z, h, openings=()):
        left = -W/2
        for x, w in (*openings, (W/2, 0)):
            right = x-w/2
            front.box((left+right)/2, z, right-left, .16, h, red, -.08)
            left = x+w/2

    shops = [(-2.52, 1.65), (-.12, 2.13), (2.5, 1.99)]
    course(-.22, 1.12)
    course(.9, 3.02, shops)
    course(3.92, .91)
    for i, (z, h, top) in enumerate(((4.83, 2.18, 7.96), (7.96, 2.18, 11.05),
                                     (11.05, 2.02, 14.47))):
        course(z, h, [(x, 1.22) for x in bays])
        course(z+h, top-z-h)
        for j, x in enumerate(bays):
            material = window if (i, j) in ((0, 2), (2, 0)) else glass
            pane = material(("688190", "526b78", "7895a2")[(i+j)%3])
            front.panel(x, z, 1.22, h, iron, -.12)
            front.panel(x, z+.09, 1.05, h-.18, pane, -.095)
            front.box(x, z+h/2, 1.09, .065, .075, iron, -.065)
            front.box(x, z-.105, 1.34, .34, .105, stone, .005)
            if i < 2:
                front.box(x, z+h, 1.49, .18, .19, stone)
                front.box(x, z+h-.015, .5, .12, .26, "996f5e", .09)
                if m.detail:
                    for dx in (-.65, 0, .65):
                        front.box(x+dx, z+h+.025, .14, .04, .14, "67483e", .16 if not dx else .1)
            if m.detail:
                for dx in (-.175, .175):
                    front.panel(x+dx, z+.09, .03, h-.18, iron, -.05)
                for t in (.27, .76):
                    front.panel(x, z+h*t, 1.06, .035, iron, -.05)
                for t in (.12, .23, .37):
                    front.panel(x, z+t, 1.13, .024, iron, .015)
                for dx in (-.54, .54):
                    front.box(x+dx, z, .033, .04, .4, iron, .015)

    # Projecting brick frieze with a diagonal dogtooth course.
    for z, d, h, color in [(13.28, .12, .085, "974b38"), (13.365, .08, .29, red),
                            (13.655, .16, .09, "984f3c"), (13.89, .24, .09, red)]:
        front.box(0, z, 7.29, d, h, color)
    if m.detail:
        for i in range(54):
            m.box((i-26.5)*.134, F-.042, 13.745, .095, .095, .145, "ac5b43", pi/4)
    front.box(.06, 3.92, 7.08, .24, .32, green)
    front.box(.06, 4.24, 7.14, .33, .055, iron)
    for j, (x, w) in enumerate(shops):
        front.panel(x, .9, w, 3.02, green, -.11)
        front.panel(x, 3.29, w-.18, .51, window("997b56") if not j else glass("52636b"), -.07)
        panes = [(x+.21, .83)] if not j else [(x+s*w/4, w/2-.22) for s in (-1, 1)]
        for u, a in panes:
            front.panel(u, 1.59, a, 1.48, glass("485d61"), -.07)
            front.panel(u, 1.05, a, .38, "172e2d", -.07)
            front.panel(u, 1.09, a-.07, .3, green, -.035)
            if j != 1:
                front.box(u+(-.5*a-.05 if u>x else .5*a+.05), 1.56, .043, .08, .21, "ba9459")
    for x in (-2.74, 2.68):
        for k in range(5):
            front.box(x, -.12, 2.14, .32, .30+.18*k, "a59a8c", 1.44-.32*k)
        for a in (x-.98, x+.98):
            m.beam(front.pt(a, 1.78, .14), front.pt(a, 1.02, 1.51), .04, iron)
            for k in range(9 if m.detail else 2):
                t = k/(8 if m.detail else 1)
                front.box(a, .81-.76*t, .038, .038, .98, iron, .14+t*1.37)
    if m.detail:
        for z in (1.48, 1.68, 1.86):
            front.box(-.08, z, 2.66, .04, .04, iron, .11)
        for x in (-1.31, 1.15):
            m.column(x, F-.55, 0, .18, .48, "bcaa90", 8, upper=.25)
            m.column(x, F-.55, .48, .036, .78, "644734", 5)
            m.ellipsoid(x, F-.55, 1.29, .38, .31, .39, "768044", 7, 4)
        front.box(-.08, .43, 1.43, .42, .07, iron, .56)
        for x in (-.68, .52):
            front.box(x, 0, .05, .32, .44, iron, .56)
            front.box(x, .5, .05, .05, .44, iron, .36)
        for z in (.63, .79, .92):
            front.box(-.08, z, 1.43, .05, .048, iron, .36)

    # Dark membrane inside a low coping, screened plant on the west.
    for s in (-1, 1):
        m.box(s*(W/2-.09), 0, 14.47, .18, D, .36, red, top=iron)
        m.box(0, s*(D/2-.09), 14.47, W-.36, .18, .36, red, top=iron)
    m.box(-2.14, 2.7, 14.47, 2.92, 3.64, 1.49, "767270", top="999793")
    for y in (1.96, 3.47):
        m.box(-2.12, y, 15.96, 1.3, 1.2, .4, "afb2aa")
        m.column(-2.12, y, 16.36, .44, .06, iron, 10)
    for x, y in ((1.76, -2.74), (2.44, 4.8)):
        m.box(x, y, 14.47, 1.12, 1.43, .32, "8a8784", top="b3b1a8")
    m.box(-2.19, .69, 14.47, 3.15, .12, 1.98, metal("687178"))
    if m.detail:
        for k in range(9):
            m.box(-2.19, .61, 14.65+.21*k, 3.14, .06, .042, iron)
    for x in (-3.3, -1.65, 0, 1.65, 3.3):
        m.box(x, -6.26, 14.47, .048, .048, .95, iron)
    m.box(0, -6.26, 15.42, 6.65, .053, .055, iron)
