"""The Margarita, viewed from Waverly Place."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="The Margarita — 117 Waverly Place", group="building",
             at=[-73.99920384, 40.7327566], angle=-32.783881,
             replace=[[0, 0, 2, 2]], frame=350, view=[0, -10, 9.5, 20.55, 49, 23])

F = -12.9685
PLAN = [(-4.1414, F), (4.0948, F), (4.0937, 1.0208), (2.7052, 1.0208),
        (2.7046, 7.5379), (4.0932, 7.538), (4.0926, 13.732),
        (-4.1436, 13.732), (-4.1432, 8.3753), (-2.3952, 6.0897),
        (-2.3948, 1.0208), (-4.1425, 1.0208)]
IRON = metal("383338")
BRONZE = metal("684a42")
STONE = "c49b84"
LIP = "e1bca2"
RED = brick("bd6651")
DECK = 18.02


def distant_sash(m, wall, s, z, w, h, pane, depth=0):
    # A bevel connecting the glass to the wall replaces solid casings.
    def ring(r, d):
        return [wall.pt(s+x*(w/2-r), z+y, depth+d)
                for x, y in [(-1, r), (1, r), (1, h-r), (-1, h-r)]]
    outer, inner = ring(0, 0), ring(.08, .075)
    m.quad(*inner, pane)
    for i in range(4):
        m.quad(outer[i-1], outer[i], inner[i], inner[i-1], IRON)


def build(m):
    m.prism(PLAN, 0, DECK, brick("966050"), cap="d4cec1")
    # Project the middle pair of bays, with narrow returns to the outer fields.
    def face(x, z, w, h, paint, out, back=-.02):
        m.box(x, F-(out+back)/2, z, w, out-back, h, paint)

    for x, width, relief in [(-3.125, 2.03, .045), (-.025, 4.17, .18), (3.075, 2.03, .045)]:
        face(x, 0, width, 1, brick("793e35"), relief)
        face(x, 1, width, 4.03, ashlar("bd9786"), relief)
        face(x, 5.03, width, 12.25, RED, relief)
        for sill in (5.03, 8.24, 11.45, 14.66):
            if sill > 6:
                face(x, sill-.1, width, .13, STONE, relief+.115)
            face(x, sill+2.17, width, .24, STONE, relief+.065)
            face(x, sill+2.41, width, .078, BRONZE, relief+.115)
            if m.detail:
                face(x, sill+2.488, width, .06, LIP, relief+.09)
                face(x, sill-.17, width, .07, BRONZE, relief+.06)
    for x in (-2.23, 2.18):
        for z, h, paint in [(1, 4.03, STONE), (5.03, 12.18, RED)]:
            face(x, z, .24, h, paint, .11, .02)

    for level, sill in enumerate((2.02, 5.03, 8.24, 11.45, 14.66)):
        for bay, x in enumerate((-2.97, -.94, .89, 2.92)):
            inner = bay in (1, 2)
            if not level and inner:
                continue
            d = .18 if inner else .045
            w, h = (1.16, 2.17) if level else (1.24, 2.22)
            pane = room_window(("49616a", "556d77", "384d56")[(bay+level)%3], x, F, sill)
            if m.detail:
                face(x, sill, w, h, IRON, d+.055, d-.015)
                face(x, sill+.08, w-.16, h-.16, pane, d+.079, d+.04)
                face(x, sill+h*.5, w-.1, .069, IRON, d+.109, d+.05)
            else:
                distant_sash(m, m.wall((0, F), (1, F)), x, sill, w, h, pane, d)
            if level < 2:
                face(x, sill-.145, w+.22, .145, STONE, d+.18)
            if m.detail:
                for side in (-1, 1):
                    face(x+side*(w/2-.035), sill, .07, h, BRONZE, d+.095, d+.045)
                if (level, bay) in ((0, 3), (0, 0), (3, 1), (4, 2)):
                    face(x, sill+.1, .72, .42, metal("cdc6b6"), d+.46, d+.065)
                    for j in range(4):
                        face(x, sill+.17+j*.075, .55, .035, IRON, d+.48, d+.44)

    # Shadowed transom and door, stone treads with a splayed bottom step.
    face(-.025, 1.32, 1.57, 2.85, "372729", .22, .15)
    face(-.025, 1.61, 1.25, 1.97, glass("273538"), .245, .21)
    face(-.025, 3.71, 1.37, .36, glass("465555"), .245, .21)
    if m.detail:
        face(-.025, 1.57, .066, 2.04, BRONZE, .27, .23)
        face(.43, 2.14, .055, .43, metal("cea164"), .31, .22)
    for i in range(8):
        end = 2.99-.31*i
        face(-.025, .17*i, 3.12 if i == 0 else 2.78, .17, STONE, end)
        if m.detail:
            face(-.025, .17*i+.125, 3.12 if i == 0 else 2.78, .045, LIP, end+.045, end-.025)
    for sign in (-1, 1):
        x = -.025+sign*1.32
        m.beam((x, F-2.84, 1.05), (x, F-.67, 2.24), .05, IRON)
        m.beam((x, F-.67, 2.24), (x, F-.12, 2.24), .05, IRON)
        for i in (range(8) if m.detail else (0, 3, 7)):
            m.box(x, F-2.84+.31*i, .17*i+.15, .063, .063, .92, IRON)
        x = -.025+sign*2.95
        face(x, .12, 1.13, .68, IRON, .095)
        face(x, .21, .98, .5, glass("465154"), .12, .08)
        m.box(x, F-.54, 1.46, 2.24, .06, .07, IRON)
        n = 14 if m.detail else 4
        for j in range(n+1):
            m.box(x-1.08+2.16*j/n, F-.54, 0, .04, .04, 1.47, IRON)

    # Modillions, ribbed corner consoles and a plain raised name tablet.
    for z, h, out, paint in [(17.21, .14, .31, BRONZE), (17.35, .48, .24, "795548"),
                             (17.83, .17, .59, IRON), (18, .15, .66, BRONZE),
                             (18.15, .07, .69, STONE)]:
        face(-.025, z, 8.22, h, paint, out)
    for x in (-3.79, 3.74):
        face(x, 17.12, .62, .71, BRONZE, .51)
        if m.detail:
            for i in range(-2, 3):
                face(x+i*.097, 17.19, .04, .54, IRON, .55, .49)
        face(x, 18.22, .57, .21, BRONZE, .5)
        m.wall((x-.28, F-.52), (x+.28, F-.52)).arch(.28, 18.19, .56, .49, BRONZE, 0)
    for x in (-1.79, -1.42, -.21, .16, 1.37, 1.74):
        face(x, 17.37, .17, .46, BRONZE, .48, .22)
        if m.detail:
            face(x, 17.62, .21, .16, STONE, .54, .45)
    if m.detail:
        for i in range(19):
            face(-1.825+i*.2, 17.36, .09, .1, IRON, .33, .22)
    face(-.025, 18.22, 2.33, .49, BRONZE, .59)
    face(-.025, 18.71, 2.49, .093, STONE, .65)

    # Court and garden elevations. Leave both party walls blind.
    for index, bays in [(3, 3), (6, 4), (8, 1), (9, 2)]:
        wall = m.wall(PLAN[index], PLAN[index+1])
        for row in range(5):
            for j in range(bays):
                s = wall.length*(j+.5)/bays
                z = 1.75+3.23*row
                if m.detail:
                    wall.box(s, z, 1.05, .08, 1.9, IRON)
                    wall.box(s, z+.07, .92, .05, 1.76, room_window("53666c", *wall.pt(s,z)), .05)
                else:
                    distant_sash(m, wall, s, z, 1.05, 1.9, room_window("53666c", *wall.pt(s,z)))
                if m.detail:
                    wall.box(s, z+.91, 1, .075, .06, IRON, .075)
                    wall.box(s, z-.11, 1.25, .23, .11, STONE, .06)

    for a, b in zip(PLAN[1:], PLAN[2:]+PLAN[:1]):
        wall = m.wall(a, b)
        wall.box(wall.length/2, DECK, wall.length, .16, .22, "b5a594", -.08)
    m.box(-.51, -3.55, DECK, 1.89, 3.25, 1.61, brick("9c6d57"))
    m.box(-.51, -3.55, DECK+1.61, 2.06, 3.43, .15, "cec4ac")
    if m.detail:
        m.box(-.51, -5.18, DECK, .97, .08, 1.49, BRONZE)
    for x, y in [(-3.74, -7), (3.69, -4), (-3.74, 11.9), (3.68, 9)]:
        m.box(x, y, DECK, .53, 1.07, .83, brick("9b624b"))
        m.box(x, y, DECK+.83, .63, 1.17, .12, STONE)
        if m.detail:
            for shift in (-.27, .27):
                m.column(x, y+shift, DECK+.95, .14, .25, IRON, 8)
    for x, y in [(-.6, -11.9), (.4, 9.3)]:
        m.box(x, y, DECK, 2.06, 1.09, .24, BRONZE)
        m.box(x, y, DECK+.24, 1.89, .95, .08, glass("809194"))
        if m.detail:
            for i in range(-2, 3):
                m.box(x+i*.32, y, DECK+.32, .055, .96, .04, IRON)
