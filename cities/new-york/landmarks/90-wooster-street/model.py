"""Corner loft at Spring and Wooster. Local north faces Spring."""
from art import brick, glass, metal, room_window

PLACE = dict(name="90 Wooster Street (138 Spring Street)",
             at=[-74.00106916, 40.72397863], angle=-32.78, group="building",
             view=[-1.7, 1.7, 13.3, 19.98, 54, 163], frame=420, replace=[[0, 0, 1.6, 1.6]])

# Survey corners clockwise from Spring at Wooster. Retain the two short
# returns to the adjoining generated L where its registration differs.
NW, NE = (-7.856, 7.690), (7.847, 7.696)
SW, SE = (-7.847, -7.695), (7.856, -7.690)
buff = brick("c89570")
stone = "a37966"
iron = metal("393035")
black = metal("24232a")
clay = "975d48"


def front(m, wall, wooster):
    L = wall.length
    middle = L / 2
    step = (L - 1.12) / 3
    box = wall.box
    panel = wall.panel

    # Rock-faced base and the continuous string courses, wrapping the corner.
    for z, h, depth, paint in [
        (0, 1.12, .13, stone), (4.36, .44, .09, stone),
        (6.12, .15, .34, iron), (6.27, .40, .10, stone),
        (9.03, .32, .09, stone), (9.62, .23, .42, iron),
        (9.85, .36, .12, stone), (21.37, .18, .44, iron),
        (21.55, .55, .22, stone), (22.1, .24, .72, clay),
        (22.34, .13, .82, iron), (25.22, .20, .32, clay),
        (25.42, .18, .46, stone)]:
        box(middle, z, L, depth, h, paint)
    if m.detail:
        for j in range(18):
            box((j+.5)*L/18, 21.68, .25, .54, .42, clay, .045)
            box((j+.5)*L/18, 21.93, .34, .59, .14, stone, .055)

    for i in range(3):
        s = .56 + (i+.5)*step
        door = i == (2 if wooster else 1)
        width = 2.72 if door and wooster else step-1.38
        base = .68 if wooster else (.12 if door else .48)
        box(s, base, width, .24, 5.23-base, black, .055)
        panel(s, base+.14, width-.34, 4.84-base,
              room_window("405568", *wall.pt(s, base)), .19)
        box(s, 5.08, width+.14, .43, .46, black, .04)
        box(s, 5.54, width+.28, .54, .1, iron, .04)
        panel(s, 3.62, width-.1, .18, black, .212)
        panel(s, base+.1, .18, 4.9-base, black, .217)
        if door:
            for sign in (-1, 1):
                panel(s+sign*width*.37, base+.12, .105, 3.48-base, iron, .22)
                if m.detail:
                    box(s+sign*.18, base+.92, .045, .14, .62, "beac94", .252)
            if wooster:
                for j in range(4):
                    box(s, 0, width+.12, .31, .17*(4-j), iron, .155+.31*j)
                for sign in (-1, 1):
                    x = s+sign*width*.49
                    for j in (0, 3):
                        box(x, .15, .065, .065, 1.51-.17*j, black, .17+.31*j)
                    m.beam(wall.pt(x, 1.66, .17), wall.pt(x, 1.15, 1.1), .05, black)
        else:
            box(s, base, width+.08, .48, .19, iron)
        if m.detail:
            for sign in (-1, 1):
                box(s+sign*(width/2-.09), base+.2, .12, .25, 4.84-base, iron, .115)
            if not door:
                for j in range(3):
                    box(s, .18+j*.13, width-.12, .26, .065, black, .05)

        # Paired second-storey punches beneath a single dressed stone lintel.
        box(s, 9.02, step-.76, .22, .38, stone, .035)
        if m.detail:
            box(s, 9.4, step-.65, .28, .075, clay)
        for sign in (-1, 1):
            x = s+sign*.99
            box(x, 6.27, 1.32, .18, 2.75, iron, .022)
            panel(x, 6.37, 1.13, 2.55, room_window("627181", *wall.pt(x, 6.37)), .13)
            panel(x, 7.6, 1.15, .09, iron, .15)

        # Three stacked triplets inside giant piers.
        span = step-1.03
        for level in range(3):
            sill = 10.08 + 3.78*level
            box(s, sill, span, .2, 2.94, iron, .046)
            for j in (-1, 0, 1):
                x = s+j*span/3
                tint = ("546775", "627586", "536579")[(level+i+j)%3]
                panel(x, sill+.13, span/3-.16, 2.64,
                      room_window(tint, *wall.pt(x, sill)), .166)
                if m.detail:
                    panel(x, sill+1.42, span/3-.14, .085, iron, .19)
                    if j != 1:
                        box(x+span/6, sill+.11, .094, .22, 2.67, black, .105)
            box(s, sill+2.94, span+.04, .39, .17, iron, .06)
            if m.detail:
                box(s, sill-.04, span+.08, .43, .13, iron, .07)
                box(s, sill+3.11, span+.12, .47, .075, stone, .05)

    for i in range(4):
        x = .56+i*step
        box(x, 10.21, 1, .34, 10.24, buff)
        box(x, 20.45, 1.08, .48, .92, clay)
        if m.detail:
            for z in (20.49, 21.18):
                box(x, z, 1.11, .58, .11, stone)
            for j in (-1, 0, 1):
                box(x+j*.32, 20.71, .18, .19, .36, stone, .23)

    # Recessed round heads framed by a continuous terra-cotta arcade.
    pitch = (L-.64)/9
    for j in range(9):
        x = .32+(j+.5)*pitch
        n = 10 if m.detail else 5
        wall.arch(x, 22.47, pitch-.02, 2.44, clay, .078, n)
        wall.arch(x, 22.47, 1.17, 2.11, iron, .11, n)
        wall.arch(x, 22.54, .94, 1.89, room_window("525f6d", *wall.pt(x, 22.54)), .14, n)
        if m.detail:
            panel(x, 23.79, .94, .08, iron, .17)
            box(x+pitch/2, 23.68, .43, .36, .17, stone, .05)

    if wooster:
        for j in range(9):
            box(.55+1.25*j, 0, .075, .075, 1.21, iron, .71)
        for z in ((.29, .59, .89, 1.18) if m.detail else (1.18,)):
            box(5.55, z, 10.06, .065, .065, black, .71)


