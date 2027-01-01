"""Christopher House. Local south is the Christopher Street elevation."""
from art import brick, glass, metal, room_window, window

PLACE = dict(name="Christopher House · 115 Christopher Street",
             at=[-74.00543443, 40.73340505], angle=12.114605,
             group="building", replace=[[0, 0, 1, 1]],
             view=[0, -10, 14, 20.15, 54, -46])

W, D = 3.645, 12.479
limestone = "e1cfac"
ivory = "fff1d3"
iron = "f7f1e2"
bronze = metal("463c36")
slate = "514e50"


def build(m):
    street = m.wall((-W, -D), (W, -D))
    garden = m.wall((W, D), (-W, D))
    m.box(0, 0, 0, 2*W, 2*D, 24.08, brick("a0705a"), bottom=False, top=slate)
    street.panel(W, 0, 2*W, 24.08, brick("caba9f"), .025)
    shop(m, street)
    for floor in range(6):
        sill = 5.08 + 3.22*floor
        for i, x in enumerate((1.59, 2.96, 4.33, 5.70)):
            paint = room_window(("435462", "536875", "354857")[i % 3],
                                *street.pt(x, sill))
            if floor == 5:
                street.arch(x, sill-.1, 1.36, 2.66, limestone, .075)
                street.arch(x, sill, 1.12, 2.43, paint, .11)
                street.box(x, sill+2.29, .23, .22, .38, ivory, .12)
            else:
                street.panel(x, sill-.13, 1.39, 2.61, limestone, .06)
                street.panel(x, sill, 1.18, 2.28, paint, .105)
            if m.detail:
                street.panel(x, sill+1.2, 1.18, .075, ivory, .14)
                street.panel(x, sill, .05, 2.27, ivory, .14)
                street.box(x-.653, sill-.08, .12, .13, 2.36, ivory, .1)
        street.box(W, sill-.19, 5.76, .27, .15, ivory, .1)
        if floor < 5:
            street.box(W, sill+2.34, 5.76, .22, .16, limestone, .07)
        # Garden elevation and exposed east wall above the lower house.
        for x in (1.03, 2.53, 4.76, 6.26):
            garden.panel(x, sill-.1, 1.24, 2.14, "63483f")
            garden.panel(x, sill, 1.02, 1.9, room_window("48545d", *garden.pt(x, sill)), .07)
            if m.detail:
                garden.box(x, sill-.14, 1.25, .2, .14, limestone, .06)
                garden.panel(x, sill+.94, 1.03, .08, "c0af98", .11)
    east = m.wall((W, -D), (W, D))
    for z in (18.15, 21.37):
        for x in (5.6, 7, 15.7, 17.1, 21):
            east.panel(x, z, .88, 1.64, room_window("43505b", *east.pt(x, z)))
            east.box(x, z-.12, 1.04, .15, .12, "ba9980", .04)
    for z, depth, height, tint in (
            (20.58, .33, .22, limestone), (20.8, .45, .13, ivory),
            (23.8, .42, .2, limestone), (24, .52, .74, "bcaa8b"),
            (24.74, .89, .23, limestone), (24.97, 1.1, .23, ivory)):
        street.box(W, z, 2*W, depth, height, tint, depth/2)
    for i in range(5):
        x = .32 + 1.66*i
        street.box(x, 23.91, .31, .71, .86, limestone, .4)
        street.box(x, 24.48, .4, .92, .26, ivory, .49)
    if m.detail:
        for i in range(4):
            x = 1.15+1.66*i
            street.panel(x, 24.16, 1.09, .38, "8f795e", .54)
            for dx in (-.36, 0, .36):
                street.box(x+dx, 24.18, .15, .13, .34, limestone, .58)
    escape(m, street)
    roof(m)


