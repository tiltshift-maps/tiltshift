"""Mead dwelling and its later shop extension on West 21st."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="5 West 21st Street", at=[-73.99103694, 40.740732],
             angle=-28.88, group="building", view=[.2, -14.3, 9.5, 21.33, 24, 29],
             frame=320, detail=59, replace=[[0, 0, 2, 2]])


def build(m):
    iron = metal("303036")
    bronze = metal("53413b")
    stone = ashlar("a36f59")
    buff = brick("e2c99e")
    trim = "d2ab78"
    roof = "716963"
    front, upper = -14.76, -13.32

    # The east party wall ends before the rear lot. Return to the footprint there.
    def west(y):
        return -3.945 + .00167*y

    for a, b, h, finish in [(front, upper, 7.74, buff), (upper, .53, 17.64, stone),
                             (.53, 6.83, 10.2, brick("995f4b"))]:
        ring = [(west(a), a), (4.46, a), (4.46, b), (west(b), b)]
        m.prism(ring, 0, h, finish, cap=roof)
    m.prism([(west(6.83), 6.83), (4.46, 6.83), (4.46, 11.16),
             (3.90, 11.16), (3.90, 14.74), (west(14.74), 14.74)],
            0, 7.5, brick("936454"), cap="817874")

    def facing(x, y, z, w, h, d, paint):
        assert min(w, h, d) > 0
        m.box(x, y-d/2, z, w, d, h, paint)

    # Sash frames, meeting rails and projecting stone heads.
    def sash(x, y, z, w, h, rear=False):
        sign = -1 if rear else 1
        assert w > .2 and h > .24
        def part(cx, level, width, height, d, finish):
            facing(cx, y+(d if rear else 0), level, width, height, d, finish)
        part(x, z, w, h, .065, bronze)
        part(x, z+.09, w-.16, h-.18, .095, room_window("465459", x, y, z))
        part(x, z-.11, w+.22, .11, .24, "c9906e")
        if not rear:
            part(x, z+h, w+.19, .18, .17, "b78060")
        if m.detail:
            part(x, z+h*.52, w-.12, .055, .13, iron)
            if h > 1.4:
                part(x, z+.07, .043, h-.14, .12, bronze)
            if not rear and (x > 2 or z > 14 and x < 0):
                part(x+sign*.20, z+.11, .51, .35, .32, "bcb5a3")
                part(x+.2, z+.17, .39, .21, .34, metal("767473"))

    for z, h in [(8.04, 2.15), (11.56, 1.94), (14.94, 1.32)]:
        for x in (-2.43, .23, 2.89):
            sash(x, upper, z, 1.28, h)
            if z > 10.2:
                sash(x, .53, z+.04, 1.14, h, True)
    for x in (-2.3, .23, 2.76):
        sash(x, 6.83, 8.04, 1.07, 1.55, True)

    # Recessed dark shop field with separate western lobby, transoms and kick plates.
    facing(.24, front, .03, 7.25, 4.12, .09, iron)
    for x, w, sill in [(-2.64, 1.22, .18), (-1.29, 1.05, .48),
                       (-.13, 1.05, .48), (1.03, 1.05, .48), (2.03, .73, .48),
                       (3.13, 1.18, .18)]:
        facing(x, front, sill, w, 2.51-sill, .13, room_window("425554", x, front, sill))
        facing(x, front, 2.61, w, .52, .13, glass("655850"))
        if m.detail and sill < .3:
            facing(x+.39, front, .86, .045, .59, .21, metal("be9962"))
    facing(.95, front, 3.14, 5.76, .16, .73, bronze)
    facing(.95, front-.72, 2.91, 5.76, .25, .045, "51433e")
    facing(.24, front, 3.98, 7.38, .13, .22, bronze)
    for j, x in enumerate((-2.77, -1.57, -.41, .75, 1.91, 3.15)):
        sash_z = 4.15 if not j else 4.44
        facing(x, front, 4.14, 1.14, 2.17, .075, bronze)
        facing(x, front, sash_z, 1.01, 6.22-sash_z, .12,
               room_window("546162", x, front, sash_z))
        if m.detail:
            facing(x, front, 5.26, 1.07, .065, .16, iron)
    facing(.24, front, 6.31, 7.31, .13, .18, trim)
    facing(.24, front, 7.42, 8.37, .32, .23, trim)
    facing(.24, front, 7.74, 8.39, .10, .31, "f1dbb8")
    if m.detail:
        for row in range(3):
            for i in range(33):
                facing(-3.72+i*.243+.12*(row%2), front, 6.77+row*.215,
                       .135, .12+row*.035, .06+row*.05, "d9b881")

    # Overhanging modillion cornice.
    facing(.24, upper, 17.02, 8.33, .27, .21, bronze)
    facing(.24, upper, 17.48, 8.37, .21, .54, iron)
    facing(.24, upper, 17.69, 8.39, .085, .60, "956849")
    for j in range(15):
        facing(-3.65+j*.555, upper, 17.25, .21, .23, .46, "aa7854")

    # Alternating escape flights. The first bridges the shop parapet.
    def rod(a, b, radius=.023):
        m.wire(a, b, radius, "302c2b")

    decks = [(-2.72, front, 4.11), (1.26, upper, 8.03),
             (-2.42, upper, 11.55), (2.91, upper, 14.93)]
    for i, (x, y, z) in enumerate(decks):
        w = 2.13
        depth = 2.46 if i == 1 else 1.26
        edge = y-depth
        facing(x, y, z-.11, w, .11, depth, iron)
        for side in (-1, 1):
            end = x+side*w/2
            rod((end, edge, z), (end, y, z-.81), .035)
            rod((end, edge, z+.91), (end, y, z+.91))
            rod((end, y, z), (end, y, z+.91))
        rod((x-w/2, edge, z+.91), (x+w/2, edge, z+.91), .032)
        count = 12 if m.detail else 4
        for k in range(count+1):
            u = x-w/2+w*k/count
            rod((u, edge, z), (u, edge, z+.91), .016)
        if not i:
            continue
        px, py, pz = decks[i-1]
        direction = 1 if x > px else -1
        def point(t, offset, rise=0):
            return (px+direction*.46+(x-px-direction*.92)*t,
                    py+(y-py)*t-offset-1.2*(t if i == 1 else 1-t if i == 2 else 0), pz+(z-pz)*t+rise)
        for offset in (.42, 1.13):
            m.beam(point(0, offset), point(1, offset), .069, iron, 4)
            rod(point(0, offset, .9), point(1, offset, .9), .034)
            for k in range(5):
                rod(point(k/4, offset), point(k/4, offset, .9))
        for k in range(1, 16 if m.detail else 9):
            t = k/(16 if m.detail else 9)
            m.box(*point(t, .775, -.03), .20, .75, .056, iron)
    for x in (3.19, 3.76):
        rod((x, upper-.66, 14.93), (x, upper-.66, 18.1), .04)
    for k in range(10):
        rod((3.19, upper-.66, 15.17+.31*k), (3.76, upper-.66, 15.17+.31*k))

    # Flat roofs, coping, skylight curbs and low service units.
    for y, z, length in [(-6.395, 17.64, 13.85), (3.68, 10.2, 6.30),
                         (10.785, 7.5, 7.91)]:
        for x in (-3.8, 3.76 if z == 7.5 else 4.32):
            m.box(x, y, z, .21, length, .24, "a68a77")
        m.box(.12, y+length/2-.1, z, 7.52, .2, .22, "a68a77")
    for y, z, w, d in [(-6, 17.64, 1.7, 2.69), (10.9, 7.5, 3.7, 3.1)]:
        m.box(.26, y, z, w, d, .19, bronze)
        m.box(.26, y, z+.19, w-.12, d-.12, .12, glass("77878b"))
        if m.detail:
            for k in (-1, 0, 1):
                m.box(.26+w*k/4, y, z+.31, .052, d, .04, iron)
    for x, y, z in [(-2.61, -2, 17.64), (2.86, 2.15, 10.2), (-2.73, 8.32, 7.5)]:
        m.box(x, y, z, 1.1, 1.44, .41, metal("aba59b"))
        if m.detail:
            m.column(x, y, z+.41, .37, .05, iron, 12)