def build(m):
    # The low southeast return is at the bottom of a service well.
    a, b, c = (5.314, -8.397), (5.284, -3.733), (8.457, -3.696)
    ring = [SW, (-7.255, -7.695), (-7.255, -8.388), a, b, c,
            (8.418, 6.984), (7.847, 6.984), NE, NW]
    m.prism(ring, 0, 25.6, buff, cap="948880")
    m.prism([a, (8.434, -8.394), c, b], 0, 14.4, stone, cap="625852")
    front(m, m.wall(NW, SW), True)
    front(m, m.wall(NE, NW), False)
    for x, y, w, d, top in [(-.012, -5.44, 4.76, 4.64, 28.7),
                             (6.68, 5.34, 3.45, 3.24, 28.9)]:
        m.box(x, y, 25.6, w, d, top-25.84, brick("937562"))
        m.box(x, y, top-.24, w+.03, d+.04, .21 if m.detail else .24, "beb5a8")
        if m.detail:
            m.box(x, y, top-.1, w-.36, d-.36, .10, "988b80")
            for j in range(5):
                m.box(x-w/2, y, 26.41+j*.16, .14, 1.48, .097, iron)
    for x, y, w, d in [(1.4, -.82, 2.09, 3.36), (6.46, .37, 1.62, 4.35)]:
        m.box(x, y, 25.6, w, d, .58, "665954")
        m.box(x, y, 26.18, w-.17, d-.17, .24, glass("56646a"))
        if m.detail:
            for j in range(1, 6):
                m.box(x, y+d*(j/6-.5), 26.36, w-.1, .075, .09, iron)
    for x, y in [(-4.2, -5.8), (-2, 4), (2.6, 5), (4, -2)]:
        m.column(x, y, 25.6, .18, .54, "bfb7a8", 6)
        if m.detail:
            m.column(x, y, 26.14, .24, .09, iron, 8)
