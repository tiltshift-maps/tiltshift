"""The Crosby house, with the studio glazing facing local +Y."""
from art import brick, metal, glass, room_window

W, F = 3.968, 9.657
PLACE = dict(name="116 East 19th Street", at=[-73.98704379, 40.73707294],
             angle=-29.062, group="building", view=[0, 7.5, 10.1, 21.12, 36, -144],
             frame=320, detail=72, replace=[[0, 0, 2, 2]])

MASONRY = brick("9c5142")
HEAD = brick("b56851")
IRON = metal("343136")
SASH = "3d3433"
SLATE = "606369"
COPPER = metal("55766d")


def build(m):
    box = m.box
    # Step the rear down twice. Close each end of the pitched studio roof.
    for y, end, height in [(-F, -1.36, 10.3), (-1.36, .43, 16.7), (.43, F, 17.7)]:
        box(0, (y+end)/2, 0, W*2, end-y, height, MASONRY,
            top="85817c" if end != F else False, bottom=False)
    box(0, 4.43, 17.7, W*2, 8, 1.5, MASONRY, top="777573", bottom=False)
    for x in (-W, W):
        tri = [(x, 8.43, 17.7), (x, F, 17.7), (x, 8.43, 19.2)]
        m.tri(*(tri if x > 0 else tri[::-1]), MASONRY)

    def slope(a, b, low, high, lift, paint):
        def point(x, t, lift=lift):
            return (x, F-(F-8.43)*t+lift, 17.7+1.5*t)
        m.quad(point(a, low), point(b, low), point(b, high), point(a, high), paint)

        if lift:
            m.quad(point(a, low, 0), point(b, low, 0), point(b, low), point(a, low), paint)
            for edge in (a, b):
                m.quad(point(edge, low), point(edge, high),
                       point(edge, high, 0), point(edge, low, 0), paint)

    slope(-W, W, 0, 1, 0, SLATE)
    # Broad flush roof light and raised glazing bars.
    slope(-2.14, 2.14, .23, .91, .04, glass("99afb5"))
    for x in (range(-4, 5) if m.detail else (-4, 0, 4)):
        slope(x*.53-.03, x*.53+.03, .22, .92, .078, IRON)
    if m.detail:
        for i in range(1, 8):
            t = i/8
            for a, b in [(-W, -2.17), (2.17, W)]:
                slope(a, b, t, t+.021, .022, "46494d")
    for y, z, d, h, color in [(F, 17.48, .48, .22, COPPER),
                                (F+.17, 17.37, .25, .11, IRON)]:
        box(0, y, z, 7.93, d, h, color)
    for x in (-3.55, 3.55):
        box(x, F+.08, 17, .28, .39, .37, IRON)
        box(x, F+.03, 16.78, .16, .2, .22, COPPER)
    # Low flashing and service details on the stepped roofs.
    for x in (-3.87, 3.87):
        box(x, -5.51, 10.3, .18, 8.29, .23, "805042")
        box(x, -.465, 16.7, .18, 1.79, .18, "805042")
    box(0, -9.56, 10.3, 7.55, .18, .23, "805042")
    box(-2.48, -3.3, 10.3, 1.34, 1.54, .25, IRON)
    box(-2.48, -3.3, 10.55, 1.24, 1.44, .09, "b6b5aa")
    if m.detail:
        for x in (-3.32, 2.96):
            m.column(x, -1.85, 10.3, .13, .7, IRON, 8)
            m.column(x, -1.85, 11, .17, .08, "979595", 8)

    def face(x, z, width, height, out, depth, paint):
        box(x, F+out-depth/2, z, width, depth, height, paint)

    def lights(x, z, width, height, count, rows, tint, transom=False):
        face(x, z, width, height, .085, .11, SASH)
        step = (width-.12)/count
        for j in range(count):
            cx = x + (j-(count-1)/2)*step
            if count == 8:
                # Adjacent casement leaves share one light.
                room = room_window(tint, (j//2-1.5)*2*step, F, z+.18)
            else:
                room = room_window(tint, cx, F, z)
            face(cx, z+.09, step-.07, height-.18, .122, .05, room)
            if m.detail:
                face(cx, z+.085, .032, height-.17, .152, .044, IRON)
                for k in range(1, rows):
                    face(cx, z+height*k/rows, step-.06, .04, .16, .05, IRON)
        if transom or m.detail:
            face(x, z+height*(.72 if transom else .49), width, .085, .185, .113, SASH)
        face(x, z+height, width+.13, .185, .055, .09, HEAD)
        face(x, z-.11, width+.14, .11, .18, .2, "794237")
        if m.detail:
            for edge in (-1, 1):
                face(x+edge*(width/2-.03), z, .064, height, .166, .1, SASH)

    lights(2.57, .72, 1.21, 1.94, 1, 4, "657278")
    lights(.09, .72, 2.47, 1.94, 3, 4, "7f8783")
    face(-2.51, 0, 1.45, 2.66, .1, .14, IRON)
    face(-2.51, .21, 1.12, 2.28, .145, .07, glass("465258"))
    face(-2.51, 2.66, 1.61, .185, .06, .1, HEAD)
    if m.detail:
        face(-2.51, 1.39, 1.13, .07, .18, .05, IRON)
        face(-2.97, .87, .05, .4, .23, .1, "c0a570")
        face(-1.53, 1.11, .2, .63, .105, .14, metal("b0a99d"))
        for x, w in [(2.57, 1.53), (.09, 1.92)]:
            face(x, 0, w, .49, .48, .49, "493736")
            for j in (-1, 0, 1):
                m.ellipsoid(x+j*w*.27, F+.23, .5, .33, .24, .19, "506541", 7, 4)

    lights(0, 3.82, 6.45, 3.48, 8, 7, "74898b", True)
    for z in (8.72, 12.28):
        for x in (-2.32, 0, 2.32):
            lights(x, z, 1.18, 2.02, 1, 4, "60737d")
    lights(0, 15.35, 3.66, 1.76, 3, 4, "73878c")
    face(0, 7.82, .34, .4, .062, .08, COPPER)
    if m.detail:
        for x, z in [(2.32, 8.78), (2.32, 12.34), (-2.32, 8.78), (.42, 3.91)]:
            face(x, z, .69, .39, .55, .44, "cec6b5")
            face(x, z+.055, .55, .28, .575, .04, metal("69686a"))

    def gallery(z, width, reach, h, divisions):
        face(0, z, width, .115, reach, reach+.015, IRON)
        line = F+reach-.045
        box(0, line, z+h, width, .084, .08, IRON)
        n = divisions*(3 if m.detail else 1)
        for i in range(n+1):
            x = (i/n-.5)*(width-.09)
            box(x, line, z+.1, .042, .042, h-.09, IRON)
        for side in (-1, 1):
            x = side*(width/2-.045)
            face(x, z+h, .076, .08, reach-.08, reach-.07, IRON)
            if m.detail:
                for k in range(1, 5):
                    box(x, F+k*reach/5, z+.1, .04, .04, h-.09, IRON)
            x *= .9
            m.beam((x, F-.02, z-.49), (x, line, z+.04), .055, IRON, 4)
    gallery(3.31, 6.72, .58, .46, 14)
    gallery(11.94, 2.55, .95, 1.03, 6)
    gallery(15.09, 7.51, .92, 1.02, 16)

    # The back court has three levels below the two recesses.
    for y, floors in [(-F, (.86, 4.05, 7.56)), (-1.36, (11.12, 14.24)), (.43, (17.13,))]:
        for x in (-2.37, 0, 2.37):
            h = 1.57 if y > 0 else 1.88
            box(x, y-.04, floors[0]-.12, 1.39, .2, .12, "835143")
            for z in floors:
                box(x, y-.021, z, 1.21, .08, h, SASH)
                box(x, y-.074, z+.09, 1.04, .053, h-.18, room_window("687981", x, y, z))
                if m.detail:
                    box(x, y-.11, z+h/2, 1.1, .073, .069, SASH)
                    if z != floors[0]:
                        box(x, y-.04, z-.12, 1.39, .2, .12, "835143")
