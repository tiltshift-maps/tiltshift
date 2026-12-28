"""200 Eleventh Avenue. Dimensions from the southwest corner of the tower."""
from art import glass, metal, room_window

PLACE = dict(name="200 Eleventh Avenue", at=[-74.006426372, 40.749242949],
             angle=-29.49749, group="building", replace=[[.62, .27, 3, 3]],
             view=[0, 0, 40, 18.58, 64, 157])

steel = metal("d2d4cf")
edge = metal("f1eee2")
tile = "ad7853"
frame = "312d30"
panel = "c5bfb6"
deck = "878382"


def build(m):
    def point(x, y):
        return x-7, y-13

    def block(x, y, a, b, z, top, paint, roof=None):
        m.box(*point((x+a)/2, (y+b)/2), z, a-x, b-y, top-z, paint,
              top=roof, bottom=False)

    def wall(x, y, a, b):
        return m.wall(point(x, y), point(a, b))

    def casements(w, s, z, width, h, base=False):
        tint = ("536976", "71848a", "627984", "455966")[int(7*s+3*z) % 4]
        w.panel(s, z, width, h, room_window(tint, *w.pt(s, z)), .055)
        if m.detail:
            for k in range(1, 4):
                w.panel(s+width*(k/4-.5), z, .105, h, frame, .11)
            for k in ([.68] if base else [.25, .5, .75]):
                w.panel(s, z+h*k, width, .065, frame, .125)
            if not base:
                for k in [-1, 1]:
                    w.panel(s+width*k*.25, z, .13, h, frame, .16)
                w.box(s, z-.085, width, .22, .09, frame, .095)

    # Fold the rainscreen back into each pier at the duplex boundaries.
    def ribbon(w, s, span, z, h, paint):
        path = [(-.5, .28), (-.36, .22), (0, .66), (.36, .22), (.5, .28)]
        if m.detail:
            path = [(-.5, .35), (-.4, .21), (-.3, .27), (-.15, .56),
                    (0, .64), (.15, .56), (.3, .27), (.4, .21), (.5, .35)]
        for (a, d), (b, e) in zip(path, path[1:]):
            x, y = s+a*span, s+b*span
            # The soffit rises in the middle of the span.
            za = z + (.32 if paint == steel else .23)*(1-4*a*a)
            zb = z + (.32 if paint == steel else .23)*(1-4*b*b)
            ta, tb = (z+h, z+h) if h > 1 else (za+h, zb+h)
            m.quad(w.pt(x, za, d), w.pt(y, zb, e), w.pt(y, tb, e),
                   w.pt(x, ta, d), paint)
            m.quad(w.pt(x, ta, d), w.pt(y, tb, e), w.pt(y, tb),
                   w.pt(x, ta), edge if paint == steel else paint)
            if m.detail:
                m.quad(w.pt(x, za), w.pt(y, zb), w.pt(y, zb, e), w.pt(x, za, d), frame)

    def piers(w, count, z, top, paint, radius):
        for j in range(count+1):
            s = w.length*j/count
            r = radius if 0 < j < count else radius*.55
            path = [(s-r, -.02), (s-r*.66, .32), (s, .48),
                    (s+r*.66, .32), (s+r, -.02)]
            for a, b in zip(path, path[1:]):
                m.quad(w.pt(a[0], z, a[1]), w.pt(b[0], z, b[1]),
                       w.pt(b[0], top, b[1]), w.pt(a[0], top, a[1]), paint)
            m.cap([w.xy(*p) for p in path], top, paint)

    # Project the low street wall to the PLUTO dimensions. Garage at the
    # south end of the avenue elevation, lobby canopy on the return.
    block(-1.5, 0, 14.96, 30.11, 0, 16, frame, deck)
    block(-1.72, -.18, 15.14, 30.32, 15.86, 16.16, tile, deck)
    for w, n in [(wall(-1.5, 30.11, -1.5, 0), 5),
                 (wall(14.96, 30.11, -1.5, 30.11), 3)]:
        span = w.length/n
        piers(w, n, 0, 16, tile, .84)
        for i in range(n):
            s = span*(i+.5)
            for j, z in enumerate([.22, 3.75, 7.18, 11.42]):
                if j < 2 and n == 5 and i >= 2:
                    w.panel(s, z, span-1.4, 3, "514643")
                    if m.detail:
                        for k in range(3):
                            w.panel(s+(k-1)*(span-1.6)/3, z+.15, (span-2)/3,
                                    2.7, "29272a", .1)
                elif j >= 2 and (n, i) in [(5, 4), (3, 1)]:
                    w.panel(s, z, span-1.4, 3.8, "201e20")
                    w.panel(s, z, span-1.25, 1, glass("95a6a9"), .3)
                    w.box(s, z+1, span-1.25, .12, .1, steel, .3)
                else:
                    casements(w, s, z, span-1.57, 3.12 if j < 2 else 3.64, True)
            for z in (6.62, 15.24):
                ribbon(w, s, span, z, .6, tile)
    block(-4, .1, -1.47, 6, 3.4, 3.9, metal("777373"))
    block(4, 30.09, 9, 31.7, 3.55, 3.8, steel)
    for x in (5, 7.95):
        block(x, 30.12, x+.12, 30.39, 0, 3.52, metal("aa9270"))

    # Tiled blind end, terrace guards and planted pockets above the corner.
    block(-1.5, -.09, 14.96, 0, 0, 15.86, "925f43")
    block(14.96, .1, 15.04, 30, 0, 15.86, "875d49")
    if m.detail:
        for w in [wall(-1.42, 30, -1.42, .1), wall(14.86, 30, -1.42, 30)]:
            w.box(w.length/2, 17, w.length, .08, .075, steel)
            for i in range(int(w.length/2)+1):
                w.box(2*i, 16.16, .06, .07, .84, frame)
        for y in (1, 2.4, 17, 23, 26, 27.4):
            block(-1.23, y, -.52, y+1.15, 16.16, 16.5, tile)
            block(-1.19, y+.04, -.56, y+1.1, 16.5, 16.97, "66774e")

    # Six CityGML roof regions registered to the footprint edges.
    block(0, 0, 7.74, 26.68, 16, 76.5, frame, deck)
    block(7.74, 0, 14.44, 6.37, 16, 49.5, panel, deck)
    block(7.74, 19.84, 14.1, 26.68, 16, 49.5, frame, deck)
    core = [(7.74, 6.37), (12.33, 6.37), (12.33, 13.23),
            (16.12, 13.23), (16.12, 19.84), (7.74, 19.84)]
    m.prism([point(*p) for p in core], 0, 81.6, panel, "dedbd0")
    block(12.33, 6.37, 16.11, 13.23, 0, 78.2, "aaa9a5", deck)
    block(7.74, 1.47, 10.04, 6.37, 49.5, 71.4, panel, deck)

    for w, n in [(wall(0, 26.68, 0, 0), 4), (wall(7.74, 26.68, 0, 26.68), 1),
                 (wall(14.1, 26.68, 7.74, 26.68), 1)]:
        wing = n == 1 and w.length < 7
        span = w.length/n
        piers(w, n, 16.16, 63.5 if wing else 76.5, steel, .61)
        for i in range(n):
            s = (i+.5)*span
            for j in range(9 if wing else 16):
                z = 16.2+j*3.62
                casements(w, s, z+.28, span-1.14, 3.06)
                if j%2:
                    ribbon(w, s, span, z+3.29, .49, steel)
            if not wing:
                ribbon(w, s, span, 74.36, 2.14, steel)

    # Open loggias on the two shoulders with glass guards and steel lintels.
    for y, a, b, top in [(0, 14.44, 6.37, 63.9), (19.84, 14.1, 26.68, 63.5)]:
        x = 10.04 if not y else 7.74
        block(a-.42, y, a, b, 49.5, top, steel)
        for z in (53.6, 60.7, top):
            block(7.74, y, a-.42, b, z-.36, z, steel, deck)
        for z in (49.5, 53.6, 60.7):
            block(x, y, a-.42, y+.09, z, z+1, glass("85979e"))
            block(x, b-.09, a-.42, b, z, z+1, glass("85979e"))
            block(a-.53, y, a-.42, b, z, z+1, glass("85979e"))
    south = wall(0, 0, 14.44, 0)
    south.panel(3.87, 16.17, 7.74, 60.33, panel)
    for i in range(17):
        z = 16.36+i*3.62
        south.panel(3.87, z, 7.74, .075, "928f8d", .14)
        if i < 9:
            south.panel(11.09, z, 6.7, .075, "928f8d", .14)
    for x, y, b in [(14.1, 19.84, 26.68), (14.44, 0, 6.37)]:
        w = wall(x, y, x, b)
        for i in range(9):
            casements(w, w.length/2, 16.5+i*3.62, 4.25, 3.03)
    rear = wall(16.12, 13.23, 16.12, 19.84)
    for i in range(16):
        z = 16.4+i*3.62
        rear.panel(3.3, z, 6.58, .11, "8b8986", .08)
        rear.panel(2, z+.45, 1.25, 2.3, room_window("52636a", *rear.pt(2, z)), .1)

    # Rooflights, vents and the lower bank of heat exchangers.
    block(.02, 0, .38, 26.68, 76.5, 76.78, steel)
    for y in (0, 26.35):
        block(.38, y, 7.74, y+.33, 76.5, 76.78, steel)
    block(1, 1.1, 5, 4, 76.5, 76.72, frame, glass("424c51"))
    block(5.58, 10, 7.28, 19, 76.5, 76.86, frame, glass("88a7af"))
    for i in range(6):
        block(5.54, 10+i*1.5, 7.31, 10.12+i*1.5, 76.86, 76.96, steel)
    for y in (7, 8.55, 10.1, 11.65):
        block(12.72, y, 15.64, y+1.18, 78.2, 79, steel, frame)
    for x, y in [(9, 8), (10, 16), (13, 17.6), (13.4, 14)]:
        block(x, y, x+1.2, y+1, 81.6, 82.07, steel, "6b6964")
    if m.detail:
        for i in range(9):
            block(16.13, 6.45, 16.23, 13.14, 75+i*.32, 75.12+i*.32, frame)
