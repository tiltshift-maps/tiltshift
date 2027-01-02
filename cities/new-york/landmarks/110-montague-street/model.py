"""Montague faces local north. East is on the viewer's left."""
from art import brick, glass, metal, room_window

PLACE = dict(name="110 Montague Street", group="building",
             at=[-73.99511465, 40.69479925], angle=-20,
             replace=[[0, 0, 2, 2]], frame=320, view=[0, 7, 9, 20.71, 42, -151])

stone = "996e5c"
rim = "bb9076"
shade = "704e42"
iron = metal("323336")
sash = "403737"
roof = "bcb9ae"
front = 11.75


def build(m):
    b = m.box
    # Both sides of the change of height intersect the registered party lines.
    main = [(-3.992, -5.45), (3.989, -5.45), (3.989, -5.192),
            (3.998, 11.743), (-3.982, 11.751)]
    shop = [(-4.053, -11.733), (3.986, -11.744), (3.986, -11.443),
            (3.989, -5.45), (-3.992, -5.45), (-3.994, -9.362)]
    m.prism(shop, 0, 3.7, brick("886351"), cap="a5a098")
    m.prism(main, 0, 17.3, brick("936753"), cap=roof)
    b(0, 11.70, 0, 7.94, .16, 17.46, stone)
    b(0, 11.69, 17.46, 7.94, .22, .25, stone)
    for x, w in [(-3.68, .58), (0, 3.52), (3.68, .58)]:
        b(x, 11.69, 17.71, w, .22, .31, stone, top=rim)
    b(0, 11.82, 17.12, 7.96, .16, .13, rim)
    if m.detail:
        b(0, 11.80, 17.03, 7.92, .12, .09, shade)
        for z in (.45, 3.18, 6.57, 10.1, 13.53, 16.89):
            b(0, 11.78, z, 7.9, .035, .035, shade)

    def opening(x, z, w, h, back=False):
        y, side = (-5.45, -1) if back else (11.78, 1)
        paint = room_window("567385", x, y, z+.09)
        b(x, y + side*.035, z, w, .11, h, sash)
        b(x, y + side*.097, z+.09, w-.16, .04, h-.18, paint)
        b(x, y + side*.09, z-.12, w+.31, .26, .12, rim)
        if m.detail:
            b(x, y + side*.12, z+h*.50, w-.12, .055, .067, sash)
            if not back:
                b(x, y+.12, z+.07, .04, .038, h-.14, sash)
                for s in (-1, 1):
                    b(x+s*(w/2+.065), y+.02, z, .13, .115, h, "a97d65")
                    b(x+s*w*.45, y+.06, z-.29, .16, .17, .17, shade)
        if not back:
            b(x, y+.052, z+h, w+.32, .19, .18, shade)
            b(x, y+.09, z+h+.18, w+.47, .29, .105, rim)

    for i, z in enumerate((7.12, 10.65, 14.14)):
        for x in (-2.5, 0, 2.5):
            opening(x, z, 1.26, (2.42, 2.21, 2.02)[i])
    for z in (4.15, 7.35, 10.72, 14.1):
        for x in (-2.55, -.38, 2.35):
            opening(x, z, 1.12, 1.91, True)
    b(-2.39, -11.77, .12, 1.12, .11, 2.35, sash)
    b(1.14, -11.78, 1.18, 2.68, .12, 1.23, glass("51626a"))

    def rail(x1, y1, x2, y2, z, h=.88):
        count = round((abs(x2-x1)+abs(y2-y1))/(.18 if m.detail else .83))
        count = max(count, 1)
        for j in range(count+1):
            t = j/count
            b(x1+(x2-x1)*t, y1+(y2-y1)*t, z-.02, .045, .045, h+.02, iron)
        b((x1+x2)/2, (y1+y2)/2, z+h-.035,
          abs(x2-x1)+.066, abs(y2-y1)+.066, .06, iron)

    # Iron galleries with successive sloping flights in front of the sash.
    for i, z in enumerate((6.86, 10.39, 13.88)):
        left, right = (-3.38 if i == 2 else -.83), 3.44
        b((left+right)/2, 12.24, z-.105, right-left, 1.02, .105, iron)
        rail(left, 12.72, right, 12.72, z)
        for x in (left+.025, right-.025):
            rail(x, 11.77, x, 12.68, z)
            if m.detail:
                m.beam((x, 11.74, z-.68), (x, 12.62, z-.08), .042, iron)
        if i:
            low = (6.86, 10.39)[i-1]
            for y in (12.21, 12.65):
                m.beam((-.42, y, low), (2.29, y, z), .066, iron, 4)
            n = 16 if m.detail else 7
            for j in range(1, n):
                b(-.42+2.71*j/n, 12.43, low+(z-low)*j/n-.035, .19, .49, .07, iron)

    # Tall upper shopfront and separate elevated residential entrance.
    b(1.14, 11.84, 3.46, 4.59, .19, 2.91, shade)
    b(1.14, 11.96, 3.66, 4.22, .11, 2.44, glass("415966"))
    b(-2.51, 11.83, 3.05, 1.92, .16, 3.22, "453533")
    b(-2.51, 11.93, 3.21, 1.53, .09, 2.72, glass("293940"))
    for x, w in [(1.14, 4.83), (-2.51, 2.25)]:
        b(x, 11.89, 6.33, w, .36, .18, shade)
        b(x, 11.94, 6.51, w+.12, .45, .12, rim)
    if m.detail:
        for x in (-.94, .46, 1.82, 3.22):
            b(x, 12.02, 3.61, .085, .08, 2.55, sash)
        b(1.14, 12.03, 5.64, 4.29, .075, .09, sash)
        for x in (-3.36, -1.66):
            b(x, 11.92, 3.05, .22, .23, 3.28, rim)
        for z in (3.52, 5.43):
            b(-2.51, 11.98, z, 1.59, .07, .11, sash)
        b(-2.51, 11.98, 3.22, .08, .06, 2.22, sash)

    b(-2.49, 12.33, 0, 2.19, 1.21, 3.05, stone)
    steps = 17 if m.detail else 9
    for j in range(steps):
        b(-2.49, 12.935+(j+.5)*4.1/steps, 0, 2.06, 4.1/steps,
          3.05*(1-j/steps), "af8874")
    for x in (-3.46, -1.52):
        rail(x, 11.77, x, 12.93, 3.05)
        m.beam((x, 12.93, 3.93), (x, 17.03, .88), .05, iron)
        for j in range(1, steps+1):
            b(x, 12.93+4.1*j/steps, 3.05*(1-j/steps), .048, .048, .9, iron)

    b(1.14, 11.83, .1, 4.91, .18, 2.89, sash)
    b(1.97, 11.94, .68, 2.98, .09, 2.07, glass("4e6871"))
    b(-.42, 11.94, .24, 1.31, .09, 2.51, glass("354d58"))
    if m.detail:
        b(-.42, 12, 2.34, 1.35, .06, .09, sash)
        b(.08, 12, .95, .06, .09, .54, rim)
        b(1.14, 11.92, 2.99, 5.02, .34, .24, shade)
    # Striped canvas on a shallow slope.
    strips = 41 if m.detail else 15
    for i in range(strips):
        x = -1.29+4.92*i/strips
        end = x+4.92/strips
        tint = "f0e6d3" if i%2 == 0 or (m.detail and i%4 == 1) else "594943"
        m.quad((x, 11.75, 3.38), (end, 11.75, 3.38),
               (end, 12.94, 2.98), (x, 12.94, 2.98), tint)
        m.quad((end, 12.94, 2.75), (x, 12.94, 2.75),
               (x, 12.94, 2.98), (end, 12.94, 2.98), tint)
    for x in (-1.27, 3.61):
        m.beam((x, 11.76, 2.85), (x, 12.94, 2.98), .037, iron)
    rail(.38, 15.85, 3.62, 15.85, 0, .79)
    rail(3.62, 11.76, 3.62, 15.79, 0, .79)

    # Flat membrane with low curbs, a vent stack and a cluster on the extension.
    for x in (-3.87, 3.87):
        b(x, 3.05, 17.3, .2, 16.98, .22, "947867", top="d5c4af")
        b(x, -8.58, 3.7, .2, 6.19, .22, shade, top=rim)
    b(0, -5.34, 17.3, 7.52, .21, .2, shade, top=rim)
    for x, y, w, d in [(-.94, 5.8, 1.76, 2.3), (-3, 3.32, .96, 2.07),
                       (-.33, -.72, 1.12, 1.17)]:
        b(x, y, 17.3, w, d, .27, "817b72")
        b(x, y, 17.57, w-.14, d-.14, .1, glass("61717a"))
        if m.detail:
            for k in (-.22, .22):
                b(x+k*w, y, 17.67, .052, d-.12, .05, "cbc4b9")
    b(2.91, 8.87, 17.3, 1.07, 1.38, .58, "b0a99c", top="dad6c7")
    for x, y in [(3.34, 1.24), (-3.32, 7.04)]:
        b(x, y, 17.3, .6, .91, .96, brick("865949"))
        b(x, y, 18.26, .71, 1.03, .13, "c3b299")
    for x, y in [(-2.48, -7.5), (-.98, -7.5), (2.67, -10.12)]:
        b(x, y, 3.7, 1.12, 1.36, .72, "d0cbbf")
        if m.detail:
            m.column(x, y, 4.42, .41, .06, iron, 10)
