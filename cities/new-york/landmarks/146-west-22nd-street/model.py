"""The Paradigm, looking toward the three pairs of casements from W 22nd."""
from art import glass, metal, room_window

PLACE = dict(name="The Paradigm", at=[-73.99521058, 40.74284137],
             group="building", angle=-29.13, replace=[[0, 0, 3, 3]],
             view=[0, 6.5, 23, 19.31, 26, -146], frame=340)

stone = "a2a2a1"
edge = metal("c7cdd0")
shadow = "50585e"
joint = metal("70787d")
silver = metal("abb7bd")
deck = "ac7961"


def build(m):
    def box(x, y, z, w, d, h, color):
        assert min(w, d, h) > 0
        m.box(x, y, z, w, d, h, color)

    # Each side of the upper street wall steps in behind the granite grid.
    # End cheeks return to the line of the rear loggias.
    ring = [(-6.485, -10.026), (-5.88, -10.025), (-5.88, -9),
            (5.88, -9), (5.88, -10.003), (6.49, -10.002),
            (6.488, 5.174), (6.487, 10.015), (6.2, 10.015),
            (6.2, 9.5), (-6.2, 9.5), (-6.2, 10.012),
            (-6.488, 10.012), (-6.484, -9.278)]
    m.prism(ring, 0, 28.4, "878689", cap=deck)
    m.prism(ring[:6] + [(6.487, 6.39), (-6.487, 6.39)],
            28.4, 40.2, "999697", cap=deck)
    box(0, -.17, 40.2, 12.974, 13.12, 2.8, stone)
    # Corrected CityGML dogleg with a higher central lift overrun.
    m.prism([(1.38, -.81), (2.3, -.81), (2.3, -1.7), (4.1, -1.7),
             (4.1, -3.48), (6.47, -3.48), (6.47, 5.04),
             (4.18, 5.04), (4.18, 5.59), (1.38, 5.59)],
            43, 45.5, "afa79c", cap="ded9cd")
    box(2.72, .81, 45.5, 2.65, 3.17, 3.7, "d3cfc6")
    box(-2.8, .58, 43, 5.92, 6.22, .08, "526457")
    for x, y, w, d in [(0, 6.29, 12.92, .18), (0, -6.63, 12.92, .18),
                       (-6.36, -.17, .2, 12.7), (6.35, -5.08, .19, 2.92)]:
        box(x, y, 43, w, d, .49, joint)
    for x, y in [(-.7, -5), (.65, -5), (5.23, 3.76)]:
        z = 43 if y < 0 else 45.5
        box(x, y, z, 1.14, 1.38, .88, silver)
        if m.detail:
            m.column(x, y, z+.88, .44, .09, shadow, 12)
            m.column(x, y, z+.97, .18, .06, joint, 8)
    if m.detail:
        box(2.72, .81, 49.08, 2.78, 3.29, .12, edge)
        for x in (-4.85, -3.54, -2.23):
            box(x, -4.84, 43, 1.16, 2.22, .12, "bb8c72")
        for x in (2.08, 3.36):
            box(x, 2.41, 47.48, 1, .09, .86, shadow)
            for j in range(4):
                box(x, 2.47, 47.53+j*.2, .95, .08, .06, silver)

    # Storefront and street wall. Separate jambs and lintels leave real reveals.
    def front(x, z, w, h, color=stone, face=10.01):
        box(x, (9.48+face)/2, z, w, face-9.48, h, color)

    def pane(x, y, z, w, h, count=2, rear=False, tint=None, transom=.62):
        sign = -1 if rear else 1
        assert w/count > .25 and h > transom+.2
        color = tint or room_window("557383" if rear else "658595", x, y, z)
        box(x, y+sign*.055, z, w, .14, h, color)
        if m.detail:
            for j in range(count+1):
                box(x-w/2+j*w/count, y+sign*.15, z, .086, .11, h, silver)
            if transom:
                box(x, y+sign*.133, z+transom, w-.05, .09, .071, edge)
            box(x, y+sign*.18, z-.09, w+.08, .4, .09, joint)

    for x in (-4.7, 4.7):
        front(x, 0, .88, 10.34)
    for x in (-1.57, 1.57):
        front(x, 0, .6, 10.34)
    for side in (-1, 1):
        x = side*5.67
        front(side*6.12, 0, .16, 10.34)
        for z, h in [(0, .48), (3.48, 1.28), (6.48, 1.48), (9.68, .66)]:
            front(side*5.59, z, .9, h)
        for z, h in [(.48, 3), (4.76, 1.72), (7.96, 1.72)]:
            pane(side*5.59, 9.5, z, .9, h, 1, transom=0)
        # Deep, blue-grey mirrored slots continue into the glazed crown.
        for row in range(6):
            pane(x, 9.5, 10.34+row*2.98, 1.06, 2.93, 2,
                 tint=glass("425e6c"), transom=.86)

    for x in (-3.14, 0, 3.14):
        w = 2.54 if not x else 2.39
        front(x, 0, w, .14, shadow)
        pane(x, 9.5, .14, w, 2.48, tint=glass("344855"), transom=0)
        front(x, 2.62, w, .79, glass("a5b6b5"), 9.83)
        front(x, 3.41, w, .73)
        if m.detail:
            front(x, 2.57, w+.02, .09, edge, 10.12 if x>0 else 9.93)
            if x>0:
                for dx in (-.16, .16):
                    box(x+dx, 9.73, .91, .046, .16, .69, edge)
        for j in range(7):
            z = 4.14+3.2*j
            pane(x, 9.5, z, w, 2.48)
            front(x, z+2.48, w, .72 if j<6 else 1.18)
        pane(x, 9.5, 27.03, w, 1.32, 2, tint=glass("91adb9"), transom=0)
    for x in (-4.7, -1.57, 1.57, 4.7):
        width = .88 if abs(x)>2 else .6
        front(x, 10.34, width, 16.66)
        pane(x, 9.5, 27.03, width, 1.32, 1, tint=glass("91adb9"), transom=0)
        if m.detail:
            box(x, 10.09, 3.08, .21, .22, .4, shadow)
            box(x, 10.21, 3.12, .12, .05, .16, "efdfb8")
            for j in range(1, 26):
                box(x, 10.02, j*1.03, width-.03, .06, .032, "898989")
    box(0, 9.78, 28.35, 12.38, .57, .1, edge)

    def balcony(x, y, z, w, depth, sign):
        box(x, y+sign*(depth/2-.03), z-.18, w, depth+.06, .18, silver)
        line = y+sign*(depth-.065)
        box(x, line, z+.98, w, .08, .08, edge)
        for u in (-.47, 0, .47):
            box(x+u*w, line, z, .074, .074, 1, joint)
        for u in (-.47, .47):
            box(x+u*w, y+sign*depth/2, z+.98, .08, depth, .08, edge)
        if m.detail:
            for u in (-.235, .235):
                box(x+u*w, line, z+.08, .47*w-.04, .044, .68, glass("58727d"))
            box(x, line, z+.75, w, .065, .06, silver)

    # Terrace doors below the three projecting upper balconies.
    for j in range(4):
        z = 28.63+j*3.47
        for x, w, n in [(-1.78, 4.08, 3), (1.94, 3.24, 2)]:
            pane(x, 6.39, z, w, 2.79, n, tint=room_window("658595", x, 6.6, z))
        if j:
            balcony(1.94, 6.39, z, 3.25, 1.55, 1)
        if m.detail:
            box(0, 6.41, z+2.92, 12.86, .08, .055, joint)
    for j in range(12):
        z = 4.1+j*3.22 if j<11 else 40.36
        for x in (-4.08, -.08, 3.96):
            pane(x, -9 if j<11 else -6.73, z, 3.17, 2.48, 3, True)
        if j<11:
            balcony(-4.08, -9, z, 3.46, .98, -1)
    box(0, -9.5, 0, 11.76, 1.03, 3.69, "818183")
    for x in (-3.7, 0, 3.7):
        pane(x, -10.015, .4, 3.23, 2.8, 2, True)
