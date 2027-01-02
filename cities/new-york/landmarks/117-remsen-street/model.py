"""Congregation B’nai Avraham, looking up the two Remsen stoops."""
from math import cos, sin, pi
from art import ashlar, brick, glass, metal, room_window, warm

PLACE = dict(name="Congregation B’nai Avraham", group="building",
             at=[-73.99362134, 40.69406406], angle=-19.528,
             replace=[[0, 0, 2, 2]], view=[.4, -9.6, 8.4, 20.85, 56, 10])

F = -9.925
iron = metal("282630")
stone = "ba8872"
lip = "d5a58d"
shade = "8c5949"


def build(m):
    main = [(-4.65, F), (5.462, F), (5.45, 5.668), (-4.653, 5.668)]
    wing = [main[3], (1.353, 5.668), (1.347, 10.653), (-.446, 12.447),
            (-3.343, 12.448), (-4.653, 10.636)]
    m.prism(main, 0, 16.3, brick("936357"), "c4bfba")
    m.prism(wing, 0, 6.5, brick("996756"), "a39c98")
    box = m.box

    def front(x, z, w, h, paint, reach, start=-.015):
        assert w > 0 and h > 0 and reach > start
        box(x, F-(reach+start)/2, z, w, reach-start, h, paint)

    front(.405, 0, 10.09, 1.98, ashlar("996555"), .067)
    front(.405, 1.98, 10.09, 14.12, ashlar("b98069"), .05)
    front(.405, 1.92, 10.1, .095, lip, .116)

    # Elliptical heads on the sash, round fanlight and repeating cornice arches.
    def arc(x, z, r, rise, depth, paint, band=0):
        count = 12 if m.detail else 6

        def point(i, inset):
            a = i*pi/count
            return x+(r-inset)*cos(a), F-depth, z+(rise-inset)*sin(a)

        for i in range(count):
            a, b = point(i, 0), point(i+1, 0)
            if band:
                m.quad(a, b, point(i+1, band), point(i, band), paint)
            else:
                m.tri((x, F-depth, z), a, b, paint)

    bays = [-2.83, .405, 3.64]
    for x in bays:
        for sill, head in [(2, 5.54), (7.47, 9.83), (11.61, 13.32)]:
            if x == bays[0] and sill == 2:
                continue
            pane = room_window("526371", x, F, sill+.12)
            front(x, sill, 1.44, head-sill, iron, .13)
            arc(x, head, .72, .235, .13, iron)
            front(x, sill+.12, 1.22, head-sill-.16, pane, .153, .105)
            arc(x, head-.04, .61, .17, .153, pane)
            front(x, (sill+head)/2, 1.32, .078, iron, .18, .117)
            if m.detail:
                front(x, sill+.08, .041, head-sill-.04, iron, .19, .11)
                for sign in (-1, 1):
                    front(x+sign*.81, sill, .17, head-sill+.75, stone, .098)
            front(x, sill-.13, 1.88, .17, stone, .28)
            if sill == 2:
                front(x, 6.16, 1.94, .19, shade, .29)
                front(x, 6.35, 2.1, .09, lip, .36)
        if m.detail:
            for i in range(4):
                u = x+(i-1.5)*.79
                arc(u, 14.93, .395, .39, .187, iron, .088)
                front(u-.395, 14.79, .11, .19, iron, .21)
                front(u, 15.41, .14, .36, iron, .34)

    for x in (-4.32, -1.49, -1.02, 1.83, 2.3, 5.13):
        front(x, 14.64, .29, 1.21, iron, .36)
        if m.detail:
            front(x, 15.1, .315, .67, iron, .55)
            front(x, 15.67, .35, .15, metal("48434a"), .61)
            front(x, 14.76, .33, .13, iron, .42)
    front(.405, 15.33, 10.09, .54, iron, .165)
    front(.405, 15.8, 10.1, .31, iron, .71)
    front(.405, 16.11, 10.1, .12, metal("56505a"), .79)
    front(.405, 16.23, 10.1, .12, "d7cec3", .81)

    # Basement arch, paired doors, fluted portal and deep hood.
    front(.405, .03, 1.39, .78, iron, .15)
    arc(.405, .81, .695, .66, .15, iron)
    if m.detail:
        arc(.405, .81, .97, .99, .157, stone, .22)
        for i in range(-3, 4):
            front(.405+i*.159, .05, .037, 1.14, metal("57515a"), .19, .115)
    door = bays[0]
    front(door, 1.94, 1.94, 2.77, iron, .17)
    arc(door, 4.71, .97, .98, .17, iron)
    arc(door, 4.745, .82, .81, .196, glass("957a65"))
    arc(door, 4.71, 1.09, 1.12, .208, lip, .1)
    for sign in (-1, 1):
        x = door+sign*1.25
        front(x, 1.91, .38, 4.7, stone, .36)
        front(x, 5.21, .43, 1.33, shade, .54)
        front(x, 4.35, .13, .28, warm("f4bf79"), .56, .34)
        front(x, 6.37, .52, .24, lip, .68)
        front(door+sign*.435, 2.92, .54, 1.47, glass("594c49"), .198, .14)
        if m.detail:
            front(x, 2.41, .16, 2.74, lip, .404, .33)
            for z in (5.26, 5.72, 6.1):
                front(x, z, .46, .14, stone, .6, .47)
            front(door+sign*.435, 2.17, .6, .56, metal("40383a"), .2, .14)
            front(door+sign*.09, 2.8, .045, .25, "d6a868", .24, .15)
    front(door, 6.56, 3.34, .22, stone, .86)
    front(door, 6.78, 3.52, .09, lip, .95)
    front(2.01, 2.41, .89, .94, iron, .146)
    front(-1.04, 2.52, .53, .94, iron, .148)

    def rail(a, b, posts, h=.83):
        x, y, z = a
        u, v, t = b
        m.beam((x, y, z+h), (u, v, t+h), .043, iron, 5)
        for i in range(posts+1):
            s = i/posts
            box(x+s*(u-x), y+s*(v-y), z+s*(t-z)-.215, .048, .048, h+.215, iron)

    for x, w, finish in [(door, 2.83, stone), (3.64, 1.61, iron)]:
        front(x, 0, w, 2, finish, .71)
        for i in range(9):
            d = .71+i*.26
            width = w+(.055*i if x == door else 0)
            front(x, 0, width, 1.8-i*.2, finish, d+.26, d)
            if m.detail:
                front(x, 1.74-i*.2, width+.034, .065, lip if x == door else "68636a",
                      d+.292, d+.22)
        for sign in (-1, 1):
            u = x+sign*(w/2-.05)
            v = u+sign*(.24 if x == door else 0)
            rail((u, F-.69, 2), (v, F-3.02, .21), 12 if m.detail else 3)
            rail((u, F-.17, 2), (u, F-.69, 2), 3 if m.detail else 1)
            if x == door:
                m.beam((u, F-.66, 2.17), (v, F-3.04, .44), .196, stone, 6)
                m.column(v, F-3, 0, .36, 1.02, stone, 8)
                m.column(v, F-3, 1.02, .42, .14, lip, 8, upper=.328)

    # Offset fire balconies with stair climbing toward the middle window.
    for x, z in [(door, 7.36), (.405, 11.49)]:
        front(x, z-.145, 1.91, .145, iron, 1.18)
        rail((x-.92, F-1.14, z), (x+.92, F-1.14, z), 10 if m.detail else 3)
        s = -.92 if x == door else .92
        rail((x+s, F-1.14, z), (x+s, F-.08, z), 6 if m.detail else 1)
        if m.detail:
            for side in (-.77, .77):
                m.beam((x+side, F, z-1), (x+side, F-1.08, z-.1), .055, iron)
    for d in (.31, 1.1):
        m.beam((door+.37, F-d, 7.35), (.08, F-d, 11.48), .092, iron)
        rail((door+.37, F-d, 7.35), (.08, F-d, 11.48), 6 if m.detail else 2)
    if not m.detail:
        m.quad((door+.37, F-1.1, 7.35), (.08, F-1.1, 11.48),
               (.08, F-.31, 11.48), (door+.37, F-.31, 7.35), iron)
    if m.detail:
        for i in range(16):
            box(door+.38+i*.158, F-.705, 7.36+i*.258, .19, .84, .05, iron)
        for x in (-3.68, -3.23):
            box(x, F-1.18, 5.9, .04, .04, 1.48, iron)
        for i in range(7):
            box(-3.455, F-1.18, 6+i*.2, .46, .04, .04, iron)

    for y, z, xs in [(5.668, 7.52, bays), (5.668, 11.62, bays),
                     (12.447, 2.57, [-2.58, -1.21])]:
        for x in xs:
            box(x, y+.035, z, 1.15, .112, 2.05, iron)
            box(x, y+.09, z+.1, .97, .056, 1.85, room_window("63737a", x, y+.118, z))
            if m.detail:
                box(x, y+.116, z+1.12, 1, .07, .067, iron)
                box(x, y+.095, z-.08, 1.36, .232, .14, stone)

    # Low perimeter upstands, pale cross strip and western roof hatch.
    for x in (-4.54, 5.34):
        box(x, -2.13, 16.3, .17, 15.58, .235, "b2a6a0")
    box(.4, 5.55, 16.3, 9.75, .18, .235, "b2a6a0")
    box(.4, -5.92, 16.3, 9.69, 3.04, .066, "dfdcd4")
    box(-3, -2.73, 16.3, 1.92, 2.77, .25, "817873")
    box(-3, -2.73, 16.55, 1.58, 2.42, .115, glass("534d4c"))
    if m.detail:
        for i in range(-2, 3):
            box(-3, -2.73+i*.45, 16.65, 1.62, .05, .055, "aca29a")
    for x, y in [(5.01, -6.16), (5.01, 1.69), (-4.18, 3.84)]:
        box(x, y, 16.3, .51, .89, .71, brick("865748"))
        box(x, y, 17.01, .565, .95, .13, "beb0a1")
