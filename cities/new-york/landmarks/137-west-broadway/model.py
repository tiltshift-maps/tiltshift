"""Commercial Building, West Broadway. Local X runs south along the shop."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="137–139 West Broadway", at=[-74.00795009, 40.71676968],
             group="building", angle=-120.85746, replace=[[0, 0, 2, 2]],
             view=[0, -5.7, 11.1, 19.65, 59, 105])

F = -7.846
# The installed Thomas wall starts at y=8.390. Return to survey at the terrace.
PLAN = [(-5.030, F), (5.056, F), (5.060, 6.608), (3.647, 7.984),
        (-.510, 7.983), (-.510, 8.380), (-4.315, 8.380),
        (-4.315, 7.983), (-5.024, 6.612)]
stone = ashlar("c6ad91")
edge = "e3c9a3"
shade = "826957"
sash = "eedab5"
iron = metal("544b46")
rail = metal("b4a48d")


def build(m):
    m.prism(PLAN, 0, 22.49, brick("977666"), cap="d6d2c5")
    front = m.wall((0, F), (1, F))
    front.panel(0, 5.42, 10.05, 17.07, stone, .025)
    shop(m, front)
    levels = [(6.18, 3.01), (10.55, 2.79), (14.57, 2.57), (18.27, 2.29)]
    for j, (z, h) in enumerate(levels):
        front.box(0, z-.22, 10.04, .32, .17, shade, .13)
        front.box(0, z-.07, 10.04, .42, .12, edge, .16)
        for i in range(4):
            x = (i-1.5)*2.32
            opening(m, front, x, z, h, i, j)
        for x in (-4.81, 4.81):
            front.box(x, z+.05, .36, .24, h+.76, shade, .11)
            if m.detail:
                for k in range(7):
                    step = (h+.76)/7
                    front.box(x, z+.07+k*step, .38, .15, step-.05, stone, .22)
    for z, d, h, paint in [(21.34,.43,.14,shade), (21.48,.51,.12,edge),
                           (21.6,.35,.51,stone), (22.11,.77,.15,shade),
                           (22.26,.93,.15,edge), (22.41,1.02,.18,stone)]:
        front.box(0, z, 10.07, d, h, paint, d/2-.025)
    for i in range(5):
        x = (i-2)*2.39
        front.box(x, 21.05, .29, .61, 1.06, stone, .39)
        if m.detail:
            front.box(x, 21.77, .41, .62, .28, edge, .48)
            front.box(x, 20.94, .22, .41, .25, shade, .28)
            if i < 4:
                for k in range(1, 6):
                    front.box(x+k*.398, 21.73, .16, .32, .38, edge, .41)
    escape(m, front, levels)
    rear = m.wall(PLAN[3], PLAN[4])
    for z, h in levels:
        for x in (1.04, 3.10):
            rear.panel(x, z, 1.32, h-.16, "493e39")
            rear.panel(x, z+.09, 1.13, h-.37,
                       room_window("516371", *rear.pt(x, z)), .065)
            if m.detail:
                rear.panel(x, z+h*.48, 1.17, .075, sash, .09)
                rear.box(x, z-.1, 1.52, .24, .14, stone, .08)
    rooftop(m)


def opening(m, w, x, z, h, bay, floor):
    pane = room_window(("516b80", "46596a", "5a7382")[(bay+floor)%3], *w.pt(x, z))
    # Low segmental heads and raised shoulders around the first loft windows.
    def arch(width, height, rise, out, paint):
        w.panel(x, z, width, height-rise, paint, out)
        n = 10 if m.detail else 4
        def point(i):
            u = 2*i/n-1
            return w.pt(x+width*u/2, z+height-rise*u*u, out)
        for k in range(n):
            m.tri(w.pt(x, z+height-rise, out), point(k+1), point(k), paint)
    arch(2.15, h+.24, .38, .068, shade)
    if m.detail:
        arch(2.02, h+.18, .38, .095, edge)
        arch(1.83, h+.07, .36, .12, "6a5546")
    arch(1.68, h, .34, .15, sash)
    arch(1.50, h-.095, .32, .18, pane)
    w.panel(x, z+h*.54, 1.57, .095, sash, .208)
    if floor in (0, 3):
        w.panel(x, z, .072, h*.54, sash, .215)
    if m.detail:
        for sign in (-1, 1):
            w.box(x+sign*.99, z+.055, .11, .19, h-.24, stone, .134)
        w.box(x, z+h+.09, .68 if floor == 0 else .29, .24, .32, stone, .14)
        if floor == 0:
            w.box(x, z+h+.41, .85, .34, .09, edge, .18)
        if (floor, bay) in ((3, 1), (0, 2), (2, 0)):
            w.box(x+.32, z+.08, .63, .49, .41, "a39785", .26)
            for k in range(4):
                w.panel(x+.32, z+.14+k*.08, .52, .036, "554f48", .519)


def shop(m, w):
    w.panel(0, 0, 10.08, 5.42, iron, .04)
    w.box(0, 0, 10.06, .29, .63, "373339", .11)
    for i in range(4):
        x = (i-1.5)*2.32
        p = room_window("354853", *w.pt(x, 1.4))
        w.panel(x, 3.45, 1.86, 1.35, p, .09)
        w.panel(x, 4.10, 1.92, .11, iron, .13)
        if i%2:
            for sign in (-1, 1):
                u = x+sign*.45
                w.panel(u, .65, .86, 2.69, "725748", .082)
                w.panel(u, 1.26, .7, 1.96, p, .124)
                if m.detail:
                    w.panel(u, .78, .67, .36, iron, .12)
                    w.box(x+sign*.1, 1.48, .046, .12, .38, edge, .16)
        else:
            w.panel(x, 1.43, 1.87, 1.88, p, .1)
            if m.detail:
                for u in (x-.47, x+.47):
                    w.panel(u, .77, .79, .5, "706156", .095)
    for i in range(5):
        x = (i-2)*2.32
        w.box(x, .63, .31, .41, 4.4, iron, .21)
        w.box(x, 4.68, .49, .54, .32, "78675a", .26)
        if m.detail:
            for d in (-.095, 0, .095):
                w.panel(x+d, 1.01, .037, 3.53, "978575", .43)
            w.box(x, .63, .43, .49, .36, "69594f", .24)
    w.box(0, 5.01, 10.08, .6, .37, shade, .26)
    w.box(0, 5.38, 10.08, .79, .17, stone, .36)
    if m.detail:
        for i in range(29):
            w.box((i-14)*.33, 4.93, .13, .22, .22, edge, .56)
    w.box(1.41, 0, 6.75, 1.27, .65, "443e3c", .84)
    for i in range(3):
        w.box(3.48, 0, 2.02, .27, .48-i*.16, "71655a", 1.61+i*.27)
    for x in (-1.9, -.56, .78, 2.12):
        w.box(x, .65, .052, .06, .84, iron, 1.42)
    w.box(.11, 1.47, 4.08, .065, .06, iron, 1.42)


def escape(m, w, levels):
    def bar(x, y, z, X, Y, Z, r=.027):
        m.beam(w.pt(x, z, y), w.pt(X, Z, Y), r, rail, 4)
    last = (1.37, 4.08)
    for i, (sill, _) in enumerate(levels):
        z = sill+.03
        sign = 1 if i%2 else -1
        x = sign*(3.36 if i == 0 else 1.55)
        w.box(x, z-.13, 2.04, 1.45, .13, rail, .79)
        count = 12 if m.detail else 4
        for j in range(count+1):
            a = x-1+j*2/count
            bar(a, 1.49, z, a, 1.49, z+.92)
        bar(x-1, 1.49, z+.92, x+1, 1.49, z+.92, .043)
        a = x+sign
        bar(a, .22, z+.92, a, 1.49, z+.92, .04)
        for d in (.24, .85):
            bar(a, d, z, a, d, z+.92)
        if m.detail:
            for u in (x-.68, x+.68):
                bar(u, .02, z-.8, u, 1.26, z-.09, .046)
        x0, z0 = last
        x1 = x+sign*.47
        if i == 0:
            # Short hanging ladder flight, ending above the transoms.
            x1 = x + .91
        for d in (.65, 1.37):
            bar(x0, d, z0-.05, x1, d, z-.05, .087)
        bar(x0, 1.37, z0+.92, x1, 1.37, z+.92, .041)
        n = (8 if i == 0 else 15) if m.detail else 4
        for j in range(n+1):
            u = x0+(x1-x0)*j/n
            v = z0+(z-z0)*j/n
            bar(u, 1.37, v, u, 1.37, v+.92)
            if j < n:
                w.box(u, v-.066, .21, .73, .052, rail, 1.01)
        last = (x+sign*.47, z)


def rooftop(m):
    # Continuous coping with mitred corners around the short rear returns.
    inner = [(-4.84, F+.19), (4.866, F+.19), (4.87, 6.528), (3.57, 7.794),
             (-.70, 7.793), (-.70, 8.19), (-4.125, 8.19), (-4.125, 7.937),
             (-4.834, 6.566)]
    for ring in (PLAN, inner[::-1]):
        m.sides(ring, 22.49, ring, 22.85, "b5a28b")
    m.cap(PLAN, 22.85, "b5a28b", [inner])
    m.box(3.51, 1.1, 22.49, 2.53, 4.22, 2.22, brick("998476"), top="b2aa9f")
    m.box(3.51, 1.1, 24.71, 2.68, 4.35, .13, "c9c0b2")
    m.box(3.62, -2.11, 22.49, 2.14, 2.19, 1.02, "bcb2a2")
    for x, y, size in [(3.62,-2.11,1.17), (-1.65,1.76,.95), (.02,4.23,.85), (-2.74,6.11,.72)]:
        z = 23.51 if x > 3 else 22.49
        m.box(x, y, z, size, 1.23, .22, "897e70", top=glass("584f49"))
        if m.detail:
            m.box(x, y, z+.22, .065, 1.22, .05, "ada69c")
    for x in (.93, 2.09, 3.25):
        m.box(x, 6.85, 22.49, .93, 1.06, .77, "a29c8e", top="696662")
        if m.detail:
            m.column(x, 6.85, 23.26, .33, .09, metal("49494a"), 10)
