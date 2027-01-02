from art import ashlar, brick, glass, metal, rectangle, room_window, clear_glass

PLACE = dict(name="150 Varick Street", group="building",
             at=[-74.00536111, 40.72602766], angle=-6.844,
             replace=[[0, 0, 4, 4]], view=[-2, -3, 21, 18.53, 55, 39],
             frame=365)

X, Y = 15.054, 32.276
stone = ashlar("e7d6b8")
lip = "f6e6c8"
red = brick("985345")
iron = metal("383839")
slate = "514e50"


def build(m):
    ring = rectangle(0, 0, 2*X, 2*Y)
    walls = m.walls(ring)
    # Open the Spring corner back to a glazed return on both terrace floors.
    dx, dy = (2*X-1)/5, (2*Y-1)/11
    east, north = -X+2*dx+.5, -Y+dy+.5
    recess = [(east, -Y), *ring[1:], (-X, north), (east, north)]
    start = 0
    for z in (21.4, 25.3):
        m.prism(ring, start, z, stone, cap=slate)
        m.prism(recess, z, z+2.75, stone, cap=False)
        for x in (-X+.47, -X+.5+dx, east):
            m.box(x, -Y+.47, z, .94, .94, 2.75, stone, top=False, bottom=False)
        for w, count in [(m.wall((-X, north), (east, north)), 2),
                         (m.wall((east, -Y), (east, north)), 1)]:
            for i in range(count):
                s = (i+.5)*w.length/count
                w.panel(s, z+.06, w.length/count-.3, 2.58, glass("364146"), .04)
        m.quad((-X, -Y, z+2.75), (-X, north, z+2.75),
               (east, north, z+2.75), (east, -Y, z+2.75), "a19580")
        start = z+2.75
    m.prism(ring, start, 40.13, stone, cap=False)
    for z, h, over, paint in [(8.57, .22, .16, "bcaa90"), (8.79, .29, .32, lip),
                              (36.14, .26, .25, lip), (39.92, .21, .16, "c2ad90"),
                              (40.13, .38, .29, lip)]:
        m.box(0, 0, z, 2*(X+over), 2*(Y+over), h, paint, top=slate if z > 40 else paint, bottom=False)

    for side, w in enumerate(walls):
        count = 5 if side%2 == 0 else 11
        step = (w.length-1)/count
        width = step-.94
        w.box(w.length/2, 40.51, w.length-(.92 if side%2 else 0), .46, .58, stone, -.23)
        for i in range(count):
            s = .5+(i+.5)*step
            retail(m, w, side, i, s, width)
            terrace = (side == 0 and i < 2) or (side == 3 and i == 10)
            for f in range(2, 9):
                z = 9.7+(f-2)*3.9
                w.panel(s, z-.83 if f > 2 else z-.49, width,
                        .72 if f > 2 else .38, red, .04)
                if terrace and f in (5, 6):
                    w.panel(s, z, width, 1.05, clear_glass("97bcc1"), -.22)
                    w.box(s, z+1.05, width+.06, .09, .07, iron, -.22)
                    for d in (-.48, 0, .48):
                        w.box(s+d*width, z, .06, .09, 1.05, iron, -.22)
                else:
                    sash(m, w, s, z, width, 2.8, f == 8)
            for sign in (-1, 1):
                sash(m, w, s+sign*step*.226, 36.72, step*.36, 2.7, False, 2)
            if m.detail:
                for j in range(5):
                    w.panel(s+(j-2)*.55, 39.6, .29, .19, "b8a183", .06)
                if i:
                    w.box(s-step/2, 33.94, .34, .22, 1.98, lip, .09)
                    w.box(s-step/2, 35.92, .58, .34, .22, stone, .12)
    rooftop(m)


