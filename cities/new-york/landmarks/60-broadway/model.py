"""Gretsch factory No. 4. Local north is across Broadway."""
from math import cos, sin, pi
from art import glass, metal, room_window, masonry

PLACE = dict(name="The Gretsch Building", at=[-73.96628401, 40.71032977],
             angle=-8.564, group="building", replace=[[0, 0, 5, 5]],
             view=[0, 2, 24, 17.94, 52, 164], detail=78)

X, Y = 38.99, 11.545
blue = masonry("505e72")
rib = "5e6d82"
edge = "8996a5"
sash = metal("c0cbd2")
iron = metal("394456")
deck = "b5a593"
stucco = "c1b8aa"


def glazing(w, s, z, width, h, divisions, seed, shop=False):
    assert width > .35 and h > .5 and divisions >= 1
    tint = ("526d84", "607993", "48637d", "718798")[seed % 4]
    paint = room_window(tint, *w.pt(s, z))
    w.panel(s, z, width, h, paint, .085)
    if w.model.detail:
        w.panel(s, z-.085, width+.12, .095, sash, .12)
        for i in range(1, divisions):
            w.panel(s+width*(i/divisions-.5), z, .117, h, sash, .14)
        for f in ((.32, .64, .84) if shop else (.68,)):
            w.panel(s, z+f*h, width, .079, sash, .185)
        if not shop:
            w.panel(s, z+h, width+.12, .13, iron, .12)
    elif divisions >= 3:
        w.panel(s, z, .135, h, sash, .14)


def crest(m, w, s):
    # Slightly bowed parapet with a recessed roundel between the finials.
    for i in range(8):
        def point(j, out):
            return w.pt(s+(j-4)*.48, 45.38+.6*sin(pi*j/8), out)
        a, b = point(i, .21), point(i+1, .21)
        m.quad((*a[:2], 44.55), (*b[:2], 44.55), b, a, rib)
        m.quad(a, b, point(i+1, -.18), point(i, -.18), edge)
        c, d = point(i, -.18), point(i+1, -.18)
        m.quad((*d[:2], 44.55), (*c[:2], 44.55), c, d, rib)
        m.tri(w.pt(s, 45.04, .265),
              *(w.pt(s+.52*cos(j*pi/4), 45.04+.52*sin(j*pi/4), .265)
                for j in (i, i+1)), blue)


