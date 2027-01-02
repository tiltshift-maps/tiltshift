"""Wythe, facing northwest. Local X runs towards North 7th."""
from math import cos, sin, tau
from art import brick, glass, metal, window

PLACE = dict(name="129 Wythe Avenue", at=[-73.95985206, 40.71985012],
             angle=-129.459205, group="building", replace=[[0, 0, 2, 2]],
             view=[.3, -4.7, 5.3, 20.55, 57, 140])

# Survey corners, CCW. The 127 party face in tile 5_-5 lies inside the
# surveyed left edge. Follow its long plane (within a centimetre).
PLAN = [(-3.99756, -6.354), (3.99388, -6.354),
        (3.99816, 6.353), (-3.99385, 6.353)]
FIT = [(-3.383, PLAN[0][1]), PLAN[1], PLAN[2], (-3.397, PLAN[3][1])]
ivory = "eee9df"
iron = metal("35343b")


def build(m):
    m.prism(FIT, 0, 10.31, brick("945e54"), cap="57555a")
    front = m.wall(FIT[0], FIT[1])
    back = m.wall(FIT[2], FIT[3])
    # Shallow parapets and a folded pale coping above the three oculi.
    for a, b in zip(FIT, FIT[1:] + FIT[:1]):
        w = m.wall(a, b)
        for z, depth, height, paint in [(10.31, .16, .29, "85594e"),
                                        (10.60, .19, .07, metal("c5bdb0"))]:
            w.box(w.length/2, z, w.length-.17, depth, height, paint, -.10)
    for x, y in [(-2.35, 4.75), (2.75, 2.4)]:
        m.column(x, y, 10.31, .19, .12, iron, 8)
        m.column(x, y, 10.43, .10, .36, metal("989497"), 8)
        m.column(x, y, 10.79, .15, .07, iron, 8)

    def sash(w, s, z, occupied, shade):
        pane = (window if occupied else glass)(shade)
        w.box(s, z, .99, .10, 1.69, ivory, .04)
        w.panel(s, z+.08, .83, 1.53, pane, .103)
        w.panel(s, z+.80, .86, .055, ivory, .124)
        if m.detail:
            w.box(s, z-.04, 1.045, .17, .08, "dad4c8", .074)
            w.box(s, z+1.64, 1.015, .135, .065, "f8f4ec", .056)
            for side in (-1, 1):
                w.panel(s+side*.425, z+.09, .025, 1.5, "918e89", .115)

    for i, s in enumerate([1.27, 3.69, 6.11]):
        for j, z in enumerate([3.68, 6.45]):
            sash(front, s, z, (i, j) == (1, 0), ["64808a", "435667", "536b78"][i-j])
        for j, z in enumerate([.64, 3.68, 6.45]):
            sash(back, s, z, (i, j) in [(0, 2), (2, 1)], "506573")

    def inset(s, z, rx, rz, depth, tint, n=8):
        def edge(i):
            a = tau*(i+.5)/n
            return front.pt(s+rx*cos(a), z+rz*sin(a), depth)
        for i in range(n):
            m.tri(front.pt(s, z, depth), edge(i), edge(i+1), tint)

    for s in [1.27, 3.69, 6.11]:
        inset(s, 8.94, .32, .30, .035, "d2b699")
        inset(s, 8.94, .266, .246, .055, glass("353b40"))
        if m.detail:
            for dx in (-.09, .09):
                for dz in (-.08, .08):
                    inset(s+dx, 8.94+dz, .071, .066, .07, "747774", 4)

    # Separate service leaf and transomed entrance with oval glazing.
    for s in (.74, 2.91):
        front.box(s, .05, 1.01, .11, 2.15, ivory, .045)
        front.panel(s, .08, .88, 2.04, "cacbc8", .114)
        if m.detail:
            front.box(s+.32, .91, .065, .085, .16, iron, .144)
            front.box(s, 0, 1.1, .42, .07, "97918a", .2)
    inset(.74, 1.34, .23, .53, .13, iron, 16)
    inset(.74, 1.34, .19, .49, .15, glass("82918e"), 16)
    front.box(.74, 2.2, 1.01, .115, .49, ivory, .045)
    front.panel(.74, 2.26, .89, .37, glass("967959"), .12)
    front.box(.74, 3.01, .17, .18, .26, iron, .085)
    front.panel(.74, 3.05, .13, .14, "efce98", .19)
    # Glass block field with pale grout.
    front.box(5.12, .52, 2.02, .11, 1.69, ivory, .045)
    front.panel(5.12, .60, 1.86, 1.53, glass("48575c"), .12)
    for i in range(1, 10 if m.detail else 5):
        front.panel(4.19+i*1.86/(10 if m.detail else 5), .60, .023, 1.53, "c0c2bc", .14)
    for i in range(1, 8 if m.detail else 4):
        front.panel(5.12, .60+i*1.53/(8 if m.detail else 4), 1.86, .024, "c0c2bc", .15)

    # Iron gate and rail, tied back to the brick at each end.
    for s in (.10, 7.27):
        front.box(s, 1.23, .05, .79, .05, iron, .38)
    for z in (.15, 1.04, 1.23):
        front.box(3.685, z, 7.22, .05, .048, iron, .76)
    for s in (.10, 1.38, 3.75, 5.51, 7.27):
        front.box(s, 0, .067, .067, 1.4, iron, .76)
        if m.detail:
            m.column(*front.xy(s, .76), 1.40, .057, .09, iron, 6, upper=.01)
    count = 43 if m.detail else 23
    for i in range(1, count):
        front.box(.10+i*7.17/count, .095, .026, .026, 1.24, iron, .76)
