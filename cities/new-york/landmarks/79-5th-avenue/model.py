"""The Knickerbocker, looking diagonally across Fifth and Sixteenth."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="Knickerbocker Building (79 Fifth Avenue)",
             at=[-73.99239495, 40.73696965], angle=-28.66, group="building",
             view=[-4, 1, 38, 18.57, 48, 136], detail=78, replace=[[0, 0, 4, 4]])

W, E, S, N = -23.94, 24.67, -16.35, 16.14
stone = ashlar("e3dbca")
cream = "f5ecd8"
shadow = "968976"
iron = metal("47494a")
back = brick("aa8067")
roof = "d2cec2"


def build(m):
    # The slot in the south wall starts at the lower terrace.
    perimeter = [(5.67, S), (14.26, S), (14.26, -15.36), (E, -15.36),
                 (E, -3.29), (21.77, -3.29), (21.77, 2.34), (E, 2.34),
                 (E, N), (W, N), (W, S), (.38, S)]
    court = [(.38, 2.8), (5.67, 2.8)]
    m.prism(perimeter, 0, 52.9, back, cap=False)
    m.cap([(.38, S), (5.67, S), *court[::-1]], 52.9, "948c80")
    m.prism(perimeter + court, 52.9, 68.9, back, cap=roof)
    # High L around the lower central roof, with an eastern service wing.
    high = [(-17.24, -9.97), (-8.6, -9.97), (-8.6, S), (-2.9, S),
            (-2.9, -10.2), (-3.38, -10.2), (-3.38, 8.87), (11.46, 8.87),
            (11.46, 3.25), (10.45, 3.25), (10.45, -4), (17.44, -4),
            (17.44, 2.57), (18.05, 2.57), (18.05, -.65), (18.84, -.65),
            (18.84, -9.11), (E, -9.11), *perimeter[4:9], (-17.24, N)]
    m.prism(high, 68.9, 73, brick("c1aa93"), cap="e4e0d5")
    for a, b, n in [((W, N), (W, S), 5), ((E, N), (W, N), 8)]:
        frontage(m, m.wall(a, b), n)

    # Narrow returns and the three stacks flanking the shaft.
    m.box(W+.56, S+.06, 0, 1.12, .2, 68.9, stone)
    m.box(E-.05, N-.56, 0, .2, 1.12, 68.9, stone)
    for x, start, stop, bays in [(E, -15.36, -3.29, (4, 8)),
                                 (21.77, -3.29, 2.34, (1.55, 4)),
                                 (E, 2.34, N, (3.3,))]:
        side = m.wall((x, start), (x, stop))
        for f in range(4, 16):
            for u in bays:
                pane(side, u, 6.05+4.13*f, 1.42, 2.5)
    for z in (23, 39.5, 56, 68.3):
        m.box(E-.23, -.47, z, .26, 5.65, .34, iron)
    for x, a, b in [(.38, S, 2.8), (5.67, 2.8, S)]:
        side = m.wall((x, a), (x, b))
        for z in (53.8, 57.9, 62, 66):
            for u in range(2, 19, 3):
                pane(side, u, z, 1.55, 2.35)
    rooftop(m)


def pane(wall, s, z, width, h, out=.08):
    wall.panel(s, z, width, h, room_window("425665", *wall.pt(s, z)), out)


def frontage(m, wall, n):
    L = wall.length
    pitch = (L-1.1)/n
    wall.panel(L/2, 0, L, 68.9, stone, .03)
    # Limestone water tables and the shallow surviving parapet.
    for z, h, d in [(5.75, .32, .4), (10.04, .47, .62), (14.45, .52, .68),
                    (47.75, .28, .36), (51.73, .56, .56),
                    (56.05, .22, .3), (64.15, .39, .52), (68.36, .54, .42)]:
        wall.box(L/2, z, L+.24, d+.08, h, cream, d/2)
        if m.detail:
            wall.panel(L/2, z-.19, L, .19, shadow, .1)
    if m.detail:
        for z in (14.12, 51.44, 68.07):
            for j in range(n*9):
                wall.box(.55+(j+.5)*pitch/9, z, .29, .36, .26, cream, .22)
    for i in range(n+1):
        u = .55 + i*pitch
        wall.box(u, 0, 1.05, .38, 10.04, stone, .18)
        wall.box(u, 51.1, .78, .48, .95, cream, .22)
        if m.detail:
            for j in range(1, 18):
                wall.panel(u, .55*j, 1.05, .055, shadow, .41)
            for z in (9.45, 14, 55.43, 67.45):
                wall.box(u, z, .63, .51, .8, cream, .23)
                wall.panel(u, z+.08, .32, .54, "c2b397", .52)

    for i in range(n):
        u = .55+(i+.5)*pitch
        end = i in (0, n-1)
        portal = n == 5 and end
        span = pitch-1.08
        width = 3.18 if portal else span
        wall.panel(u, .18, width, 5.47, glass("35434a"), .09)
        wall.panel(u, 6.22, span, 3.43, glass("465762"), .09)
        wall.box(u, 9.35, .74, .45, .82, cream, .22)
        if portal:
            for sign in (-1, 1):
                wall.box(u+sign*2, .04, .73, .61, 5.67, cream, .29)
                if m.detail:
                    for j in range(10):
                        wall.box(u+sign*1.93, .45+j*.51, .32, .19, .41, "cebea2", .65)
            wall.box(u, 5.13, 4.64, .82, .62, cream, .4)
            wall.box(u, 4.99, .48, .92, .96, stone, .45)
        if m.detail:
            for z, h in [(.18, 5.47), (6.22, 3.43)]:
                w = width if z < 1 else span
                for k in (-1, 0, 1):
                    wall.panel(u+k*w/4, z, .13, h, iron, .16)
                wall.panel(u, z+h*.58, w, .19, iron, .19)
            if not portal:
                wall.box(u, 4.56, span, .46, .62, iron, .25)
                wall.panel(u, .16, span, .56, iron, .18)

        if m.detail:
            for j in range(7):
                for sign in (-1, 1):
                    wall.panel(u+sign*(pitch/2-.49), 10.69+j*.47, 1.04, .07, shadow, .11)
            if not end:
                for sign in (-1, 1):
                    wall.box(u+sign*(pitch/2-.45), 18.97, .36, .23, 28.32, cream, .1)
        for floor in range(3, 17):
            z = 11.02+(floor-3)*4.13
            loft = not end and (5 <= floor <= 11 or floor in (14, 15))
            count = 4 if loft else 2
            step = (pitch-1.53)/4 if loft else pitch*.36
            pw = step-.13 if loft else 1.55
            if loft:
                wall.panel(u, z-.53, pitch-1.36, 4.13, iron, .08)
                if m.detail:
                    wall.box(u, z-.47, pitch-1.22, .28, .24, "b4a58e", .15)
                else:
                    wall.panel(u, z-.47, pitch-1.22, .24, "b4a58e", .15)
            for k in range(count):
                s = u+(k-(count-1)/2)*step
                pane(wall, s, z, pw, 2.78, .16)
                if m.detail:
                    wall.panel(s, z+1.46, pw, .085, iron, .21)
                    if not loft:
                        wall.panel(s, z+2.78, pw+.18, .17, shadow, .12)
                        wall.panel(s, z-.17, pw+.22, .17, cream, .12)
            if m.detail and loft:
                for k in (-1, 0, 1):
                    wall.panel(u+k*step, z-.42, step*.73, .35, "817b70", .19)
                wall.panel(u, z, .19, 2.78, "978979", .23)
            if not end and floor in (4, 11, 15):
                wall.box(u, z+2.94, pitch-1, .54, .41, cream, .26)
                if m.detail:
                    for sign in (-1, 1):
                        wall.box(u+sign*(pitch/2-.92), z+2.48, .42, .47, .55, stone, .22)


def rooftop(m):
    def block(x, y, X, Y, base, top, color=back):
        m.box((x+X)/2, (y+Y)/2, base, X-x, Y-y, top-base, color,
              top="bbb9b2", bottom=False)

    block(W, S, -19.34, -8.8, 68.9, 74.4)
    block(-19.34, S, -8.6, -9.97, 68.9, 77.9)
    block(5.67, S, 11.8, -9.11, 68.9, 73.4)
    block(11.8, S, 14.26, -9.11, 68.9, 72.5)
    block(14.26, -15.36, 17.15, -9.11, 68.9, 72.5)
    block(17.15, -15.36, E, -9.11, 68.9, 76.3)
    m.column(8.73, -12.7, 73.4, 2.54, 4.06, "907259", 16)
    m.column(8.73, -12.7, 77.46, 2.69, .84, metal("b3a08b"), 16, .11)
    for z in (74, 75.5, 77):
        m.column(8.73, -12.7, z, 2.59, .1, iron, 16, cap=False)
    block(-14, 4, -8, 12, 73, 74.2, metal("9faaa9"))
    block(-6, 9, 6, 11, 73, 74, metal("b3b6b2"))
    for x, y, z in [(-12, 6, 74.2), (-12, 10, 74.2), (15, 0, 73),
                    (21, -12, 76.3), (14, -12, 72.5), (7, 12, 73)]:
        m.box(x, y, z, 2.6, 2.6, 1.1, metal("879194"))
        m.column(x, y, z+1.1, .97, .18, iron, 10)
    if m.detail:
        for j in range(3):
            m.box(-20+j*.55, 12, 68.9, .12, .12, 5-j, iron)
        for j in range(8):
            m.box(-5+j*1.39, 10, 74, .12, 2, .12, iron)
