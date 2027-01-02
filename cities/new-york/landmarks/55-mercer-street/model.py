"""Mercer iron front, aligned to the long party walls."""
from art import brick, glass, metal, room_window

PLACE = dict(name="55 Mercer Street", at=[-74.00122203, 40.72199845],
             angle=57.2, group="building", replace=[[0, 0, 3, 3]],
             view=[.63, -19.9, 14, 20.34, 30, -39], frame=320)


def build(m):
    ivory, chalk, shadow = "eee9dc", "fffaf0", "b4aa9a"
    iron = metal("605c58")
    brickwork = brick("995947")
    slate = "8e8883"
    f = -20.445
    # Low courtyard annexes of commands 33 and 30 meet the back corner.
    south = [(-2.95, 10.04), (-2.944, f), (4.218, f)]
    # The Greene extension (25) rises another 48 cm above the returns.
    tail = [(-.23, 16.56), (-7.528, 16.522), (-7.53, 10.04)]
    low = south + [(4.21, 9.54), (3.54, 9.54), (3.51, 11.09),
                   (3.48, 16.56)] + tail
    course = south + [(4.208, 17.155), (-.23, 17.152)] + tail
    full = south + [(4.208, 17.155), (-7.528, 17.146), (-7.53, 10.04)]
    m.prism(low, 0, 4.72, brickwork, cap=False)
    m.prism(course, 4.72, 5.20, brickwork, cap=False, bottom=True)
    m.prism(full, 5.20, 24.5, brickwork, cap="c1b8a9")
    box = m.box

    def front(x, z, w, h, depth, paint, start=-.02):
        assert min(w, h, depth-start) > 0
        box(.635+x, f-(start+depth)/2, z, w, depth-start, h, paint)

    bays = (-2.25, 0, 2.25)
    piers = (-3.365, -1.125, 1.125, 3.365)
    front(0, 0, 7.15, 24.49, .06, ivory)
    # Paired leaves flank the raised display and perforated apron.
    for x in bays:
        paint = room_window("37494e", x+.635, f, 1)
        front(x, .93 if x == 0 else .57, 1.65, 2.32 if x == 0 else 2.68, .103, paint, .045)
        front(x, 3.42, 1.65, 1.27, .104, glass("435459"), .04)
        front(x, 3.25, 1.74, .17, .16, chalk)
        if x:
            front(x, .08, .105, 3.16, .18, ivory)
            if m.detail:
                for side in (-1, 1):
                    front(x+side*.092, .96, .035, .44, .21, iron, .09)
                    front(x+side*.435, .14, .65, .36, .12, "cec9c0")
        else:
            front(x, .08, 1.66, .79, .12, iron)
            if m.detail:
                for i in range(12):
                    front(-.77+i*.14, .26, .035, .58, .153, ivory, .11)
                for z in (.36, .55, .74):
                    front(0, z, 1.7, .035, .16, ivory, .105)
    for x in piers:
        front(x, 0, .415, 4.35, .19, ivory)
        front(x, 0, .425, .34, .32, shadow)
        front(x, .34, .42, .82, .28, chalk)
        if abs(x) < 2:
            m.column(x+.635, f-.19, 1.16, .186, 2.75, chalk, 12 if m.detail else 6)
        front(x, 3.91, .425, .25, .355, ivory)
        if m.detail:
            for j in range(-3, 4):
                front(x+j*.051, .39, .024, .71, .305, shadow, .27)
    front(0, 4.16, 7.14, .63, .26, ivory)
    front(0, 4.79, 7.16, .18, .42, shadow)
    front(0, 4.97, 7.16, .21, .56, chalk)
    for x in piers:
        front(x, 5.18, .405, .64, .45, ivory)
        if m.detail:
            front(x, 5.32, .28, .32, .47, shadow, .44)
            front(x, 5.36, .22, .24, .49, chalk, .46)
    front(0, 5.74, 7.16, .13, .475, chalk)
    for x in bays:
        for j in range(-3, 4):
            u = .635+x+j*.244
            if m.detail:
                m.lathe(u, f-.315, [(.095, 5.18), (.055, 5.31), (.1, 5.45),
                                    (.057, 5.63), (.09, 5.74)], ivory, 6)
            else:
                box(u, f-.315, 5.18, .108, .12, .56, ivory)

    # Diminishing loft openings with recessed sash, eased lintel corners
    # and engaged round columns between the flat outer pilasters.
    for level, (sill, head, belt) in enumerate(((6.06, 9.67, 10.61), (11.18, 14.31, 15.24),
                                               (15.81, 18.47, 19.38), (19.95, 22.12, 23.02))):
        h = head-sill
        for x in bays:
            front(x, sill-.12, 1.89, h+.25, .095, shadow)
            front(x, sill, 1.61, h, .126, room_window("536e7a", x+.635, f+.15, sill), .08)
            front(x, sill+h*.51, 1.66, .078, .163, chalk, .11)
            if m.detail:
                front(x, sill, .038, h, .148, ivory, .12)
                for s in (-1, 1):
                    front(x+s*.846, sill-.05, .075, h+.12, .189, ivory, .085)
                    for j, w in enumerate((.045, .11, .235)):
                        front(x+s*(.96-w/2), head-.16+j*.115, w, .115, .27, ivory, .052)
                front(x, sill-.11, 1.85, .09, .226, chalk)
            front(x, head+.185, 1.98, .135, .285, chalk)
        for x in piers:
            if abs(x) < 2:
                m.column(.635+x, f-.132, sill, .15, h-.16, chalk, 10 if m.detail else 6)
            else:
                front(x, sill, .315, h-.16, .236, ivory)
            front(x, sill-.18, .386, .18, .296, ivory)
            front(x, head-.16, .38, .225, .305, chalk)
            if m.detail:
                front(x, sill-.06, .356, .108, .33, chalk)
                front(x, head-.222, .345, .065, .327, shadow)
        front(0, belt-.13, 7.15, .13, .29, shadow)
        front(0, belt, 7.16, .205, .413, chalk)
        if m.detail:
            front(0, belt+.205, 7.14, .067, .33, ivory)
    # Bracketed crown with a split curved crest.
    front(0, 23.28, 7.14, .6, .304, ivory)
    front(0, 23.88, 7.16, .22, .675, chalk)
    front(0, 24.1, 7.16, .24, .58, ivory)
    front(0, 24.34, 7.16, .16, .715, chalk)
    for x in piers:
        front(x, 23.05, .39, .83, .61, ivory)
        front(x, 23.64, .416, .21, .697, shadow)
    if m.detail:
        for x in bays:
            for j in range(-2, 3):
                front(x+j*.356, 23.54, .187, .34, .535, chalk)
                front(x+j*.356, 23.47, .135, .13, .46, shadow)
                front(x+j*.356, 4.68, .133, .23, .458, ivory)
    for j in range(-6, 7):
        front(j*.176, 24.49, .176, .48-.01*j*j, .49, ivory, .01)
    front(0, 24.41, .23, .65, .556, chalk, .41)

    # Exposed brick flank above 53 and the wider courtyard end.
    for row, z in enumerate((1.5, 6.42, 11.80, 16.03, 20.07)):
        h = (2.7, 2.95, 2.68, 2.36, 2.01)[row]
        for y in (-16.9, -9.8, -1.3, 6.8) if row >= 2 else ():
            box(-2.97, y, z, .09, 1.34, h, room_window("445660", -2.95, y, z))
            if m.detail:
                box(-3, y, z+h*.54, .11, 1.36, .08, iron)
                box(-2.99, y, z-.12, .21, 1.55, .12, "b29983")
        for x in (-6.15, -3.92, -1.69, .54, 2.77):
            if row:
                box(x, 17.17, z, 1.26, .095, h, room_window("4d6068", x, 17.15, z))
                if m.detail:
                    box(x, 17.2, z+h*.51, 1.29, .115, .08, iron)
                    box(x, 17.19, z-.14, 1.51, .22, .14, "b09a82")
    # Surveyed roof break lines corrected to the footprint datum.
    box(.63, -2.85, 24.5, 7.145, 13.9, 3.6, "a1988d")
    box(.63, -2.85, 28.1, 7.15, 13.91, .04, "d2ccc0")
    for x in (-1.51, .63, 2.77):
        box(x, -9.83, 24.68, 1.85, .11, 2.95, room_window("48585f", x, -9.8, 24.68))
        if m.detail:
            box(x, -9.88, 24.68, .067, .105, 2.95, iron)
    box(.63, -15.05, 24.5, 6.86, 10.14, .08, slate)
    for x in (-2.81, 4.07):
        box(x, -15.1, 24.5, .18, 10.56, .45, "b5aca0")
    if m.detail:
        for j in range(12):
            box(.63, -19.72+j*.83, 24.57, 6.65, .035, .026, "aaa096")
    box(.48, -1.7, 28.14, 2.34, 3.45, .22, iron)
    box(.48, -1.7, 28.36, 2.09, 3.23, .11, glass("465660"))
    if m.detail:
        for j in range(-2, 3):
            box(.48, -1.7+j*.56, 28.46, 2.1, .05, .055, iron)
    box(-3.56, 13.46, 24.5, 7.5, 6.72, .11, "817a75")
    for x, y, z in [(-6.34, 11, 24.61), (-4.88, 11, 24.61), (-2, 15.3, 24.61),
                    (3.21, -6.85, 28.14), (3.21, -5.19, 28.14)]:
        box(x, y, z, 1.08, 1.34, .73, metal("d4cfc3"))
        m.column(x, y, z+.73, .39, .075, iron, 10 if m.detail else 5)
