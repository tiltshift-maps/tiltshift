"""The Goelet store and loft row, looking south across West 14th."""
from art import brick, glass, metal, room_window

PLACE = dict(name="402–408 West 14th Street", at=[-74.00600323, 40.74091929],
             group="building", angle=-29.0795, replace=[[0, 0, 3, 3]],
             view=[0, 7, 8.4, 19.5, 58, -166])

iron = metal("302e32")
zinc = metal("535961")
stone = "baa28a"
red = brick("a95740")
roof = "514f54"
east, front, rear = 14.95, 14.53, -15.197


def loft(w, count, levels, principal=False):
    for z in levels:
        for i in range(count):
            s = (i + .5) * w.length / count
            h = 2.48 if principal else 1.97
            color = ("50606a", "47555e", "64717a", "44515a")[(3*i+int(z)) % 4]
            pane = room_window(color, *w.pt(s, z))
            w.panel(s, z, 1.16, h, iron, .034)
            w.panel(s, z+.08, 1, h-.16, pane, .065)
            lintel = stone if z < 9 else "a58a70"
            if w.model.detail:
                w.box(s, z+h, 1.47, .19, .29, lintel, .075)
                w.box(s, z-.12, 1.34, .29, .12, "998575", .12)
                w.box(s, z+h*.49, 1.08, .06, .075, iron, .10)
                for j in (-1, 1):
                    w.box(s+j*.555, z, .07, .11, h, iron, .074)
            else:
                w.panel(s, z+h, 1.47, .29, lintel, .09)
                w.panel(s, z-.12, 1.34, .12, stone, .09)


def street(m):
    w = m.wall((east, front), (-14.686, front))
    c = w.length/2
    # Shallow pressed-metal cornice and the rail over the shop transoms.
    for z, d, h, color in [(4.04, .27, .31, iron), (4.35, .42, .11, zinc),
                            (12.04, .31, .19, iron), (12.23, .39, .44, zinc),
                            (12.67, .72, .23, iron)]:
        w.box(c, z, w.length, d, h, color, d/2-.02)
    loft(w, 15, (5.04, 9.01), True)
    if m.detail:
        for i in range(16):
            s = .2+i*(w.length-.4)/15
            w.box(s, 12.13, .15, .4, .53, iron, .30)
            w.box(s, 12.52, .24, .29, .14, iron, .43)
            w.panel(s, 11.65, .16, .16, iron)
        w.box(c, 12.79, w.length, .11, .065, zinc, .71)
    # Shop openings run east to west. Door indices are local to each shop.
    for a, b, n, door in [(.38, 9.55, 6, 2), (10.3, 16.72, 5, 2),
                          (17.35, 18.82, 1, 0), (19.37, 21.03, 1, 0),
                          (21.26, 25.66, 3, 1), (25.85, 29.33, 3, 0)]:
        span = (b-a)/n
        assert span > .42
        w.box((a+b)/2, 0, b-a, .16, 4.04, iron, .065)
        for i in range(n):
            s = a+(i+.5)*span
            sill = .07 if i == door else .34
            pane = room_window("455664" if i != door else "344350", *w.pt(s, sill))
            w.panel(s, sill, span-.14, 2.95-sill, pane, .17)
            w.panel(s, 3.14, span-.14, .69, glass("54616a"), .17)
            if m.detail:
                w.box(s-span/2+.04, 0, .08, .15, 4, iron, .17)
                if i == door:
                    w.box(s, .05, .075, .09, 2.93, iron, .2)
                    for sign in (-1, 1):
                        w.box(s+sign*.13, .85, .035, .11, .71, metal("ccb394"), .21)
                else:
                    w.box(s, .23, span-.08, .18, .09, zinc, .19)
        if m.detail:
            w.box((a+b)/2, 2.97, b-a, .18, .14, iron, .17)


def terrace(m, x1, x2, y, z, n):
    for i in range(n+1):
        m.box(x1+(x2-x1)*i/n, y, z, .065, .065, 1.03, zinc)
    m.box((x1+x2)/2, y, z+1.03, x2-x1+.065, .085, .07, zinc)
    if m.detail:
        for i in range(1, 6):
            m.wire((x1, y, z+i*.17), (x2, y, z+i*.17), .015, "67686c")


