"""Mortimer Building. Local X runs along East 22nd toward Broadway."""
from art import ashlar, glass, metal, room_window

PLACE = dict(name="Mortimer Building", at=[-73.98983796, 40.74057], angle=-28.9,
             group="building", replace=[[0, 0, 4, 4]], view=[0, 0, 14, 19.19, 48, 151])

PLAN = [(22.957, -7.042), (15.051, 11.759), (-18.951, 11.741),
        (-18.939, -11.373), (3.998, -11.361), (12.697, -11.356)]
IRON = metal("353337")
EDGE = metal("514d4a")
STONE = ashlar("d6b995")
TRIM = "e1c6a4"
SHADE = "98785f"
BLACK = "29262a"


def opening(m, w, x, i, n, floor, z, h, vent):
    major = i % 2 == 0
    width = 1.84 if major else 1.57
    pane = BLACK if vent else room_window("52606a", *w.pt(x, z))
    if floor == 3:
        # The arch and sash belong to one room.
        for extra, color, out in [(.48, SHADE, .045), (.36, TRIM, .09),
                                  (.16, BLACK, .13), (0, pane, .17)]:
            w.arch(x, z, width+extra, h+extra/2, color, out, 9 if m.detail else 5)
        if m.detail:
            w.box(x, z+h-.06, .25, .23, .43, TRIM, .19)
            for sign in (-1, 1):
                w.box(x+sign*(width/2+.14), z+h-width/2, .29, .23, .15, TRIM, .16)
    else:
        if floor != 4:
            w.panel(x, z, width+.53, h+.32, SHADE, .045)
            w.panel(x, z, width+.42, h+.24, TRIM, .085)
        w.panel(x, z, width+.16, h+.1, BLACK, .13)
        w.panel(x, z+.04, width, h-.04, pane, .17)
    if m.detail:
        if vent:
            for j in range(1, 16):
                w.panel(x, z+j*h/16, width, .055, EDGE, .21)
        else:
            w.panel(x, z, .095, h, BLACK, .215)
            w.panel(x, z+h*.57, width, .085, BLACK, .22)
        if floor < 4:
            for sign in (-1, 1):
                w.box(x+sign*(width/2+.19), z, .115, .18,
                      h-width/2 if floor == 3 else h+.21, TRIM, .12)
                w.box(x+sign*(width/2+.1), z-.35, .27, .29, .29, TRIM, .14)
    if floor >= 3:
        return
    y = z+h+.21
    span = width+.82
    if m.detail:
        w.box(x, y-.12, span-.18, .32, .14, SHADE, .17)
        if major:
            for sign in (-1, 1):
                w.box(x+sign*(width/2+.17), y-.56, .2, .28, .45, TRIM, .23)
    w.box(x, y, span, .49 if major else .32, .15, TRIM, .2)
    # Segmental and triangular hoods reverse at the inner 22nd Street bays.
    if major and floor < 2:
        curved = (floor == 0) != (n == 9 and i in (2, 6))
        steps = 7 if curved and m.detail else 4 if curved else 2
        def point(j, lift, depth):
            t = 2*j/steps-1
            rise = .52*(1-(t*t if curved else abs(t)))
            return w.pt(x+span*t/2, y+.15+rise+lift, depth)
        for j in range(steps):
            a, b = point(j, 0, .34), point(j+1, 0, .34)
            m.tri(w.pt(x, y+.15, .34), b, a, SHADE)
            m.quad(a, b, point(j+1, .13, .34), point(j, .13, .34), TRIM)
            if m.detail:
                m.quad(point(j, .13, .34), point(j+1, .13, .34),
                       point(j+1, .13, 0), point(j, .13, 0), TRIM)


