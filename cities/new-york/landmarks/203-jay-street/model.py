"""The Amberly, with Jay Street on the left and the plaza below."""
from art import glass, metal, room_window

PLACE = dict(name="The Amberly", at=[-73.98663827, 40.69815069], angle=-2.727,
             group="building", view=[5, -5, 52, 17.75, 64, 32], detail=85,
             replace=[[0, 0, 4, 4]])

CLAY = "bd705c"
RIB = metal("cc8061")
IRON = metal("303943")
ROOF = "a99f94"
BLUE = glass("436378")
# The extra collinear point on the plaza frontage marks the change of use.
A, B, C = (-16.315, -17.596), (-4.13, -17.596), (28.03, -17.596)
D, E = (28.204, -2.351), (.789, -2.055)
F, G = (1.122, 27.935), (-16.315, 28.126)
H = (-4.13, -2.002)


def build(m):
    # A common shopfront plinth with separate entrances on Jay and Nassau.
    base = [A, B, C, D, E, F, G]
    m.prism(base, 0, 5, glass("254052"), cap=False)
    for i, w in enumerate(m.walls(base)):
        n = (6, 16, 7, 13, 14, 8, 22)[i]
        step = w.length / n
        if not m.detail:
            w.panel(w.length/2, 4.5, w.length, .48, IRON, .15)
            if i in (1, 6):
                w.box(w.length*(.40 if i == 1 else .55), 3.45, 7, 2.1, .3, IRON, .93)
            continue
        for j in range(n):
            s = step * (j + .5)
            w.panel(s, .24, step-.14, 3.6, BLUE, .07)
            if m.detail:
                w.box(j*step, 0, .32 if j%4 == 0 else .11, .32, 4.7,
                      "aa9984" if j%4 == 0 else IRON, .08)
        w.box(w.length/2, 4.5, w.length, .55, .48, IRON)
        if i in (1, 6):
            s = w.length * (.40 if i == 1 else .55)
            w.box(s, 3.45, 7, 2.1, .3, IRON, .93)
            for sign in (-1, 1):
                w.box(s+sign*2, 0, .4, .5, 3.45, RIB, .18)
                w.panel(s+sign*.82, .08, 1.51, 3.24, glass("7997a0"), .15)
                if m.detail:
                    w.panel(s+sign*.28, .78, .08, 1.3, "d1b995", .23)

    # Office curtain wall. The northern end stops one storey early.
    low = [A, B, H, E, F, G]
    high = [A, B, H, E, (1.04, 20.3), (-16.315, 20.49)]
    for k, ring in enumerate((low, high)):
        z, rows = (5, 6) if not k else (26, 1)
        m.prism(ring, z, z+rows*3.5, IRON, ROOF)
        for i, w in enumerate(m.walls(ring)):
            if i in (1, 2):
                continue
            n = (7, 0, 0, 16-4*k, 9, 24-4*k)[i]
            step = w.length/n
            for r in range(rows):
                sill = z+r*3.5+.16
                if not m.detail:
                    w.panel(w.length/2, sill, w.length, 3.14, BLUE)
                for j in range(n):
                    s = step*(j+.5)
                    pane = room_window("547280", *w.pt(s, sill))
                    if m.detail or pane.kind != BLUE.kind:
                        w.panel(s, sill, step-.09, 3.14, pane, .09)
                    if m.detail:
                        w.panel(s, sill+2.36, step, .09, IRON, .15)
                        w.panel(s+.28, sill, .07, 3.14, IRON, .15)
                        if i == 5:
                            w.box(j*step+.16*(r%2), sill, .14, .52, 3.12, RIB, .29)
                if m.detail:
                    w.box(w.length/2, sill-.21, w.length, .34, .12, "b7aea3", .14)
            if m.detail and (k or i == 4):
                w.box(w.length/2, z+rows*3.5, w.length, .10, .83, glass("879aa2"), -.14)
                w.box(w.length/2, z+rows*3.5+.83, w.length, .15, .07, IRON, -.14)
            if i == 5 and not m.detail:
                for j in range(n):
                    w.panel(j*step+.1, z, .22, rows*3.5, RIB, .15)
    for x, y, width, depth, rise in [(-9, 4, 6, 20, 1.6), (-6, -3, 5, 8, 2.4),
                                     (-10, 6, 3, 12, 2.1)]:
        m.box(x, y, 29.5, width, depth, rise, "877f79", top="bdb7aa")

    # The two terrace cuts only move the plaza elevation. On the opposite
    # side the lounge withdraws beneath a deep, clay-clad mechanical brow.
    for start, rows, retreat, inset in [(0, 24, 0, 0), (24, 4, 2.45, 0),
                                        (28, 1, 4.9, 0), (29, 2, 4.9, 3),
                                        (31, 2, 4.9, 0)]:
        z = 5 + start*3.2
        ring = [(-4.13, B[1]+retreat), (C[0]+retreat*.0114, C[1]+retreat),
                (D[0]-inset*.0114, D[1]-inset), (H[0], H[1]-inset)]
        lounge = inset > 0
        crown = start == 31
        m.prism(ring, z, z+rows*3.2, CLAY, ROOF, bottom=crown)
        for side, w in enumerate(m.walls(ring)):
            long = side%2 == 0
            n = (20 if side == 0 else 18) if long else round(w.length/2.1)
            if crown:
                n -= 2 if long else 0
            pitch = w.length/n
            if (retreat and side == 0 and start in (24, 28)) or (lounge and side == 2):
                ledge = 2.45 if side == 0 else 3
                w.box(w.length/2, z, w.length, .12, .91, glass("829ba2"), ledge-.08)
                w.box(w.length/2, z+.91, w.length, .17, .09, IRON, ledge-.08)
            if crown and side == 2:
                w.box(w.length/2, z-.17, w.length, .45, .24, IRON)
            if crown and not m.detail:
                for j in range(1, n-1):
                    w.panel((j+.5)*pitch, z+.16, pitch*.48, 6.05, BLUE, .075)
                continue
            for r in range(rows):
                sill = z+r*3.2
                if m.detail:
                    w.panel(w.length/2, sill, w.length, .105, IRON, .08)
                for j in range(n):
                    corner = j in (0, n-1) and not crown
                    if crown and j in (0, n-1):
                        continue
                    if side == 3 and sill < 29:
                        continue
                    parity = (start+r+j//4)%2
                    s = (j+.5)*pitch
                    if corner:
                        width = pitch-.035
                    elif lounge and side == 2:
                        width = pitch-.12
                    else:
                        width = (.52 if long else .34)*pitch
                        s += (.14 if parity else -.14)*pitch
                    tint = room_window("456579" if long else "365165", *w.pt(s, sill))
                    w.panel(s, sill+.13, width, 2.98, BLUE if crown else tint, .075)
                    if m.detail:
                        w.panel(s, sill+.53, width, .12, IRON, .14)
                        w.panel(s, sill+2.69, width, .09, IRON, .14)
                        if corner:
                            w.panel(s, sill+.13, .1, 2.98, IRON, .14)
                        elif long:
                            w.panel(s-width/2, sill+.12, .08, 3, IRON, .14)

    # Screened roof, paired tanks on the south and cooling plant to the north.
    for w in m.walls(ring):
        w.box(w.length/2, 110.6, w.length+.12, .24, 1.57, CLAY, top="d1c6b8")
    for x in (3, 20.5):
        m.column(x, -10, 110.6, 2.21, 1.43, "ac8764", 12 if m.detail else 7)
    for x in (1, 15.8, 22):
        m.box(x, -5.2, 110.6, 5.4, 4.7, 1, "858989")
        m.column(x, -5.2, 111.6, 1.91, .26, IRON, 10 if m.detail else 6)
        if m.detail:
            for a in (0, 1.047, 2.094):
                m.box(x, -5.2, 111.87, 3.42, .43, .1, "c0bbaf", a)
    m.box(9.2, -7.4, 110.6, 5.6, 8.5, 1.24, "cbc4b5")
