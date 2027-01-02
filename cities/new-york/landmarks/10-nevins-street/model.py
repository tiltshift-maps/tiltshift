from art import brick, glass, metal, room_window

PLACE = dict(name="The Brooklyn Grove", at=[-73.98141397, 40.68839411],
             angle=-27, group="building", replace=[[0, 0, 4, 4]],
             frame=320, view=[6, 9, 36, 18.42, 48, -110])

coal = brick("535257")
end = "66646a"
stone = "bbb9ae"
rim = metal("83838a")
ink = metal("262632")
slate = metal("343541")

# Survey in block axes. Fit the north return against both roof sections.
court = [(-2.482, 6.012), (-6.879, 5.722), (-6.812, -2.907),
         (-5.889, -5.144), (-16.984, -5.219)]
living = [(-16.968, -31.154), (-3.463, -31.154)]
heel = (-3.488, -3.272)
street = [(16.085, -3.657), (16.067, 25.71)]
back = (-2.218, 25.73)


def build(m):
    def shell(ring, low, high, blind):
        for i, w in enumerate(m.walls(ring)):
            w.panel(w.length/2, low, w.length, high-low, end if i in blind else coal, 0)
        m.cap(ring, high, stone)

    def rows(a, b, count, base, pairs, show=False):
        # Two independent rooms in a single folded metal surround.
        w = m.wall(a, b)
        pitch = (w.length-.54)/count
        width = pitch*.73
        assert width > .65
        for j in range(count):
            x = .27 + pitch*(j+.5)
            for k in range(pairs):
                z = base + k*5.8 + .36
                w.panel(x, z, width, 5.08, ink, .055)
                for level in range(2):
                    sill = z+.17+level*2.9
                    tint = ("718695", "8495a1", "687c8b")[(j+level+2*k)%3]
                    w.panel(x, sill, width-.24, 1.84,
                            room_window(tint, *w.pt(x, sill)), .112)
                    if m.detail:
                        w.panel(x, sill, .078, 1.84, slate, .16)
                if not m.detail:
                    continue
                w.panel(x, z+2.11, width-.18, .85, slate, .13)
                if show:
                    # Splayed reveals with brighter edges towards the sky.
                    def loop(r, d):
                        return [w.pt(x+u*(width/2+r), z+v, d)
                                for u, v in [(-1, -r), (1, -r), (1, 5.08+r), (-1, 5.08+r)]]
                    outer, lip, inner = loop(.17, 0), loop(.025, .27), loop(-.065, .05)
                    for i in range(4):
                        m.quad(outer[i-1], outer[i], lip[i], lip[i-1],
                               (rim, slate, "666670", rim)[i])
                        m.quad(lip[i-1], lip[i], inner[i], inner[i-1], ink)

    def edge(a, b, z, height=.72):
        w = m.wall(a, b)
        w.box(w.length/2, z, w.length, .18, height, coal, -.11)
        if m.detail:
            w.box(w.length/2, z+height, w.length, .22, .07, rim, -.11)

    podium = living + [heel] + street + [back] + court
    shell(podium, 0, 22.9, {1, 2, 4, 9, 10})
    rows(*street, 8, 5.5, 3, True)
    rows(*living, 4, 5.5, 3, True)
    rows(back, court[0], 5, 5.5, 3)
    edge(*street, 22.9)
    edge(*living, 22.9)

    # Narrow end doors flank three broad openings. Suspended entrance hood.
    for face, modules in [(street, [1, 2, 2, 2, 1]), (living, [1, 2, 1])]:
        wall = m.wall(*face)
        step = (wall.length-.54)/sum(modules)
        pos = .27
        for j, n in enumerate(modules):
            x = pos+n*step/2
            span = n*step-.66
            pos += n*step
            main = j == len(modules)//2
            wall.panel(x, .04, span, 5.15, ink, .06)
            for h, dz in [(.12, 2.94), (3.52, 1.52)]:
                wall.panel(x, h, span-.36, dz, glass("51616a" if main else "657581"), .14)
            if m.detail:
                for i in range(1, n*3):
                    wall.panel(x+(span-.36)*(i/(3*n)-.5), .12, .085, 4.92, ink, .20)
                for sign in (-1, 1):
                    wall.box(x+sign*(span/2-.07), .02, .14, .32, 5.18, slate, .14)
            if main:
                wall.box(x, 3.22, span+.35, 1.68, .26, ink, .81)
                if m.detail:
                    for sign in (-1, 1):
                        wall.box(x+sign*span*.36, 3.48, .05, .05, 1.95, rim, 1.45)
                        wall.box(x+sign*span*.36, 5.4, .06, 1.5, .06, rim, .73)
                        wall.box(x+sign*.94, 0, .14, .44, 3.22, rim, .2)

    # Through-block connector with its own short plant roof.
    neck = [(-6.812, -2.907), (-5.889, -5.144), (-3.486, -5.13), heel,
            (1, -3.35), (1, 6.24), court[1]]
    shell(neck, 22.9, 74.2, {0, 3, 5})
    m.box(-3.2, 4, 74.2, 4.4, 2.7, 1.65, end, bottom=False)
    for i in range(3):
        m.box(-5.2+1.65*i, -.26, 74.2, 1.1, 1.5, .95, rim, bottom=False)

    for x, low, high, pairs in [(12, 22.9, 69.3, 8), (8.9, 69.3, 80.9, 2)]:
        front = [(x, -3.272-(x+3.488)*.01965), (x, 25.70)]
        tower = [(1, -3.36)] + front + [back, court[0], (1, 6.24)]
        shell(tower, low, high, {0, 2})
        rows(*front, 8, low, pairs, True)
        rows(back, court[0], 5, low, pairs)
        edge(*front, high)
    for a, b in [(back, court[0]), ((8.9, 25.7), back), ((1, -3.36), (8.9, -3.515))]:
        edge(a, b, 80.9)

    # Livingston slab steps back twice, with plant along the inner court.
    for y, low, high, pairs in [(-27, 22.9, 57.7, 6), (-17, 57.7, 75.1, 3)]:
        face = [(-16.98, y), (-3.48, y)]
        wing = face + [(-3.486, -5.13)] + court[-2:]
        shell(wing, low, high, {1, 4})
        rows(*face, 4, low, pairs, True)
        rows(*court[-2:], 3, low, pairs)
        edge(*face, high)

    for x, y, z, nx, ny in [(3.3, 18, 80.9, 3, 3), (-15.1, -9, 75.1, 6, 2)]:
        m.box(x+(nx-1)*.94, y+(ny-1)*.96, z, nx*1.88, ny*1.92, .42, ink, bottom=False)
        for i in range(nx):
            for j in range(ny):
                u, v = x+1.88*i, y+1.92*j
                m.box(u, v, z+.42, 1.46, 1.48, 1.1, rim, bottom=False)
                if m.detail:
                    m.column(u, v, z+1.52, .48, .11, slate, 8)
    for y in (0, 4.3, 8.6):
        m.box(5.7, y, 80.9, 1.05, 2.5, .38, slate, bottom=False)
    m.box(4.85, 23.7, 80.9, 4.8, 2.1, 2.15, end, bottom=False)