def street(m, w, face, n, shops):
    length = w.length
    mid = length/2
    for z, depth, height, paint in [
            (0, .3, .31, EDGE), (4.96, .46, .83, IRON), (5.79, .77, .22, EDGE),
            (6.48, .35, .14, TRIM), (12.02, .44, .15, TRIM), (16.92, .44, .15, TRIM),
            (21.41, .44, .15, TRIM), (25.47, .26, .14, TRIM),
            (27.35, .58, .28, IRON), (28.05, 1.16, .34, IRON), (28.39, 1.32, .16, EDGE)]:
        w.box(mid, z, length+depth*.47, depth, height, paint, depth*.24)
    if m.detail:
        for z in (5.14, 6.39, 11.91, 16.81, 21.3, 25.33, 27.27, 27.91):
            w.box(mid, z, length+.2, .34, .09, SHADE if 6 < z < 26 else EDGE, .13)
        for j in range(n*4):
            w.box((j+.5)*length/(4*n), 27.58, .33, .68, .47, EDGE, .35)
    pitch = length/shops
    for j in range(shops):
        x = (j+.5)*pitch
        door = (face == 0 and j == shops-2) or (face == 2 and j in (1, shops-2))
        w.panel(x, .32, pitch-.24, 4.58, glass("3f515b"), .065)
        w.panel(x, 3.94, pitch-.21, .2, IRON, .13)
        if door:
            w.panel(x, .04, 2.29, 3.89, BLACK, .15)
            for sign in (-1, 1):
                w.panel(x+sign*.53, .27, .91, 3.36, room_window("667477", *w.pt(x, .27)), .21)
                if m.detail:
                    w.box(x+sign*.16, 1.07, .06, .12, .99, "c69e5e", .28)
        if face == 0 and j == 0:
            w.panel(x, .33, pitch-.17, 4.57, "91857a", .17)
    for j in range(shops+1):
        x = min(length-.27, max(.27, j*pitch))
        w.box(x, .26, .65 if j in (0, shops) else .4, .51, 4.71, IRON, .14)
        if m.detail:
            for z in (.31, 4.62):
                w.box(x, z, .61, .64, .29, EDGE, .18)
    for i in range(n):
        x = length*(.62+i)/(n+.24)
        for f, (z, h) in enumerate(((6.7, 3.6), (12.21, 3.12), (17.11, 3.04),
                                    (21.61, 3.05), (25.66, 1.58))):
            opening(m, w, x, i, n, f, z, h, f < 2 and
                    ((face == 0 and i == 0) or (face == 2 and i == 4)))
    if face != 1 and m.detail:
        x = length-.84 if face == 0 else .84
        w.box(x, 6.83, .18, 1.02, .25, IRON, .49)
        # Plain circular projecting case, without insignia.
        m.beam(w.pt(x-.16, 7.29, .81), w.pt(x+.16, 7.29, .81), .54, IRON, 16)
        for sign in (-1, 1):
            m.beam(w.pt(x+sign*.16, 7.29, .81), w.pt(x+sign*.2, 7.29, .81),
                   .44, "d5c29d", 16)


def escape(m, w):
    x = w.length/2
    for z in (6.31, 11.87, 16.77, 21.26):
        w.box(x, z, 5.85, 1.32, .12, IRON, .72)
        w.box(x, z+1.09, 5.85, .09, .09, IRON, 1.32)
        for j in range(-4, 5, 1 if m.detail else 2):
            w.box(x+j*.72, z+.12, .056, .06, .97, IRON, 1.32)
        if m.detail:
            for sign in (-1, 1):
                w.box(x+sign*2.88, z+1.09, .07, 1.28, .09, IRON, .7)
                m.beam(w.pt(x+sign*2.44, z-.9), w.pt(x+sign*2.44, z, 1.25), .06, IRON, 4)
    for sign in (-1, 1):
        w.box(x+sign*.4, 6.43, .075, .09, 22.73, IRON, .76)
    if m.detail:
        for i in range(55):
            w.box(x, 6.74+i*.41, .8, .07, .052, IRON, .76)


def roof(m):
    for w in m.walls(PLAN):
        w.box(w.length/2, 27.58, w.length, .32, 1.32, STONE, -.16, "eee3cf")
    # CityGML service spine and lightly framed extension to the street.
    x, y = -1.46, -6.7
    m.box(x, -3.94, 27.58, 3.4, 10.32, 4.92, "74685e", top="9a9088")
    for sign in (-1, 1):
        a = x+sign*1.44
        m.box(a, 5.98, 31.94, .18, 10.14, .34, IRON)
        for b in (1.45, 6.1, 10.93):
            m.box(a, b, 27.58, .19, .19, 4.36, IRON)
        if m.detail:
            for b in (1.45, 6.1):
                m.beam((a, b, 27.65), (a, b+4.65, 32), .084, EDGE, 4)
    for i in range(7):
        m.box(x, 1.49+1.55*i, 32.28, 3.12, .17, .18, EDGE)
    m.box(1.8, -8.25, 27.58, 2.87, 4.22, 2.67, "81776c", top="b2aaa1")
    m.box(1.8, -9.05, 30.25, 2.32, 1.86, .63, EDGE)
    m.column(x, y, 32.5, 2.01, 3.95, metal("605855"), 16)
    m.column(x, y, 36.45, 2.15, .92, "9d7454", 16, .1)
    if m.detail:
        for i in range(7):
            m.column(x, y, 32.6+i*.61, 2.06, .065, IRON, 16, cap=False)
        for i in range(2):
            m.column(1.25+i*1.1, -9.05, 30.88, .43, .1, BLACK, 10)


def build(m):
    m.prism(PLAN, 0, 5.99, IRON, False)
    m.prism(PLAN, 5.99, 27.58, STONE, "dbd3c4")
    walls = m.walls(PLAN)
    for face, (n, shops) in enumerate(((5, 8), (9, 13), (5, 9))):
        street(m, walls[face], face, n, shops)
    escape(m, walls[1])
    roof(m)