def shop(m, f):
    f.panel(W, 0, 2*W, 4.4, "e5d7c0", .06)
    f.box(W, 3.92, 2*W, .34, .56, limestone, .15)
    f.box(W, 4.4, 2*W, .48, .13, ivory, .2)
    f.panel(1.33, .04, 1.34, 3.83, "89765e", .09)
    f.panel(1.33, 2.83, 1.19, .92, glass("534e46"), .13)
    for x in (1.03, 1.63):
        f.panel(x, .15, .58, 2.62, ivory, .13)
        f.panel(x, .65, .47, 2, glass("454a49"), .16)
    f.panel(4.39, .84, 4.64, 3.05, bronze, .1)
    f.panel(6.13, .13, 1.16, 2.6, bronze, .13)
    f.box(6.13, 0, 1.22, .49, .15, "b6a38a", .25)
    f.panel(6.13, .93, .92, 1.58, glass("293436"), .18)
    for i in range(6):
        x = 2.39+i*.57
        f.panel(x, .96, .52, .77, glass("343336"), .14)
        f.panel(x, 1.8, .53, .96, window("664734") if i in (1, 4) else glass("363b40"), .14)
    for i in range(8):
        f.panel(2.39+i*.57, 2.88, .5, .86, glass("302e2f"), .15)
    if m.detail:
        for x in (.32, 6.99):
            for j in range(7):
                f.box(x, j*.54+.04, .59, .14, .51, "efe3ca", .1)
        f.box(.48, 2.48, .18, .22, .32, window("ffd69b"), .23)
        f.box(5.78, .86, .05, .1, .63, metal("c6a065"), .23)


def escape(m, f):
    # Open grating, front balusters and a return on each end.
    for floor in range(6):
        z = 4.76+3.22*floor
        f.box(W, z, 5.84, 1.12, .12, iron, .62)
        f.box(W, z+1.14, 5.84, .065, .065, iron, 1.15)
        for x in (.75, 6.54):
            f.box(x, z+1.14, .065, 1.12, .065, iron, .62)
            if m.detail:
                for j in range(6):
                    f.box(x, z+.12, .04, .04, 1.02, iron, .18+.164*j)
        n = 36 if m.detail else 12
        for j in range(n+1):
            x = .75+5.79*j/n
            f.panel(x, z+.11, .038 if m.detail else .06, 1.04, iron, 1.16)
        if m.detail:
            for x in (1, 2.44, 4.85, 6.29):
                m.beam(f.pt(x, z-.61, .07), f.pt(x, z, 1.04), .048, iron, 4)
        if floor == 5:
            continue
        for d in (.35, 1.02):
            m.beam(f.pt(2.23, z+.1, d), f.pt(5.06, z+3.25, d), .094, iron, 4)
        if m.detail:
            m.beam(f.pt(2.23, z+.9, 1), f.pt(5.06, z+4.05, 1), .034, iron, 4)
            for j in range(14):
                f.box(2.33+.202*j, z+.18+.225*j, .23, .68, .055, iron, .685)
    f.box(W, 4.02, 5.86, .74, .12, iron, 1.49)
    for x in (4.4, 5.07):
        m.beam(f.pt(x, 4.05, 1.85), f.pt(x, 4.8, .61), .085, iron, 4)


def roof(m):
    for side in (-1, 1):
        x = side*(W-.1)
        m.box(x, 0, 24.08, .2, 2*D, .99, brick("976e5c"))
        m.box(x, 0, 25.07, .2, 2*D, .13, "c1afa2")
    m.box(0, D-.1, 24.08, 6.89, .2, 1.12, brick("a0705a"), top="c1afa2")
    # Survey roof break, registered to the footprint in both LODs.
    ring = [(-W+.025,-8), (-.24,-8), (-.22,-5.51), (-1.18,-5.5),
            (-1.2,-1.72), (-W+.025,-1.7)]
    m.prism(ring, 24.08, 27.9, "716961", cap="46454a")
    m.box(-2.23, -1.66, 24.1, 1.05, .11, 2.23, bronze)
    m.box(0, 7.83, 24.08, 6.72, 8.76, .13, "a69686")
    m.box(-.24, 8.8, 24.21, 1.6, 2.07, .31, ivory)
    for x in (-.57, .09):
        m.box(x, 8.8, 24.52, .52, 1.75, .06, glass("627981"))
    for y in (5.6, 8.42):
        m.box(2.12, y, 24.21, 1.26, 2.12, .63, "c7beb0")
        m.column(2.12, y, 24.84, .45, .08, slate, 10)
    m.box(-1.03, .38, 24.08, 4.27, 2, 1.46, "c4bcae", top="524f49")
    m.box(-1.03, .38, 25.54, 3.63, 1.54, .1, glass("34474c"))
    if m.detail:
        for i in range(25):
            m.box(0, 3.58+i*.35, 24.21, 6.67, .028, .025, "77695e")
        for i in range(4):
            m.box(-2.31+i*.86, .38, 25.64, .065, 1.56, .07, ivory)
        for y in (-6.5, -5.7, -4.9):
            m.column(2.8, y, 24.08, .17, 1.19, metal("bbb7ac"), 8)
