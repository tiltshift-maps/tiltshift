"""Waverly Place, in a frame along its north curb."""
from art import brick, metal, glass, room_window

L, R, F, B = -3.696, 3.450, -10.156, 5.242
C = (L + R) / 2
PLACE = dict(name="121 Waverly Place", at=[-73.99937007, 40.73280791],
             angle=-32.783406, group="building", view=[C, -9.8, 7.8, 21.0, 57, 58], frame=350,
             replace=[[0, 0, 1, 1]])


def build(m):
    wall = brick("ba806a")
    iron = metal("292831")
    pewter = metal("54515a")
    cream = "dfcbb3"
    roof = "cdc7bc"
    box = m.box
    main = [(L, F), (R, F), (3.449, B), (-3.697, B)]
    tail = [(-3.697, B), (3.449, B), (3.4485, 11.358), (-1.116, 11.358),
            (-1.116, 10.125), (-.542, 10.125), (.243, 9.344), (.243, 8.45),
            (-3.6975, 8.45)]
    m.prism(main, 0, 14.16, wall, cap=roof)
    m.prism(tail, 0, 8.4, brick("956657"), cap="777779")

    def front(x, z, w, h, d, paint, start=0):
        box(x, F-start-d/2, z, w, d, h, paint)

    # Channelled garden storey, with its door below the right parlor window.
    front(C, 0, 7.13, 2.65, .05, cream)
    if m.detail:
        for z in (.48, .96, 1.44, 1.92):
            front(C, z, 7.12, .035, .016, "9d887a", .05)
    front(C, 2.53, 7.14, .12, .10, "efe1cb", .05)
    front(2.22, .02, 1.51, 2.22, .09, iron, .05)
    front(2.22, .05, 1.16, 1.83, .05, "54392f", .14)
    front(2.22, 1.95, 1.14, .19, .025, glass("53616b"), .14)
    if m.detail:
        for x in (1.96, 2.48):
            for z, h in ((.18, .5), (.78, .93)):
                front(x, z, .43, h, .035, "392c2c", .19)
        front(2.71, .86, .07, .17, .07, metal("bf9562"), .19)

    bays = (-2.46, -.12, 2.22)
    for row, (z, h) in enumerate(((.23, 1.76), (2.8, 3.48), (7.28, 2.38), (10.8, 1.81))):
        for j, x in enumerate(bays[:2] if not row else bays):
            w = 1.17 if row < 2 else 1.12
            depth = .07 if row else .085
            front(x, z-.07, w+.16, h+.14, depth, iron, .05 if not row else 0)
            face = depth if row else depth+.05
            pane = room_window(("586575", "657281", "495461")[j], x, F, z)
            front(x, z, w, h, .025, pane, face)
            front(x, z+h*.49, w+.02, .055, .04, iron, face+.025)
            if row:
                front(x, z-.15, w+.31, .10, .19, pewter)
                front(x, z+h+.07, w+.31, .15, .16, iron)
                if m.detail:
                    front(x, z+h+.22, w+.43, .065, .22, pewter)
                    front(x, z+h+.11, w+.35, .035, .038, pewter, .16)
                    for side in (-1, 1):
                        front(x+side*(w/2+.03), z, .05, h, .042, pewter, face)
            if row == 1:
                for side in (-1, 1):
                    u = x+side*.914
                    front(u, z-.07, .489, h+.14, .11, iron)
                    if m.detail:
                        for dz, length in ((.04, .39), (.54, 2.4), (3.05, .37)):
                            front(u, z+dz, .346, length, .026, "383744", .11)
            if not row:
                for k in range(-3, 4):
                    front(x+k*.145, z-.04, .03, h+.06, .05, iron, .16)
                if m.detail:
                    for dz in (.31, 1.36):
                        front(x, z+dz, 1.25, .04, .034, iron, .21)

    # Raised planter edges, low gate and continuous iron area fence.
    for left, right in ((-3.57, 1.14), (2.48, 3.36)):
        front((left+right)/2, 0, right-left, .28, .34, brick("914e3e"), .96)
    front(1.81, .05, 1.34, .34, .075, iron, 1.09)
    for z in (.29, 1.21):
        front(-.105, z, 6.94, .057, .074, iron, 1.09)
    n = 44 if m.detail else 16
    for i in range(n+1):
        front(-3.54+6.87*i/n, .12, .04, 1.19, .04, iron, 1.107)
    for x in (-3.54, 3.33):
        front(x, 1.21, .066, .057, 1.09, iron)
        for k in range(4):
            front(x, 0, .05, 1.21, .05, iron, .17+k*.26)

    # Dentil course below the folded metal crown.
    front(C, 13.58, 7.14, .22, .14, iron)
    front(C, 13.80, 7.14, .23, .34, pewter)
    front(C, 14.03, 7.14, .13, .46, iron)
    if m.detail:
        for i in range(29):
            front(-3.51+i*.242, 13.62, .113, .18, .15, "b6a088", .14)

    for y, xs, levels in ((B, bays, (9.02, 11.66)), (8.45, (-2.67, -.8), (.8, 4.58)),
                          (11.358, (.06, 2.17), (.8, 4.58))):
        for z in levels:
            for x in xs:
                box(x, y+.04, z-.07, 1.19, .08, 1.97, "51413d")
                box(x, y+.095, z, 1.04, .03, 1.82, room_window("596572", x, y, z))
                if m.detail:
                    box(x, y+.13, z+.9, 1.07, .04, .055, cream)
                    box(x, y+.11, z-.14, 1.29, .22, .08, cream)

    for x in (L+.095, R-.095):
        box(x, -2.46, 14.16, .18, 15.38, .29, "a88978")
    box(C, 5.13, 14.16, 6.77, .19, .29, "ab9284")
    box(-2.96, .92, 14.16, .95, 1.54, 1.63, brick("945848"))
    box(-2.96, .92, 15.79, 1.07, 1.65, .285, "89776a")
    box(.86, -2.2, 14.16, 1.59, 2.35, .26, pewter)
    box(.86, -2.2, 14.42, 1.41, 2.16, .13, glass("85969d"))
    if m.detail:
        for y in (-2.74, -2.2, -1.66):
            box(.86, y, 14.55, 1.41, .055, .04, "dbd6ca")
    for y in (.51, 1.31):
        box(-2.96, y, 16.075, .58, .55, .025, "463f3d")
    box(2.17, 7.24, 8.4, .95, 1.26, .52, "9b9b98")
    box(2.17, 7.24, 8.92, .75, 1.05, .06, pewter)
