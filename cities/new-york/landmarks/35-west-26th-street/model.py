from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="35 West 26th Street", group="building",
             at=[-73.99021932, 40.74454727], angle=-29,
             replace=[[0, 0, 3, 4]], frame=320, view=[0, -14.3, 10, 20.95, 23, 23])


def build(m):
    # Survey corners in the street grid. Carry the two rear party-line
    # endpoints through the lower extension.
    front = [(-3.6975, -14.4118), (3.7039, -14.4096)]
    step = [(3.6996, 5.12), (-3.7018, 5.12)]
    back = [(3.6978, 13.0099), (3.6975, 14.4113),
            (-3.7038, 14.4091), (-3.7035, 13.072)]
    side = brick("987461")
    cream = ashlar("ead8b9")
    buff = brick("c9aa84")
    shadow = "947456"
    iron = metal("383737")
    cap = metal("8a8881")
    m.prism(front + step, 0, 18.45, side, "d7d1c4")
    m.prism(step[::-1] + back, 0, 8.6, side, "837f77")
    f = m.wall(*front)
    c = f.length / 2

    def relief(x, z, w, h, paint, depth):
        assert min(w, h, depth) > 0
        f.box(c+x, z, w, depth+.04, h, paint, (depth-.04)/2)

    # Two banded piers flank a single stack of broad showroom openings.
    for sign in (-1, 1):
        x = sign*3.265
        relief(x, 0, .84, 19.27, buff, .19)
        relief(x, 0, .86, .52, shadow, .25)
        relief(x, .52, .86, 3.66, cream, .23)
        for floor in range(4):
            z = 4.48+floor*3.5
            for dz in (.23, 2.66):
                relief(x, z+dz, .85, .21, cream, .24)
            if m.detail:
                for dz in (.92, 1.51, 2.1):
                    relief(x, z+dz, .81, .075, "e0c39c", .215)
                relief(sign*2.91, z+.46, .095, 2.16, shadow, .225)

    for floor in range(4):
        z = 4.48+floor*3.5
        relief(0, z+.29, 5.7, 2.52, iron, .07)
        relief(0, z+.18, 5.75, .14, cream, .28)
        for i in range(4):
            x = (i-1.5)*1.39
            pane = room_window(["547081", "435d6e", "607987"][(i+floor)%3],
                               *f.pt(c+x, z+.4))
            relief(x, z+.4, 1.26, 2.27, pane, .105)
            if m.detail:
                relief(x, z+1.51, 1.29, .085, iron, .15)
                relief(x, z+2.23, 1.29, .06, iron, .145)
        if m.detail:
            for x in (-1.39, 0, 1.39):
                relief(x, z+.33, .092, 2.41, metal("625046"), .17)
        # Framed cast-stone tablets in the spandrels and taller attic.
        h = 1.45 if floor == 3 else .85
        relief(0, z+2.82, 5.69, h, cream, .155)
        for x in (-2.085, -.695, .695, 2.085):
            relief(x, z+2.94, 1.17, h-.24, shadow, .18)
            if m.detail:
                relief(x, z+3, 1.05, h-.36, "d5b994", .207)
                relief(x, z+3.1, .83, h-.56, buff, .23)
    relief(0, 18.78, 7.36, .48, buff, .22)
    relief(0, 19.26, 7.39, .14, cream, .34)
    m.box(0, -14.23, 18.43, 7.37, .37, .97, buff)
    if m.detail:
        relief(0, 18.82, 7.33, .09, cream, .28)
        for x in (-3.24, 0, 3.24):
            relief(x, 18.51, .29, .74, cream, .29)

    # Separate narrow lobby door, shop door and two display lights.
    relief(0, 0, 5.71, 4.23, iron, .09)
    for i, (x, w) in enumerate(((-2.17, 1.05), (-.88, 1.19), (.51, 1.31), (2, 1.42))):
        sill = .18 if i < 2 else .46
        relief(x, sill, w, 2.8-sill, room_window("365463", *f.pt(c+x, sill)), .14)
        relief(x, 2.93, w, .71, glass("59707b"), .135)
        if m.detail and i < 2:
            relief(x+w*.32, .91, .055, .67, "cfb58b", .205)
    relief(-1.55, 0, .13, 3.72, cream, .25)
    relief(0, 4.19, 7.35, .23, cream, .33)
    relief(.62, 3.05, 4.47, .65, "829369", .9)
    relief(.62, 3, 4.51, .13, "566749", .95)
    if m.detail:
        relief(0, 3.81, 5.62, .25, cap, .18)
        for x in (-1.43, 2.67):
            relief(x, 3.12, .08, .51, "adc19a", .935)

    # Rear wall rises above the low tail. No openings on either party wall.
    for wall, floors in ((m.wall(*step), (9.1, 12.6, 16.1)),
                         (m.wall(back[1], back[2]), (1, 5.1))):
        for z in floors:
            for x in (1.37, 3.17, 5.88):
                wall.box(x, z, 1.21, .11, 2.02, iron)
                wall.box(x, z+.09, 1.03, .15, 1.82,
                         room_window("516675", *wall.pt(x, z)))
                if m.detail:
                    wall.box(x, z+.94, 1.13, .2, .08, iron)
                    wall.box(x, z-.1, 1.34, .32, .14, cream)

    for x in (-3.58, 3.58):
        m.box(x, -4.46, 18.44, .19, 19.16, .31, "b2a390")
        m.box(x, 9.73, 8.59, .19, 9.22, .25, side)
    for y in (-4.1, -.9):
        m.box(-.65, y, 18.44, 1.84, 1.82, .19, cap)
        m.box(-.65, y, 18.62, 1.59, 1.58, .13, glass("544e49"))
        if m.detail:
            for x in (-1.03, -.27):
                m.box(x, y, 18.74, .06, 1.61, .06, cap)
    m.box(2.46, -3.8, 18.44, 1.99, 3.97, .8, "827564")
    m.box(2.46, -3.8, 19.24, 2.04, 4.08, .13, cap)
    if m.detail:
        for y in (-4.7, -2.95):
            m.box(2.46, y, 19.36, 1.14, 1.15, .04, iron)
        for x in (-2.57, -1.94):
            m.column(x, 3.72, 18.44, .17, .69, cap, 8)
