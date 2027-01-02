"""East 19th, looking up the block from the south side."""
from math import pi, cos, sin
from art import brick, glass, metal, room_window

PLACE = dict(name="131 East 19th Street", group="building",
             at=[-73.98583987, 40.73695985], angle=-28.57,
             replace=[[0, 0, 1, 1]], view=[-.32, -9.85, 9.6, 20.32, 47, 39],
             frame=340)

F = -10.305
C = -.33
plan = [(-4.063, F), (3.433, F), (3.433, -2.46), (3.407, -2.46),
        (3.406, 5.08), (3.43, 5.08), (3.43, 10.981), (-3.897, 10.98),
        (-3.897, 6.772), (-1.949, 6.772), (-1.948, -.998), (-4.063, -.998)]
stone, pale, shade = "dcc6a5", "f2dfbd", "b19676"
sash, iron = "332e2e", metal("37363b")


def build(m):
    m.prism(plan, 0, 18.74, brick("995c48"), cap="59565a")
    front = m.wall((0, F), (4, F))
    front.panel(C, 0, 7.46, 18.72, stone, .025)
    front.panel(C, 0, 7.45, 1.46, "ab8c6b", .05)

    def opening(w, x, z, b, h, paint=None, trim=True):
        assert b > .17 and h > .19 and w.length > 0
        pane = paint or room_window("485768", *w.pt(x, z))
        w.panel(x, z, b, h, sash, .075)
        w.panel(x, z+.08, b-.14, h-.16, pane, .095)
        if m.detail:
            w.panel(x, z+.49*h, b-.08, .06, sash, .12)
            if trim:
                for side in (-1, 1):
                    w.box(x+side*(b+.085)/2, z, .085, .155, h, pale, .075)
                w.box(x, z-.095, b+.27, .25, .095, pale, .11)
                w.box(x, z+h, b+.18, .16, .075, shade, .08)

    # Shallow stone archivolts and radial fluting above the outer lights.
    def fan(w, x, z, radius, rise, fill, ribs=True):
        n = 16 if m.detail else 8

        def point(i, pad, depth):
            a = i*pi/n
            return w.pt(x+(radius+pad)*cos(a), z+(rise+pad)*sin(a), depth)

        for i in range(n):
            m.tri(w.pt(x, z, .105), point(i, 0, .105), point(i+1, 0, .105), fill)
            m.quad(point(i, 0, .14), point(i, .105, .14),
                   point(i+1, .105, .14), point(i+1, 0, .14), pale)
            if ribs and m.detail and i:
                m.tri(w.pt(x, z, .13), point(i-.13, -.04, .13),
                      point(i+.13, -.04, .13), pale)

    def roundel(w, x, z, r):
        for j, color in enumerate((shade, pale, stone)):
            if j and not m.detail:
                break
            depth = .105+.02*j
            p = [w.pt(x+r*cos(i*pi/6), z+r*sin(i*pi/6), depth) for i in range(12)]
            for i in range(1, 11):
                m.tri(p[0], p[i], p[i+1], color)
            r *= .78 if not j else .44

    def course(z, h, depth, color):
        m.box(C, F-depth/2, z, 7.455, depth, h, color)

    for z in (1.4, 5.16, 15.04):
        course(z, .14, .27, pale)
        if m.detail:
            course(z-.075, .075, .18, shade)
            course(z+.14, .055, .205, stone)

    levels = [(1.98, 2.29), (5.57, 2.49), (9.14, 1.98), (12.55, 2.19), (15.55, 1.95)]
    left, right = C-2.43, C+2.43
    for x in (left, right):
        for floor, (z, h) in enumerate(levels):
            if floor == 0:
                if x == left:
                    pane = room_window("46505a", x, F, z)
                    opening(front, x, z, 1.38, 1.81, pane, False)
                    fan(front, x, z+1.81, .69, .69, pane, False)
                continue
            opening(front, x, z, 1.38, h)
            if floor == 2:
                fan(front, x, z+h+.09, .71, .6, shade)
            if floor == 3:
                fan(front, x, z+h, .69, .115, stone, False)
        if m.detail:
            for z in (8.36, 17.78):
                front.box(x, z, 1.53, .105, .48, shade, .05)
                for dx in (-.37, .37):
                    front.panel(x+dx, z+.06, .65, .36, pale, .13)
            for dx in (-.81, .81):
                roundel(front, x+dx, 12.05, .13)

    # Three facets continuing through the fourth story, tucked under a flat attic.
    def bow(d):
        return [(C-1.19-d, F), (C-.51-d/3, F-.55-d),
                (C+.51+d/3, F-.55-d), (C+1.19+d, F)]

    m.prism(bow(0), 1.51, 15.03, stone, bottom=True)
    for z in (1.52, 1.84, 5.13, 8.99, 11.43, 12.37, 14.91):
        m.prism(bow(.105), z, z+.12, pale, bottom=True)
        if m.detail:
            m.prism(bow(.068), z-.055, z, shade, bottom=True)
    for k, (a, b) in enumerate(zip(bow(0), bow(0)[1:])):
        w = m.wall(a, b)
        x = w.length/2
        for floor, (z, h) in enumerate(levels[:4]):
            width = .68 if k == 1 else .49
            opening(w, x, z+.015, width, h+.09,
                    room_window("415466", C, F-.55, z), False)
            if floor == 1:
                fan(w, x, z+h+.12, width/2, .28, shade, False)
            if m.detail:
                for side in (-1, 1):
                    w.box(x+side*(width/2+.045), z+.03, .085, .115, h, pale, .06)
                    w.box(x+side*(width/2+.045), z+h-.14, .135, .175, .13, shade, .09)
        roundel(w, x, 11.94, .268)
        if m.detail:
            for i in range(5):
                w.panel((i+.5)*w.length/5, 4.83, .055, .19, shade, .08)
    opening(front, C, 15.55, 1.36, 1.95)
    fan(front, C, 17.61, .67, .51, shade)

    for dx in (-3.49, -1.41, 1.41, 3.49):
        x = C+dx
        front.box(x, 5.37, .36, .135, 9.52, "e5cfad", .07)
        if m.detail:
            for i in range(10):
                front.box(x, 5.48+i*.92, .4, .21, .105, pale, .11)
                front.panel(x, 5.67+i*.92, .195, .54, stone, .155)
    for dx in (-3.52, -1.36, -.96, .96, 1.36, 3.52):
        x = C+dx
        front.box(x, 17.49, .25, .32, .95, pale, .16)
        front.box(x, 18.11, .31, .55, .31, stone, .285)
        if m.detail:
            for j in (-1, 0, 1):
                front.panel(x+j*.06, 17.58, .027, .47, shade, .34)
            front.panel(x, 18.18, .16, .16, shade, .59)
    course(18.42, .19, .64, iron)
    course(18.61, .13, .72, metal("50484a"))

    # Raised vestibule, transom and stone stair cheeks.
    front.box(right, 1.42, 1.55, .125, 2.99, sash, .07)
    for dx in (-.35, .35):
        front.panel(right+dx, 1.81, .57, 1.78, glass("272d34"), .16)
        front.panel(right+dx, 1.54, .58, .22, metal("a17d49"), .17)
    front.panel(right, 3.74, 1.32, .53, glass("554537"), .16)
    roundel(front, right, 4.79, .26)
    for i in range(7):
        m.box(right, F-2.33+i*.295, 0, 1.67, .295, (i+1)*.18, "555054")
    m.box(right, F-.206, 0, 1.67, .415, 1.44, "474344")
    for x in (right-1, right+1):
        m.box(x, F-1.24, 0, .33, 2.48, .98, stone)
        m.box(x, F-.24, .98, .33, .48, 1.19, pale)
        a, b = (x, F-2.24, .98), (x, F-.47, 2.17)
        for side in (-1, 1):
            u = x+.165*side
            m.tri((u, a[1], .98), (u, b[1], .98), (u, b[1], 2.17), stone)
        m.quad((x-.165, a[1], .98), (x+.165, a[1], .98),
               (x+.165, b[1], 2.17), (x-.165, b[1], 2.17), pale)
        for y, z in ((a[1], .98), (b[1], 2.17)):
            m.box(x, y, z-.04, .05, .05, .24, iron)
        m.beam((x, a[1], 1.17), (x, b[1], 2.36), .042, iron)
        if m.detail:
            m.column(x, F-.24, 2.17, .115, .21, shade, 8, upper=.19)
            m.column(x, F-.24, 2.38, .18, .095, "6d643e", 8)
    opening(front, left, .29, 1.27, .93, glass("333941"), False)
    opening(front, C, .05, 1, 1.18, glass("302c29"), False)
    for x in (-3.91, -1.76, .78):
        m.box(x, F-.89, 0, .16, .17, 1.16, pale)
    for h in (.19, .96):
        m.box(-1.565, F-.89, h, 4.69, .052, .055, iron)
    for i in range(1, 26 if m.detail else 10):
        m.box(-3.91+4.69*i/(26 if m.detail else 10), F-.89, .22, .036, .036, .79, iron)

    # Rear and facing light courts. Keep solid party walls at either end.
    for index, count in ((3, 3), (6, 4), (7, 2), (9, 3)):
        w = m.wall(plan[index], plan[index+1])
        for i in range(count):
            for z, h in levels:
                opening(w, w.length*(i+.5)/count, z+.18, .94, min(h-.25, 1.78),
                        trim=False)
                if m.detail:
                    w.box(w.length*(i+.5)/count, z+.08, 1.12, .2, .1, shade, .1)
    for w in m.walls(plan):
        if w.length > .25:
            w.box(w.length/2, 18.74, w.length, .155, .27, "8a6958", -.08)
    m.box(.52, 3.1, 18.74, 1.4, 2.1, .28, iron)
    m.box(.52, 3.1, 19.02, 1.27, 1.95, .115, glass("79858a"))
    if m.detail:
        for y in (2.54, 3.1, 3.66):
            m.box(.52, y, 19.135, 1.3, .07, .06, iron)
    for y in (-5.2, 8.27):
        m.box(-3.26, y, 18.74, .69, .98, 1.03, brick("945942"))
        m.box(-3.26, y, 19.77, .79, 1.08, .14, shade)
