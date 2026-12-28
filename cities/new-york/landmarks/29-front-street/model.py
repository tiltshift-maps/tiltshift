"""60 Water. Local north is perpendicular to the Water Street curtain wall."""
from art import glass, metal, room_window, rectangle

PLACE = dict(name="60 Water Street & Dock Street School",
             at=[-73.99207256, 40.70296389], angle=-2.96, group="building",
             view=[1, 0, 22, 18.38, 48, 158], detail=52, replace=[[0, 0, 4, 4]])

S, N, E, T = -31.055, 30.745, 34.94, 17
SW, SE, NE, NW = (-33.892, S), (E, S), (E, N), (-35.976, N)
B = 9.82
rim = metal("cad7d7")
slate = metal("475665")
skin = glass("7493a4")
pale = metal("acc3cd")


def build(m):
    def block(x, y, z, w, d, h, color):
        m.box(x, y, z, w, d, h, color, bottom=False)

    def facade(a, b, bays, rows, fins=False, base=B, school=False, step=3):
        w = m.wall(a, b)
        dx = w.length / bays
        step = 5.6 if school else step
        for j in range(rows):
            z = base + step*j
            w.panel(w.length/2, z, w.length, .32, pale, .055)
            for i in range(bays):
                x = (i+.5)*dx
                col = ("63879d", "86a7b9", "7196ab", "95b2bf")[(i*3+j//4)%4]
                pane = room_window(col if not school else "436371", *w.pt(x, z+.38))
                w.panel(x, z+.38, dx-.19, step-.54, pane, .085)
                if m.detail:
                    w.panel(x+.13*dx, z+.33, .074, step-.35, rim, .117)
                    w.panel(x, z+step-.65, dx-.16, .062, pale, .12)
                    if (i+j*3)%7 == 1:
                        w.panel(x-.18*dx, z+step-1.28, dx*.52, .66, "b8c8cb", .14)
        if not fins:
            return
        # Twin facets alternate their handedness within each stack.
        for i in range(1, bays*2):
            x = i*dx/2
            if m.detail:
                w.panel(x, base, .064, rows*step, rim, .155)
            if not m.detail and i%2:
                continue
            for j, count in ([(0, 1)] if school else ([(0, 2), (3, rows-3)] if rows <= 7 else [(0, 5), (7, 5), (14, 1)])):
                if j >= rows or count <= 0:
                    continue
                lo = base + step*j + .22
                hi = base + step*min(rows, j+count) - .15
                mid = (lo+hi)/2
                tip = w.pt(x+.21, mid, .65)
                foot, head = w.pt(x, lo, .16), w.pt(x, hi, .16)
                m.tri(foot, tip, head, metal("d5e4e6"))
                m.tri(foot, head, w.pt(x-.19, mid, .42), metal("698694"))
                if m.detail:
                    m.tri(foot, w.pt(x-.19, mid, .42), tip, pale)
                    m.tri(head, tip, w.pt(x-.19, mid, .42), rim)

    # Two school levels and the through-block retail plinth.
    m.prism([SW, SE, NE, NW], 0, B, metal("798991"), cap="cecac0")
    for a, b, count in [(NE, NW, 19), (NW, SW, 16), (SW, SE, 18)]:
        w = m.wall(a, b)
        w.panel(w.length/2, .13, w.length, 3.87, glass("283e49"))
        w.box(w.length/2, 3.9, w.length, .32, .31, slate, .13)
        for i in range(count):
            x = (i+.5)*w.length/count
            w.panel(x, .22, w.length/count-.24, 3.27, glass("425968"), .1)
            if m.detail:
                w.box(x, .05, .13, .24, 3.8, rim, .12)
                w.panel(x, 2.85, w.length/count, .095, rim, .17)
        facade(a, b, count, 1, True, 4.22, True)

    # Angled apron and entrance on Dock. Low silver wedge turns onto Front.
    for a, b, start, end in [(NW, SW, 19, 61.8), (SW, SE, 0, 50.89)]:
        w = m.wall(a, b)
        left, right = (3.85, .55) if a == NW else (.55, 3.85)
        m.quad(w.pt(start, 0, .28), w.pt(end, 0, .28),
               w.pt(end, right, .28), w.pt(start, left, .28), metal("9dabae"))
    for a, b, x, width in [(NE, NW, 51, 7.8), (NW, SW, 26, 6.2), (SW, SE, 55, 4)]:
        w = m.wall(a, b)
        w.box(x, 3.48, width, 1.8, .21, rim, .88)
        w.panel(x, 0, width-.3, 3.44, slate, .32)
        for k in range(4):
            w.panel(x+(k-1.5)*1.14, .08, 1.01, 2.92, glass("73949c"), .36)
        if m.detail:
            for side in [-1, 1]:
                w.box(x+side*(width/2-.2), 0, .19, .19, 3.48, rim, .6)

    # East slab, lower Water Street bar and one more step at Dock Street.
    m.prism([(T, S), SE, NE, (T, N)], B, 51.82, skin, cap="dddcd5")
    facade((T, S), SE, 5, 15, True, step=2.8)
    facade(NE, (T, N), 5, 15, True, step=2.8)
    facade((T, 14), (T, S), 13, 15, True, step=2.8)
    facade((T, N), (T, 14), 5, 8, False, 27.82)
    facade(SE, NE, 17, 12, False, 18.22, step=2.8)
    facade(SE, (E, -10), 6, 3, step=2.8)
    m.wall(SE, NE).panel(30.9, .2, 61.8, 9.55, slate)
    m.prism([(-20, 14), (T, 14), (T, N), (-20, N)], B, 27.82, skin, cap="b1a89b")
    facade((T, N), (-20, N), 11, 7, True, step=18/7)
    facade((-20, 14), (T, 14), 11, 7, step=18/7)
    facade((-20, N), (-20, 14), 5, 2, False, 21.82)
    corner = (-35.411, 14)
    m.prism([corner, (-20, 14), (-20, N), NW], B, 21.82, skin, cap="dfded6")
    facade((-20, N), NW, 5, 4, True)
    facade(NW, corner, 5, 4, True)
    facade(corner, (-20, 14), 5, 4)

    # Chamfered gym and planted roof, with an exposed perimeter walk.
    gym = [(-29, -9), (-13, -25), (7, -25), (7, 3), (-29, 3)]
    m.prism(gym, B, 13.55, slate, cap="606957")
    for w in m.walls(gym):
        w.box(w.length/2, 13.5, w.length, .33, .3, rim)
        if m.detail:
            for k in range(7):
                w.panel(w.length/2, 10.1+k*.46, w.length, .085, "879599")
    block(-20, -8, 13.55, .46, 21.8, .06, "bdb9ac")
    block(-6.5, -15, 13.55, 26.6, .45, .06, "bdb9ac")
    for x, y, w, d in [(-5, 7, 20, 3), (-6,-28, 25, 2), (12,-12, 2, 28)]:
        block(x, y, B, w, d, .34, "777852")
    for x, y, w, d, z in [(25.97, -.155, 17.94, 61.8, 51.82),
                           (-1.5, 22.3725, 37, 16.745, 27.82)]:
        for wall in m.walls(rectangle(x, y, w, d)):
            wall.box(wall.length/2, z-.1, wall.length, .19, .48, rim)
    for x in [-8, 0, 8]:
        block(x, 22, 27.82, 5.7, 6, .17, "958577")
        for side in [-1, 1]:
            block(x+side*2, 22, 27.99, 1.3, 4, .42, "68734d")
        for y in [17, 27]:
            block(x, y, 27.82, 6, 2, .45, "7f6854")
            block(x, y, 28.27, 5.8, 1.86, .39, "657249")
    block(-15, 22, 27.82, 5, 7, 3.3, slate)
    block(-15, 22, 31.12, 5.3, 7.3, .22, rim)
    # Long mechanical enclosure and grouped condensers toward Front.
    block(25, 13, 51.82, 9, 23, 4, slate)
    block(25, 13, 55.82, 9.45, 23.45, .22, rim)
    block(25, 13, 56.04, 8.62, 22.6, .08, "505760")
    block(25, 19, 56.12, 7.8, 8, .65, metal("777d83"))
    for x, y, z in [(25,-19,51.82), (24,-7,51.82), (25,7,56.12), (-28,22,21.82)]:
        block(x, y, z, 6, 5, 1.6, metal("939fa0"))
        if m.detail:
            for dx in [-1.38, 1.38]:
                for dy in [-1.18, 1.18]:
                    m.column(x+dx, y+dy, z+1.6, .95, .13, slate, 8)
                    block(x+dx, y+dy, z+1.73, 1.58, .17, .09, rim)
