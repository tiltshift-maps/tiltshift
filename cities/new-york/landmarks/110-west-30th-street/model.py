"""West 30th loft, street at positive local Y."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="110 West 30th Street", at=[-73.99041577, 40.74736301],
             angle=-28.98, group="building", replace=[[0, 0, 3, 4]],
             view=[.63, 10, 13, 20.1, 47, -159], detail=52)

iron = metal("303338")
copper = metal("944c38")
clay = "ba7353"
cream = ashlar("e6dece")
stone = brick("d5bd98")
flashing = metal("938880")


def escape(m, wall, floors):
    # Open iron landings, inclined flights and a ladder above the top rail.
    for i, z in enumerate(floors):
        wall.box(2.86, z-.11, 4.22, 1.16, .11, iron, .68)
        wall.box(2.86, z+.9, 4.22, .07, .07, iron, 1.24)
        for x in (.78, 4.94):
            wall.box(x, z+.9, .07, 1.12, .07, iron, .68)
            m.beam(wall.pt(x, z-.82, .12), wall.pt(x, z-.1, 1.17), .055, iron, 4)
        n = 22 if m.detail else 4
        for j in range(n+1):
            wall.box(.78+4.16*j/n, z, .045, .05, .91, iron, 1.24)
        if not i:
            continue
        low = floors[i-1]
        for out in (.41, 1.03):
            m.beam(wall.pt(1.26, low, out), wall.pt(4.47, z, out), .092, iron, 4)
        if m.detail:
            m.beam(wall.pt(1.26, low+.78, 1.04), wall.pt(4.47, z+.78, 1.04), .045, iron, 4)
            for j in range(1, 15):
                wall.box(1.26+3.21*j/15, low+(z-low)*j/15, .235, .65, .05, iron, .72)
    # Retracted lower stair over the shop.
    for out in (.42, 1.04):
        m.beam(wall.pt(.64, 2.32, out), wall.pt(2.65, 4.44, out), .079, iron, 4)
    if m.detail:
        for j in range(10):
            wall.box(.64+j*.201, 2.32+j*.212, .21, .64, .045, iron, .73)
    for x in (4.28, 4.86):
        wall.box(x, floors[-1], .065, .065, 3.82, iron, 1.16)
    if m.detail:
        for j in range(11):
            wall.box(4.57, floors[-1]+.29+j*.33, .59, .06, .04, iron, 1.16)


def build(m):
    # Follow the finished school to its rear corner. Extend the existing
    # street and roof-break lines west, leaving all bays in place.
    west, east = (-5.26, 14.69336), (5.959, 14.666)
    a, b = (-5.265, -14.149), (5.961, -11.911)
    main = [a, b, (5.995, -9.392), (5.975, -5.616), east, west]
    tail = [(-5.265, -15.29), (-4.692, -16.025), (-4.712, -17.537), (.656, -16.135),
            (6, -14.819), b, a]
    m.prism(tail, 0, 5.9, brick("885844"), "847e76")
    m.prism(main, 0, 25.3, brick("a07158"), "cbc9be")
    f = m.wall(east, west)
    mid = f.length/2
    f.panel(mid, 0, f.length, 8.18, cream)
    f.panel(mid, 8.18, f.length, 17.12, stone)
    if m.detail:
        for j in range(1, 14):
            f.panel(mid, j*.59, f.length-.01, .036, "ab9f90", .061)

    # Recessed black shop surrounds and narrower glazed lobby on viewer's right.
    for x, w in [(2.87, 4.12), (6.99, 2.52), (9.05, 1.48)]:
        f.box(x, .02, w, .11, 4.21, iron, .132)
        f.panel(x, .23, w-.19, 3.44, glass("48606a"), .21)
        f.box(x, 3.65, w+.04, .32, .51, metal("45403d"), .24)
        if m.detail:
            for j in range(1, round(w)):
                f.panel(x-w/2+j*w/round(w), .2, .075, 3.48, iron, .24)
            f.panel(x, 2.74, w, .09, iron, .24)
            if w < 2:
                f.box(x-.48, 1.03, .05, .09, .57, "d8bd86", .28)
    f.box(mid, 7.97, f.length-.01, .32, .24, cream, .19)
    f.box(mid, 8.21, f.length-.01, .44, .13, copper, .22)

    floors = [4.44, 8.52, 11.86, 15.2, 18.54, 22.04]
    for i, z in enumerate(floors):
        h = 3.05 if i == 0 else (2.04 if i == 5 else 2.38)
        for x in (2.87, 7.79):
            frame = iron if not i else metal("67564b")
            f.box(x, z, 4.09, .12, h, frame, .13)
            pane = room_window("647684" if i % 2 else "576a76", *f.pt(x, z+.11))
            for k in range(4):
                c = x+(k-1.5)*.979
                f.panel(c, z+.11, .91, h-.22, pane, .212)
            f.panel(x, z+h*.53, 3.99, .085, frame, .241)
            f.box(x, z-.12, 4.22, .34, .13, copper if i else iron, .21)
            if 0 < i < 4 and m.detail:
                for j in (-1, 0, 1):
                    c = x+1.32*j
                    f.panel(c, z+h+.15, 1.16, .47, "967052", .083)
                    f.panel(c, z+h+.21, 1.04, .35, "e2c8a0", .113)
            if i in (4, 5):
                top = 21.4 if i == 4 else 24.48
                f.box(x, top, 4.52, .35, .52 if i == 4 else 1.25, copper, .19)
                f.box(x, top+.37, 4.62, .62, .15, clay, .32)
                if i == 5:
                    f.box(x, 25.57, 4.69, .81, .29, copper, .42)
                    if m.detail:
                        for j in range(12):
                            f.box(x+(j-5.5)*.389, 25.06, .17, .44, .51, clay, .43)
    for x in (.39, 5.33, 10.27):
        f.box(x, 8.34, .71, .21, 13.12, stone, .14)
        f.box(x, 21.22, .79, .43, .26, cream, .25)
    escape(m, f, floors)

    rear = m.wall(a, b)
    for z in floors[1:]:
        for j in range(5):
            x = rear.length-10.891+1.39+j*2.01
            rear.panel(x, z, 1.54, 2.23, iron)
            rear.panel(x, z+.1, 1.36, 2, room_window("506471", *rear.pt(x, z)), .07)
            if m.detail:
                rear.panel(x, z+1, 1.4, .09, iron, .11)
                rear.box(x, z-.12, 1.68, .27, .12, "bdab94", .11)

    for p, q in [(a, b), (b, east), (west, a)]:
        edge = m.wall(p, q)
        edge.box(edge.length/2, 25.3, edge.length, .23, .43, flashing, -.13)
    for x, y, w, d in [(-2.8, 4, 2.65, 4.8), (-.3, .7, 2.1, 1.9), (-3.45, 10, 1.35, 2)]:
        m.box(x, y, 25.3, w, d, .46, flashing, top="b1ada4", bottom=False)
        if m.detail:
            for j in (-1, 1):
                m.column(x, y+j*d*.23, 25.76, min(w, d)*.2, .08, iron, 12)
    if m.detail:
        for j in range(6):
            m.column(-3.8+j*.64, -12.36+j*.13, 25.3, .13, .55, copper, 8)
