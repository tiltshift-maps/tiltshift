"""Wythe runs left to right, Grand to North 1st."""
from art import brick, metal, glass, room_window

PLACE = dict(name="296 Wythe Avenue", group="building",
             at=[-73.96434366, 40.71617877], angle=50.64918,
             replace=[[0, 0, 2, 2]], view=[1, -8, 10, 19.13, 52, -88])

ivory = brick("e4e0d6")
steel = metal("303943")
slate = "46515c"
deck = "666967"
roof = "d6d3c7"
levels = [0, 4.5, 8.05, 11.6, 15.15, 18.7, 22.25]


def xy(x, y):
    return x-37.1827, y-11.6226


def build(m):
    def mass(points, low, high, finish):
        m.prism([xy(*p) for p in points], levels[low], levels[high], ivory, finish)

    def wall(a, b):
        return m.wall(xy(*a), xy(*b))

    def block(x, y, z, w, d, h, paint):
        m.box(*xy(x, y), z, w, d, h, paint)

    # Survey perimeter and the open slot over the retail podium.
    grand = (-2.8266, 9.7196)
    north = (68.8057, 0)
    end = (65.8318, 26.277)
    back = [(42.7189, 25.6836), (26.4095, 24.9615), (25.7592, 26.0063),
            (19.7469, 24.0002), (19.3244, 17.5524), (10.6241, 14.4478), grand]
    court = [(52, 25.922), (52, 13.6), (26.1, 13.6), (26.4095, 24.9615)]
    rear = court + back[2:]
    mass([(0, 0), north, end] + back, 0, 1, "858381")
    mass([(0, 0), north, end] + rear, 1, 3, deck)
    mass([(-1.16, 4), (17.2, 4), (17.2, 0), north, end] + rear, 3, 4, roof)
    block(29.6, 2.22, 15.15, 24.76, 4.42, .05, "587360")
    mass([(27, 4.6), (42, 4.6), (42, 0), north, end] + court[:2] +
         [(27, 13.6)], 4, 5, deck)
    mass([(29, 5.6), (42, 5.6), (42, 0), (54, 0), (54, 4.4),
          (66.3, 4.4), (64, 24), (53, 24), (53, 12.6), (29, 12.6)], 5, 6, roof)

    def shop(a, b, count, doors=(), garage=False):
        w = wall(a, b)
        pitch = w.length/count
        for i in range(count):
            s = (i+.5)*pitch
            width = pitch-.76
            assert width > 1.4
            w.panel(s, .07, width, 3.89, steel)
            if garage and i == count-1:
                w.panel(s, .12, width-.23, 3.5, slate, .08)
                if m.detail:
                    for j in range(11):
                        w.panel(s, .35+j*.28, width-.31, .05, steel, .12)
                continue
            w.panel(s, .32, width-.22, 3.24, room_window("587385", *w.pt(s, 1)), .08)
            if m.detail:
                w.panel(s, 2.82, width-.18, .11, steel, .13)
                for j in (1, 2, 3):
                    w.panel(s+(j-2)*width/4, .28, .09, 3.32, steel, .16)
                if i in doors:
                    w.box(s, 3.78, width+.12, .85, .18, steel, .39)
                    for side in (-1, 1):
                        w.box(s+side*.16, .96, .055, .2, 1, "c4b99d", .18)
                if i:
                    w.box(i*pitch, 2.44, .17, .16, .42, steel, .06)

    shop((0, 0), north, 12, (2, 9))
    shop(north, end, 5, (3,), True)
    shop(grand, (0, 0), 2, (1,))

    def balcony(w, s, z):
        w.box(s, z-.16, 3.06, 1.39, .19, "c5bcac", .66)
        for side in (-1, 1):
            post = s+side*1.45
            if m.detail:
                w.box(post, z, .08, .09, 1.07, steel, 1.28)
                w.box(post, z+1, .08, 1.31, .07, steel, .64)
            else:
                w.panel(post, z, .1, 1.07, steel, 1.28)
                m.quad(w.pt(post, z+1), w.pt(post, z+1, 1.28),
                       w.pt(post, z+1.07, 1.28), w.pt(post, z+1.07), steel)
        w.box(s, z+1.01, 2.98, .1, .08, steel, 1.28)
        if m.detail:
            w.panel(s, z+.14, 2.9, .06, steel, 1.28)
            for j in range(-7, 8):
                w.panel(s+j*.18, z+.03, .038, 1, steel, 1.28)
            for side in (-1, 1):
                for j in range(1, 7):
                    w.box(s+side*1.45, z+.02, .04, .04, 1, steel, j*.18)

    def bays(a, b, n, lo, hi, stacks=(), corner=False):
        w = wall(a, b)
        step = w.length/n
        z, top = levels[lo], levels[hi]
        assert step > 1.15
        w.panel(w.length/2, z, w.length, top-z, slate, .04)
        for i in range(n):
            s = step*(i+.5)
            width = step-.54
            if i or not corner:
                w.box(i*step+.03, z-.05, .49, .38, top-z+1.12, ivory, .16)
            for j in range(lo, hi):
                sill = levels[j]+.24
                tint = ("738e9e", "849eaa", "587587", "648091")[(i*7+j*3+i*j)%4]
                paint = room_window(tint, *w.pt(s, sill))
                w.panel(s, sill, width, 2.69, paint, .1)
                if m.detail:
                    for dz in (.41, 2.23):
                        w.panel(s, sill+dz, width, .085, steel, .15)
                    w.box(s, sill-.08, width, .22, .085, steel, .1)
        for pos in ((.08, w.length-.08) if corner else (w.length-.08,)):
            w.box(pos, top-.05, .09, .16, 1.08, steel, .05)
        w.box(w.length/2, top+.94, w.length, .09, .09, steel, .07)
        if m.detail:
            for i in range(n):
                w.box((i+.5)*step, top, .05, .08, .98, steel, .07)
        for i, floors in stacks:
            for j in floors:
                balcony(w, step*i, levels[j])

    bays((0, 0), (17.2, 0), 9, 1, 3, [(4, [2])], True)
    bays((17.2, 0), (42, 0), 13, 1, 4, [(3, [2]), (8, [2, 3]), (11, [2, 3])])
    bays((42, 0), (54, 0), 6, 1, 6, [(2, range(2, 6)), (5, range(2, 5))])
    bays((54, 0), north, 8, 1, 5, [(3, range(2, 5)), (6, range(2, 5))])
    bays(north, end, 14, 1, 5, [(7, range(2, 5)), (10, range(2, 5))], True)
    bays(grand, (-1.16, 4), 3, 1, 4, [(1, [2])])
    bays((-1.16, 4), (0, 0), 2, 1, 3)
    bays((-1.16, 4), (17.2, 4), 10, 3, 4)
    bays((27, 4.6), (42, 4.6), 8, 4, 5)
    bays((54, 4.4), (66.3, 4.4), 6, 5, 6)
    bays((66.3, 4.4), (64, 24), 10, 5, 6)

    # Courtyard elevations and recessed upper floor.
    for a, b, n, lo, hi in [
        ((52, 13.6), (27, 13.6), 12, 1, 5), (court[0], court[1], 5, 1, 5),
        (court[2], court[3], 4, 1, 4), ((53, 12.6), (29, 12.6), 10, 5, 6),
        ((29, 5.6), (42, 5.6), 6, 5, 6), ((27, 13.6), (27, 4.6), 4, 4, 5),
        ((42, 4.6), (42, 0), 2, 4, 6), ((54, 0), (54, 4.4), 2, 5, 6)]:
        w = wall(a, b)
        for j in range(lo, hi):
            for i in range(n):
                s = w.length*(i+.5)/n
                z = levels[j]+.47
                w.panel(s, z, 1.32, 2.19, room_window("627886", *w.pt(s, z)))
                if m.detail:
                    w.panel(s, z+.47, 1.32, .09, steel, .09)

    for x, y, z, width, depth in [(58, 12, 22.25, 6, 5), (24, 10, 15.15, 4, 6),
                                  (12, 9, 15.15, 4, 3)]:
        block(x, y, z, width, depth, 2.76, "bcbab2")
        block(x, y, z+2.75, width+.24, depth+.24, .19, roof)
        if m.detail:
            block(x, y-depth/2, z, 1.16, .17, 2.16, slate)
    for x, y, z, n in [(31, 10.9, 22.25, 10), (4, 6, 15.15, 8), (55, 19, 22.25, 4)]:
        block(x+(n-1)*.94, y, z, n*1.88, 1.77, .26, slate)
        if not m.detail:
            block(x+(n-1)*.94, y, z+.25, n*1.88-.25, 1.4, .88, "a2a5a1")
            continue
        for i in range(n):
            u = x+i*1.88
            block(u, y, z+.25, 1.55, 1.4, .88, "a2a5a1")
            m.column(*xy(u, y), z+1.12, .48, .09, steel, 8)
    # Rooftop walking surfaces and curb along the court.
    for x, y, z, length in [(40.8, 12.49, 22.25, 23.5), (59, 23.8, 22.25, 10),
                            (39.5, 13.45, 18.7, 24.9)]:
        block(x, y, z, length, .18, .38, "c1bfb5")
    if m.detail:
        for x in (34, 38, 42, 46):
            block(x, 7.5, 22.25, 3.8, 2.4, .08, "b7ac97")
        for x in (4, 8, 16, 20):
            block(x, 9, 15.15, .48, .48, .45, slate)
    for x in (19, 23, 27, 31, 35, 39):
        block(x, 2.2, 15.19, 2, 1.36, .32, "aca698")
        block(x, 2.2, 15.46, 1.8, 1.16, .08, glass("718889"))