def equipment(m, x, y, z, width, depth):
    m.box(x, y, z, width, depth, .19, zinc)
    m.box(x, y, z+.19, width-.13, depth-.13, .63, "bbb9ad")
    if m.detail:
        m.column(x, y-depth*.18, z+.82, .37, .07, iron, 12)
        for j in range(4):
            m.box(x, y+depth*.12+j*.10, z+.82, width-.34, .05, .04, zinc)


def build(m):
    # Split the footprint at roof breaks. Western corners interpolate the
    # retained tile wall, including its small change of direction at the step.
    a, b, d = -6.306, -3.383, -5.118
    back = "846053"
    m.prism([(-14.713, rear), (a, rear), (a, d), (-14.71, d)], 0, 12.7, back, "92897e")
    m.prism([(b, rear), (8.46, rear), (8.46, d), (east, d),
             (east, .60), (b, .60)], 0, 12.2, back, "746a63")
    m.prism([(8.46, rear), (east, rear), (east, d), (8.46, d)], 0, 6.2, back, roof)
    base = [(-14.71, d), (b, d), (b, .60), (east, .60), (east, front),
            (-14.686, front), (-14.686, 13.799), (-14.734, 11.699), (-14.707, 4.706)]
    m.prism(base, 0, 12.9, red, "aa9686")
    street(m)
    for x1, x2, count in [(-14.713, a, 4), (b, 8.46, 6)]:
        loft(m.wall((x1, rear), (x2, rear)), count, (1.3, 5, 8.85))
    for p, q in [((a, rear), (a, d)), ((b, d), (b, rear))]:
        loft(m.wall(p, q), 4, (5, 8.85))
    loft(m.wall((8.46, d), (east, d)), 3, (8.85,))

    # Folded penthouse with a pale stair bay extending onto the street deck.
    ph = [(-14.71, d), (b, d), (b, .60), (east, .60), (east, 4.16),
          (11.4, 4.16), (11.4, 9.62), (-.56, 9.62), (-.56, 13.35),
          (-3.86, 13.35), (-3.86, 10.92), (-6.71, 10.92), (-6.71, 9.98),
          (-14.727, 9.98), (-14.707, 4.706)]
    m.prism(ph, 12.9, 17.2, zinc, roof)
    m.box(13.175, 8.025, 12.9, 3.55, 7.73, 7.1, "726862", top=roof)
    m.box(-2.21, 13.355, 12.92, 3.32, .16, 4.12, "c8a78f")
    m.box(-2.21, 13.42, 17.04, 3.47, .32, .16, iron)
    for x1, x2, y, n in [(11.4, -.56, 9.62, 8), (-6.71, -14.727, 9.98, 5),
                         (-1.43, -2.99, 13.435, 1), (b, east, .60, 12),
                         (-14.71, b, d, 7)]:
        w = m.wall((x1, y), (x2, y))
        pitch = w.length/n
        assert pitch > .4
        for i in range(n):
            s = (i+.5)*pitch
            w.panel(s, 13.48, pitch-.12, 3.03, room_window("527083", *w.pt(s, 13.48)), .065)
            if m.detail:
                w.box(s, 15.78, pitch-.05, .09, .09, iron, .105)
                w.box(s, 13.48, .065, .1, 3.03, iron, .11)
    terrace(m, -14.49, -3.91, 14.19, 12.9, 7)
    terrace(m, -.49, 14.69, 14.19, 12.9, 10)
    terrace(m, -3.14, 8.22, -14.95, 12.2, 8)
    for x, y, z, width, depth in [(-8, -2.6, 17.2, 1.65, 2.56),
                                  (-11.7, -8.4, 12.7, 3.8, 1.8),
                                  (-13, -13, 12.7, 1.5, 1.7),
                                  (-10.8, -13, 12.7, 1.5, 1.7),
                                  (12, -11, 6.2, 2, 2.4)]:
        equipment(m, x, y, z, width, depth)
    # Coping around the high roof and the lower skylight on the rear terrace.
    for p, q in zip(ph, ph[1:]+ph[:1]):
        w = m.wall(p, q)
        if w.length > .5:
            w.box(w.length/2, 17.2, w.length-.04, .14, .14, "95918a", -.082)
    m.box(2.6, -1.45, 12.2, 10, 1.78, .27, iron)
    m.box(2.6, -1.45, 12.47, 9.8, 1.57, .16, glass("63717a"))
    if m.detail:
        for i in range(11):
            m.box(-2.23+i*.966, -1.45, 12.61, .07, 1.64, .085, zinc)
        for i in range(5):
            m.box(13.2, 11.91, 17.9+i*.18, 2.22, .1, .115, iron)
