"""35 Union Square West. Local +X runs from the yard toward the park."""
from art import brick, glass, metal, room_window, window

PLACE = dict(name="35 Union Square West", at=[-73.99090437, 40.73693783],
             angle=-28.905696, group="building", view=[20, 0, 10, 20.20, 39, -60],
             detail=65, replace=[[0, 0, 3, 3]])

X, Y, H = 21.996, 4.895, 18.81
red = brick("ab503e")
buff, light, shade = "dbb993", "f5dbaf", "936a51"
iron, bronze = metal("302f34"), metal("84604b")


def segment(m, wall, center, width, spring, rise, paint, out, trim=False):
    # Shallow segmental heads and the alternating wedge stones above.
    def point(i, extra):
        t = i / 5 - 1
        return wall.pt(center + t*(width/2+extra),
                       spring + rise*(1-t*t) + extra*(1-.8*t*t), out)
    for i in range(10):
        if trim:
            m.quad(point(i, 0), point(i+1, 0), point(i+1, .21), point(i, .21),
                   light if i in (0, 4, 5, 9) else paint)
        else:
            def base(j):
                return wall.pt(center+(j/5-1)*width/2, spring-.04, out)
            m.quad(base(i), base(i+1), point(i+1, 0), point(i, 0), paint)


def front(m, w):
    mid = Y
    w.panel(mid, 4.91, 2*Y, H-4.91, red, .03)
    # Cast storefront, private door on left and recessed restaurant entry.
    w.panel(mid, 0, 2*Y, 4.91, iron)
    for i, (start, end) in enumerate(((.14, 1.36), (1.48, 3.65), (3.94, 5.89),
                                      (6.05, 7.19), (7.29, 9.64))):
        c, width = (start+end)/2, end-start
        pane = (window if i == 2 else glass)("51646c")
        depth = .075 if i == 2 else .21
        w.panel(c, .17, width, 3.83, pane, depth)
        if m.detail:
            for z in (1.12, 2.23, 2.85, 3.45):
                w.panel(c, z, width, .095 if z == 2.23 else .045, iron, depth+.046)
            if width > 1.5:
                w.panel(c, .17, .065, 3.83, iron, depth+.05)
            if i in (0, 2):
                w.box(end-.15, .86, .05, .09, .48, buff, depth+.07)
    for s in (.08, 1.42, 5.97, 7.24, 9.71):
        w.box(s, 0, .14, .26, 4.05, iron, .14)
    m.column(*w.xy(3.8, .26), 0, .16, 4.1, iron)
    w.box(mid, 4.02, 9.77, .49, .95, bronze, .23)
    w.box(mid, 4.94, 9.78, .61, .13, light, .28)
    for floor, z in enumerate((5.21, 9.42, 13.63)):
        arch = floor == 2
        height = 2.6 if arch else 3.08
        for bay, (s, width) in enumerate(((1.96, 2.55), (mid, 1.59), (7.83, 2.55))):
            color = ("577080", "465b6d", "62747b")[(bay+floor*2)%3]
            pane = (window if (floor, bay) in ((0, 2), (2, 1)) else glass)(color)
            w.panel(s, z-.08, width+.18, height+.16, iron, .08)
            w.panel(s, z, width, height, pane, .12)
            for sign in (-1, 1):
                w.box(s+sign*(width/2+.145), z-.08, .13, .16, height+.16, buff, .11)
            w.box(s, z-.16, width+.46, .32, .14, light, .15)
            if arch:
                segment(m, w, s, width+.18, z+height+.04, .27, iron, .111)
                segment(m, w, s, width, z+height, .24, pane, .13)
                segment(m, w, s, width+.2, z+height+.055, .27, "c47254", .17, True)
            else:
                w.box(s, z+height+.08, width+.43, .23, .26, buff, .13)
            if bay != 1:
                w.panel(s, z, .10, height+(.26 if arch else 0), iron, .19)
            for ratio in (.26, .62):
                w.panel(s, z+height*ratio, width, .083, iron, .18)
            if m.detail:
                for sign in (-1, 1):
                    w.panel(s+sign*(width/2-.055), z, .06, height, iron, .175)
                if not arch:
                    w.box(s, z+height+.32, width+.55, .31, .09, light, .15)
        if floor < 2:
            for dz in (3.19, 3.99):
                w.box(mid, z+dz, 9.76, .23, .105, buff, .13)
            for s in (.28, 9.51):
                w.box(s, z+3.19, .52, .22, .9, light, .15)
                if m.detail:
                    m.beam(w.pt(s, z+3.64, .26), w.pt(s, z+3.64, .34), .183, shade, 10)
    # High brick attic, stepped stone coping and end blocks.
    for z, h, d, paint in ((17.06, .14, .29, shade), (17.2, .16, .44, light),
                            (18.51, .19, .31, buff), (18.70, .11, .46, light)):
        w.box(mid, z, 9.77, d, h, paint, d/2)
    for s in (.32, 9.47):
        w.box(s, 17.36, .45, .26, 1.15, buff, .14)
        if m.detail:
            w.box(s, 18.37, .61, .34, .15, light, .18)


def build(m):
    ring = [(-X, -Y), (X, -Y), (X, Y), (-X, Y)]
    shell = brick("896052")
    m.prism(ring, 0, H-.56, shell, cap="868588")
    front(m, m.wall(ring[1], ring[2]))
    rear = m.wall(ring[3], ring[0])
    for z in (5.55, 9.76, 13.97):
        for s in (1.53, 3.56, 6.23, 8.26):
            rear.panel(s, z, 1.41, 2.43, iron)
            rear.panel(s, z+.1, 1.21, 2.22, room_window("526777", *rear.pt(s, z)), .084)
            if m.detail:
                rear.panel(s, z+1.22, 1.27, .08, iron, .13)
                rear.box(s, z-.09, 1.6, .26, .12, buff, .08)
    rear.panel(2, .04, 1.6, 3.35, iron)
    for side in (-1, 1):
        m.box(0, side*(Y-.12), H-.56, 2*X, .24, .56, shell, top=buff)
        m.box(side*(X-.14), 0, H-.56, .28, 2*Y-.48, .56, red, top=buff)
    # Low service plant behind the parapet and a few smaller vent curbs.
    for x, y, a, b, h in ((17.8, -2.27, 3.42, 3.19, 1.74),
                           (10.4, 2.87, 2.25, 1.64, 1.07),
                           (-13.8, .82, 3.9, 2.64, 1.45)):
        m.box(x, y, H-.56, a, b, h, metal("69696a"))
        m.box(x, y, H+h-.56, a+.16, b+.16, .13, metal("c1bcb0"))
        if m.detail:
            for j in range(4):
                m.box(x+a/2, y, H+h-.8-j*.15, .09, b*.7, .075, iron)
    for x, y in ((14, -3), (8, 3), (-4, 2.6), (-17, -2.2)):
        m.column(x, y, H-.56, .34, .92, bronze, 8)
        m.column(x, y, H+.36, .44, .12, iron, 8)
