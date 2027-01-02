"""The white-corniced house in the row facing the seminary."""
from art import brick, metal, glass, room_window

PLACE = dict(name="Anthony Perkins House · 467 West 21st Street",
             at=[-74.00461512, 40.74641075], angle=-28.97, group="building",
             replace=[[0, 0, 2, 2]], view=[0, -7.55, 6.0, 21.05, 58, -13], frame=360)

F = -7.705
iron = metal("313635")
sash = "e8e4d6"
stone = "89746a"
cream = "e2dcc5"
clay = brick("b65f49")
roof = "544e4e"


def build(m):
    box = m.box
    west, east, split = -3.095, 3.264, 2.89
    front = [(west, F), (east, F), (east, split), (west, split)]
    back = [(west, split), (east, split), (east, 6.61), (1.222, 6.61),
            (.344, 8.34), (west, 8.334)]
    m.prism(front, 0, 1.84, "897269", cap=False)
    m.prism(front, 1.84, 11.18, clay, cap=roof)
    m.prism(back, 0, 9.18, brick("955843"), cap=roof)
    # Close only the registration seam up to the generated eastern wall.
    for y0, y1, h in [(F+.09, split, 10.98), (split, 6.59, 9.07)]:
        m.prism([(east, y0), (3.813, y0), (3.813, y1), (east, y1)],
                0, h, brick("8d5041"), cap=roof)

    for ring, z, skip in [(front, 11.18, 0), (back, 9.18, 0)]:
        for i, (p, q) in enumerate(zip(ring, ring[1:]+ring[:1])):
            if i != skip:
                wall = m.wall(p, q)
                wall.box(wall.length/2, z, wall.length, .14, .22, "a29080", out=-.07)

    # Two low glazed roof lights, vent stack and a slatted rear roof.
    for x, y, w, d in [(-1.65, -3.8, 1.12, 2.5), (1.68, -2.5, .82, 1.46)]:
        box(x, y, 11.18, w, d, .16, metal("aca89d"))
        box(x, y, 11.34, w-.15, d-.16, .045, glass("83949a"))
        if m.detail:
            for t in [-.22, 0, .22]:
                box(x, y+t*d, 11.38, w-.1, .054, .04, cream)
    box(2.77, -5.94, 11.18, .62, 1.05, .83, clay)
    box(2.77, -5.94, 12.01, .74, 1.16, .12, stone)
    for y in [-6.16, -5.73]:
        m.column(2.77, y, 12.13, .135, .24, metal("706765"), 8)
    box(.05, .93, 11.18, 5.59, 3.04, .055, "75635a")
    if m.detail:
        for i in range(13):
            box(.05, -.49+i*.23, 11.235, 5.57, .04, .018, roof)

    def face(x, z, w, h, depth, color, start=0):
        box(x, F-start-depth/2, z, w, depth, h, color)

    def panel(x, z, w, h, out, color):
        y = F-out
        m.quad((x-w/2, y, z), (x+w/2, y, z),
               (x+w/2, y, z+h), (x-w/2, y, z+h), color)

    face(.085, 1.62, 6.36, .24, .105, "99857c")
    for z, h, depth, color in [(10.69, .1, .16, cream), (10.79, .38, .12, "baaf96"),
                               (11.17, .11, .49, cream), (11.28, .12, .56, sash)]:
        face(.085, z, 6.36, h, depth, color)
    for x in [-2.9, -1.47, -.54, .73, 1.66, 3.05]:
        face(x, 10.8, .15, .37, .23, cream, .12)
        if m.detail:
            face(x, 11.03, .19, .14, .13, sash, .35)
            face(x, 10.82, .18, .08, .047, "cec6ad", .35)

    def guard(x, z, h, count):
        for dz in [0, h]:
            face(x, z+dz, .99, .044, .065, iron, .18)
        if m.detail and h > .5:
            for dx in [-.345, -.115, .115, .345]:
                cx = x+dx
                for cz in [z+.19, z+h-.15]:
                    m.rail([(cx+u, F-.223, cz+v) for u, v in
                            [(-.11, 0), (-.08, .09), (0, .125), (.08, .09), (.11, 0),
                             (.08, -.09), (0, -.125), (-.08, -.09)]], .014, iron, 4, True)
        for i in range(count):
            face(x-.46+.92*i/(count-1), z+.044, .029, h-.044,
                 .16 if i in (0, count-1) else .034, iron,
                 .056 if i in (0, count-1) else .19)

    for floor, (z, h) in enumerate([(.32, 1.12), (2.01, 2.86), (5.96, 1.87), (8.91, 1.41)]):
        for bay, x in enumerate([-2.12, .045, 2.21]):
            if bay == 2 and floor < 2:
                continue
            face(x, z, 1.06, h, .065, sash)
            panel(x, z+.075, .91, h-.15, .078, room_window("45555c", x, F-.078, z))
            face(x, z-.105, 1.24, .105, .18, stone)
            if floor:
                m.prism([(x-.63, F-.145), (x+.63, F-.145), (x+.63, F), (x-.63, F)],
                        z+h, z+h+.19, stone,
                        roof=[(x-.69, F-.145), (x+.69, F-.145), (x+.69, F), (x-.69, F)])
            bars = 4 if floor == 1 else 2
            for j in range(1, bars):
                panel(x, z+j*h/bars-.028, .94, .056, .096, sash)
            if m.detail:
                for side in [-1, 1]:
                    face(x+side*.49, z+.035, .054, h-.07, .047, cream, .065)
                panel(x, z+.06, .054, h-.12, .112, sash)
                if floor == 0:
                    for j in range(6):
                        face(x-.4+.16*j, z, .026, h, .03, iron, .115)
            if floor == 1 or (m.detail and floor > 1 and bay < 2):
                guard(x, z, .74 if floor == 1 else .3, 9 if m.detail else 4)
    for z in (1.97, 5.48, 8.45):
        face(-1.02, z, .43, .115, .036, iron)

    # Transomed, panelled oak double doors and stepped hood.
    face(2.21, 1.86, 1.38, 3.27, .115, cream)
    panel(2.21, 4.51, 1.13, .48, .13, glass("3e3834"))
    panel(2.21, 4.51, .042, .48, .15, stone)
    for x in [1.92, 2.5]:
        face(x, 1.86, .564, 2.52, .049, "a46430", .115)
        for z, h in [(1.99, .72), (2.84, 1.4)]:
            panel(x, z, .425, h, .18, "683a22")
            panel(x, z+.05, .333, h-.1, .197, "bc7c40")
        if m.detail:
            face(x, 2.76, .16, .055, .06, metal("d6ab68"), .16)
    for x in (1.42, 3):
        face(x, 4.76, .19, .37, .24, stone)
        face(x, 4.99, .215, .14, .11, "b49983", .24)
    face(2.21, 5.13, 1.82, .13, .39, stone)
    face(2.21, 5.26, 1.96, .09, .46, "ae9381")

    face(2.21, 0, 1.8, 1.86, .95, stone)
    for i in range(9):
        h = 1.674-.186*i
        face(2.21, 0, 1.8, h, .29, "886d5d", .95+i*.29)
        if m.detail:
            face(2.21, h-.055, 1.82, .055, .045, "b79983", 1.24+i*.29)
    for x in [1.39, 3.03]:
        for i in range(10):
            if m.detail or i % 3 == 0:
                box(x, F-.95-i*.29, 1.82-i*.186, .055, .055, .925, iron)
        for z in ([2.37, 2.73] if m.detail else [2.73]):
            m.beam((x, F-.95, z), (x, F-3.56, z-1.674), .045, iron, 6)
            m.beam((x, F-.1, z), (x, F-.95, z), .045, iron, 6)
        box(x, F-3.56, 0, .116, .116, 1.14, iron)
        m.column(x, F-3.56, 1.14, .09, .12, iron, 8, upper=.03)

    # Garden side openings are interpretive.
    for x, y in [(-2.15, 8.336), (-.56, 8.338), (2.25, 6.61)]:
        for z in [.62, 3.62, 6.63]:
            box(x, y+.038, z, 1.07, .09, 1.93, "b4a794")
            box(x, y+.1, z+.075, .93, .04, 1.78, room_window("44525a", x, y, z))
            box(x, y+.08, z-.09, 1.2, .2, .09, stone)
            if m.detail:
                box(x, y+.135, z+.98, .97, .04, .06, cream)
                box(x, y+.135, z+.07, .055, .03, 1.8, cream)
