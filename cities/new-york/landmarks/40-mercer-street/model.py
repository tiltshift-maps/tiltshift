"""Jean Nouvel's 40 Mercer. Local X runs along Grand towards Broadway."""
from art import metal, glass, clear_glass, room_window, water

PLACE = dict(name="40 Mercer Street", at=[-74.00095449, 40.72121492],
             group="building", angle=-32.93, replace=[[0, 0, 2, 2]],
             view=[0, 0, 26, 18.45, 56, -9])

steel = metal("485467")
edge = metal("939fac")
silver = metal("b9c9d3")
ink = metal("283647")
blue = glass("213b80")
wine = glass("722e3c")
deck = "aaa098"
X, Y = 30.305, 10.52


def build(m):
    def volume(a, b, c, d, z, top, color, roof=None):
        assert b > a and d > c and top > z
        m.box((a+b)/2, (c+d)/2, z, b-a, d-c, top-z, color,
              top=roof, bottom=False)

    volume(-X, X, -Y, Y, 0, 22.3, steel, deck)

    def podium(a, b, bays, end, doors=()):
        w = m.wall(a, b)
        L = w.length
        step = L/bays
        assert step > 1.5
        for i in range(bays):
            s = (i+.5)*step
            corner = i in (0, bays-1) and end
            door = i in doors
            tone = ("426070", "516f7a", "354f61")[i % 3]
            sill = .08 if door else .49
            w.panel(s, sill, step-.23, 4.94-sill, glass(tone), .04)
            if not door:
                w.panel(s, .02, step-.22, .45, "928f91", .04)
            if door or m.detail:
                w.panel(s, .07 if door else .5, .09, 3.45 if door else 3.02, edge, .10)
                w.panel(s, 3.53, step-.18, .14, edge, .10)
            if door:
                w.box(s, 3.75, step-.12, .86, .13, ink, .38)
                if m.detail:
                    for sign in (-1, 1):
                        w.box(s+sign*.18, 1, .06, .17, .99, silver, .09)
            for j in range(4):
                z = 5.1+4.15*j
                color = ("456071", "526b76", "3f566b", "607781")[(i+3*j) % 4]
                pane = room_window(color, *w.pt(s, z+.74))
                w.panel(s, z+.74, step-.24, 3.24, pane, .04)
                w.panel(s, z+.12, step-.24, .58, end if corner else edge, .04)
                if m.detail:
                    if corner or (step < 3 and i % 4 in (1, 2)):
                        w.panel(s, z+2.72, step-.21, .11, edge, .11)
                    w.panel(s, z+.66, step-.19, .07, silver, .12)
                    w.panel(s-step*.30, z+.79, .05, 3.12, edge, .09)
        if m.detail:
            for i in range(int(a == (0, -Y)), bays+1):
                w.box(i*step, .02, .17, .29, 21.75, steel, .095)
                w.panel(i*step, 5.14, .105, 16.56, edge, .26)
        for i in range(5):
            z = 5.1+i*4.15
            if m.detail:
                w.box(L/2, z-.11, L, .46, .14, ink, .16)
            else:
                w.panel(L/2, z-.11, L, .14, ink, .09)
        w.panel(L/2, 21.82, L, .41, edge, .07)

    podium((-X, -Y), (0, -Y), 8, wine)
    podium((0, -Y), (X, -Y), 14, blue)
    podium((X, -Y), (X, Y), 10, blue, (2, 7))
    podium((-X, Y), (-X, -Y), 5, wine, (1,))
    podium((X, Y), (-X, Y), 16, None)

    # Six full tower levels. A seventh stops short of Broadway and the
    # eighth wraps a notch on the Mercer side.
    west, east = -25.65, 26.8
    front = .69
    volume(west, east, front, Y, 22.3, 45.5, edge, steel)
    volume(west, 17.15, front, Y, 45.5, 49.2, edge, "92989a")
    crown = [(-21.77, front), (17.15, front), (17.15, Y),
             (-19.1, Y), (-19.1, 5.46), (-21.77, 5.46)]
    m.prism(crown, 49.2, 53.2, edge, cap="777e82")

    def curtain(a, b, n, z, h, rear=False):
        w = m.wall(a, b)
        step = w.length/n
        width = step*(.62 if rear else 1)-.17
        assert width > .7 and h > 1
        if rear:
            w.panel(w.length/2, z, w.length, h, steel, .035)
        for i in range(n):
            s = step*(i+.5)
            color = ("6e91ab", "587891", "839eb6", "56778e")[(i+int(z)) % 4]
            pane = room_window(color, *w.pt(s, z+.55))
            w.panel(s, z+.55, width, h-.65, pane, .08)
            if m.detail:
                w.panel(s-width*.23, z+.55, .063, h-.65, edge, .135)
                w.panel(s, z+h-.34, width, .09, steel, .14)
                if not rear:
                    w.panel(s, z+.79, width, .065, silver, .14)
                    w.panel(s+width*.36, z+.55, .09, h-.65, steel, .19)
                    if i in (0, n-1):
                        w.panel(s, z+h-.62, width, .22, wine if i == 0 else blue, .13)
        if not rear:
            w.panel(w.length/2, z+.05, w.length, .44, silver, .07)
            if m.detail:
                w.box(w.length/2, z+.45, w.length, .21, .08, edge, .075)

    levels = [22.3+i*23.2/6 for i in range(7)]+[49.2, 53.2]
    for j, (z, top) in enumerate(zip(levels, levels[1:])):
        h = top-z
        a, b = (west if j < 7 else -21.77), (east if j < 6 else 17.15)
        c = a if j < 7 else -19.1
        curtain((a, front), (b, front), 10 if j < 6 else 8, z, h)
        curtain((b, front), (b, Y), 2, z, h)
        curtain((b, Y), (c, Y), 15 if j < 6 else 12, z, h, True)
        if j == 7:
            curtain((c, Y), (c, 5.46), 1, z, h)
            curtain((a, 5.46), (a, front), 1, z, h)
        else:
            curtain((a, Y), (a, front), 2, z, h)

    # Cobalt brise soleil turns over the top of the east bay.
    for y in (1, 4.35, 6.92, 10.2):
        m.box(17.09, y, 53.2, .16, .15, .61, steel)
        m.box(26.7, y, 45.5, .18, .15, 8.45, steel)
        m.box(22, y, 53.78, 9.9, .14, .16, edge)
    count = 16 if m.detail else 9
    for i in range(count):
        m.box(26.88, 5.6, 45.57+i*8.1/count, .63, 9.58, 4/count, blue)
        m.box(17.48+i*9.45/count, 5.6, 53.71, 5.6/count, 9.58, .13, blue)

    # Glass parapet, planted terrace and cabanas.
    for a, b in [((-X, Y), (-X, -Y)), ((-X, -Y), (X, -Y)), ((X, -Y), (X, Y))]:
        w = m.wall(a, b)
        L = w.length
        w.panel(L/2, 22.3, L, 1.33, clear_glass("91b3c4"), -.1)
        w.box(L/2, 23.58, L, .11, .09, steel, -.1)
        n = round(L/(2.6 if m.detail else 5))
        for i in range(n):
            w.box((i+.5)*L/n, 22.3, .09, .14, 1.29, steel, -.1)
    for x in (-25, 25):
        m.box(x, -5, 22.3, 6, 2.85, .33, "dedad1", top=water("438589"))
    for x in (-9, -3, 3, 9):
        m.box(x, -8, 22.3, 4.5, 2.42, 1.55, "877367", top="e0dbd0")
    for sign in (-1, 1):
        for x in (15, 21, 27):
            m.box(x*sign, -8.52, 22.3, 5.6, 1.48, .52, "80786c")
            m.box(x*sign, -8.52, 22.82, 5.32, 1.22, .95, "495d3c")
            for i in range(2):
                m.column((x-1.4+2.7*i)*sign, -8.52, 23.77, .93,
                         1.05+(x+i*3)%5*.35, "647549", 6 if m.detail else 4, upper=.57)
        m.box(16*sign, -5, 22.3, 2.1, 3.7, .75, "5b704c")
    for x in (-27, -20, -13, 14, 21, 27):
        m.box(x, -2, 22.3, 4.8, 1.71, .64, steel)
        m.box(x, -2, 22.94, 4.56, 1.52, 1.03, "546441")
        if m.detail:
            for i in range(3):
                m.column(x-1.45+i*1.45, -2, 23.94, .87, 1+(i+x)%3*.46,
                         "64794b", 6, upper=.41)

    # Paired service houses and central plant.
    for x, width, low, high in [(-11.65, 9.45, 56.3, 59.2), (10.63, 8.3, 56.5, 59.3)]:
        m.box(x, 6.4, 53.2, width, 5, low-53.2, "999894", top="bdbbb5")
        u = x+1.89
        m.box(u, 7.35, low, 5.43, 3, high-low, "aaa69f", top="e4ded3")
        if m.detail:
            for i in range(6):
                m.box(u, 5.82, low+.25+i*.39, 4.6, .15, .2, steel)
        if m.detail:
            for k in range(3):
                m.box(x-2.7, 5.25+k*1.12, low, 1.6, .82, .54, edge, top=silver)
            for k in (-1, 1):
                m.box(x+1.7*k, 2.9, 53.2, 2.8, 1.15, 1.32, steel, top=edge)
                m.box(x+1.7*k, 3.68, 54.4, .68, 1.49, .56, silver)
    for x in (-3, 1.5):
        m.box(x, 6, 53.2, 3.7, 5.35, 1.95, edge, top=steel)
        if m.detail:
            for y in (4.8, 7.2):
                m.column(x, y, 55.15, 1, .28, silver, 10, cap=ink)
