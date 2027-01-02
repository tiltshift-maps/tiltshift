"""Wheeler row house with a postwar brick front and a deep shop extension."""
from art import brick, metal, glass, room_window

PLACE = dict(name="31 East 20th Street", group="building",
             at=[-73.98889301, 40.73905129], angle=-28.932875,
             replace=[[0, 0, 2, 2]], frame=320, view=[0, -13.12, 6.3, 21.46, 27, 49])

# The rear extension runs past 29. The opposite wall meets 33's custom mesh.
L, R = -3.183, 3.184
F, STEP, END = -13.6, 3.6, 13.6


def build(m):
    iron, brass = metal("383536"), metal("dbb670")
    tile, edge = brick("ceb598"), "dac7ac"
    enamel, deep = metal("6ab3ac"), metal("377877")
    zinc, lead = metal("b8b9b2"), metal("666365")

    def block(a, b, c, d, z, top, paint):
        assert b > a and d > c and top > z
        m.box((a+b)/2, (c+d)/2, z, b-a, d-c, top-z, paint)

    # Leave room for two recessed doors, and build up the veneer around the sash.
    block(L, R, -13.19, STEP, 0, 3.65, brick("816352"))
    block(L, R, -13.44, STEP, 3.65, 13.32, brick("98806b"))
    block(L, R, STEP, END, 0, 4.6, brick("a28067"))
    bays = (-1.72, .39, 1.99)
    rows = ((4.13, 6.11), (7.28, 9.18), (10.39, 12.18))
    bottom = 3.65
    for floor, (sill, head) in enumerate(rows):
        block(L, R, F, -13.44, bottom, sill, tile)
        left = L
        for i, x in enumerate(bays):
            a, b = x-.543, x+.543
            block(left, a, F, -13.44, sill, head, tile)
            left = b
            pane = room_window(("485054", "596165", "424f57")[i], x, F, sill)
            block(a, b, -13.48, -13.44, sill, head, iron)
            block(a+.076, b-.076, -13.503, -13.48, sill+.08, head-.08, pane)
            mid = (sill+head)/2
            block(a+.04, b-.04, -13.55, -13.5, mid-.05, mid+.04, iron)
            block(a-.035, b+.035, -13.68, -13.47, sill-.072, sill+.021, edge)
            if m.detail:
                for j in (a+.04, b-.08):
                    block(j, j+.04, -13.534, -13.47, sill+.03, head-.02, lead)
                block(a+.01, b-.01, -13.586, -13.45, head-.05, head, iron)
            if (floor, i) in ((0, 0), (0, 1), (2, 2)):
                block(x-.32, x+.32, -13.89, -13.49, sill+.025, sill+.48, zinc)
                if m.detail:
                    for k in range(6):
                        h = sill+.1+.054*k
                        block(x-.26, x+.25, -13.908, -13.88, h, h+.027, lead)
        block(left, R, F, -13.44, sill, head, tile)
        bottom = head
    block(L, R, F, -13.44, bottom, 13.32, tile)

    # Flat folding lights, recessed vestibules, brass-edged sheet metal piers.
    for a, b in ((L, -2.61), (-1.57, -1.04), (2.57, R)):
        block(a, b, F, -13.19, 0, 2.78, enamel)
        if m.detail:
            for j in (a+.02, b-.05):
                block(j, j+.03, F-.035, F, .02, 2.75, brass)
    for a, b, color in ((-2.61, -1.57, iron), (1.62, 2.57, deep)):
        block(a, b, -13.26, -13.19, 0, 2.78, color)
        block(a+.11, b-.11, -13.29, -13.26, .21, 2.48, glass("384548"))
        block(a, b, F, -13.26, 0, .071, "aa9985")
        if m.detail:
            block(a+.14, b-.14, -13.35, -13.28, 1.05, 1.107, brass)
    block(-1.04, 1.62, -13.56, -13.19, 0, 2.78, deep)
    for i in range(4):
        a = -1.04+i*.665
        block(a+.049, a+.616, F, -13.56, .19, 2.68, glass("415758"))
        if m.detail:
            block(a+.003, a+.045, F-.024, -13.56, .04, 2.77, enamel)
    block(L, R, F, -13.19, 2.78, 3.65, tile)
    for z, h, out in ((2.78, .34, .066), (3.28, .66, .18)):
        block(L+.02, R-.02, F-out, F, z, z+h, brass)
        block(L+.078, R-.078, F-out-.027, F-out, z+.044, z+h-.044, enamel)
    if m.detail:
        for x in (-2.54, -.85, .98, 2.74):
            p = (x, -14.04, 4.16)
            m.beam((x, -13.59, 4.03), p, .026, iron)
            m.beam(p, (x, -14.26, 4.015), .025, iron)
            m.column(x, -14.26, 3.84, .146, .19, lead, 10, upper=.039)
        m.beam((-1.3, -13.59, .8), (-1.3, -13.93, .8), .11, deep, 8)
        m.column(-1.3, -13.93, 0, .115, .84, deep, 8)

    # Rear sash above the dining room and two separately flashed roofs.
    for z in (5.15, 8.09, 10.93):
        for x in (-1.91, -.22, 1.71):
            block(x-.51, x+.51, STEP, STEP+.05, z, z+1.62, iron)
            block(x-.43, x+.43, STEP+.05, STEP+.08, z+.08, z+1.54,
                  room_window("49575c", x, STEP, z))
            if m.detail:
                block(x-.48, x+.48, STEP+.076, STEP+.12, z+.76, z+.84, lead)
                block(x-.56, x+.56, STEP, STEP+.18, z-.09, z+.01, edge)
    for start, end, h in ((F, STEP, 13.32), (STEP, END, 4.6)):
        block(L+.1, R-.1, start+.1, end-.1, h, h+.036, "c5c3b9")
        for a in (L, R-.1):
            block(a, a+.1, start, end, h, h+.23, zinc)
        for y in (start, end-.1):
            block(L+.1, R-.1, y, y+.1, h, h+.23, edge)
    block(L, R, F-.055, F+.18, 13.55, 13.6, zinc)
    for x, y, z, w, length in ((2.14, -6, 13.35, 1.06, 2.3),
                               (.16, 8.26, 4.63, 2.38, 3.22)):
        block(x-w/2, x+w/2, y-length/2, y+length/2, z, z+.23, lead)
        for sign in (-1, 1):
            a = (x+sign*w/2, y-length/2, z+.23)
            b = (x, y-length/2, z+.52)
            c = (x, y+length/2, z+.52)
            d = (a[0], c[1], a[2])
            m.quad(*( [a,b,c,d] if sign < 0 else [d,c,b,a] ), glass("565860"))
            if m.detail:
                for t in (0, .33, .67, 1):
                    m.beam((a[0], a[1]+length*t, a[2]),
                           (x, a[1]+length*t, b[2]), .035, zinc)
        for v in (y-length/2, y+length/2):
            half = w/2 if v < y else -w/2
            m.tri((x-half, v, z+.23), (x+half, v, z+.23), (x, v, z+.52), lead)
    for x, y, r in ((-2.34, -5.1, .44), (-2.35, -3.68, .29)):
        m.column(x, y, 13.34, r, .46, lead, 10)
        m.column(x, y, 13.8, r+.067, .14, zinc, 10)

        m.column(x, y, 13.94, r*.72, .038, iron, 10)
