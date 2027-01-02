"""Cantor Film Center. Local left is the corner at Greene."""
from art import brick, glass, metal, room_window, lit
from math import hypot, atan2

PLACE = dict(name="Iris & B. Gerald Cantor Film Center",
             at=[-73.99444178, 40.73119041], angle=147.268,
             group="building", replace=[[0, 0, 3, 3]],
             view=[2.5, -12.8, 5.6, 19.92, 45, -112], frame=365)

pearl = metal("e2e7e5")
zinc = metal("88878b")
iron = metal("45454a")
slate = brick("757474")
duct = metal("b9bcb9")
tar = "827d79"


def build(m):
    corner = (-15.176, -17.762)
    end = (15.411, -16.082)
    front = m.wall(corner, end)
    side = m.wall((-15.18, 16.902), corner)
    width = front.length
    # Survey faces meet at the bottom of the transverse service well.
    a = (-15.18, -.41)
    b = (15.409, -.41)
    c = (7.55, -.41)
    d = (7.55, -5.3)
    e = (6.24, -6.02)
    f = (15.41, -4.48)
    g = (-8.71, -6.02)
    h = (-8.71, -5.15)
    i = (-15.178, -5.15)
    split = front.xy(width-8.7)
    m.prism([a, b, (15.407, 17.219), (12.811, 17.219),
             (12.811, 16.902), (-15.18, 16.902)], 0, 10, slate, "918c87")
    m.prism([i, h, g, e, d, c, a], 0, 5.7, slate, "615d5d")
    m.prism([d, f, b, c], 0, 8.3, slate, tar)
    m.prism([corner, split, e, g, h, i], 0, 8.8, slate, "aaa39c")
    # Recess the lobby behind the shop line.
    jamb = width-4.35
    m.prism([split, front.xy(jamb), front.xy(jamb, -.92),
             front.xy(width, -.92), f, d, e], 0, 3.4, zinc, False)
    m.prism([split, end, f, d, e], 3.4, 12.5, zinc, "a69e96", bottom=True)

    # Fifteen courses of enamel panels. The center of the top tier
    # is a perforated marquee with daylight behind it.
    def courses(w, start, stop, full):
        length = stop-start
        for j in range(12 if full else 9):
            w.panel((start+stop)/2, 3.5+.6*j, length, .6,
                    zinc if j % 2 == 0 else pearl, .055)

    front.box(1.55, 8.79, 3.1, .21, 1.91, zinc, -.09)
    side.box(side.length-2.5, 8.79, 5, .21, 1.91, zinc, -.09)
    courses(front, 0, 3.1, True)
    courses(front, 3.1, width-8.7, False)
    courses(front, width-8.7, width, True)
    courses(side, side.length-5, side.length, True)
    for w, start, stop in [(front, 0, width), (side, side.length-5, side.length)]:
        mid = (start+stop)/2
        length = stop-start
        for j in (12, 13, 14):
            w.box(mid, 3.5+.6*j, length, .22, .6,
                  pearl if j == 13 else zinc, -.065)
        w.box(mid, 8.68, length, .23, .18, zinc, -.06)
        if m.detail:
            for j in range(1, 15):
                if 9 <= j < 12:
                    continue
                w.panel(mid, 3.49+.6*j, length, .024, iron, .069)
    screen = width-11.8
    for j in range(3):
        front.box(3.1+screen/2, 8.84+j*.84, screen, .14, .075, iron, -.05)
    count = 92 if m.detail else 35
    for j in range(count):
        front.panel(3.1+(j+.5)*screen/count, 8.83, screen/count*.53,
                    1.9, metal("746e67"), .024)
    for j in range(1, 7):
        s = width-j*width/7
        front.box(s, 3.48, .048, .19, 8.99, iron, -.015)

    def casement(w, s, z, span, ac=False):
        # A single room turns the corner.
        if w is side and span == 1.94:
            tint = room_window("55717a", *front.pt(.8, z))
        else:
            tint = room_window("55717a", *w.pt(s, z))
        w.box(s, z-.04, span+.12, .14, 1.88, pearl, .085)
        w.panel(s, z, span, 1.8, tint, .17)
        w.panel(s, z+.86, span, .07, duct, .19)
        if span > 1.6:
            w.panel(s, z, .095, 1.8, pearl, .21)
        w.panel(s, z-.51, 1.08, .4, iron, .095)
        if m.detail:
            for j in range(5):
                w.panel(s, z-.48+j*.075, 1.08, .022, zinc, .11)
            w.box(s, z-.08, span+.18, .24, .07, duct, .11)
            if ac:
                w.box(s+.51, z+.03, .86, .51, .48, duct, .36)
                w.panel(s+.51, z+.09, .69, .35, iron, .627)

    for j in range(7):
        s = .8 if not j else width*(j+.5)/7
        casement(front, s, 5.3, 1.48 if not j else 2.34, j in (1, 2))
        if j >= 5:
            casement(front, s, 8.9, 2.34)
    casement(side, side.length-1.04, 5.3, 1.94)
    casement(side, side.length-8.1, 5.3, 2.14, True)

    # Painted, panelled corner restaurant and adjacent plate glass.
    def shop(w, left, right, bays, dark):
        pitch = (right-left)/bays
        trim = iron if dark else pearl
        mid = (left+right)/2
        w.box(mid, 2.77, right-left, .34, .7, trim, .14)
        w.box(mid, 2.72, right-left, .44, .09, zinc, .2)
        for j in range(bays):
            s = left+(j+.5)*pitch
            door = j == bays//2
            sill = .12 if door else (.72 if dark else .24)
            tone = room_window("304858", *w.pt(s, sill))
            w.panel(s, sill, pitch-.11, 2.72-sill, tone, .075)
            w.box(s-pitch/2+.06, 0, .12, .2, 2.72, trim, .09)
            if dark and not door:
                w.panel(s, 0, pitch-.14, .7, iron, .09)
                if m.detail:
                    w.panel(s, .12, pitch-.34, .44, zinc, .11)
                    w.panel(s, .17, pitch-.44, .34, iron, .13)
            if m.detail:
                w.panel(s, 2.26, pitch-.12, .055, trim, .13)
                if door:
                    w.box(s+.38, .85, .045, .1, .56, pearl, .12)

    shop(side, side.length-9, side.length, 6, True)
    shop(front, 0, 8.65, 6, True)
    shop(front, 8.65, jamb, 10, False)
    for j in range(4):
        s = jamb+.33+(j+.5)*.92
        front.panel(s, .14, .82, 2.47, glass("344554"), -.895)
        if m.detail:
            front.box(s, .84, .83, .055, .05, pearl, -.85)
            front.box(s+(.34 if j%2 == 0 else -.34), .72,
                      .045, .15, .51, iron, -.82)
    for s in (jamb+.15, width-.15):
        front.box(s, 0, .3, 1.06, 2.8, pearl, -.4)
    front.box(width-2.175, 2.75, 4.35, 1.26, .65, pearl, -.37)
    front.box(19.58, 3.42, 22.04, 1.48, .105, metal("bad0d1"), .69)
    front.box(19.58, 3.37, 22.04, .09, .17, pearl, 1.44)
    if m.detail:
        for j in range(21):
            front.box(8.68+1.09*j, 3.31, .075, 1.43, .11, pearl, .7)
        for s in (9, 13, 13.6, 17.6, 18.2, 22.2, 22.8, 25.9, 26.6, 30.17):
            m.ellipsoid(*front.xy(s, .32), 3.05, .145, .145, .145,
                        lit("fbd598"), 8, 4)
    # Projecting banner, unlettered.
    front.box(jamb, 4.08, .11, 1.31, 8.38, pearl, .63)
    front.box(jamb, 4.28, .15, 1.15, 8.03, "643f98", .74)

    for s in (4, 12, 18, 23):
        side.box(s, .04, 2.18, .09, 2.88, iron, .04)
        side.panel(s, .12, .045, 2.78, zinc, .11)
        side.panel(s, 4.15, 2.28, 1.18, iron, .07)
        if m.detail:
            for j in range(9):
                side.panel(s, 4.2+j*.126, 2.28, .04, zinc, .09)
    for s in (1.6, 9.8, 15.9, 21.2):
        side.box(s, 0, .15, .16, 9.9 if s < 17 else 5.65, duct, .07)

    # Roof perimeter flashings, plant and a bent run across the higher wing.
    def run(u, v, z, size, height, paint):
        x, y = u
        dx, dy = v[0]-x, v[1]-y
        m.box(x+dx/2, y+dy/2, z, hypot(dx, dy), size, height,
              paint, atan2(dy, dx))

    for path, z in [([i, h, g, e], 8.8), ([a, b], 10),
                    ([(-15.08, .05), (-15.08, 16.79), (12.7, 16.79)], 10),
                    ([(6.68, -15.9), (6.31, -6.1), (7.56, -5.41), (15.21, -4.65)], 12.5)]:
        for u, v in zip(path, path[1:]):
            run(u, v, z-.08, .18, .22, pearl)
    path = [(7, -6.8), (10.6, -10.4), (14.8, -10.16)]
    for u, v in zip(path, path[1:]):
        run(u, v, 12.49, .78, .54, duct)
    for x, y, z, w, depth in [(8.8, -8, 12.5, 1.56, 1.58),
                                (-7, -8.4, 8.8, 2.65, 3.45),
                                (-3, -8, 8.8, 1.64, 2.1),
                                (2, -7.5, 8.8, 2.1, 1.75),
                                (9, -2.7, 8.3, 2.4, 1.4),
                                (-11, 2, 10, 1.2, 1.45)]:
        m.box(x, y, z, w, depth, .72, duct, top=iron)
        if m.detail:
            m.column(x, y, z+.72, .49, .11, zinc, 10)
            m.column(x, y, z+.83, .34, .03, iron, 10)
    for x, y in [(-13, 7), (-8, 9), (-5, 14), (1, 4), (5, 11), (12, 10)]:
        m.column(x, y, 10, .28, .46, duct, 8)
    if m.detail:
        for j in range(6):
            x = -13+3.41*j
            run((x, -17.4+.055*(x+15)), (x-.2, -11.6), 8.79, .12, .22, duct)
        for j in range(4):
            run((-14.9, 3+j*3.65), (15.16, 3+j*3.65), 9.98, .055, .05, zinc)