def sash(m, w, s, z, width, h, arch=False, panes=5):
    tint = room_window("516472", *w.pt(s, z))
    flat = h-.48 if arch else h
    w.panel(s, z, width, flat, tint, .055)
    if arch:
        n = 8 if m.detail else 4
        for j in range(n):
            def curve(k, rise):
                t = 2*k/n-1
                return w.pt(s+width*t/2, z+flat+rise+.48*(1-t*t), .055)
            a, b = curve(j, 0), curve(j+1, 0)
            mid = w.pt(s, z+flat, .055)
            m.tri(mid, b, a, tint)
            m.quad(a, b, curve(j+1, .18), curve(j, .18), "bdab8e")
    if m.detail:
        for j in range(1, panes):
            w.panel(s+width*(j/panes-.5), z, .084, flat, iron, .094)
        for y in (.05, flat*.34, flat*.69, flat-.05):
            w.panel(s, z+y-.04, width, .08, iron, .117)
        w.box(s, z-.11, width+.09, .2, .11, lip, .073)


def retail(m, w, side, i, s, width):
    sash(m, w, s, 5.55, width, 2.65)
    entry = side == 3 and i == 5
    dock = side in (1, 2) and i < 2
    if entry:
        for sign in (-1, 1):
            w.box(s+sign*2.19, 0, 1.38, .84, 5.35, stone, .37)
            w.box(s+sign*2.19, 3.23, .34, .31, .25, iron, .88)
            w.box(s+sign*2.19, 3.48, .42, .36, .23, "fff2cd", .88)
        w.box(s, 4.25, 3, .84, 1.1, stone, .37)
        w.box(s, 5.35, 6, 1.12, .32, lip, .46)
        w.panel(s, .04, 3, 4.21, glass("655e4e"), .12)
        if m.detail:
            for j in range(21):
                w.box(s+(j-10)*.27, 5.15, .14, .19, .2, lip, .87)
            for j in range(-1, 2):
                w.panel(s+j*.76, 0, .065, 4.25, metal("c1b9a5"), .16)
            w.panel(s, 2.55, 3, .11, lip, .16)
        return
    w.panel(s, 0, width, 4.32, iron, .049)
    if not dock:
        w.panel(s, .32, width-.18, 3.02, glass("405056"), .082)
    if m.detail:
        if dock:
            for k in range(9):
                w.panel(s, .4+k*.4, width, .09, "686765", .09)
        else:
            for k in (-1, 1):
                w.panel(s+k*width*.21, .3, .1, 3.08, iron, .12)
        for k in range(7):
            w.arch(s+(k-3)*width/7, 4.58, .48, .73, "bca98c", .06, 5)


def rooftop(m):
    m.box(6, 0, 40.51, 6.3, 8.6, 3.19, "938c81", top="bcb8ab")
    for y, r, h in [(1.6, 2.32, 4.24), (-2.58, 1.48, 3.1)]:
        n = 16 if m.detail else 10
        m.column(6, y, 43.7, r, h, "84634d", n, cap=False)
        m.column(6, y, 43.7+h, r, 1.16, metal("585657"), n, upper=.12)
        if m.detail:
            for k in range(5):
                m.column(6, y, 43.88+k*(h-.38)/4, r+.052, .075, iron, n, cap=False)
    for j in range(8):
        y = -23.1+6.6*j
        m.box(-.75, y, 40.51, 3.52, 3.57, .58, "c7c5bc", top="eee9db")
        if m.detail:
            m.box(-.75, y, 41.09, 3.21, 1.43, .1, "b1bab8")
    m.box(12.6, 19, 40.51, 3.25, 13, 2, "99958d", top="ded8cc")
    m.box(5.25, 21, 40.51, 7, 3.1, 1.6, "747271", top="393c41")
    for y in (11, 15):
        m.box(5.25, y, 40.51, 7, 2.8, 1.3, "a9a79e", top="e1ddd1")
        if m.detail:
            for j in range(5):
                for d in (-.65, .65):
                    m.column(2.55+j*1.35, y+d, 41.81, .51, .13, iron, 8)
