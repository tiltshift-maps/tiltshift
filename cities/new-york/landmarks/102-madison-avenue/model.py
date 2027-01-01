"""Madison and East 29th. Local east faces Madison."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="102 Madison Avenue", at=[-73.98537438, 40.74493412],
             angle=-28.96, group="building", replace=[[0, 0, 4, 4]],
             detail=60, view=[4, -4, 26, 19.08, 32, -8])

X, Y = 14.446, 14.968
buff = ashlar("e7dac3")
trim = "f2e3cc"
wall = brick("a48777")
rib = brick("b69b87")
iron = metal("39383a")
roof = "8e8782"


def street(m, f, avenue):
    length = f.length
    pitch = (length - .66) / 5
    mid = length / 2
    f.panel(mid, 0, length, 9.25, buff, .025)
    f.panel(mid, 0, length, .69, "776966", .055)
    for z, h, depth, paint in [(5.03, .19, .23, buff), (8.83, .32, .29, buff),
                               (9.15, .18, .48, trim), (37.96, .48, .24, buff),
                               (38.44, .17, .36, trim), (45.51, .49, .21, buff),
                               (46, .30, .32, trim)]:
        f.box(mid, z, length, depth, h, paint, depth/2)
    for j in range(5):
        s = mid + (j-2)*pitch
        width = pitch - 1.1
        lobby = avenue and j == 3
        door = lobby or (avenue and j in (1, 2)) or (not avenue and j == 0)
        sill = .06 if door else .71
        f.panel(s, sill, width+.34, 4.74-sill, iron, .09)
        f.panel(s, sill+.09, width, 3.78-sill, glass("516068"), .135)
        f.panel(s, 5.69, width+.18, 2.89, iron, .075)
        f.panel(s, 5.81, width, 2.64, room_window("51616b", *f.pt(s, 5.81)), .12)
        f.box(s, 5.49, width+.42, .24, .2, trim, .14)
        if lobby:
            f.box(s, 3.46, width+.41, 2.22, .38, iron, 1.1)
            f.box(s, 3.84, width+.53, 2.32, .07, metal("656369"), 1.15)
        if m.detail:
            for k in (-1, 1):
                f.panel(s+k*width/6, 5.8, .13, 2.68, iron, .16)
                f.box(s+k*width*.49, sill, .16, .26, 3.85-sill, iron, .16)
            f.panel(s, 7.48, width, .105, iron, .17)
            for k in (-1, 0, 1):
                f.panel(s+k*width/4, sill, .07, 3.86-sill, iron, .19)
            if door:
                f.box(s, 2.87, width*.53, .32, .14, iron, .19)
                for k in (-1, 1):
                    f.panel(s+k*.13, .9, .06, 1.27, "c8aa76", .24)

        # Ten ranks of three sashes per bay. Broad outer piers rise into
        # raised parapets while the middle bays terminate in a lower frieze.
        outer = j in (0, 4)
        if outer:
            f.box(s, 46.3, pitch+.31, .58, .67, rib, -.06)
            f.box(s, 46.97, pitch+.42, .71, .16, trim, -.06)
        for i in range(10):
            z = 9.68 + 3.59*i
            if i >= 8:
                z += .23
            h = 2.32 if i < 8 else 2.22
            if m.detail:
                f.box(s, z-.13, width+.23, .2, .13, "d9c4a9", .095)
                if i < 7 and not outer:
                    f.panel(s, z+h+.54, .18, .18, iron, .06)
            for k in (-1, 0, 1):
                u = s + k*width/3
                w = width/3-.43
                window = room_window("485560", *f.pt(u, z))
                if m.detail:
                    f.panel(u, z, w+.14, h, "473933", .045)
                    f.panel(u, z+.085, w-.04, h-.17, window, .09)
                    f.panel(u, z+1.08, w, .095, iron, .135)
                else:
                    f.panel(u, z, w, h, window, .07)
        if m.detail:
            for k in range(-3, 4):
                u = s+k*pitch/7
                f.panel(u, 38.07, .29, .24, "bca287", .28)
                f.panel(u, 45.62, .28, .25, "bca287", .24)
                if outer:
                    f.box(u, 45.55, .41, .21, 1.14, trim, .29)
                    f.panel(u, 45.84, .23, .61, "cab397", .43)
    for i in range(6):
        s = mid + (i-2.5)*pitch
        f.box(s, 9.33, .61, .22, 28.63, rib, .07)
        f.box(s, 38.61, .61, .22, 6.9, rib, .07)
        f.box(s, 44.98, .7, .35, 1.45, buff, .1)
        if m.detail:
            f.box(s, 46.43, .78, .42, .16, trim, .11)
            f.panel(s, 45.14, .28, .98, "b79779", .32)


def tanks(m):
    for x, shade in [(-.38, "927158"), (5.11, "ad8563")]:
        n = 14 if m.detail else 8
        m.box(x, 4.29, 50.4, 3.1, 3.1, .53, iron)
        m.column(x, 4.29, 50.93, 2.15, 3.35, shade, n)
        m.column(x, 4.29, 54.28, 2.32, .99, metal("777472"), n, .16)
        if m.detail:
            for z in (51.12, 51.61, 52.31, 53.29, 54.08):
                m.column(x, 4.29, z, 2.19, .07, iron, n)


def build(m):
    # Clear the west tower ribs above its podium. Keep the low NW court.
    base = [(-X, -Y), (X, -Y), (X, Y), (-X, Y)]
    upper = [(-X, -Y), (X, -Y), (X, Y), (-14.29, Y),
             (-14.29, -5.2), (-X, -5.2)]
    main = upper[:3] + [(-9.07, Y), (-9.07, 7.53), (-14.29, 7.53)] + upper[4:]
    m.prism(base, 0, 12.39, wall, cap=roof)
    m.prism(upper, 12.39, 16.9, wall, cap=roof)
    m.prism(main, 16.9, 46.3, wall, cap=roof)
    street(m, m.wall(base[0], base[1]), False)
    street(m, m.wall(base[1], base[2]), True)
    for a, b in [(main[3], main[4]), (main[4], main[5])]:
        f = m.wall(a, b)
        for row in range(8):
            z = 17.1 + row*3.59
            for k in range(2):
                s = f.length*(.3+.4*k)
                f.panel(s, z, 1.31, 2.15, room_window("49545a", *f.pt(s, z)))

    # Seven CityGML surfaces include the split court and its headhouse.
    m.prism([(-X,-8.67), (-8.87,-8.67), (-8.87,1.6), (-14.29,1.6),
             (-14.29,-5.2), (-X,-5.2)], 46.3, 55.31 if m.detail else 55.4, brick("957665"), cap="b8ada1")
    m.prism([(1.46,10), (8.09,10), (8.09,12.22), (12.37,12.22),
             (12.37,Y), (1.46,Y)], 46.3, 50.7, rib, cap="b5aba0")
    m.box(-6.61, 13.49, 46.3, 4.92, 2.94, 3.2, rib, top="ccc0ae")
    m.box(2.31, 4.29, 46.3, 11.48, 5.36, 4.1, brick("947563"), top="686364")
    tanks(m)
    for x,y,w,d in [(0,-Y+.17,17,.32),(X-.17,0,.32,17.6)]:
        m.box(x, y, 46.3, w, d, .5, buff)
    if m.detail:
        for x in (-2.5, -.53, 1.44, 3.41):
            m.box(x, -3.21, 46.3, 1.83, 4.08, .46, iron)
            m.box(x, -3.21, 46.76, 1.64, 3.84, .09, glass("68797c"))
        for x in (-12.85, -10.48):
            m.box(x, -4.09, 55.31, 1.62, 3.3, .09, metal("676461"))
        for x in (3, 5.22, 7.44):
            m.box(x, 1.55, 47.22, 1.55, .2, 2.3, iron)
        m.box(-5.8, -2.3, 46.3, 1.22, 8.63, 1.12, metal("bbb5ac"))
        m.box(-4.13, -6.05, 46.3, 2.1, 1.13, 1.12, metal("bbb5ac"))
