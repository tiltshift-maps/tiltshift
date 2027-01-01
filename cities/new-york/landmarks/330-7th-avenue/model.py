from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="330 Seventh Avenue", at=[-73.99335253, 40.7477745],
             angle=-29.077, group="building", replace=[[0, 0, 4, 4]],
             view=[0, 0, 41, 18.53, 44, -133])

# Walk from the south party wall along Seventh, then west on 29th.
PLAN = [(-8.96, -19.95), (12.58, -19.92), (12.57, -14.31),
        (12.52, 17.21), (6.99, 17.20), (-16.61, 17.16),
        (-16.65, 2.60), (-9, 2.61)]
BUFF = brick("d9bd99")
PALE = brick("ead5b4")
STONE = ashlar("e2cfb2")
TRIM = "f5e5ca"
BRONZE = metal("866f56")
SHADE = "796655"
ROOF = "544f50"


def lights(w, s, z, width, height, count, base=False):
    pane = room_window("526471", *w.pt(s, z))
    w.panel(s, z, width, height, pane, .075)
    if not w.model.detail:
        return
    w.panel(s, z + height * .54, width, .083, BRONZE, .108)
    for j in range(1, count):
        w.panel(s + width * (j/count - .5), z, .16, height,
                BRONZE if base else "b8a58c", .14)
    w.panel(s, z + height, width, .12, SHADE, .11)
    w.panel(s, z - .10, width, .10, TRIM, .11)


def course(w, start, end, z, size=.4, teeth=0):
    mid = (start+end)/2
    w.box(mid, z, end-start, size*1.6, size, TRIM, .09)
    if w.model.detail:
        w.panel(mid, z-.21, end-start, .21, SHADE, .08)
        for i in range(teeth):
            w.box(start+(i+.5)*(end-start)/teeth, z-.43, .34, .51, .43, STONE, .11)


def street(w, avenue):
    split = 21.45 if avenue else 0
    # The two builds have different bay rhythms and cornice profiles.
    bays = ([(3.68+7*i, 5.2, 4) for i in range(3)] if avenue else [])
    pitch = (w.length-split)/ (3 if avenue else 6)
    bays += [(split+(i+.5)*pitch, pitch-.98, 3 if avenue else (4 if i==0 else 3))
             for i in range(3 if avenue else 6)]
    for i, (s, width, panes) in enumerate(bays):
        door = avenue and i == 3
        span = width + .37
        w.panel(s, .22, span, 4.65, glass("40525a"), .09)
        w.box(s, 4.15, span, .31, .85, "dbd5ca", .07)
        if door:
            w.box(s, 4.14, span+.48, 2.66, .86, metal("babdc0"), 1.25)
            w.panel(s, 4.39, span+.46, .34, glass("b6cdcf"), 2.62)
        if w.model.detail:
            for t in ((0, .24, .47) if door else (-.24, 0, .24)):
                w.panel(s+t*span, .22, .115, 3.91, BRONZE, .18)
            w.panel(s, 3.25, span, .12, BRONZE, .19)
        for z in (6.0, 10.05):
            lights(w, s, z, span, 2.97, panes+2, True)
            if w.model.detail:
                w.panel(s, z+2.04, span, .14, BRONZE, .18)
                for j in range(panes+2):
                    x = s+span*((j+.5)/(panes+2)-.5)
                    w.panel(x, z-.9, span/(panes+2)-.05, .85, BRONZE, .13)
                    w.panel(x, z-.77, .43, .57, "c2a982", .18)
        lights(w, s, 14.04, span, 2.48, panes)
        for row in range(12):
            lights(w, s, 18.36+3.8*row, width, 2.34, panes)
        if w.model.detail:
            for side in (-1, 1):
                w.box(s+side*(width/2+.13), 17.4, .23, .22, 38, BUFF, .045)
                w.box(s+side*(width/2+.13), 55.65, .26, .3, 2.94, STONE, .09)
    for z in (13.35, 17.05, 55.21):
        course(w, 0, w.length, z)
    course(w, split, w.length, 59.0, .53, 15 if avenue else 30)
    course(w, split, w.length, 63.21, .57, 13 if avenue else 25)
    if avenue:
        course(w, 0, split, 58.85, .8, 18)
        w.box(split-.28, 17.42, 1.23, .37, 41.38, STONE, .05)


