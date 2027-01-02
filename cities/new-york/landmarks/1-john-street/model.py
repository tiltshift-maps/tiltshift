"""One John Street, from John Street Park."""
from math import radians
from art import brick, metal, glass, clear_glass, room_window, rectangle

PLACE = dict(name="One John Street", group="building", at=[-73.98783365, 40.70462347],
             replace=[[0, 0, 4, 4]], view=[0, 0, 21, 18.64, 64, 147])

# SW first, counterclockwise. Preserve the nonparallel survey lines.
PLAN = [(-19.967, -10.254), (18.941, -12.234), (19.843, 10.356), (-18.907, 12.168)]
EDGE = metal("292b30")
STONE = "c6bfb2"
ROOF = 39.9


def apartments(m):
    m.prism(PLAN, 4.35, ROOF, brick("ae9c90"), cap="d7d0bf")
    m.cap(PLAN[::-1], 4.35, "92694c")
    for face, wall in enumerate(m.walls(PLAN)):
        count = (19, 11, 19, 11)[face]
        pitch = (wall.length - .52) / count
        for i in range(11):
            # The sash becomes both narrower and shorter toward the sky.
            width, height = 1.82 - .065*i, 2.91 - .055*i
            z = 4.46 + 3.2*i + (3.2-height)/2
            for j in range(count):
                s = .26 + pitch*(j+.5)
                tone = ("557684", "456471", "70909a", "557684", "496876")[
                    (j*j + i*3 + face + i*j//3) % 5]
                pane = room_window(tone, *wall.pt(s, z))
                if m.detail:
                    wall.box(s, z, width, .175, height, EDGE, .075)
                else:
                    # Keep the front face of the liner, dropping only its returns.
                    wall.panel(s, z, width, height, EDGE, .1625)
                wall.panel(s, z+.085, width-.15, height-.17, pane, .175)


def arcade(m):
    # The glass line is set further back on the two park frontages.
    lobby = [(-17.2, -9.4), (18.1, -11.1), (18.85, 8.1), (-16.3, 9.75)]
    m.prism(lobby, 0, 4.35, EDGE, cap=False)
    for k, wall in enumerate(m.walls(lobby)):
        n = (20, 10, 20, 10)[k]
        step = wall.length/n
        for j in range(n):
            s = step*(j+.5)
            door = (k == 0 and j in (9, 10)) or (k == 3 and j == 5)
            if k == 0 and j >= 16:
                wall.panel(s, .15, step-.08, 4, metal("535454"))
                if m.detail:
                    for r in range(15):
                        wall.panel(s, .4+r*.24, step-.15, .065, EDGE, .07)
                continue
            tint = room_window("51717a", *wall.pt(s, .4))
            wall.panel(s, .14, step-.09, 4.06, tint)
            if door:
                wall.box(s, .04, step-.025, .13, 2.97, metal("987754"), .055)
                wall.panel(s, .18, step-.22, 2.68, glass("39505a"), .14)
                if m.detail:
                    wall.box(s+(.55 if j == 9 else -.55), .85, .055, .16, 1.26, STONE, .19)
            elif m.detail:
                wall.panel(s, 2.96, step-.09, .06, EDGE, .07)
        if k == 0:
            wall.box(wall.length/2, 3.09, 5.2, 1.14, .14, EDGE, .54)
    for k, wall in enumerate(m.walls(PLAN)):
        for s in ([1, 4.2, 8.2, 14.3, 20.4, 26.5, 32.6, 37.7] if k%2 == 0
                  else [6.1, 12.1, 18.1]):
            m.column(*wall.xy(s, -.6), 0, .34, 4.35, STONE, 12 if m.detail else 7, cap=False)


def terrace(m):
    # Roof furniture follows the mean long axis.
    a = radians(-2.8)
    def xy(x, y):
        return .9988*x+.04885*y, .9988*y-.04885*x

    def block(x, y, z, w, d, h, paint):
        m.box(*xy(x, y), z, w, d, h, paint, a, bottom=False)

    for wall in m.walls(rectangle(0, 0, 38.2, 21.9, a)):
        wall.panel(wall.length/2, ROOF, wall.length, 1.1, clear_glass("85999f"), 0)
        if m.detail:
            for i in range(round(wall.length/2)):
                wall.panel(wall.length*i/round(wall.length/2), ROOF, .045, 1.1, EDGE, .03)
    for x in (-13, -5, 0, 7, 13):
        block(x, 6.3, ROOF, .18, 8.8, 1.85, "837d76")
    for x in (-16, -9, -2.5, 3.5, 10, 16):
        block(x, 8, ROOF, 3, 1, .46, "a88869")
        if m.detail:
            block(x, 8, 40.36, 2.85, .9, .26, "738254")
    # Recessed terrace rooms, projecting canopy and screened mechanical floor.
    block(1, -.8, ROOF, 24, 4.3, 2.65, glass("465660"))
    block(1, -.8, 42.55, 25, 5, .22, EDGE)
    block(1.6, -5, ROOF, 13.2, 9, 6.95, "898990")
    block(11, -5, ROOF, 5.55, 8.8, 4.2, "aaa8a5")
    for y in (-6.9, -3.1):
        x0, y0 = xy(11, y)
        n = 16 if m.detail else 8
        m.column(x0, y0, 44.1, 1.62, 3.75, "ae8567", n, cap=False)
        m.column(x0, y0, 47.85, 1.74, 1.22, "845741", n, upper=.06)
        if m.detail:
            for z in (44.35, 45.32, 46.29, 47.55):
                m.column(x0, y0, z, 1.65, .075, EDGE, n)
    for j in range(5):
        y = -8.4 + j*1.7
        block(1.6, y, 46.85, 11.8, 1.26, .84, "c7c5be")
        if m.detail:
            for i in range(10):
                m.column(*xy(-3.6+i*1.15, y), 47.69, .44, .085, EDGE, 8)
    for x in (-4.05, -3.2):
        m.column(*xy(x, -9.7), ROOF, .27, 6.45, metal("c9c4bb"), 8)
    for j in range(4):
        block(16.25, -8+j*2.45, ROOF, 2, 1.4, 1, "9c9186")
    if m.detail:
        for wall in m.walls(rectangle(*xy(1.6, -5), 13.2, 9, a)):
            for j in range(7):
                wall.panel(wall.length/2, 43.85+j*.205, 3.3, .14, EDGE, .04)


def build(m):
    arcade(m)
    apartments(m)
    terrace(m)
