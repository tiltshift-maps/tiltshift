"""No. 33, with Sutton's two-storey bow facing local south."""
from art import brick, glass, metal, room_window, window

PLACE = dict(name="33 East 20th Street", at=[-73.98881759, 40.73902435],
             angle=-28.934, group="building", view=[0, -10, 8.8, 20.3, 38, 22],
             frame=340, detail=65, replace=[[0, 0, 2, 2]])

iron = metal("303640")
wine = metal("814555")
lip = metal("b57b80")
stone = "bc9480"
roof = "67676c"
wall = brick("a65b47")
w = 3.839
front = -13.5


def build(m):
    # CityGML sections registered on the footprint, with the shop recessed.
    box = m.box
    box(0, 0, 0, 2*w, 27, 8.6, wall, top=roof)
    box(0, -2.775, 8.6, 2*w, 21.45, 5.2, wall, top=roof)
    box(0, .9, 13.8, 2*w, 14.1, 3.7, brick("80534b"), top="777576")

    def sash(face, x, z, width, height, paint, paired):
        assert width > .5 and height > .6
        s = face.length/2+x
        face.panel(s, z, width, height, iron, .03)
        face.panel(s, z+.085, width-.16, height-.17, paint, .055)
        face.box(s, z-.115, width+.23, .24, .115, stone, .07)
        face.box(s, z+height, width+.25, .17, .19, stone, .045)
        if paired:
            face.panel(s, z, .085, height, iron, .082)
        if m.detail:
            for k in ((.34, .68) if paired else (.52,)):
                face.panel(s, z+height*k, width-.12, .048, iron, .104)
            for sign in (-1, 1):
                face.box(s+sign*(width/2-.035), z, .065, .09, height, "624339", .053)

    for i, (y, z) in enumerate(((front, 7.68), (front, 10.78), (-6.15, 14.3))):
        face = m.wall((-w, y), (w, y))
        for j, x in enumerate((-2.36, 0, 2.36)):
            tint = ("516678", "647889", "425567")[(i+j) % 3]
            paint = (window if (i, j) in {(0, 2), (2, 0)} else glass)(tint)
            sash(face, x, z, 1.38 if i < 2 else 1.61, 1.88 if i == 0 else 1.69,
                 paint, True)

    for y, levels in ((13.5, (.62, 4.6)), (7.95, (9.2, 11.55, 14.5))):
        rear = m.wall((w, y), (-w, y))
        for z in levels:
            for x in (-2.29, 0, 2.29):
                sash(rear, x, z, 1.17, 1.63, room_window("516572", x, y, z), False)

    for z, h, depth, color in ((13.12, .34, .18, wine), (13.46, .16, .43, iron),
                               (13.62, .18, .61, wine)):
        box(0, front-depth/2+.03, z, 7.66, depth, h, color)
    if m.detail:
        for k in range(19):
            box((k-9)*.395, -13.73, 13.29, .15, .23, .17, lip)

    # Faceted shop window. Outer doors recede behind the central pair.
    def course(z, h, projection, paint):
        ring = [(-3.79, -13.62-projection), (-1.89, -14.04-projection),
                (1.89, -14.04-projection), (3.79, -13.62-projection),
                (3.79, -13.47), (-3.79, -13.47)]
        m.prism(ring, z, z+h, paint, bottom=True)

    for z, h, p, c in ((0, .18, .03, "766663"), (3.01, .24, .05, wine),
                       (6.19, .49, .03, wine), (6.68, .18, .21, lip),
                       (6.86, .16, .32, wine)):
        course(z, h, p, c)
    if m.detail:
        course(6.34, .07, .13, lip)
        course(3.12, .06, .1, lip)

    for sign in (-1, 1):
        box(sign*3.66, -13.61, .18, .29, .35, 6.01, wine)
        box(sign*3.66, -13.67, .19, .36, .38, .62, lip)
        box(sign*1.91, -13.84, .18, .16, .53, 2.83, iron)
        box(sign*2.71, -13.55, .18, 1.53, .14, 2.83, "392c2c")
        box(sign*2.71, -13.65, .19, 1.21, .13, 2.44, iron)
        box(sign*2.71, -13.72, .55, 1.02, .05, 1.94, glass("9ba9ae"))
        if m.detail:
            box(sign*3.09, -13.77, 1.04, .052, .08, .46, metal("ccb798"))
            for dx in (-.083, .083):
                box(sign*3.66+dx, -13.8, .81, .049, .065, 5.38, lip)

    bow = [(-3.53, -13.67), (-1.89, -14.04), (0, -14.04),
           (1.89, -14.04), (3.53, -13.67)]
    for k, (a, b) in enumerate(zip(bow, bow[1:])):
        f = m.wall(a, b)
        s = f.length/2
        f.panel(s, 3.25, f.length, 2.94, iron, 0)
        paint = (window if k == 1 else glass)("59737a")
        for z, h in ((3.34, 1.91), (5.34, .75)):
            f.panel(s, z, f.length-.126, h, paint, .03)
        if m.detail:
            f.box(s, 5.25, f.length-.05, .09, .09, iron, .045)
        if k in (1, 2):
            f.panel(s, .18, f.length, 2.83, glass("344654"), 0)
    box(0, -14.04, .18, .096, .11, 2.83, iron)
    box(-1.89, -14.04, 3.25, .115, .13, 2.94, iron)
    box(-1.89, -14.53, 3.83, .092, .92, .68, iron)
    if m.detail:
        box(-1.89, -14.55, 4.51, .074, .99, .055, metal("928783"))
    # The stair shows through the glass, rising to the left.
    for x, z, dx, dz in ((-1.85, 3.12, 2.6, -1.65), (.75, 1.47, 1.09, 0)):
        for lift, thick, color in ((0, .24, "849296"), (.85, .05, "c9b69c")):
            a, b = z+lift, z+lift+dz
            m.quad((x, -14.113, a), (x+dx, -14.113, b),
                   (x+dx, -14.113, b+thick), (x, -14.113, a+thick), color)
        n = round(dx*(5 if m.detail else 2))
        for i in range(n):
            box(x+dx*i/n, -14.103, z+dz*i/n+.19, .038, .055, .68, "a0a7a5")
    box(1.84, -14.106, 1.6, .05, .06, .77, iron)

    # Low roof curbs, service trunk and vent housings.
    for y, depth, z in ((-9.825, 7.35, 13.8), (.9, 14.1, 17.5), (10.725, 5.55, 8.6)):
        for sign in (-1, 1):
            box(sign*3.735, y, z, .18, depth, .22, "968680")
    for y in (-6.04, 7.84):
        box(0, y, 17.5, 7.29, .18, .22, "a69b95")
    box(-2.74, 1, 17.5, .53, 9.6, .29, metal("88898a"))
    for y in (-2.76, 2.95):
        box(-1.66, y, 17.5, 1.75, 2.1, .23, iron)
        box(-1.66, y, 17.73, 1.55, 1.92, .76, metal("b4b0a6"))
        m.column(-1.66, y, 18.49, .51, .09, iron, 12)
        for i in (range(-3, 4) if m.detail else (0,)):
            box(-1.66+i*.118, y, 18.58, .041, .71, .034, "969796")
    box(.43, 10.73, 8.6, 2.8, 2.53, .23, iron)
    m.prism([(-.9, 9.54), (1.76, 9.54), (1.76, 11.92), (-.9, 11.92)],
            8.83, 9.73, glass("729098"),
            roof=[(.29, 10.6), (.57, 10.6), (.57, 10.86), (.29, 10.86)])