def build(m):
    m.prism(PLAN, 0, 17.3, STONE, cap=False)
    m.prism(PLAN, 17.3, 63.1, BUFF, ROOF)
    street(m.wall(PLAN[1], PLAN[3]), True)
    street(m.wall(PLAN[3], PLAN[5]), False)
    # Keep the deep notch open. Rear elevations have smaller punched lights.
    for i, n, first in [(5, 6, 2), (6, 3, 3), (7, 8, 2), (0, 7, 11)]:
        w = m.wall(PLAN[i], PLAN[(i+1) % 8])
        for r in range(first, 17):
            for j in range(n):
                if i == 0 and r >= 14 and j == n-1:
                    continue
                s = (j+.5)*w.length/n
                z = 10.76+3.8*r
                if r >= 14:
                    z = (63.93, 67.05, 70.63)[r-14]
                w.panel(s, z, 1.38, 2.13, room_window("655f5a", *w.pt(s, z)))
                if m.detail:
                    w.panel(s, z-.14, 1.58, .14, STONE)
    # Successive ledges follow the city roof breaks on the two frontages.
    def tier(east, north, low, high):
        ring = [PLAN[0], (east, -19.92), (east, north),
                (-16.61, north), PLAN[6], PLAN[7]]
        m.prism(ring, low, high, PALE, ROOF)
        return m.wall(*ring[1:3]), m.wall(*ring[2:4])

    def row(w, a, b, n, z):
        step = (b-a)/n
        for j in range(n):
            lights(w, a+(j+.5)*step, z, step-.97, 2.19, 3)

    m.prism([PLAN[0], (10.88, -19.92), (10.88, -14.31),
             (12.57, -14.31), PLAN[3], PLAN[5], PLAN[6], PLAN[7]], 63.1, 63.8, PALE, ROOF)
    e, n = tier(10.88, 15.35, 63.8, 69.7)
    m.box(11.71, -9.1, 63.8, 1.66, 10.42, 3.2, BUFF, top=ROOF)
    row(m.wall((12.54, -14.31), (12.54, -3.89)), 0, 10.42, 2, 63.89)
    row(e, 16.03, e.length, 4, 64.19)
    row(e, 0, e.length, 7, 67.12)
    for z in (64.19, 67.12):
        row(n, 0, n.length, 6, z)
    course(e, 0, e.length, 69.48, .31, 32)
    course(n, 0, n.length, 69.48, .31, 24)
    # Central gable over the older broad bays.
    a, b, c = e.pt(6.4, 69.8, .4), e.pt(11, 71.45, .4), e.pt(15.6, 69.8, .4)
    m.tri(a, c, b, STONE)
    for p in (a, c):
        m.beam(p, b, .23, TRIM)
    e, n = tier(9.8, 14.44, 69.7, 73.5)
    row(e, 0, e.length, 7, 70.49)
    row(n, 0, n.length, 6, 70.49)
    course(n, 0, n.length, 73.45, .32)
    m.box(-11.8, 14.9, 69.7, 9.6, .92, .9, PALE, top=ROOF)
    m.box(-3.4, 13.53, 73.5, 26.4, 1.82, 1, STONE, top=ROOF)
    crown = [(-3.1, -16.55), (.8, -16.55), (.8, -19.92), (9.8, -19.92),
             (9.8, -16.05), (6.85, -16.05), (6.85, -15), (2.2, -15),
             (2.2, -2.35), (6.85, -2.35), (6.85, -1.47), (9.8, -1.47),
             (9.8, 12.62), (-12, 12.62), (-12, 8), (-14, 8), (-14, 2.61),
             (-2.5, 2.61), (-2.5, -1), (-3.1, -1)]
    m.prism(crown, 73.5, 78.6, PALE, ROOF)
    for i, count in [(7, 3), (11, 3), (12, 5), (19, 4)]:
        w = m.wall(crown[i], crown[(i+1)%len(crown)])
        row(w, 0, w.length, count, 75.15)
        course(w, 0, w.length, 78.21, .34)
    for x, y, w, d, bottom, top in [
            (-14.3, 7.95, 4.6, 10.66, 73.5, 81.7),
            (-5.1, 5.06, 5.2, 4.9, 73.5, 88.9),
            (5.42, 4.95, 7.36, 4.62, 78.6, 83.5)]:
        m.box(x, y, bottom, w, d, top-bottom-.26, BUFF)
        m.box(x, y, top-.26, w+.21, d+.21, .26, TRIM, top=ROOF)
        if m.detail:
            for j in range(3):
                m.box(x, y-d/2, top-2+j*.29, 1.66, .16, .17, SHADE)
    for y, r in [(-6, 2.15), (-11.13, 1.91)]:
        m.column(-.38, y, 78.6, r*.84, 1.23, SHADE)
        m.column(-.38, y, 79.83, r, 4.5, "987054")
        m.column(-.38, y, 84.33, r+.11, .81, "c19876", upper=0)
        if m.detail:
            for z in (80, 81.37, 82.74, 84.11):
                m.column(-.38, y, z, r+.04, .1, metal("514944"), cap=False)
    m.box(-6.65, -9, 73.5, 2.18, 7.18, 1.47, metal("948e82"))
    for j in range(4):
        m.column(-6.65, -11.6+j*1.72, 74.97, .7, .24, "484746", 8)
