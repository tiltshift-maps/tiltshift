"""Third Avenue faces local +X. The row climbs towards +Y."""
from art import brick, glass, metal, window

PLACE = dict(name="194 Third Avenue", at=[-73.98591204, 40.73560867],
             angle=-29.10121, group="building", replace=[[0, 0, 1.6, 1.6]],
             frame=320, view=[10, 0, 8.1, 20.85, 54, -56])

D, W = 15.181, 3.565
iron = metal("35383b")
bronze = metal("504942")
cream = brick("e5ccb0")
stone = "efdac1"
tar = "857e79"
sash = metal("292f32")


def build(m):
    # CityGML sections registered to the footprint instead of the tile offset.
    edges = [-D, -11.91, -2.86, 1.04, D]
    for a, b, h in zip(edges, edges[1:], (4.8, 8.8, 11.8, 16.1)):
        if a == -D:
            # Command 44 supplies this corner up to the shared roof plane.
            rear = [(-14.61448, -W), (b, -W), (b, W), (a, W),
                    (a, 1.525), (-14.61631, 1.51902)]
            m.prism(rear, 0, h, cream, cap=tar, bottom=True)
        else:
            m.box((a+b)/2, 0, 0, b-a, W*2, h, cream, top=tar)
        for side in (-1, 1):
            m.box((a+b)/2, side*(W-.095), h, b-a, .19, .21, "b6a292")
        m.box(a+.09, 0, h, .18, 2*W-.38, .21, "b6a292")
        if m.detail:
            for j in range(1, int(b-a)):
                m.box(a+j, 0, h, .032, 6.75, .024, "968e87")
    f = m.wall((D, -W), (D, W))
    # Dark projecting sills, tall single hung windows shortening upwards.
    def opening(wall, s, z, height, occupied, width=1.16):
        assert width > .22 and height > .3
        wall.box(s, z, width, .10, height, sash, .04)
        wall.panel(s, z+.09, width-.16, height-.18, (window if occupied else glass)("536471"), .125)
        wall.box(s, z-.12, width+.17, .26, .12, iron, .105)
        wall.box(s, z+height*.47, width-.09, .10, .074, sash, .105)
        if m.detail:
            wall.box(s, z+height, width+.14, .145, .085, stone, .046)
            for dx in (-.42, .42):
                wall.box(s+dx, z-.22, .105, .16, .10, bronze, .055)

    for i, (z, h) in enumerate(((5.12, 2.71), (9.08, 2.42), (12.58, 2.09))):
        for j, s in enumerate((1.31, W, 5.82)):
            opening(f, s, z, h, (i, j) in {(0, 1), (2, 0)})
    # Box air conditioner under the top right sash.
    f.box(5.82, 12.69, .74, .48, .42, "c5bcae", .22)
    f.panel(5.82, 12.75, .62, .3, iron, .49)
    if m.detail:
        for j in range(4):
            f.panel(5.82, 12.78+j*.064, .57, .025, "898884", .52)

    # The upper cornice has a deep soffit and a second rank of small teeth.
    for z, depth, h, paint in ((15.31,.24,.14,bronze), (15.45,.18,.54,iron),
                               (15.99,.78,.14,iron), (16.13,.88,.11,bronze),
                               (16.24,.96,.12,iron)):
        f.box(W, z, 2*W, depth, h, paint, depth/2)
    for i in range(7):
        s = .205+i*1.12
        f.box(s, 15.20, .19, .34, .79, iron, .17)
        f.box(s, 15.68, .23, .64, .31, bronze, .32)
        if m.detail:
            f.box(s, 15.88, .27, .76, .11, sash, .38)
            f.box(s, 15.13, .23, .38, .07, bronze, .19)
    if m.detail:
        for i in range(24):
            f.box(.34+i*.28, 15.81, .115, .21, .18, bronze, .285)

    # Separate left residential entry and shop with a central door.
    f.box(W, 0, 6.62, .15, 3.49, bronze, .074)
    for s, width, door in ((.9,1.01,True),(2.37,1.56,False),
                           (3.96,1.34,True),(5.77,1.98,False)):
        assert width > .24
        f.panel(s, .18 if door else .42, width, 2.55 if door else 2.31,
                glass("415159" if door else "667880"), .18)
        f.panel(s, 2.85, width, .50, glass("59666b"), .18)
        if m.detail:
            for t in (-1,1):
                f.box(s+t*width/2, .09, .06, .12, 3.32, "ac9e89", .16)
            if door:
                f.box(s+.33, .92, .045, .14, .49, "d6c6aa", .19)
            else:
                f.box(s, .15, width-.09, .1, .19, "b8ab9a", .16)
    f.box(W, 3.49, 6.68, .28, 1.24, "c9b399", .14)
    f.panel(W, 3.61, 6.41, .96, stone, .31)
    for z in (3.42,4.73):
        f.box(W, z, 6.83, .43, .07, bronze, .215)
    for s in (.14,6.99,1.5):
        f.box(s, 0, .255 if s != 1.5 else .14, .26, 3.41, stone, .13)
    # Small iron landing at the right-hand long window.
    f.box(5.8, 4.94, 1.94, .83, .095, iron, .415)
    for s in (5.0,6.6):
        m.beam(f.pt(s,4.36), f.pt(s,4.97,.71), .05, iron)
    for s in (4.88,6.72):
        f.box(s, 5, .055, .055, 1.05, iron, .78)
        f.box(s, 6, .055, .78, .055, iron, .39)
    f.box(5.8, 6, 1.89, .055, .055, iron, .78)
    if m.detail:
        for j in range(1,10):
            f.box(4.88+j*.184, 5, .034, .034, 1.01, iron, .78)

    for x, z in ((1.04,12.54),(-2.86,9.35),(-11.91,5.57)):
        rear = m.wall((x,W),(x,-W))
        for i,s in enumerate((1.43,3.565,5.7)):
            opening(rear,s,z,1.94,(x,i) in {(1.04,2),(-11.91,1)},1.02)
    # Low rectangular stair cover with a dogleg and a smaller rear monitor.
    for x,y,z,w,d,h in ((6.9,-.64,16.1,5.9,1.77,1.52),
                        (9.01,1.01,16.1,1.68,1.53,1.52),
                        (-7.78,.26,8.8,3.75,4.35,1.07)):
        m.box(x,y,z,w,d,h,"a58d7c",top="716c68")
        m.box(x,y,z+h,w+.16,d+.16,.10,"aba29a")
        m.box(x,y,z+h+.1,w-.15,d-.15,.04,tar)
    for x,y,z in ((2.27,1.92,16.1),(-4.21,-1.59,8.8),(-13.83,-1.92,4.8)):
        m.box(x,y,z,.98,.89,.24,"736c65")
        m.column(x,y,z+.24,.34,.46,metal("b6b4aa"),10)
        m.column(x,y,z+.70,.41,.11,iron,10)
