"""Kent Avenue Shops, Brooklyn. Long axis points north-northeast."""
from art import brick, metal, glass, room_window

PLACE = dict(name="Kent Avenue Shops", at=[-73.96859795, 40.71145839],
             angle=-18.780606, group="building", view=[0, -8, 4, 18.69, 70, -25], frame=420,
             detail=70, replace=[[0, 0, 4, 4]])

HALL = [(-21.504, -50.686), (16.993, -50.695), (16.993, 56.327),
        (-13.824, 56.334), (-13.824, -12.152), (-21.504, -12.15)]
OFFICE = [(-6.5, -20.15), (9, -20.15), (9, 26), (-6.5, 26)]
clay = brick("a95c46")
coping = "d5c9b4"
felt = "48464a"
iron = metal("393739")
zinc = metal("98938c")


def sash(w, s, z, width, h, divisions, index):
    assert width > .35 * divisions and h > .5
    color = ("455461", "50616b", "3e4a53", "54616a")[index % 4]
    tint = room_window(color, *w.pt(s, z))
    w.panel(s, z, width, h, iron, .045)
    w.panel(s, z+.11, width-.22, h-.22, tint, .085)
    if w.model.detail:
        for j in range(1, divisions):
            w.panel(s+width*(j/divisions-.5), z+.06, .095, h-.12, iron, .13)
        w.panel(s, z+.42*h, width-.1, .085, iron, .16)
        w.box(s, z-.095, width+.14, .24, .12, zinc, .08)


def shutter(w, s, span):
    w.panel(s, .02, span+.36, 4.28, iron, .05)
    w.panel(s, .06, span, 4.09, metal("938f86"), .09)
    w.box(s, 4.2, span+.43, .57, .44, "75675c", .22)
    if w.model.detail:
        for j in range(1, 15):
            w.panel(s, .24+j*.25, span, .055, "665f58", .135)
        for side in [-1, 1]:
            w.box(s+side*(span/2+.19), 0, .18, .19, 1.28, "a06838", .37)


def entry(w, s):
    w.panel(s, 0, 2.68, 3.5, "ddd3c1", .055)
    w.panel(s, 0, 2.33, 3.24, iron, .105)
    for d in [-.55, .55]:
        w.panel(s+d, .32, .96, 2.08, glass("435566"), .15)
        if w.model.detail:
            w.panel(s+d, 1, .99, .11, zinc, .19)
    w.panel(s, 2.57, 2.12, .53, glass("60737a"), .15)


def build(m):
    m.prism(HALL, 0, 1.15, "b6a998", cap=False)
    m.prism(HALL, 1.15, 8.28, clay, cap=felt)
    m.prism(OFFICE, 8.28, 11.54, brick("a65a43"), cap=felt)
    for ring, z, lip in [(HALL, 8.28, 8.7), (OFFICE, 11.54, 11.7)]:
        # Miter the corners of the two parapets, including the yard notch.
        def inset(d):
            return [(x+d*dx, y+d*dy) for (x, y), (dx, dy) in zip(
                ring, [(1, 1), (-1, 1), (-1, -1), (1, -1), (1, -1), (1, 1)])]
        for outer, inner, low, high, paint in [
                (ring, inset(.26), z, lip-.105, clay),
                (inset(-.05), inset(.31), lip-.105, lip, coping)]:
            for j in range(len(ring)):
                m.prism([outer[j-1], outer[j], inner[j], inner[j-1]], low, high, paint)

    south, kent, north, river, step, yard = m.walls(HALL)
    # The south yard and the two rear shop ranges have vehicle access.
    for w, n, gates in [(south, 5, (1, 4)), (north, 4, (1, 2)),
                        (river, 9, (2, 5, 7)), (yard, 5, (1, 3))]:
        pitch = w.length/n
        for i in range(n):
            s = pitch*(i+.5)
            sash(w, s, 4.99, pitch-.59, 2.36, 6, i)
            if i in gates:
                shutter(w, s, 4.52)
            elif i == 0 and w is river:
                entry(w, s)
            elif w is not north:
                sash(w, s, 1.87, 3.85, 1.98, 4, i+1)
    sash(step, 3.84, 5, 5.65, 2.35, 5, 1)

    # High industrial lights above a mostly solid street wall.
    pitch = kent.length/14
    for j in range(14):
        s = (j+.5)*pitch
        sash(kent, s, 4.48, pitch-.36, 2.85, 6, j+2)
        if j in (5, 7, 8):
            sash(kent, s, 1.52, 5.3, 2.19, 5, j)
        if j in (3, 11, 13):
            kent.panel(s, 1.55, 1.45, .8, iron)
            if m.detail:
                for l in range(4):
                    kent.panel(s, 1.62+l*.18, 1.4, .06, zinc, .09)
    entry(kent, 6.5*pitch)
    # Projecting entrance shelter with a thin fascia and a steel frame.
    kent.box(53.51, 3.93, 22.85, 1.95, .29, metal("696361"), .92)
    for j in range(6):
        s = 42.31+4.48*j
        kent.box(s, 0, .14, .14, 3.94, iron, 1.73)
        if m.detail:
            kent.box(s, 3.76, .16, 1.88, .18, iron, .92)
    if m.detail:
        for j in range(19):
            kent.box(42.71+1.2*j, 4.21, .09, 1.82, .075, zinc, .93)
        for w, s in [(south, 36.9), (kent, 1.14), (kent, 76.45), (yard, 7.68)]:
            w.box(s, .2, .09, .13, 4.02, "705749", .06)
            w.box(s, 2.96, .82, .33, .77, zinc, .15)
            w.panel(s, 3.1, .52, .43, iron, .36)

    for i, w in enumerate(m.walls(OFFICE)):
        n = 10 if i%2 else 3
        for j in range(n):
            s = (j+.5)*w.length/n
            narrow = (i == 3 and j in (2, 3)) or (i == 1 and j == 4)
            sash(w, s, 8.86, 1.12 if narrow else 3.14, 1.71, 1 if narrow else 3, j+i)
            if m.detail and not narrow and j%3 != 1:
                w.box(s+1.95, 9.06, .59, .54, .48, "c7c2b6", .23)
                w.panel(s+1.95, 9.13, .45, .29, "68686a", .54)

    for x, y, z, size in [(-11, 53, 8.28, 1.4), (14, 46, 8.28, .87),
                           (-11, -10, 8.28, 1.24), (13, -28, 8.28, 1.1),
                           (12, -9, 8.28, .9), (12, -7, 8.28, .9),
                           (4, -12, 11.54, 1.63), (-3, 4, 11.54, 1.17),
                           (3, 7, 11.54, 1.2)]:
        m.box(x, y, z, size, size, .51, "666365", top=False, bottom=False)
        m.box(x, y, z+.51, size+.19, size+.19, .21, zinc)
        m.box(x, y, z+.72, size*.62, size*.62, .08, iron, bottom=False)
