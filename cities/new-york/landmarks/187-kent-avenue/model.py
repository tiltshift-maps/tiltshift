"""The Kent House. Dimensions in the block frame from Kent and Metropolitan."""
from math import cos, sin, pi
from art import brick, metal, glass, room_window

PLACE = dict(name="The Kent House", at=[-73.964087, 40.71768644], angle=-39.102608,
             group="building", view=[-1, 1, 11, 18.87, 50, 173], detail=90,
             replace=[[0, 0, 2, 2]])

iron = metal("242830")
face = brick("ac705d")
deck = "bcae9d"


def xy(x, y):
    return x-21.315, y-34.618


def build(m):
    fine = m.detail
    # Traverse from the southwest corner along Metropolitan, then the elbow.
    a, b, c, d, e, f = [xy(*p) for p in [
        (0, 0), (24.524, .512), (23.132, 30.681), (53.204, 31.617),
        (51.724, 58.194), (0, 57.965)]]
    m.prism([a, b, c, d, e, f], 0, 9.45, face, deck)
    j, k = xy(18, 37), xy(52.85, 37.3)
    mid = [a, b, xy(24.02, 11.44), xy(18, 11.44), j, k, e, f]
    m.prism(mid, 9.45, 19.24, face, deck)
    crown = [xy(*p) for p in [
        (4.3, 4.2), (6, 4.2), (6, .126), (15, .314), (15, 4.2),
        (21, 4.2), (21, 11), (17, 11), (17, 38), (50, 38.4),
        (50, 54), (39, 54), (39, 58.13), (29.5, 58.096), (29.5, 54),
        (16, 54), (16, 58.036), (6, 57.992), (6, 54), (4.3, 54),
        (4.3, 40.5), (0, 40.5), (0, 17.5), (4.3, 17.5)]]
    m.prism(crown, 19.24, 25.91, face, "c6bfb3")

    def railing(w, z, reach, spacing):
        n = max(2, round(w.length/spacing))
        def at(i, h, out=reach):
            return w.pt(i*w.length/n, z+h, out)
        m.wire(at(0, 1), at(n, 1), .045, iron)
        for i in range(n+1):
            m.wire(at(i, 0), at(i, 1), .026, iron)
        if reach > 0:
            for i in (0, n):
                m.wire(at(i, 1, 0), at(i, 1), .036, iron)
        if fine:
            m.wire(at(0, .19), at(n, .19), .024, iron)

    def balcony(w, s, z, width):
        w.box(s, z-.16, width, 1.12, .16, "b6a89b", .53)
        rail = m.wall(w.xy(s-width/2+.06), w.xy(s+width/2-.06))
        railing(rail, z, 1.03, .28 if fine else 1.1)

    def arcade(w, count, street):
        pitch = w.length/count
        for i in range(count):
            s = pitch*(i+.5)
            r = pitch*.5-.46
            rise = 8.55-r
            n = 12 if fine else 6
            # Bent sheet steel hoods project at the spring and taper to grade.
            w.arch(s, .08, 2*r+.32, 8.63, iron, .055, n)
            w.arch(s, .16, 2*r, 8.39, glass("668183"), .11, n)
            w.panel(s, 4.23, 2*r, 1, iron, .17)
            for side in (-1, 1):
                def point(t, depth):
                    return w.pt(s+side*r*cos(t), rise+r*sin(t), depth)
                m.quad(w.pt(s+side*r, .05), point(0, .04),
                       point(0, .91), w.pt(s+side*r, .05, .16), iron)
                for t in range(n//2):
                    u, v = t*pi/n, (t+1)*pi/n
                    m.quad(point(u, .04), point(u, .91),
                           point(v, .91), point(v, .04), iron)
                    m.wire(point(u, .91), point(v, .91), .066, iron)
            w.panel(s, 3, 2*r, 1.22, glass("32424a"), .14)
            if fine:
                w.panel(s, rise+.75, 1.88*r, .085, iron, .18)
            div = 3 if fine else 2
            for q in range(-2, 3) if fine else (-1, 0, 1):
                w.panel(s+q*r/div, .12, .079 if fine else .115, rise+r*(1-(q/div)**2)**.5-.12, iron, .19)
            if fine:
                if (street, i) in [(0, 8), (0, 3), (1, 1), (2, 5)]:
                    w.panel(s, .04, 2.1, 2.96, iron, .23)
                    for sign in (-1, 1):
                        w.panel(s+sign*.49, .18, .87, 2.62, glass("466071"), .28)
                if street == 2 and i == 0:
                    w.panel(s, .01, 2*r, 4.16, metal("46484a"), .25)
                    for q in range(12):
                        w.panel(s, .28+q*.31, 2*r, .055, iron, .3)

    def rooms(w, bays, high=False, terraces=(), round_heads=False):
        pitch = w.length/bays
        width = min(1.94, pitch*.68)
        for i in range(bays):
            s = pitch*(i+.5)
            projecting = i in terraces
            for level in range(2 if high else 3):
                floor = (19.24 if high else 9.45)+level*3.18
                z = floor+(.12 if projecting or high else .52)
                h = floor+2.83-z
                tint = room_window(("425865", "526978", "394d5b")[(i+level)%3], *w.pt(s, z))
                if high and level and round_heads:
                    w.arch(s, z, width, h, tint, .095, 8 if fine else 4)
                    w.arch(s, z-.09, width+.2, h+.19, iron, .044, 8 if fine else 4)
                else:
                    w.panel(s, z, width, h, tint, .095)
                    w.panel(s, z-.09, width+.2, h+.19, iron, .044)
                if fine:
                    w.panel(s, z, .08, h, iron, .15)
                    w.panel(s, z+h*.61, width, .09, iron, .16)
                    if not high:
                        w.panel(s, floor+2.96, width+.27, .13, brick("925547"), .055)
                if projecting and (not high or level):
                    balcony(w, s, floor+.06, min(pitch-.12, 2.84))
            if high and round_heads:
                w.panel(s, 22.05, width+.19, .49, iron, .2)

    for street, (start, end, bays, platforms) in enumerate([
            (f, a, 9, (2, 3, 5, 8, 9, 12, 14, 15)),
            (a, b, 4, (2, 5, 6)), (e, f, 8, (3, 4, 8, 10, 13))]):
        w = m.wall(start, end)
        arcade(w, bays, street)
        rooms(w, bays*2, terraces=platforms)
        railing(w, 19.24, -.16, .75 if fine else 2.5)
        w.panel(w.length/2, 18.99, w.length, .16, "875444", .06)
        if fine:
            for i in range(1, bays):
                w.box(w.length*i/bays, 8.78, .16, .21, 10.15, iron, .05)
            for i in range(bays*2):
                for t in range(9):
                    w.panel((i+.5)*w.length/(2*bays)+((t*7+i)%11-5)*.23,
                            9.57+3.18*(t%3)+.12*(t//3), .21, .087, "dfc7ae", .065)

    rooms(m.wall(mid[3], j), 8)
    rooms(m.wall(j, k), 11, terraces=(2, 3, 7, 8))
    for i, p in enumerate(crown):
        w = m.wall(p, crown[(i+1) % len(crown)])
        if i in (5, 6, 9) or w.length < 4.5:
            continue
        count = round(w.length/3)
        rooms(w, count, True, (1,) if i in (4, 10, 19, 23) else (),
              i not in (7, 8))
        if fine:
            w.panel(w.length/2, 25.56, w.length, .14, "875444", .055)
    # Low perimeter flashing and continuous guards at the open ends.
    for i, p in enumerate(crown):
        w = m.wall(p, crown[(i+1) % len(crown)])
        m.wire(w.pt(0, 25.94), w.pt(w.length, 25.94), .096, "79554a")
    for i in (1, 2, 4, 5):
        railing(m.wall(mid[i], mid[i+1]), 19.24, -.16, 1.25 if fine else 2.5)
    for i in (2, 12, 16, 21):
        railing(m.wall(crown[i], crown[i+1]), 25.91, -.25, 1.6)

    def plant(x, y, z, width, depth, h, tint, lid):
        m.box(*xy(x, y), z, width, depth, h, tint, top=lid, bottom=False)

    # Lift houses, service runs and paired condenser banks.
    plant(13, 8, 25.91, 6, 4, 2.95, brick("915c50"), "d9d6cc")
    plant(31, 51, 25.91, 8, 3.6, 2.6, "96867b", "dedbd1")
    plant(12, 32, 25.91, 2.4, 5.5, 2.18, "918678", "dedbd1")
    for x, y, w, d, h in [(13, 8, 6, 4, 2.95), (31, 51, 8, 3.6, 2.6),
                               (12, 32, 2.4, 5.5, 2.18)]:
        plant(x, y, 25.91+h-.12, w+.24, d+.24, .16, "766c66", "dedbd1")
        if fine:
            plant(x-w/2-.11, y, 25.91, .32, 1.3, 2, iron, "b5ae9e")
    for t in range(7):
        plant(10, 19+t*1.1, 25.91, 4, .93, .1, "978577", "ae9984")
    if fine:
        for t in range(4):
            plant(17+t*1.8, 43, 25.91, 1.35, 1.6, .48, "958b7b", "dfdbce")
            m.column(*xy(17+t*1.8, 43), 26.39, .46, .13, iron, 10)
    else:
        plant(19.7, 43, 25.91, 6.75, 1.6, .48, "958b7b", "948d82")

    for x, y, n in [(22, 40, 17), (17, 5.25, 3)]:
        for row in range(2):
            ry = y+row*1.55
            plant(x+.75*(n-1), ry, 25.91, n*1.5-.14, 1.26, .34, iron, iron)
            if fine:
                for t in range(n):
                    cx = x+t*1.5
                    plant(cx, ry, 26.25, 1.21, 1.08, .86, "a29988", "dedcd1")
                    m.column(*xy(cx, ry), 27.11, .37, .06, iron, 8)
            else:
                plant(x+.75*(n-1), ry, 26.25, n*1.5-.2, 1.08, .86, "a29988", "dedcd1")
                # Low square fan caps sit directly on the grouped casing.
                for t in range(n):
                    plant(x+t*1.5, ry, 27.11, .66, .66, .06, iron, iron)
