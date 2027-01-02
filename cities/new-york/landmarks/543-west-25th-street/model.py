"""Chelsea Arts Tower. Local X follows West 25th toward Tenth Avenue."""
from math import hypot
from art import glass, metal, room_window

PLACE = dict(name="Chelsea Arts Tower", group="building",
             at=[-74.00493395, 40.74995501], angle=-28.92,
             replace=[[0, 0, 3, 3]], view=[0, -3, 36, 18.31, 45, 66])

skin = metal("464c59")
frame = metal("30353f")
silver = metal("bbc6cc")
slate = metal("727f8a")
deck = "aba89f"
shadow = "252e39"
panes = ("61859a", "7194a4", "59819a", "7e9daa", "628ea6")


def build(m):
    def block(x, u, y, v, z, h, paint, top=None):
        assert x < u and y < v and z < h
        m.box((x+u)/2, (y+v)/2, z, u-x, v-y, h-z, paint, top=top)

    def curtain(a, b, z, end, floors, bays, dark=False, split=True):
        # Follow the cant with continuous mullions and a separate ventilator sash.
        dx, dy = b[0]-a[0], b[1]-a[1]
        length = hypot(dx, dy)
        width, rise = length/bays, (end-z)/floors
        assert width > .35 and rise > 1.5
        dx, dy = dx/length, dy/length

        def p(s, h, offset=.045):
            return (a[0]+dx*s+dy*offset, a[1]+dy*s-dx*offset, h)

        def face(s, t, low, high, offset, paint):
            assert s < t and low < high
            m.quad(p(s, low, offset), p(t, low, offset),
                   p(t, high, offset), p(s, high, offset), paint)

        for i in range(floors):
            base = z+i*rise
            sill, head = base+(.54 if dark else .23), base+rise-.13
            for j in range(bays):
                s = j*width
                color = panes[(j*3+i*7+i*j)%5]
                paint = room_window(color, *p(s+width/2, sill))
                face(s+.055, s+width-.055, sill, head, .045, paint)
            if m.detail:
                face(0, length, base+.05, sill-.04, .055, frame if dark else slate)
                if not dark:
                    face(0, length, sill+.53, sill+.61, .075, silver)
                    face(0, length, head, head+.085, .075, silver)
        if m.detail:
            n = bays*2 if split else bays
            for k in range(n+1):
                s = k*length/n
                face(max(0, s-.045), min(length, s+.045), z, end,
                     .09, frame if dark else silver)

    def rail(a, b, h, count):
        def point(t, z):
            return tuple(x+(y-x)*t for x, y in zip(a, b))+(h+z,)
        for i in range(count+1):
            t = i/count
            m.wire(point(t, 0), point(t, 1), .046, frame)
            if m.detail and i:
                t0 = (i-1)/count
                m.quad(point(t0, .1), point(t, .1), point(t, .95),
                       point(t0, .95), glass("779299"))
        m.wire(point(0, 1), point(1, 1), .065, silver)

    # Street plinth and low service roof, with the notch at the west return.
    west, east = -9.64, 10.41
    rear = [(east, 8.11), (east, 14.28), (-9.19, 14.28),
            (-9.19, 8.85), (-7.87, 8.85), (-7.87, 8.11)]
    m.prism(rear, 0, 5.7, skin, deck)
    back = [(east, 8.11), (-7.87, 8.11), (-7.87, 7.14), (west, 7.14)]
    m.prism([(west, -15.65), (4.73, -15.65), (4.73, -9.07),
             (east, -9.07)]+back, 0, 9.5, skin, deck)
    for x in (-9.12, -2.18):
        block(x, x+6.46, -15.74, -15.64, .08, 5.24, glass("354958"))
        for k in range(6):
            u = x+.05+1.27*k
            block(u, u+.09, -15.83, -15.74, .08, 5.24, silver)
        for k in range(1, 5):
            block(x, x+6.46, -15.81, -15.74, k, k+.08, slate)
    m.column(-2.41, -15.76, 0, .23, 5.25, slate)
    curtain((-9.1, -15.65), (4.2, -15.65), 5.45, 9.07, 1, 6)
    curtain((4.73, -15.25), (4.73, -9.2), 5.45, 9.07, 1, 3)
    rail((-9.45, -15.51), (4.59, -15.51), 9.5, 9)
    rail((4.59, -15.51), (4.59, -13.05), 9.5, 2)

    # Pale lobby cheek and a cantilevered, dark-soffit canopy.
    block(7.56, east, -15.33, -9.07, 0, 8.36, "b9bbb9", slate)
    block(4.73, 7.56, -13.32, -9.07, 0, 5.36, frame)
    curtain((4.8, -13.32), (7.48, -13.32), 0, 5.26, 1, 2, True, False)
    block(3.95, 7.59, -17.45, -13.28, 4.77, 5.47, skin, slate)
    if m.detail:
        for x in (5.91, 6.27):
            block(x, x+.06, -13.54, -13.36, .77, 1.82, silver)
        for x in (4.53, 5.77, 7.01):
            for y in (-16.95, -16.02):
                m.column(x, y, 4.73, .105, .04, "fff2c7", 8)

    # Six gallery storeys under a deep folded metal hood.
    lower = [(west, -10.92), (4.73, -13.21), (4.73, -9.07),
             (east, -9.07)]+back
    m.prism(lower, 9.5, 30.9, skin, deck)
    curtain((-9.14, -11), lower[1], 9.5, 30.54, 6, 6)
    curtain(lower[1], lower[2], 9.5, 30.54, 6, 3, split=False)
    block(west, -9.21, -13.21, -10.8, 9.5, 30.53, skin)
    block(west, 4.78, -13.43, -10.82, 30.53, 30.97, slate, deck)
    rail((-9.44, -13.26), (4.62, -13.26), 30.97, 9)

    # Counter-cant above the terrace. The four wedge balconies grow
    # deeper toward their free end and share the left jamb.
    upper = [(west, -9.07), (5.32, -8.17), (5.32, -9.07),
             (east, -9.07)]+back
    m.prism(upper, 30.9, 78.8, skin, deck)
    curtain(upper[0], upper[1], 30.9, 78.62, 13, 7)
    for i in range(4):
        h = 60.37+i*3.66
        a, b, c = (west, -9.38), (-1.51, -10.6), (-1.51, -8.45)
        m.prism([a, b, c, (west, -8.95)], h-.26, h, silver, deck, bottom=True)
        rail(a, b, h, 5)
        rail(b, c, h, 2)
    # North curtain and west glass wrap, above adjoining gallery.
    curtain((7.2, 8.11), (-7.81, 8.11), 5.7, 9.5, 1, 6)
    for z, end, n, front in ((9.5, 30.9, 6, -10.75), (30.9, 78.62, 13, -8.9)):
        curtain((7.2, 8.11), (-7.81, 8.11), z, end, n, 7)
        curtain((west, 7.0), (west, front), z, end, n, 10, split=False)

    # Dark lift blade continues past the main roof, with an open crown.
    curtain((5.52, -9.07), (7.77, -9.07), 5.7, 78.65, 20, 1, True)
    curtain((east, -5.7), (east, -4.32), 10.54, 78.65, 19, 1, True, False)
    if m.detail:
        for y in (-8.75, -6.13, -3.82, -1.3, 1.22, 3.74, 6.26):
            m.wire((east+.02, y, 10.3), (east+.02, y, 78.8), .033, frame)
        for k in range(19):
            z = 10.54+3.58*k
            m.wire((east+.02, -9.07, z), (east+.02, 8.11, z), .027, frame)
    block(7.29, east, -9.07, 8.11, 78.8, 85.45, skin, shadow)
    for x in (7.29, 10.16):
        for y, v in ((-9.07, -6), (-4.6, .8), (2.5, 8.11)):
            block(x, x+.25, y, v, 85.45, 87.79, skin)
    for y in (-9.07, 7.86):
        block(7.54, 10.16, y, y+.25, 85.45, 87.79, skin)
    block(7.29, east, -9.07, 8.11, 87.79, 87.91, slate, "727881")
    for x in (7.29, 10.21):
        block(x, x+.2, -9.07, 8.11, 87.91, 88.1, silver)
    for y in (-9.07, 7.91):
        block(7.49, 10.21, y, y+.2, 87.91, 88.1, silver)
    if m.detail:
        for i in range(6):
            y = -7.5+2.46*i
            block(8.16, 9.42, y, y+1.36, 87.91, 88.05, frame)
            for j in range(4):
                t = y+.15+.31*j
                block(8.24, 9.34, t, t+.1, 88.05, 88.1, slate)

    # U-shaped rooftop screen, recessed plant and adjoining headhouse.
    screen = [(-2.7, -5.32), (4.79, -5.32), (4.79, -4.82),
              (-2.2, -4.82), (-2.2, 4.1), (4.79, 4.1),
              (4.79, 4.6), (-2.7, 4.6)]
    m.prism(screen, 78.8, 84.2, frame, silver)
    block(4.29, 7.29, -4.18, 1.55, 78.8, 86.1, skin, shadow)
    for y in (-3.58, -.97):
        block(4.84, 6.68, y, y+1.95, 86.1, 86.6, slate)
        m.column(5.76, y+.97, 86.6, .69, .16, frame, 12)
    block(.42, 3.42, -4.2, 3.49, 78.8, 82.45, slate, silver)
    for i in range(4):
        m.column(1.92, -3.1+i*1.84, 82.45, .76, .2, skin, 12)
    for x, u in ((west, -9.44), (7.07, 7.28)):
        block(x, u, -8, 7.14, 78.8, 79.14, silver)
    block(-9.44, 4.85, -8.12, -7.93, 78.8, 79.14, silver)
    block(-7.87, 7.07, 7.88, 8.11, 78.8, 79.14, silver)
