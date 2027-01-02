"""192 Third Avenue. X runs out to the avenue, Y uptown."""
from art import brick, glass, metal, window

PLACE = dict(name="192 Third Avenue", at=[-73.98595335, 40.73555222],
             angle=-29.11, group="building", view=[14, 0, 5.4, 21.0, 55, -45], frame=365,
             detail=55, replace=[[0, 0, 4, 3]])

iron = metal("303035")
pewter = metal("706e69")
cream = "e1d9bc"
buff = brick("d8ab72")
tar = "948d86"
zinc = metal("aaa9a1")


def build(m):
    # Main deck, one-storey tail and a recessed closure to the offset south wall.
    m.box(1.48, 0, 0, 27.4, 7.22, 9.6, buff, top=tar)
    m.box(-13.41, 0, 0, 2.38, 7.22, 2.9, brick("9c745c"), top="706e69")
    for x0, x1, h in ((-14.6, -12.22, 2.88), (-12.22, 15.14, 9.56)):
        m.box((x0+x1)/2, -3.965, 0, x1-x0, .71, h, brick("ac805a"), top=tar)
    for y in (-3.51, 3.51):
        m.box(1.36, y, 9.6, 27.16, .2, .38, "aa927d", top=zinc)
    m.box(-12.1, 0, 9.6, .24, 6.82, .4, "977969", top=zinc)
    m.box(15.06, 0, 9.6, .24, 7.22, .84, buff)
    m.box(15.05, 0, 10.44, .37, 7.22, .14, pewter)
    m.box(15.05, -3.15, 10.58, .36, .87, .16, zinc)

    f = m.wall((15.18, -3.61), (15.18, 3.61))

    def trim(s, z, w, h, paint, depth=.12):
        assert min(w, h, depth) > 0
        f.box(s, z, w, depth, h, paint, depth/2)

    # Tall black storefront with separate stair door and double transom.
    trim(3.61, 0, 7.2, 4.34, iron, .08)
    for z, h, d in ((.03, .16, .23), (2.29, .1, .21), (4.12, .2, .25),
                    (4.32, .08, .29)):
        trim(3.61, z, 7.22, h, iron, d)
    for s in (.21, 1.52, 6.99):
        trim(s, .19, .26, 3.93, iron, .22)
        if m.detail:
            for offset in (-.098, .098):
                f.panel(s+offset, .46, .026, 3.4, cream, .234)
            for z in (.26, 2.16, 3.92):
                trim(s, z, .3, .08, pewter, .26)
                f.panel(s, z+.1, .075, .12, cream, .24)
    trim(.86, .21, .86, 2, "393638", .13)
    trim(2.99, .21, .42, 3.87, "26262a", .14)
    for z, tint in ((2.42, "958367"), (3.26, "704d41")):
        f.panel(.86, z, .78, .71, glass(tint), .11)
    # One of five lower lights occupied. Maintain identical choices at distance.
    for i, s in enumerate((2.21, 3.65, 4.51, 5.37, 6.23)):
        w = .93 if not i else .76
        pane = window("886f53") if i == 1 else glass("455355" if i else "374347")
        f.panel(s, .29, w, 1.92, pane, .105)
        if m.detail:
            for z in (.72, 1.18, 1.64):
                f.panel(s, z, w, .028, iron, .136)
            f.panel(s, .29, .028, 1.92, iron, .14)
    for s, w in ((2.21, .94), (4.05, 1.57), (5.79, 1.68)):
        for z in (2.43, 3.29):
            f.panel(s, z, w, .76, glass("574c42"), .11)
            if m.detail:
                for k in (-1, 1):
                    f.panel(s+k*w/6, z, .03, .76, iron, .145)
    if m.detail:
        trim(1.79, .92, .045, .44, zinc, .18)
        trim(2.99, 1.6, .34, .49, pewter, .18)
        f.panel(2.99, 1.65, .26, .38, cream, .195)
        for s in (.79, 3.99):
            m.beam(f.pt(s, 4.71), f.pt(s, 4.71, .39), .036, iron)
            m.column(*f.xy(s, .39), 4.54, .14, .18, iron, 8, .046)

    # Former pub fascia and studio ribbon with divided end sashes.
    trim(4.17, 4.72, 3.36, .97, "504841", .13)
    trim(4.17, 4.79, 3.22, .83, "39383a", .16)
    trim(3.6, 5.98, 5.64, 2.64, iron, .085)
    trim(3.6, 5.88, 5.78, .1, "926b49", .16)
    for i, (s, w) in enumerate(((1.43, 1.12), (2.81, 1.44), (4.37, 1.44), (5.76, 1.12))):
        pane = window("829394") if i == 1 else glass("475d66" if i == 2 else "627780")
        f.panel(s, 6.09, w, 2.4, pane, .104)
        if i in (0, 3):
            for z in ((7.24,) if i == 0 else (6.99, 7.82)):
                trim(s, z, w, .065, iron, .135)
        if m.detail:
            trim(s, 8.24, w, .19, "999184", .12)
            trim(s, 8.45, w, .045, pewter, .15)
            trim(s, 8.96, .17, .066, "825e42", .05)
    trim(5.84, 6.04, .9, .47, cream, .47)
    f.panel(5.84, 6.1, .76, .34, pewter, .49)
    if m.detail:
        for j in range(6):
            f.panel(5.84, 6.13+j*.05, .73, .022, iron, .506)
        m.beam(f.pt(5.84, 5.59), f.pt(5.84, 6.05, .41), .036, zinc)
        m.beam(f.pt(1.47, 4.39, .095), f.pt(1.47, 5.91, .095), .042, pewter)

    # Rear service elevation above the low extension.
    back = m.wall((-12.22, 3.61), (-12.22, -3.61))
    for s in (1.46, 3.61, 5.76):
        back.box(s, 6.23, 1.48, .14, 1.96, iron)
        back.panel(s, 6.34, 1.26, 1.73, window("788383") if s == 5.76 else glass("546267"), .09)
        if m.detail:
            back.panel(s, 7.22, 1.26, .07, iron, .12)
            back.box(s, 6.14, 1.64, .27, .09, zinc)

    # Folded metal exhaust run, raised cabinets and flashing.
    for x, y, w, d, h in ((11.7, .45, 1.82, 1.5, 1.78), (-7.8, -.18, 2.26, 1.36, .92)):
        m.box(x, y, 9.6, w+.2, d+.2, .23, pewter)
        m.box(x, y, 9.83, w, d, h, zinc)
        m.box(x, y, 9.83+h, w+.19, d+.19, .1, pewter)
        if m.detail:
            for j in range(6):
                m.box(x+w/2, y, 10.02+j*.105, .075, d-.22, .056, iron)
    for x, y, w, d in ((2.2, -1.44, 8.1, .89), (5.8, .105, .9, 2.2),
                       (-2.3, -.7, .9, 2.37)):
        m.box(x, y, 9.6, w, d, .87, "827b76", top=zinc)
    if m.detail:
        for x in range(-1, 6):
            m.box(x, -1.44, 10.38, .062, .95, .13, pewter)
        for y in (-2.53, 2.54):
            m.box(1.1, y, 9.6, 25.8, .05, .035, "797675")
    for x, y in ((-10, 1.95), (8.93, -.35)):
        m.column(x, y, 9.6, .3, .64, pewter, 10)
        m.column(x, y, 10.24, .48, .28, zinc, 10, .37)
