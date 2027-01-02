from art import brick, metal, glass, window

PLACE = dict(name="Kingdom Hall of Jehovah’s Witnesses — West Chelsea",
             at=[-74.00648597, 40.74598563], angle=-29, group="building",
             replace=[[0, 0, 3, 3]], view=[.3, 12.8, 4.35, 21.18, 34, -161], frame=410)


def build(m):
    buff = brick("d59c69")
    side = brick("a66d51")
    belt = brick("a76145")
    stucco = "ebd4b6"
    iron = metal("343338")
    zinc = metal("888781")
    roof = "d5cfc4"

    # Walk westward from the showroom. Keep the survey skew of the lintel.
    east, west = (5.003, 14.344), (-4.33, 14.423)
    front = m.wall(east, west)
    pt = front.xy
    span = front.length
    mid = span / 2
    joint = [(-4.33, -4.04), (5.019, -4.04)]
    main = joint + [east, west]
    annex = [(-4.33, -14.355), (.843, -14.351), (5.028, -14.352),
             joint[1], joint[0]]
    m.prism(annex, 0, 5.1, side, cap="bcb7ae")
    # True soffits and sheltered entrances, including the separate west door.
    lower = joint + [east, pt(1), pt(1, -.92), pt(4.85, -.92), pt(4.85),
                     pt(7.93), pt(7.93, -.48), pt(9, -.48), pt(9), west]
    m.prism(lower, 0, 2.16, stucco, cap=False)
    m.prism(main, 2.16, 4.02, stucco, cap=False, bottom=True)
    m.prism(main, 4.02, 9, buff, cap=roof)
    front.box(mid, 4, span-.04, .09, .2, belt)
    front.box(mid, 7.24, span-.04, .08, .19, belt)
    front.box(mid, 9, span-.03, .32, .49, buff, -.15)
    front.box(mid, 9.49, span-.02, .39, .11, zinc, -.15)

    def inset(s, z, w, h, paint, face, depth=.08):
        assert min(w, h, depth) > 0
        front.box(s, z, w, depth, h, paint, face-depth/2)

    # One occupied upper room. Keep the same sash and door lights at distance.
    for i, s in enumerate((1.57, mid, span-1.57)):
        inset(s, 5.36, 1.25, 1.91, iron, .075)
        pane = (glass("4a575c"), window("707775"), glass("36434a"))[i]
        inset(s, 5.44, 1.09, 1.73, pane, .1, .04)
        inset(s, 5.28, 1.35, .11, belt, .2, .23)
        inset(s, 6.26, 1.13, .075, iron, .14, .06)
        if m.detail:
            inset(s, 7.12, 1.16, .1, "272226", .165, .12)
            for dx in (-.6, .6):
                inset(s+dx, 5.41, .06, 1.82, "82573e", .155, .11)
            for j in range(8):
                inset(s+(j-3.5)*.16, 5.295, .14, .08, "c08155", .215, .04)

    inset(3.08, .03, 1.89, 2.11, iron, -.85, .1)
    for s in (2.63, 3.53):
        inset(s, .18, .79, 1.84, glass("394b52"), -.81, .065)
        if m.detail:
            inset(s, .91, .86, .085, zinc, -.765)
            inset(s, .08, .85, .09, zinc, -.765)
            inset(s+(.35 if s < 3 else -.35), .8, .035, .42, zinc, -.715)
    inset(1.46, .02, .85, 2.1, "493c36", -.87)
    inset(8.46, .02, .98, 2.1, "806956", -.42)
    inset(4.41, 1.36, .42, .65, iron, -.845, .1)
    inset(4.41, 1.42, .33, .52, "ccb998", -.81)
    if m.detail:
        for i in range(7):
            inset(1.1+.12*i, .06, .033, 2, iron, -.81)
        inset(8.12, .93, .1, .06, zinc, -.36)
        inset(7.48, 1.16, .25, .105, iron, .04)
        inset(2.93, 2.34, .25, .1, iron, .09, .13)
        for s in (3.1, 6.23):
            m.beam(front.pt(s, 4.71, -.04), front.pt(s, 5, .66), .054, iron, 6)
            inset(s, 4.92, .39, .17, iron, .81, .32)
            inset(s, 4.895, .32, .04, "f5deb0", .77, .24)

    # Soldier-course frame and nine linked diamonds in stepped relief.
    inset(mid, 7.93, 7.27, .83, brick("b87951"), .055)
    for z in (7.91, 8.69):
        inset(mid, z, 7.34, .1, buff, .15, .18)
    for s in (mid-3.62, mid+3.62):
        inset(s, 8.01, .1, .68, buff, .15, .18)
    for i in range(9):
        s = mid+(i-4)*.79
        if m.detail:
            for j in range(-3, 4):
                dz = (3-abs(j))*.076
                for off in ({0} if not dz else (-dz, dz)):
                    inset(s+j*.111, 8.3+off, .11, .095, "e7ab72", .145, .11)
        else:
            for dx in (-.38, .38):
                for dz in (-.24, .24):
                    m.beam(front.pt(s+dx, 8.35, .06), front.pt(s, 8.35+dz, .06),
                           .062, "e7ab72", 4)

    for x in (-4.21, 4.89):
        m.box(x, 5, 9, .21, 18, .2, side, top=zinc)
        m.box(x, -9.16, 5.1, .21, 10.15, .18, side, top=zinc)
    m.box(.35, -14.22, 5.1, 9.3, .18, .17, side)
    m.box(.35, -3.91, 9, 9.3, .22, .19, side)
    # Warm white membrane with small packaged units and vent collars.
    for x, y, z, w, d in ((-.95, 4.85, 9, 1.28, 1.66),
                           (-2.35, -1.85, 9, 1.62, 1.06),
                           (1.63, -7.8, 5.1, 1.3, 1.4)):
        m.box(x, y, z, w+.2, d+.2, .19, iron)
        m.box(x, y, z+.19, w, d, .73, zinc, top="dfdacf")
        m.column(x, y, z+.92, .41, .07 if m.detail else .11, iron, 12 if m.detail else 8)
        if m.detail:
            m.column(x, y, z+.99, .13, .04, zinc, 8)
            for j in range(4):
                m.box(x, y+d/2, z+.32+j*.12, w-.24, .08, .051, iron)
    for x, y in ((3, 7), (2.6, 2), (-2.7, 9.5), (.32, 4)):
        m.column(x, y, 9, .19, .43, zinc, 8)
        if m.detail:
            m.column(x, y, 9.43, .24, .08, iron, 8)