def factory(m):
    # Follow 84 Broadway below its deck only. The slight inward bend
    # at -1.165 clears the generated service core during isolated preview.
    joint = [(X, -Y), (39.225, -Y), (39.255, -6.41), (39.233, -1.165),
             (39.22, 10.65), (X, Y)]
    shoulder = 23.65
    m.prism([(-X, -Y), *joint[1:], (-X, Y)], 0, shoulder, blue, cap=False)
    m.cap(joint, shoulder, rib)
    m.box(0, 0, shoulder, 2*X, 2*Y, 44.8-shoulder, blue, top=deck, bottom=False)
    front = m.wall((X, Y), (-X, Y))
    west = m.wall((-X, Y), (-X, -Y))
    rear = m.wall((-X, -Y), (X, -Y))
    east = m.wall((X, -Y), (X, Y))
    for w, n in ((front, 15), (west, 4), (rear, 15), (east, 4)):
        step = w.length/n
        street = w in (front, west)
        if w is east:
            w.panel(9, 31.1, 17.9, 13.64, stucco, .035)
        if street:
            for z, h, depth in [(9.36, .43, .38), (39.06, .5, .48),
                                (44.32, .48, .34)]:
                w.box(w.length/2, z, w.length, depth, h, rib, .12)
                if m.detail:
                    w.box(w.length/2, z+h, w.length, depth+.16, .14, edge, .14)
            for i in range(1, n):
                s = i*step
                w.box(s, 9.81, .79, .28, 29.24, rib, .042)
                w.box(s, .02, .92, .33, 9.31, rib, .046)
                if m.detail:
                    for j in range(1, 16):
                        w.panel(s, j*.58, .925, .069, iron, .25)
                    w.box(s, 38.44, 1, .36, .6, edge, .088)
        for i in range(n):
            s = step*(i+.5)
            pair = ((w is front and i in (0, 7, 14)) or
                    (w is west and i in (1, 2)))
            for k in range(10):
                if w is east and k < 7:
                    continue
                if w is front and k == 0 and i == 7:
                    continue
                z = (.43 if k == 0 else 6.22 if k == 1 else 10.34+(k-2)*4.17)
                h = 4.44 if not k else 2.83
                seed = i*5+k*7+i*k
                if pair and k:
                    for side in (-1, 1):
                        glazing(w, s+side*step*.205, z, 1.21, h, 1, seed+side)
                elif w is east:
                    glazing(w, s, z, 1.26 if i in (0, 3) else 3.36,
                            h, 1 if i in (0, 3) else 3, seed)
                else:
                    glazing(w, s, z, step-1.17, h, 4 if street and k != 9 else 3,
                            seed, not k)
            if street and m.detail:
                w.box(s, 5.93, step-.95, .3, .19, edge, .081)
        if w is rear:
            for j in range(1, n):
                w.panel(step*j, .1, .62, 44.6, rib, .062)
    for s in (X-13, X+13, .49, 4.72, 2*X-4.72, 2*X-.49):
        front.box(s, 39.61, .74, .72, 6.3, rib, -.04)
        front.box(s, 45.91, .91, .88, .29, edge, -.04)
        if m.detail:
            m.ellipsoid(*front.xy(s, -.04), 46.43, .25, .25, .26, edge, 8, 4)
        else:
            m.column(*front.xy(s, -.04), 46.2, .22, .49, edge, 5)
    for s in (2.6, 2*X-2.6):
        crest(m, front, s)
    front.box(X, 42.82, 25.2, .35, 1.42, rib, .11)
    front.panel(X, 43.04, 23.4, .98, "708094", .34)
    # Deep lintel, hanging console blocks and glazed vestibule.
    front.panel(X, .07, 3.86, 5.04, glass("263b4f"), .1)
    for side in (-1, 1):
        front.box(X+side*2.31, 0, .58, .65, 5.87, rib, .22)
        front.box(X+side*2.31, 3.68, .43, .49, 2.12, edge, .52)
        front.panel(X+side*.99, 0, .093, 5.08, sash, .185)
        front.box(X+side*3.14, 3.01, .29, .37, 1.37, iron, .167)
    front.panel(X, 0, .105, 2.42, sash, .19)
    front.panel(X, 2.42, 3.86, .125, sash, .23)
    front.box(X, 5.12, 4.08, .67, .69, rib, .24)
    front.box(X, 5.81, 5.49, 1.26, .48, edge, .39)
    for i in (5, 10):
        s = (i+.5)*2*X/15
        front.box(s, 4.91, 3.73, .45, .91, iron, .17)
        front.panel(s, .03, 1.92, 2.59, glass("263a48"), .235)
        front.panel(s, .02, .1, 2.56, sash, .29)


