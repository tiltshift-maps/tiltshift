"""300 West 23rd. Local positive X follows 23rd toward Eighth Avenue."""
from art import ashlar, brass, brick, glass, metal, room_window, window

PLACE = dict(name="300 West 23rd Street", at=[-73.9989797, 40.74518315],
             group="building", angle=-28.3, view=[1, 2, 34, 18.75, 59, -111],
             replace=[[0, 0, 2, 2]])

E, N, W, S = 14.528, 16.966, -15.551, -17.79
LOT = [(-12.618, S), (14.525, -17.792), (14.531, 16.964),
       (-15.549, 16.967), (-15.553, -4.845), (-12.616, -4.845)]
BUFF = brick("d7c4a9")
STONE = ashlar("c2af98")
TILE = "ab9077"
CAP = "eadac3"
STEEL = metal("373c42")
ROOF = "766f69"


def build(m):
    # Survey terraces, clockwise from the west side of the light court.
    street = [(-12.3, N), (E, N), (E, S), (-.65, S), (-.65, -15.1)]
    notch = [(-9.55, 1.95), (-9.55, 4.35), (-12.3, 4.35)]
    court = [(-2, -4.25), (-2, 1.95)]
    shoulder = [(-2, -4.25), (-2, 1.95), (-9.55, 1.95),
                (-9.55, 4.35), (-12, 4.35), (-12, 14.7)]
    south = [(12.4, -5.5), (12.4, -14.1), (-3.2, -14.1), (-3.2, -4.25)]
    tiers = [
        (28.9, court + [(-12.3, 1.95)] + street + [(-10.2, -15.1), (-10.2, -4.25)]),
        (37.4, court + [(-12.3, 1.95)] + street +
         [(-3.95, -15.1), (-3.95, -13.9), (-8.15, -13.9), (-8.15, -4.25)]),
        (38.4, court + [(-12.3, 1.95)] + street +
         [(-3.95, -15.1), (-3.95, -12.7), (-6.85, -12.7), (-6.85, -4.25)]),
        (42.8, court + notch + street +
         [(-3.95, -15.1), (-3.95, -12.7), (-6.85, -12.7), (-6.85, -4.25)]),
        (48.6, court + notch + street +
         [(-3.95, -15.1), (-3.95, -12.7), (-5.15, -12.7), (-5.15, -4.25)]),
        (54.8, shoulder + [(-5.5, 14.7), (-5.5, N), (6.7, N), (6.7, 14.5),
                          (12.9, 14.5), (12.9, 5.75), (E, 5.75), (E, -5.5)] + south),
        (58.1, shoulder + [(-2.8, 14.7), (-2.8, 13.45), (5.3, 13.45),
                           (5.3, 14.5), (12.9, 14.5), (12.9, 5.75),
                           (11.6, 5.75), (11.6, -5.5)] + south),
        (61.6, [(-2, -1.3), (-2, 3.15), (-6.3, 3.15), (-6.3, 6),
                (-9, 6), (-9, 14), (-4.25, 14), (-4.25, 12.5),
                (6.6, 12.5), (6.6, 13.7), (11.3, 13.7), (11.3, 6.8),
                (10.35, 6.8), (10.35, -.85), (11.6, -.85), (11.6, -6.75),
                (10.75, -6.75), (10.75, -13.05), (-.15, -13.05),
                (-.15, -4.25), (-1.2, -4.25), (-1.2, -1.3)])]
    m.prism(LOT, 0, 4.65, ashlar("87796e"), cap=False)
    m.prism(LOT, 4.65, 6.8, STONE, cap=ROOF)
    low = 6.8
    for high, ring in tiers:
        m.prism(ring[::-1], low, high, BUFF, cap="b89480" if high > 47 else ROOF)
        low = high

    def sash(w, s, z, width, i, j, front=False):
        assert width > .32 and 0 < s-width/2 < s+width/2 < w.length
        pane = room_window(("405365", "506578", "354753")[(i+2*j)%3], *w.pt(s, z))
        if not m.detail:
            w.panel(s, z, width, 1.77, pane, .09)
            return
        w.panel(s, z-.06, width+.15, 1.92, STEEL, .075)
        w.panel(s, z, width, 1.77, pane, .105)
        w.panel(s, z+.87, width, .075, STEEL, .14)
        if width > 1.5:
            w.panel(s, z, .09, 1.77, STEEL, .17)
        if front and (i*7+j*13+i*j)%17 in (1, 4, 7):
            t = s + (.42 if width > 1.5 else 0)
            w.box(t, z-.1, .71, .51, .44, metal("b3ada2"), .22)
            w.panel(t, z-.03, .57, .29, "646163", .5)

    # Independent street rhythms. Double lights at the ends and at the
    # transitions from the long avenue wings to the ribbed central panel.
    avenue = m.wall((E, S), (E, N))
    cross = m.wall((E, N), (-12.3, N))
    for w, mid, wings in [(avenue, 17.91, [6.86, 8.92, 10.68, 13.33, 15.52]),
                          (cross, 13.93, [6.85, 8.64, 11.26])]:
        bays = [(i*1.82+.91, 1.01) for i in range(3)]
        bays += [(d, 2.02 if d == wings[-1] or d == 6.86 else 1.03) for d in wings]
        for side in (-1, 1):
            for i, (d, width) in enumerate(bays):
                s = mid+side*d
                stop = 17 if i < 3 else 15
                if i < 3 or d == 6.86:
                    w.panel(s, 7.9, width+.22, (stop-2)*3.1, "b9a489", .038)
                    if m.detail:
                        for k in range(-2, 3):
                            w.panel(s+k*width*.19, 8, .068, (stop-2)*3.1-.25, TILE, .055)
                for j in range(1, stop):
                    sash(w, s, 5.25+(j-1)*3.1, width, side*(i+1), j, True)
            t = mid+side*5.56
            w.box(t, 7.76, .52, .26, 47.27, STONE, .085)
            w.box(t, 53.94, .64, .36, 1.29, CAP, .1)
            w.box(t, 7.8, .62, .38, .55, "915e46", .14)
            start, end = (0, mid-5.91) if side < 0 else (mid+5.91, w.length)
            for z in (45.42, 48.22):
                w.box((start+end)/2, z, end-start, .32, .24, CAP, .1)
                if m.detail:
                    for dz in (-.43, -.22):
                        w.panel((start+end)/2, z+dz, end-start, .085, TILE, .075)
        for i in range(-2, 3):
            w.box(mid+i*1.82, 51.68, .43, .26, 3.28, STONE, .06)
        w.box(w.length/2, 7.58, w.length, .26, .21, CAP, .07)

    # Recessed secondary elevations follow the changing court and shoulders.
    for j in range(2, 19):
        z = 5.25+(j-1)*3.1 + {13: .69, 15: .38, 17: .38, 18: .78}.get(j, 0)
        ring = next(r for h, r in tiers if h > z+.9)
        for a, b in zip(ring, ring[1:]+ring[:1]):
            if a[0] == b[0] == E or a[1] == b[1] == N:
                continue
            w = m.wall(b, a)
            if w.length < 2.35 or (a[1] == b[1] == S and j < 10):
                continue
            n = max(1, round(w.length/2.56))
            for i in range(n):
                sash(w, (i+.5)*w.length/n, z, 1.65 if n>3 and i in (0,n-1) else 1, i, j)
            if j in (15, 17, 18):
                w.box(w.length/2, z+2.04, w.length, .22, .17, CAP, .055)

    # Retail piers, black fascia and a brass lobby behind a divided canopy.
    for w, count in [(avenue, 10), (m.wall((E, N), (W, N)), 9)]:
        pitch = w.length/count
        for i in range(count):
            s = (i+.5)*pitch
            if w != avenue and i == 4:
                w.box(s, 0, 3.23, .3, 4.3, CAP, .1)
                w.panel(s, 0, 2.36, 3.12, brass("bc904c"), .28)
                for dx in (-.54, .54):
                    w.panel(s+dx, .19, .95, 2.74, window("504840"), .32)
                w.box(s, 3.68, 4.6, 3.65, .62, STEEL, 1.91)
                w.panel(s, 3.83, 4.52, .32, glass("aec5c5"), 3.76)
                if m.detail:
                    for k in range(-4, 5):
                        w.panel(s+k*.48, 3.8, .05, .4, STEEL, 3.8)
                continue
            w.panel(s, .33, pitch-.33, 3.1, room_window("46606a", *w.pt(s, .33)), .055)
            if not m.detail:
                w.panel(s, 3.47, pitch-.15, .66, STEEL, .12)
            if m.detail:
                w.box(s, 3.47, pitch-.15, .24, .66, STEEL, .09)
                w.panel(s, .32, .085, 3.13, STEEL, .1)
                w.panel(s, 2.82, pitch-.33, .09, STEEL, .13)
                w.box(s, .2, pitch-.27, .17, .14, TILE, .055)
        w.box(w.length/2, 4.46, w.length, .34, .18, STONE, .095)

    # Low coping around the upper garden and planted street corners.
    for w in m.walls(tiers[-1][1][::-1]):
        if w.a[0] == w.b[0] == 10.35:
            continue
        if m.detail:
            w.box(w.length/2, 61.55, w.length, .18, .63, STONE, -.09)
            w.box(w.length/2, 62.18, w.length, .24, .09, CAP, -.09)
        else:
            w.panel(w.length/2, 61.6, w.length, .67, STONE, 0)
    for x, y, dx, dy in [(-8.3, 13.32, 3.15, .51), (7.2, 13, 3.3, .49),
                         (10.58, 7.3, .52, 4.8), (10.05, -12.4, .46, 4.28),
                         (.53, -12.45, 4.75, .51)]:
        m.box(x+dx/2, y+dy/2, 61.6, dx, dy, .84, "617250", bottom=False)
        if m.detail:
            for k in (1, 3, 6, 8):
                m.box(x+dx*k/10, y+dy*k/10, 62.42, .42, .42, .12+.08*(k%3),
                      "809060", bottom=False)
    if m.detail:
        for w in m.walls(tiers[4][1][::-1]):
            if w.a[0] == w.b[0] == E or w.a[1] == w.b[1] == N:
                for t in (1.55, w.length-1.55):
                    w.box(t, 48.57, 2.75, .34, .49, STONE, -.26)
                    w.box(t, 49.06, 2.68, .3, .27, "63764e", -.26)

    # Sculpted service tower with recessed louvres and a castellated rim.
    m.prism([(1, -7.05), (1.8, -7.05), (1.8, -9.6), (7.85, -9.6),
             (7.85, -5.45), (1, -5.45)], 61.6, 64, STONE, cap=ROOF)
    tower = [(.95, -5.45), (10.35, -5.45), (10.35, 5.55), (.95, 5.55)]
    m.prism(tower, 61.6, 72.24, BUFF, cap=ROOF)
    for w in m.walls(tower):
        for i in range(3):
            s = w.length*(i+.5)/3
            w.panel(s, 64.9, 1.31, 4.85, TILE, .055)
            w.panel(s, 65.14, 1.04, 4.32, STEEL, .09)
            if m.detail:
                for k in range(12):
                    w.panel(s, 65.3+k*.35, 1.04, .075, "81817b", .125)
            for sign in (-1, 1):
                w.box(s+sign*1.09, 63.5, .38, .37, 9.4, STONE, .09)
        w.box(w.length/2, 71.6, w.length, .29, .28, CAP, .18)
    for y in (-2.9, -.7):
        m.box(3, y, 72.24, 1.67, 1.84, .42, STEEL, bottom=False)
    m.box(6.8, 1.6, 72.24, 1.86, 1.63, .31, CAP, bottom=False)
