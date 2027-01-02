"""119 Waverly Place. Distances from the west end of the street elevation."""
from art import ashlar, brick, glass, metal, room_window


def xy(u, v):
    return u - 4.01303, v - 12.290845


PLACE = dict(name="119 Waverly Place", group="building",
             at=[-73.9992821, 40.73278768], angle=-32.78408,
             view=[*xy(3.65, 2.5), 9.35, 20.55, 59, 45],
             replace=[[0, 0, 1, 1]])

iron = metal("303039")
stone = "ac8b79"
lip = "c1a28d"
reveal = "493834"
sash = "312e30"
cream = "ebd5b0"
coping = metal("84776e")


def build(m):
    def block(u, v, z, w, d, h, paint, **kw):
        m.box(*xy(u, v), z, w, d, h, paint, **kw)

    # Roof break at the return of the light court. Retain its small rear jog.
    main = [(0, 0), (7.298, 0), (7.2967, 15.398), (-.0014, 15.398)]
    tail = [(2.2875, 15.398), (7.2967, 15.398), (7.2956, 26.7006),
            (1.8386, 26.7006), (1.839, 23.1447), (2.2868, 23.1448)]
    m.prism([xy(*p) for p in main], 0, 18.03, brick("916856"), cap="645e5c")
    m.prism([xy(*p) for p in tail], 0, 14.6, brick("956957"), cap="58575a")
    face = m.wall(xy(0, 0), xy(7.298, 0))
    face.panel(3.649, 0, 7.298, 17.44, ashlar("a38270"), .022)
    face.box(3.65, .83, 7.28, .14, .13, stone, .06)

    def light(wall, x, z, w, h, street=False):
        tint = room_window("54717b" if street else "52636b", *wall.pt(x, z))
        wall.panel(x, z, w, h, reveal, .048)
        wall.panel(x, z+.08, w-.16, h-.16, tint, .074)
        wall.box(x, z-.115, w+.22, .23, .115, stone if street else "ae9179", .10)
        wall.panel(x, z+h*.49, w-.12, .065, sash, .105)
        if not m.detail:
            return
        for sign in (-1, 1):
            wall.box(x+sign*(w/2-.035), z, .07, .112, h, sash, .056)
        if street:
            # Nine lights above one undivided lower sash.
            for i in (1, 2):
                wall.panel(x+(i-1.5)*(w-.16)/3, z+h*.5, .033, h*.5-.08, sash, .109)
                wall.panel(x, z+h*(.5+i/6), w-.16, .036, sash, .114)
            wall.panel(x, z-.19, w+.13, .065, "795d51", .05)
            wall.panel(x, z+h, w+.23, .18, stone, .052)

    for i, (z, h, w) in enumerate([(1.54, 2.7, 1.24), (5.48, 2.36, 1.2),
                                   (9.18, 2.13, 1.15), (12.59, 1.96, 1.12),
                                   (15.73, 1.53, 1.06)]):
        for x in (1.32, 3.56, 5.85):
            if i or x < 5:
                light(face, x, z, w, h, True)
                if not i:
                    face.panel(x, .065, 1.19, .71, glass("36414a"), .045)
                    if m.detail:
                        for k in range(-3, 4):
                            face.panel(x+k*.15, .04, .033, .74, iron, .09)

    # The high opening includes a dark transom and slim side lights.
    face.panel(5.85, .94, 1.8, 3.48, "30282a", .055)
    face.panel(5.85, 1, 1.1, 2.62, "33404a", .08)
    face.panel(5.85, 1.76, .85, 1.66, glass("36464d"), .102)
    face.panel(5.85, 3.69, 1.53, .55, glass("283236"), .086)
    for x in (5.16, 6.54):
        face.panel(x, 1.4, .18, 2.1, glass("465354"), .094)
    for x in (4.87, 6.83):
        face.box(x, .98, .17, .22, 3.48, stone, .09)
    face.box(5.85, 4.46, 2.15, .25, .23, lip, .10)
    if m.detail:
        face.panel(5.85, 1.23, .83, .38, "263036", .108)
        face.box(5.46, 1.86, .06, .14, .22, metal("bf9757"), .12)
        face.box(5.85, 3.86, .18, .24, .24, "e0bc84", .18)
        face.box(5.85, 4.10, .05, .18, .35, iron, .116)

    # Landing, gated flight, side cheeks and basement area fence.
    block(5.85, -.6, 0, 2.08, 1.2, 1, lip)
    for j in range(5):
        block(5.85, -1.35-j*.3, 0, 2.08, .3, (5-j)/6, "cbb199")
    for x in (4.48, 7.08):
        block(x, -1.36, 0, .36, 2.72, .54, stone)
        block(x, -1.36, .54, .4, 2.76, .09, lip)
        for j in range(9 if m.detail else 3):
            v = -.08-j*2.56/(8 if m.detail else 2)
            block(x, v, .63, .055, .055, 1.01, iron)
        block(x, -1.36, 1.61, .084, 2.67, .07, iron)
    for a, b, v, base in ((.06, 4.35, -1.63, 0), (4.69, 6.87, -2.72, .045)):
        count = round((b-a)/(.16 if m.detail else .42))
        for j in range(count+1):
            block(a+(b-a)*j/count, v, base, .046, .046, 1.24, iron)
        for z in (.19, 1.14):
            block((a+b)/2, v, z, b-a+.06, .07, .057, iron)
    block(5.78, -2.72, 0, 2.12, .12, .065, stone)
    for x in (5.04, 6.66):
        block(x, -.84, 1, .46, .46, .43, "544e49")
        m.column(*xy(x, -.84), 1.43, .29, .69, "475736", 7, upper=.12)

    # Pale bracketed head and shallow inset frieze.
    for z, d, h, paint in [(17.36, .21, .11, lip), (17.47, .16, .31, "cbb394"),
                           (17.78, .48, .14, cream), (17.92, .57, .11, coping)]:
        face.box(3.649, z, 7.29, d, h, paint, d/2-.012)
    for j in range(10):
        x = .25+j*.755
        face.box(x, 17.49, .15, .32, .29, cream, .22)
        if m.detail:
            face.box(x, 17.69, .20, .22, .09, lip, .303)
            if j < 9:
                face.panel(x+.3775, 17.55, .44, .155, stone, .18)

    back = m.wall(xy(7.2956, 26.7006), xy(1.8386, 26.7006))
    court = m.wall(xy(2.2868, 23.1448), xy(2.2875, 15.398))
    return_wall = m.wall(xy(7.2967, 15.398), xy(-.0014, 15.398))
    for i, z in enumerate((1.53, 5.46, 9.1, 12.33, 15.67)):
        if i < 4:
            for x in (1.27, 3.91):
                light(back, x, z, 1.23, 1.72)
            for x in (1.35, 4.14, 6.34):
                light(court, x, z, .97, 1.69)
        for x in ((1.4, 3.71, 6.15) if i == 4 else (6.15,)):
            light(return_wall, x, z, 1.1, 1.54)

    # Dark membrane behind the terrace, skylights and small flues.
    block(4.82, 26.57, 14.6, 4.95, .21, .28, coping)
    for x in (2.41, 7.16):
        block(x, 20.91, 14.6, .21, 11.02, .28, coping)
    for x, y in ((3.69, 19), (5.64, 24.26), (5.71, 8.52)):
        base = 14.6 if y > 15 else 18.15
        block(x, y, base, 1.35, 1.94, .26, coping)
        block(x, y, base+.26, 1.11, 1.7, .09, glass("849296"))
        if m.detail:
            block(x, y, base+.35, .054, 1.74, .04, iron)
    block(3.62, 7.5, 18.03, 5.9, 10.86, .12, "bd9981")
    for x in (.25, 7.04):
        block(x, 7.69, 18.03, .47, 15.35, .4, brick("976858"))
        for y in (4.15, 12.92):
            block(x, y, 18.43, .46, 1.13, .68, brick("975b49"))
            block(x, y, 19.11, .5, 1.19, .12, lip)
            for dy in (-.27, .27):
                m.column(*xy(x, y+dy), 19.23, .136, .25, coping, 8)
    block(3.64, .14, 18.03, 6.76, .26, .42, coping)
    for x in (1.52, 3.58, 5.64):
        block(x, 2.43, 18.15, 1.96, .58, .46, iron)
        block(x, 2.43, 18.61, 1.89, .52, .48, "657044")
    block(1.66, 9, 18.15, 1.8, 2.25, .37, coping)
    block(1.66, 9, 18.52, 1.62, 2.07, .08, "d7cab6")
    if m.detail:
        for j in range(16):
            block(3.62, 3.1+j*.63, 18.15, 5.86, .026, .017, "947363")