def roof(m):
    # Survey planes, translated back to the Broadway and Wythe edges.
    def tier(x0, y0, x1, y1, base, top, color, cap, count=0):
        assert x1 > x0 and y1 > y0 and top > base
        m.box((x0+x1)/2, (y0+y1)/2, base, x1-x0, y1-y0, top-base,
              color, top=cap, bottom=False)
        if count:
            w = m.wall((x1, y1), (x0, y1))
            step = w.length/count
            for j in range(count):
                glazing(w, step*(j+.5), base+.43, step-.71, top-base-1, 3, j)
    tier(-23.5, -11.545, 6.8, 6.86, 44.8, 49.4, stucco, deck, 8)
    tier(-18.55, -11.53, -.31, 4.48, 49.4, 53.8, stucco, "ded9cd", 5)
    tier(-.31, -11.53, 6.78, 5.19, 49.4, 53.8, stucco, "ded9cd", 2)
    tier(-13.25, -3.5, -6.99, -.44, 53.8, 58, stucco, "e6e1d5")
    tier(6.8, -2.85, 16.36, -.19, 44.8, 53.9, stucco, "e4dfd4")
    # The service core separates two groups of south-facing lofts.
    for x, y, z, count in [(-23.5, -Y, 45.32, 6), (-18.55, -11.53, 49.93, 5)]:
        w = m.wall((x, y), (6.78, y))
        for j in range(count):
            if j != count-2:
                glazing(w, (j+.5)*w.length/count, z, 3.25, 3.08, 3, j)
    for x, z in [(-23.5, 45.32), (-18.55, 49.93)]:
        w = m.wall((x, 4), (x, -11))
        for j in range(4):
            glazing(w, 1.7+j*3.67, z, 2.68, 3.08, 3, j)
    east_roof = [(32.21, -5.51), (X, -5.51), (X, 6.31), (32.21, 6.31),
                 (32.21, 2.4), (33.51, 2.4), (33.51, -1.6), (32.21, -1.6)]
    m.prism(east_roof, 44.8, 48.6, stucco, cap=deck)
    end = m.wall((X, 6.31), (32.21, 6.31))
    for s in (1.7, 5.08):
        glazing(end, s, 45.23, 2.59, 2.8, 3, 2)
    w = m.wall((X, -5.51), (X, 6.31))
    for s in (3, 8.82):
        glazing(w, s, 45.15, 3.5, 2.81, 3, 2)
    for x, z in ((19.34, 50.1), (26.39, 50)):
        tier(x-2.7, -9.14, x+2.7, -5.68, 44.8, z, iron, "8b9ba1")
        if m.detail:
            for j in range(5):
                m.box(x-2+j, -7.41, z, .12, 3.42, .09, edge, bottom=False)
    # Low terrace curbs and roof machinery.
    for x, y, b, d in ((0, 11.36, 77.94, .34), (-38.8, 0, .32, 22.33),
                       (22.87, -11.37, 32.16, .31), (-31.26, -11.37, 15.45, .31)):
        m.box(x, y, 44.8, b, d, .75, rib, top=edge, bottom=False)
    # Dark mechanical apron behind the east terrace. Solid terrace dividers
    # on the Wythe end, open guard along the raised end roof.
    m.box(19.5, -8, 44.8, 24.65, 6.21, .065, "696970", bottom=False)
    for y in (-4.65, 4.3):
        m.box(-31.04, y, 44.8, 14.94, .21, 1.09, stucco, bottom=False)
    for x in (-34.2, -27.5):
        m.box(x, -8.74, 44.8, 1.97, 1.66, .52, "877a69", bottom=False)
    for y in (-5.29, 6.08):
        m.box(35.6, y, 49.51, 6.56, .105, .11, edge)
        for j in range(5):
            m.box(32.4+j*1.6, y, 48.6, .095, .095, .95, edge, bottom=False)
    for x, y, z in ((-15, -7, 53.8), (-4, -4, 53.8), (35, 1, 48.6)):
        m.box(x, y, z, 2.17, 2.68, 1.24, edge, bottom=False)
        if m.detail:
            m.column(x, y, z+1.24, .85, .16, iron, 10)
    # Tank house and hooped timber cylinder within the high survey tier.
    tier(-3.27, -3.78, 6.75, 1.7, 53.8, 54.62, iron, edge)
    n = 16 if m.detail else 10
    m.column(2, -1, 54.62, 2.27, 3.49, "977055", n, cap=False)
    m.column(2, -1, 58.11, 2.27, .69, "746455", n, upper=0)
    if m.detail:
        for z in (54.69, 55.7, 57.13, 57.95):
            m.lathe(2, -1, [(2.25, z), (2.32, z+.02),
                            (2.32, z+.10), (2.25, z+.12)], iron, n)


def build(m):
    factory(m)
    roof(m)
