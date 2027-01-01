"""Broadway between West 26th and 27th, looking into the narrow end of the block."""
from art import brick, glass, metal, room_window, window

S, N, NW, SW = (10.77, -5.18), (11.71, 1.55), (-11.43, 4.79), (-12.24, -.98)
plan = [S, N, NW, SW]
PLACE = dict(name="1145 Broadway", at=[-73.98922554, 40.74411761],
             group="building", angle=0, detail=52, frame=320, view=[11, -1.7, 11.25, 21.08, 50, -103],
             replace=[[0, 0, 2, 2]],
             buildingCut=[[N, NW, (-11.44, 4.70), (11.69, 1.46)]])

iron = metal("364045")
edge = metal("576064")
stone = "ab9584"
cream = "f3dfbb"
trim = "fff0cf"
shadow = "292931"


def build(m):
    f = m.wall(S, N)
    mid = f.length / 2
    # The right entrance is open back to the inner door.
    lower = [S, f.xy(5.24), f.xy(5.24, -1.22), f.xy(6.5, -1.22),
             f.xy(6.5), N, NW, SW]
    m.prism(lower, 0, 3.5, brick("977264"), cap=False)
    m.prism(plan, 3.5, 19.25, brick("ac5946"), cap="777577")
    f.box(5.87, .02, 1.26, 1.23, .075, "a89987", -.60)
    f.box(5.87, 3.44, 1.26, 1.23, .06, cream, -.60)
    f.panel(5.87, .11, 1.22, 3.29, glass("314048"), -1.18)
    f.panel(2.62, 0, 5.24, 3.52, cream)
    f.panel(6.645, 0, .29, 3.52, cream)
    for x, w, z in [(1.09, 1.14, .76), (3.48, 3.05, .86)]:
        f.panel(x, z, w+.12, 2.88-z, "b29b7e", .06)
        f.panel(x, z+.06, w, 2.75-z, window("48575c") if x > 2 else glass("48575c"), .085)
        if m.detail:
            f.box(x, z-.04, w+.19, .15, .09, trim, .09)
            f.panel(x, .17, w, .44, "cbb795", .065)
            f.panel(x, .22, w-.11, .34, cream, .09)
    for x, w in [(1.09, 1.2), (2.68, 1.48), (4.29, 1.48), (5.86, 1.23)]:
        f.panel(x, 2.99, w, .42, glass("393d40"), .09)
    for x in (.42, 1.81, 5.16, 6.59):
        f.box(x, 0, .15, .16, 3.5, cream, .08)
    f.box(mid, 3.49, 6.79, .23, 1.03, cream, .1)
    f.box(mid, 4.52, 6.79, .2, .31, "942f2a", .08)
    for z in (3.45, 4.49, 4.81):
        f.box(mid, z, 6.79, .34, .075, trim, .15)
    if m.detail:
        for x in (2.95, 3.77, 4.59):
            m.column(*f.xy(x, .33), 4.52, .105, .14, metal("9a3830"), 8, .045)
            f.box(x, 4.64, .045, .22, .04, iron, .24)
        f.box(1.56, 1.08, .04, .09, .4, iron, .14)

    # Broad show window with four transoms over a tripartite lower light.
    f.panel(mid, 4.87, 5.62, 2.92, iron)
    for x, w in [(1.31, 1.22), (mid, 2.72), (5.49, 1.22)]:
        f.panel(x, 4.94, w, 2.09, room_window("59717b", *f.pt(x, 4.94)), .075)
    f.row(4, 7.15, .51, 1.27, glass("50636a"), .62, .075)
    for z, depth, h, paint in [(7.74,.21,.13,iron), (7.87,.39,.25,iron),
                                (8.12,.49,.07,edge)]:
        f.box(mid, z, 6.79, depth, h, paint, depth/2)

    for row, (z, h) in enumerate([(9.35, 2.18), (12.86, 1.93), (15.97, 1.48)]):
        for i, x in enumerate((1.18, mid, 5.62)):
            f.panel(x, z, 1.15, h, shadow)
            f.panel(x, z+.055, .973, h-.11,
                    room_window("59727e" if i != row else "48636e", *f.pt(x, z+h*.5)), .066)
            f.box(x, z-.105, 1.32, .21, .105, stone, .07)
            f.box(x, z+h, 1.28, .17, .185, stone if row<2 else "cdb9a9", .06)
            f.panel(x, z+h*.49, 1.04, .08, iron, .096)
            if m.detail:
                for dx in (-.52,.52):
                    f.box(x+dx, z, .072, .09, h, iron, .059)
                if row < 2:
                    f.box(x, z+h+.18, 1.44, .27, .08, "947a69", .102)
                    for j in range(3):
                        f.panel(x, z+h+.27+j*.065, 1.14-.29*j, .065, "c0785d", .036)

    # Bracketed sheet-metal crown.
    f.box(mid, 18.36, 6.79, .15, .89, iron, .07)
    for z, d, h in [(18.31,.27,.09), (19.1,.41,.15), (19.25,.53,.1)]:
        f.box(mid, z, 6.79, d, h, edge, d/2)
    for i in range(8):
        x = .24+i*.9
        f.box(x, 18.43, .17, .28, .67, iron, .215)
        if m.detail:
            f.box(x, 18.93, .23, .34, .15, edge, .24)
            f.box(x, 18.42, .21, .22, .11, edge, .195)

    for a, b in ((N,NW), (NW,SW), (SW,S)):
        wall = m.wall(a,b)
        wall.box(wall.length/2, 19.25, wall.length-.06, .16, .21, "998e82", -.09)
    # Low rear plant and a dark access enclosure along the south side.
    # Project the hotel party line into frontage and depth coordinates.
    dx, dy = SW[0]-S[0], SW[1]-S[1]
    slope = (dx*f.cs + dy*f.sn) / (dy*f.cs - dx*f.sn)

    def enclosure(eave):
        front, rear = 13.715-eave, 19.965+eave
        south = .32-eave
        return [f.xy(slope*front+south, -front), f.xy(2.75+eave, -front),
                f.xy(2.75+eave, -rear), f.xy(slope*rear+south, -rear)]

    m.prism(enclosure(0), 19.25, 20.61, brick("765549"), cap=False)
    m.prism(enclosure(.055), 20.61, 20.72, "535356", bottom=True)
    for x, back in [(4.7,14.9),(4.7,16.38),(4.7,17.86),(3.54,17.86)]:
        f.box(x, 19.25, .93, 1.16, .77, metal("aca9a0"), -back)
        if m.detail:
            m.column(*f.xy(x,-back),20.02,.35,.047,iron,10)
            m.column(*f.xy(x,-back),20.067,.1,.035,edge,8)
    f.box(3.83, 19.25, 1.12, 2.29, .22, iron, -8.83)
    f.box(3.83, 19.47, .99, 2.16, .06, glass("748084"), -8.83)
    if m.detail:
        for back in (8.4,9.26):
            f.box(3.83, 19.53, 1.06, .058, .05, edge, -back)
