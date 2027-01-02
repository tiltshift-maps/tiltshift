"""West 21st Street. Local negative Y faces the sidewalk."""
from art import brick, metal, glass, window, room_window

PLACE = dict(name="131 West 21st Street", at=[-73.99487955, 40.74233376],
             angle=-29.11796, group="building", replace=[[0, 0, 2, 4]],
             view=[0, -12.7, 7.9, 21.68, 29, 29], frame=320)

BUFF = brick("cda984")
EDGE = "e2c59f"
RUSSET = "914e40"
IRON = metal("342f30")
F = -13.031


def build(m):
    # The structural shell backs the recessed glazing. Only the masonry
    # frame and relief project beyond the opening plane.
    m.box(0, 0, 0, 7.076, 26.062, 13.18, brick("a17e68"),
          top="817c76", bottom=False)

    def front(x, z, w, h, paint, reach, start=0):
        assert w > 0 and h > 0 and reach > start
        m.box(x, F-(start+reach)/2, z, w, reach-start, h, paint)

    for side in (-1, 1):
        front(side*3.239, 0, .598, 13.78, BUFF, .21)
        front(side*3.239, 13.78, .598, .1, EDGE, .25)
        m.box(side*3.448, 0, 13.18, .18, 26.062, .41, brick("b59a80"), top=EDGE)
    m.box(0, 12.94, 13.18, 6.716, .182, .41, BUFF, top=EDGE)

    # Black shopfront, paired entrances and high transoms.
    front(0, 0, 5.88, 2.72, IRON, .08)
    for i, (a, b) in enumerate(zip((-2.91, -1.99, -1.23, -.21, .59, 2.21),
                                    (-1.99, -1.23, -.21, .59, 2.21, 2.91))):
        x, width = (a+b)/2, b-a-.07
        low = 1.08 if i == 0 else (.16 if i in (1, 2) else .52)
        pane = window("896a4c") if i == 3 else glass(("889596", "38454b", "47585c",
                                                     "475154", "46575d", "48525a")[i])
        front(x, low, width, 2.02-low, pane, .115, .08)
        front(x, 2.1, width, .55, glass("65594c"), .115, .08)
        if m.detail and i < 3:
            front(b-.12, .88, .035, .33, metal("ccb99c"), .17, .11)
    front(0, 2.72, 5.88, .82, BUFF, .18)

    # Narrow outer lights, paired wide central panes, deep meeting stiles.
    cuts = (-2.94, -2.12, -1.30, 0, 1.30, 2.12, 2.94)
    for floor, z in enumerate((3.54, 6.72, 9.9)):
        front(0, z, 5.88, 2.2, IRON, .07)
        for i, (a, b) in enumerate(zip(cuts, cuts[1:])):
            color = ("53616a", "829498", "96aaaf", "889da6", "74888c", "515b61")[i]
            pane = window(color) if i == (3, 1, 4)[floor] else glass(color)
            front((a+b)/2, z+.06, b-a-.07, 2.08, pane, .1, .07)
            if m.detail and i:
                front(a, z+.02, .06, 2.16, IRON, .15, .07)
        front(0, z-.08, 5.88, .08, EDGE, .24, .18)
        front(0, z+2.2, 5.88, 1.06 if floor < 2 else 1.94, BUFF, .18)
        # Three linked open lozenges in framed spandrels.
        mid = z-(.43 if floor == 0 else .54)
        for x in (-.68, 0, .68):
            for j in range(-2, 3):
                dx = .16*(2-abs(j))
                for u in ((-dx, dx) if dx else (0,)):
                    front(x+u, mid+j*.102-.046, .13, .092, "965f4b", .26, .18)
        if m.detail:
            for s in (-1, 1):
                front(0, mid+s*.29-.02, 3.18, .04, "98735c", .205, .18)
                front(s*1.565, mid-.27, .05, .54, "98735c", .205, .18)
                for j in range(4):
                    front(s*(1.79+.29*j), mid-.2+.13*(j%2), .09, .28,
                          "b07660", .21, .18)

    # Raised alternating brick diamonds and shallow peaked coping.
    for i in range(7):
        x, z = (i-3)*.72, 12.91-.22*(i%2)
        for j in range(-2, 3):
            front(x, z+j*.085, .13+(2-abs(j))*.21, .085,
                  RUSSET if j%2 else "a45e4d", .27, .18)
    front(0, 13.36, 5.88, .09, EDGE, .24, .18)
    front(0, 14.04, 5.88, .09, EDGE, .23, .18)
    for s in (-1, 1):
        front(s*.21, 13.57, .105, .41, RUSSET, .245, .18)
    m.box(0, F+.095, 13.18, 5.88, .19, .86, BUFF)
    # A solid gable with a separate sloping cap.
    for y, sign in ((F-.18, 1), (F+.19, -1)):
        m.tri((-1.5*sign, y, 14.04), (1.5*sign, y, 14.04), (0, y, 14.55), BUFF)
    for s in (-1, 1):
        a, b = (s*1.5, 14.04), (0, 14.55)
        if s == 1:
            a, b = b, a
        m.quad((a[0], F-.24, a[1]), (b[0], F-.24, b[1]),
               (b[0], F+.19, b[1]), (a[0], F+.19, a[1]), EDGE)
        m.quad((a[0], F-.24, a[1]-.08), (b[0], F-.24, b[1]-.08),
               (b[0], F-.24, b[1]), (a[0], F-.24, a[1]), "a88368")

    for x, z in ((-.55, 2.13), (1.77, 3.55), (2.49, 6.26)):
        front(x, z, .71, .49, metal("cdcac1"), .59, .076)
        front(x, z+.05, .61, .39, metal("43484a"), .61, .59)
        if m.detail:
            for j in range(5):
                front(x, z+.09+.072*j, .59, .024, "848889", .64, .61)

    # Rear sash arrangement and roof services are interpretive.
    for z in (.75, 3.71, 6.89, 10.07):
        for x in (-2.19, 0, 2.19):
            m.box(x, 13.081, z, 1.33, .10, 1.94, room_window("5a727e", x, 13, z))
            if m.detail:
                m.box(x, 13.11, z-.11, 1.54, .158, .11, EDGE)
                m.box(x, 13.16, z+.94, 1.33, .058, .06, IRON)
    m.box(-1.8, 7, 13.18, 1.87, 3.1, .78, brick("99755e"))
    m.box(-1.8, 7, 13.96, 2.02, 3.23, .12, metal("bab6a9"))
    for y in (1.9, 3.5):
        m.box(-1.9, y, 13.18, 1.1, 1.25, .58, metal("b3b0a7"))
        m.column(-1.9, y, 13.76, .39, .08, IRON, 12)
        if m.detail:
            for j in range(-2, 3):
                m.box(-1.9, y+j*.12, 13.84, .59, .04, .03, "aaa69c")
    for y in (-8, 9.3):
        m.column(2.55, y, 13.18, .14, .64, metal("827978"), 8)
        m.column(2.55, y, 13.82, .21, .1, metal("bdb8ae"), 8)
