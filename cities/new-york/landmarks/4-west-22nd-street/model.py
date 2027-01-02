from art import ashlar, brick, glass, metal, room_window

# Looking into the lot from 22nd Street. Local right is block west.
PLACE = dict(name="4 West 22nd Street", group="building",
             at=[-73.99079024, 40.74092982], angle=151.15,
             replace=[[0, 0, 2, 2]],
             view=[0, -15.5, 20, 19.33, 42, -119], frame=320)

W, F, B, R = 3.741, -15.681, 11.36, 15.681
cream, buff, shade = "f2e1c6", "d6bda1", "a18872"
iron, steel = metal("30353e"), metal("626873")
wall, face = brick("926052"), brick("b06247")
roof = "aca69b"


def build(m):
    fine = m.detail
    m.box(0, (F+B)/2, 0, 2*W, B-F, 43.6, wall, top=roof, bottom=False)
    m.box(0, (R+B)/2, 0, 2*W, R-B, 24.4, wall, top=roof, bottom=False)
    front = m.wall((-W, F), (W, F))

    def relief(x, z, w, h, depth, color, start=-.025):
        assert w > 0 and h > 0 and depth > start
        front.box(W+x, z, w, depth-start, h, color, (start+depth)/2)

    def sheet(x, z, w, h, out, color):
        assert min(w, h) > 0
        front.panel(W+x, z, w, h, color, out)

    def sash(x, z, w, h, out=.115):
        sheet(x, z, w, h, out, iron)
        sheet(x, z+.095, w-.18, h-.19, out+.035,
              room_window("536572", x, F, z))
        if fine:
            relief(x, z+h*.53, w-.06, .074, out+.088, iron)
            for edge in (-1, 1):
                relief(x+edge*(w/2+.035), z, .08, h, out+.066, shade)

    # Restaurant oriel and dark entrance, with a rolled metal hood.
    relief(0, 0, 7.46, 12.65, .065, ashlar("ddcab4"))
    relief(0, .04, 5.87, 5.13, .10, iron)
    for x in (1.15, 2.24):
        sheet(x, .21, .98, 3.1, .15, glass("35414a"))
        if fine:
            relief(x+.36, 1.05, .045, .64, .22, buff)
    sheet(1.69, 3.49, 2.07, .98, .14, glass("4d5558"))
    relief(-1.17, .08, 3.48, 4.32, .91, iron)
    for x in (-1.99, -.35):
        sheet(x, .49, 1.55, 2.84, .95, glass("637785"))
    for sign in (-1, 1):
        m.box(-1.17+sign*1.76, F-.55, .5, .05, .63, 2.8, glass("465761"))
        relief(sign*3.32, .02, .81, 7.28, .21, buff)
        relief(sign*3.32, .05, .83, .91, .32, shade)
        relief(sign*3.32, .96, .83, .19, .37, cream)
    sheet(-1.17, 3.44, 3.26, .77, .96, metal("786c61"))
    for i in range(4):
        relief(-1.17, 4.32+i*.106, 3.64-i*.075, .11, 1.02-i*i*.06, iron)
    if fine:
        for i in range(17):
            relief(-2.75+i*.197, 3.43, .033, .79, 1, steel, .885)
    relief(0, 4.83, 5.89, .32, .31, iron)

    # Five lights with a continuous segmental arch and proud central key.
    def head(x):
        return 8.11-.067*x*x

    for i in range(5):
        x = (i-2)*1.14
        a, b = x-.533, x+.533
        front.model.quad(front.pt(W+a, 5.18, .13), front.pt(W+b, 5.18, .13),
                         front.pt(W+b, head(b), .13), front.pt(W+a, head(a), .13),
                         room_window("465961", x, F, 5.18))
        relief(x, 6.54, 1.08, .07, .20, iron)
    for i in range(6):
        x = (i-2.5)*1.14
        relief(x, 5.15, .085, head(x)-5.15, .22, iron)
    for i in range(12):
        a, b = (i-6)*.48, (i-5)*.48
        for dz, out, r, color in [(0, .155, .103, buff), (.19, .20, .123, cream)]:
            m.beam(front.pt(W+a, head(a)+dz, out), front.pt(W+b, head(b)+dz, out),
                   r, color, 6 if fine else 4)
    relief(0, 7.97, .6, .84, .43, buff)
    relief(0, 8.04, .35, .68, .52, cream)
    for z, d, h in [(8.78, .46, .3), (12.33, .58, .34),
                    (39.33, .51, .45), (43.22, .23, .38)]:
        relief(0, z, 7.48, h, d, buff)
        if fine:
            relief(0, z+h-.09, 7.48, .11, d+.085, cream)
            relief(0, z-.09, 7.43, .09, d-.09, shade)

    for x in (-1.78, 0, 1.78):
        sash(x, 9.24, 1.4, 2.44)
        relief(x, 11.72, .42, .61, .4, cream)
    if fine:
        for i in range(9):
            relief((i-4)*.83, 12.03, .34, .31, .49, buff)
        for s in (-1, 1):
            for i in range(6):
                relief(3.13*s, 9.14+i*.46, 1.15, .41, .195, cream)

    # Six red brick stages with inset tablets, round bosses and keystones.
    relief(0, 12.67, 7.45, 19.74, .063, face)
    for i in range(6):
        z = 12.67+i*3.29
        for x in (-1.69, 0, 1.69):
            sash(x, z+.12, 1.34, 2.13)
            if fine:
                relief(x, z+2.15, .29, .46, .33, buff)
                relief(x, z+2.74, 1.44, .39, .236, shade)
                sheet(x, z+2.79, 1.32, .28, .268, cream)
                m.ellipsoid(x, F-.28, z+2.94, .19, .095, .18, buff, 8, 4)
        relief(0, z+2.26, 4.97, 1.025, .19, buff)
        relief(0, z+3.15, 5.02, .13, .29, cream)
        for s in (-1, 1):
            relief(3.105*s, z+2.73, 1.19, .43, .144, cream)
            if fine:
                sheet(3.105*s, z+2.81, 1.01, .26, .18, shade)
                relief(.84*s, z+1.99, .34, .27, .24, cream)
                if i == 0:
                    relief(3.1*s, z+.32, .78, 1.66, .22, buff)
                    sheet(3.1*s, z+.46, .59, 1.36, .26, cream)

    # Overscale cartouches carry the dark shelf under the paired iron stories.
    relief(0, 32.35, 7.48, .29, .91, steel)
    relief(0, 32.64, 7.44, 6.69, .079, iron)
    for s in (-1, 1):
        x = 3.08*s
        relief(x, 29.09, 1.2, 3.26, .32, buff)
        m.ellipsoid(x, F-.35, 31.15, .53, .39, 1.08, cream, 10, 6)
        relief(x, 32.65, 1.24, 6.67, .32, cream)
        relief(.84*s, 32.65, .19, 6.67, .33, iron)
        if fine:
            for j in range(6):
                m.ellipsoid(x, F-.37, 37+j*.37, .13+j*.032, .16, .22, buff, 8, 4)
                relief(.84*s, 33+j*1.11, .25, .12, .38, steel)
            for t in (-1, 1):
                m.ellipsoid(x+t*.42, F-.42, 31.68, .22, .23, .34, buff, 8, 4)
            relief(x, 28.58, .57, 1.5, .47, cream)
    relief(0, 39.78, 7.44, 3.44, .073, ashlar("e9d4bb"))
    for x in (-1.68, 0, 1.68):
        for z in (32.88, 36.27, 39.97):
            sash(x, z, 1.44, 2.53, .166)
        if fine:
            for j in range(7):
                relief(x+(j-3)*.20, 35.49, .065, .54, .245, steel)
            relief(x, 35.99, 1.47, .096, .29, steel)
    for s in (-1, 1):
        m.ellipsoid(3.08*s, F-.14, 42.55, .45, .25, .51, buff, 10, 5)

    # Alley windows stay clear of the fire escape across the gap.
    east = m.wall((-W, R), (-W, F))
    for i in range(11):
        z = 5.51+i*3.43
        for y in (-13.34, -9.55, -5.6, -.85, 3.96, 8.22):
            u = R-y
            east.panel(u, z, 1.34, 2.04, room_window("425460", -W, y, z), .034)
            if fine:
                east.box(u, z-.12, 1.54, .29, .13, shade, .08)
                east.panel(u, z+1.05, 1.35, .085, iron, .067)
                if y == -13.34 and i in (0, 2, 5, 8):
                    east.box(u, z+.07, .85, .46, .43, "c6bfb4", .19)
    for i in range(11):
        z = 5.47+3.43*i
        rear = m.wall((W, R if i < 5 else B), (-W, R if i < 5 else B))
        for x in (-2.39, -.79, .79, 2.39):
            rear.panel(W+x, z, 1.09, 1.94, room_window("475969", *rear.pt(W+x, z)))
            if fine:
                rear.box(W+x, z-.11, 1.26, .24, .12, buff, .05)
                rear.panel(W+x, z+1, 1.1, .08, iron, .075)

    # West roof spine, deck, skylight and service end.
    m.box(2.766, -6.09, 43.59, 1.95, 13.1, 3.01, "a28f7b", top="c2bcaf")
    m.box(-.96, -7.79, 43.57, 5.19, 14.96, .18, "ac8870")
    m.box(-.84, -9.86, 43.72, 2.41, 4.02, .37, steel)
    m.box(-.84, -9.86, 44.06, 2.16, 3.78, .13, glass("75909a"))
    if fine:
        for i in range(5):
            m.box(-.84, -11.34+i*.74, 44.15, 2.25, .07, .09, iron)
        for i in range(19):
            m.box(-.96, -15+i*.79, 43.73, 5.07, .042, .044, "967862")
    for s in (-1, 1):
        m.box(s*3.65, -2.16, 43.58, .17, 26.98, .65, shade)
        m.box(s*3.64, 13.48, 24.38, .18, 4.29, .48, wall)
    for y in (-15.56, 11.24):
        m.box(0, y, 43.58, 7.46, .2, .68, shade)
    for y in (5.95, 8.08):
        m.box(-1.53, y, 43.58, 2.22, 1.64, 1.04, "cfc7ba")
        if fine:
            m.column(-1.53, y, 44.61, .62, .1, steel, 12)
    x, y = 1.36, 3.13
    m.box(x, y, 43.58, 2.61, 2.61, .76, steel)
    m.column(x, y, 44.32, 1.37, 2.68, "966849", 16)
    for z in (44.33, 45.22, 46.11, 46.92):
        m.column(x, y, z, 1.41, .085, iron, 16)
    m.column(x, y, 46.99, 1.5, .73, metal("796c61"), 16, upper=.12)
