"""7 West 24th Street, the former Falls house."""
from art import ashlar, brick, metal, room_window

PLACE = dict(name="7 West 24th Street", at=[-73.98994113, 40.74278692],
             angle=-28.98, group="building", replace=[[0, 0, 2, 3]],
             view=[.27, -9.9, 10.7, 21.33, 23, 30], frame=320, detail=55)

F = -9.909
C = .274
IRON = metal("413c3e")
EDGE = metal("756962")
SHADE = "302a2b"
STONE = "955b4e"
LIP = "c2856b"
UMBRA = "653c36"


def build(m):
    # The west face follows command 194. The eastern party wall opens
    # onto the adjoining podium at the back of the house.
    ring = [(-3.395, F), (3.944, F), (3.95, 6.21), (3.95, 9.908), (-3.378, 9.908)]
    m.prism(ring, -.45, 17.41, brick("855e50"), "746d68")

    def front(x, z, w, h, depth, paint, start=-.012):
        assert min(w, h, depth-start) > 0
        m.box(C+x, F-(depth+start)/2, z, w, depth-start, h, paint)

    def disc(x, z, r, start, end, paint):
        m.beam((C+x, F-start, z), (C+x, F-end, z), r, paint, 10)

    # Commercial alteration. Two doors between display panes and a
    # broad central light on the upper iron front.
    front(0, -.08, 7.31, 7.38, .055, IRON)
    front(0, 7.3, 7.3, 10.06, .049, ashlar("ae6956"))
    for x, w, sill in [(-2.46, 1.81, .29), (-.79, .93, .1),
                       (.62, .91, .1), (1.83, .96, .32), (2.87, .96, .32)]:
        pane = room_window("48616a", x+C, F, sill)
        front(x, sill, w, 2.5-sill, .089, pane, .05)
        front(x, 2.68, w, .37, .09, pane, .05)
        if m.detail:
            front(x, 2.51, w+.03, .061, .143, EDGE, .04)
            if abs(x) < 1:
                front(x, .15, w+.02, .43, .12, IRON, .083)
                front(x-.36, .98, .04, .54, .17, "c2a473", .085)
            else:
                front(x, .21, w+.03, .074, .155, EDGE, .045)
    front(2.35, 0, 2.23, .18, .46, "ac9783")
    front(2.35, .18, 2.19, .095, .29, "c8b59e")
    for x in [-3.51, -.09, 1.22, 3.51]:
        front(x, 0, .194, 3.19, .18, IRON)
        front(x, 2.91, .24, .24, .225, EDGE)
        if m.detail:
            front(x, .03, .225, .69, .21, EDGE)
            for i in [-1, 0, 1]:
                front(x+i*.054, .77, .026, 2.09, .195, "88776b", .176)
            disc(x, 3.02, .064, .21, .26, IRON)
    for x, w in [(-2.87, 1.05), (-1.72, 1.02), (0, 2.25), (1.72, 1.02), (2.87, 1.05)]:
        front(x, 3.58, w, 2.91, .109, room_window("596c75", x+C, F, 3.58), .045)
        if m.detail and abs(x) == 1.72:
            front(x, 5.52, w+.07, .051, .155, IRON, .1)
    for x in [-3.5, 3.5]:
        front(x, 3.32, .18, 3.39, .175, EDGE)
    for z, h, depth, paint in [(3.19, .12, .25, EDGE), (3.31, .2, .2, IRON),
                                (3.51, .07, .265, EDGE), (4.31, .079, .159, IRON),
                                (6.49, .13, .21, EDGE), (6.62, .44, .19, IRON),
                                (7.06, .15, .48, IRON), (7.21, .09, .53, EDGE)]:
        front(0, z, 7.29 if z != 4.31 else 6.85, h, depth, paint, .052)
    if m.detail:
        for i in range(-9, 10):
            front(i*.377, 6.91, .097, .15, .404, EDGE, .17)
        for x in [.61, 2.35]:
            disc(x, 3.29, .109, .19, .36, "efdbad")

    # Three decreasing orders of brownstone surrounds.
    for floor, (sill, h) in enumerate([(7.49, 1.99), (10.81, 1.7), (13.86, 1.43)]):
        for bay in (-1, 0, 1):
            x = bay*2.39
            z = sill+h
            front(x, sill-.06, 1.27, h+.15, .101, SHADE, .04)
            pane = room_window("435966", C+x, F, sill)
            front(x, sill, 1.026, h, .134, pane, .097)
            front(x, sill+h*.51, 1.07, .067, .17, IRON, .12)
            front(x, sill-.17, 1.87, .125, .329, STONE)
            for sign in [-1, 1]:
                u = x+sign*.715
                front(u, sill-.045, .187, h+.158, .187, STONE, .038)
                if m.detail:
                    front(u+sign*.091, sill+.18, .044, h-.136, .219, LIP, .159)
                    disc(u+sign*.07, sill+.092, .151, .034, .247, STONE)
                    disc(u+sign*.07, sill+.092, .082, .239, .269, UMBRA)
                    disc(u+sign*.07, sill+.092, .046, .261, .29, LIP)
                    if floor:
                        front(u, sill-.36, .193, .19, .236, UMBRA)
                        front(u, sill-.31, .218, .093, .293, STONE)
            # Crown with a shallow raised middle and projecting keystone.
            front(x, z+.079, 1.78, .229, .232, UMBRA)
            for tier, depth, w, rise, tint in [
                    (.3, .375, .987, .13, STONE), (.43, .41, 1.023, .052, LIP)]:
                if not m.detail and tier > .3:
                    continue
                for sign in [-1, 1]:
                    a, b = sorted((x, x+sign*w))
                    za = z+tier+(.108 if a == x else 0)
                    zb = z+tier+(.108 if b == x else 0)
                    lo = [(C+a, F-depth, za), (C+b, F-depth, zb),
                          (C+b, F-.048, zb), (C+a, F-.048, za)]
                    hi = [(i, j, k+rise) for i, j, k in lo]
                    m.quad(*hi, tint)
                    m.quad(*lo[::-1], tint)
                    for i in (0, 1, 3):
                        j = (i+1) % 4
                        m.quad(lo[i], lo[j], hi[j], hi[i], tint)
            front(x, z+.197, .32, .39, .424, STONE, .169)
            if m.detail:
                front(x, z+.558, .46, .07, .473, LIP, .106)
                disc(x, z+.169, .094, .21, .377, LIP)
                front(x, sill-.075, 1.93, .047, .355, LIP, .06)
            if (floor, bay) in {(0, 0), (0, 1), (1, 0), (1, 1), (2, -1)}:
                front(x, sill+.005, .55, .293, .423, "c9bdab", .101)
                if m.detail:
                    for i in range(4):
                        front(x, sill+.048+i*.053, .44, .029, .435, IRON, .419)

    # Deep bracketed cornice with recessed roundels.
    front(0, 16.22, 6.99, .114, .23, EDGE)
    front(0, 16.334, 6.91, .866, .137, IRON)
    for i in range(6):
        x = (i-2.5)*1.312
        front(x, 16.36, .293, .84, .332, EDGE)
        front(x, 16.91, .36, .29, .523, IRON)
        if m.detail:
            front(x, 16.41, .347, .117, .387, STONE)
            disc(x, 16.73, .123, .33, .406, IRON)
            if i < 5:
                disc(x+.656, 16.737, .221, .126, .19, EDGE)
                disc(x+.656, 16.737, .17, .185, .224, IRON)
    front(0, 17.2, 7.26, .265, .64, IRON)
    front(0, 17.465, 7.31, .215, .72, EDGE, -.255)

    # Flat membrane, party flashings, service hatch and low vent.
    for x in (-3.28, 3.84):
        m.box(x, .05, 17.41, .18, 19.54, .27, "998475")
    m.box(C, 9.816, 17.41, 7.3, .18, .27, "998475")
    m.box(-1.68, 5.45, 17.41, 1.55, 2.22, .23, IRON)
    m.box(-1.68, 5.45, 17.64, 1.67, 2.34, .09, metal("ada99d"))
    m.column(2.58, 3.72, 17.41, .31, .42, EDGE, 8)
    m.column(2.58, 3.72, 17.83, .39, .14, IRON, 8, upper=.25)
    for z in (1., 4.58, 7.85, 11.05, 14.08):
        for x in (-2., .27, 2.54):
            m.box(x, 9.943, z, 1.19, .091, 1.66, room_window("435260", x, 9.91, z))
            if m.detail:
                m.box(x, 9.976, z-.115, 1.4, .204, .115, "b69479")
                m.box(x, 9.99, z+.796, 1.23, .068, .075, IRON)
