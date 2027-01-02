"""St. John's Terminal. Local +Y follows Washington toward Houston."""
from art import brick, glass, metal, room_window

PLACE = dict(name="St. John’s Terminal", at=[-74.01003188, 40.72819472],
             angle=-8.465, group="building", replace=[[0, 0, 6, 6]],
             view=[0, 5, 31, 17.87, 62, 137])

# NYC outline, merging collinear survey vertices.
BASE = [(9.62, -92.07), (35.98, -92.07), (35.979, 79.712),
        (-43.298, 77.936), (-31.749, -77.111), (9.62, -77.112)]
BLOCK = [(-26, -74), (24, -74), (24, 60), (-31, 60)]
LOFT = [(-22, -69), (20, -69), (20, 54), (-26, 54)]
IRON = metal("49494a")
RIM = metal("a89885")
STONE = "deceb3"
BED = "637840"
DECK = "baa992"


def build(m):
    # Recessed north curtain wall between the two remaining brick returns.
    front = m.wall(BASE[2], BASE[3])
    length = front.length
    podium = BASE[:3] + [front.xy(1), front.xy(1, -6),
                         front.xy(length-1, -6), front.xy(length-1)] + BASE[3:]
    m.prism(podium, 0, 20, brick("d3b58e"), cap=False)
    m.prism(BASE, 20, 21, IRON, DECK, bottom=True)
    for side, wall in enumerate(m.walls(BASE)):
        if side == 2:
            continue
        span = wall.length
        count = [3, 20, 0, 18, 5, 2][side]
        pitch = span/count
        wall.panel(span/2, 0, span, 6.4, IRON, .05)
        wall.panel(span/2, 8.7, span, .34, STONE, .06)
        for i in range(count):
            x = pitch*(i+.5)
            if side == 1 and i < 8:
                wall.panel(x, .1, pitch-.9, 5.6, metal("78746b"), .12)
                if m.detail:
                    for k in range(6):
                        wall.panel(x, 1+k*.76, pitch-1, .09, IRON, .18)
            else:
                wall.panel(x, .4, pitch-1, 5.3, room_window("41505a", *wall.pt(x, 1)), .12)
            for z in (10, 15.3):
                width = pitch*(.54 if i in (0, count-1) else .7)
                wall.panel(x, z, width, 4, room_window("464b50", *wall.pt(x, z)), .08)
                if m.detail:
                    wall.box(x, z-.2, width+.35, .42, .2, STONE, .12)
                    for k in range(1, 6):
                        wall.panel(x+width*(k/6-.5), z, .093, 4, "282c30", .15)
                    for k in (1, 2, 3):
                        wall.panel(x, z+k, width, .093, "292d30", .21)
            if m.detail:
                wall.panel(x, .45, .21, 5.3, IRON, .2)
                wall.panel(x, 4.6, pitch-.95, .18, IRON, .26)

    lobby = m.wall(podium[4], podium[5])
    for i in range(24):
        p = lobby.length/24
        x = (i+.5)*p
        for z, h in ((.5, 6.7), (8.7, 5.4), (14.25, 5.6)):
            lobby.panel(x, z, p-.13, h, room_window("53616a", *lobby.pt(x, z)), .09)
        lobby.panel(x-p/2, .4, .16, 19.5, IRON, .17)
        if m.detail:
            lobby.box(x, 19.36, .35, 6.15, .66, STONE, 3)
    center = lobby.length/2
    lobby.box(center, 0, 11, 1.8, 4, IRON, .82)
    for i in range(6):
        lobby.panel(center+(i-2.5)*1.7, .6, 1.52, 3, glass("6a8187"), 1.79)
    for i in range(4):
        lobby.box(center, i*.18, 15, 1.1, .18, "c3b7a4", 5.2-i*1.1)

    # Ends of the freight tracks and planted breaks in the concrete deck.
    for i in range(7):
        x = center+(i-3)*10.6
        depth = (4.1, 5.4, 4.7, 5.9, 4.7, 5.4, 4.1)[i]
        lobby.box(x, 8, 10.45, depth+.2, .63, STONE, depth/2)
        for j in range(5 if m.detail else 3):
            s = x+(j-2)*2 if m.detail else x+(j-1)*3.6
            lobby.box(s, 7, .65, depth+.1, 1.03, "c9b99f", depth/2)
            if m.detail:
                lobby.panel(s, 7.14, .14, .76, IRON, depth+.12)
        lobby.box(x, 8.62, 7.8, 2, .7+i%3*.32, BED, depth-1.2)

    # Low glass reveal under the suspended six-storey metal frame.
    reveal = [(-24, -72), (22, -72), (22, 58), (-29, 58)]
    m.prism(reveal, 21, 26, glass("39444b"), cap=False)
    m.prism(BLOCK, 26, 56, metal("877f76"), "ded5c2", bottom=True)
    m.prism(LOFT, 56, 65, IRON, BED)
    for k, wall in enumerate(m.walls(BASE)):
        if k in (1, 2, 3):
            for i in range(5):
                wall.box((i+.5)*wall.length/5, 20.98, wall.length/5-2, 2.5,
                         .85+.27*(i%3), BED, -2.1)
    if m.detail:
        # Small crowns grouped behind the low perimeter planting.
        for wall in (front, m.walls(BASE)[1], m.walls(BASE)[3]):
            for i in range(3, int(wall.length)-4, 5):
                if wall.a == BASE[1] and i < 80:
                    continue
                x, y = wall.xy(i, -3.8-(i%4)*.33)
                m.column(x, y, 20.97, .19, 1.65, "695642", 5)
                m.column(x, y, 22.12, .19, .28, "597047", 6, upper=1.24, cap=False)
                m.column(x, y, 22.4, 1.24, 1.15+i%3*.35,
                         ("739051", "587746", "8d994f")[i%3], 6, upper=.65)
        for j in range(7):
            x = center+(j-3)*10.6
            lobby.box(x, 8.6, 3.3, 1.7, 1.7+j%3*.4, "536e3f", 2.9)
    for ring, n, start, step, courses in (
            (reveal, (9, 22), 21, 5, 1), (BLOCK, (12, 32), 26, 5, 6),
            (LOFT, (8, 22), 56, 4.5, 2)):
        for k, wall in enumerate(m.walls(ring)):
            count = n[k%2]
            pitch = (wall.length-1)/count
            long = k%2
            main = ring is BLOCK
            h = step-(.42 if long else 1.28) if main else step-.58
            for row in range(courses):
                z = start+step*row
                for i in range(count):
                    x = .5+(i+.5)*pitch
                    tint = ("81939a", "758992", "8e9ea1", "788a91")[(i*7+row//2+k)%4]
                    wall.panel(x, z+.32, pitch-.13, h, room_window(tint, *wall.pt(x, z)), .07)
                    if m.detail:
                        wall.panel(x, z+.32, .11, h, IRON, .14)
                if main and not long:
                    wall.box(wall.length/2, z-.02, wall.length-.7, .95, .37, RIM, .37)
                    wall.panel(wall.length/2, z+4.06, wall.length-.8, .8, "bfaa95", .12)
                    if m.detail:
                        for j in range(6):
                            wall.box((j+.5)*wall.length/6, z+.34, pitch*1.68, .5,
                                     .3+.12*(j%2), BED, .48)
                if main and long and row%2 == 0:
                    wall.box(wall.length/2, z-.12, wall.length, .58, .5, RIM, .21)
            if main:
                for i in range(0, count+1, 2 if long else count):
                    wall.box(.5+i*pitch, 26, .51, .92, 30, RIM, .36)
                wall.box(wall.length/2, 55.63, wall.length, .72, .44, RIM, .24)
            if m.detail:
                for i in range(1, count):
                    wall.panel(.5+i*pitch, start+.25, .15, step*courses-.58, IRON, .2)

    # Roof garden surrounds a faceted mechanical enclosure with a central recess.
    plant = [(-14, -58), (9, -58), (14, -41), (14, -15), (8, -15),
             (8, -4), (15, -4), (15, 32), (10, 43), (-17, 43)]
    m.prism(plant, 65, 68.9, metal("898882"), "cfcaba")
    for y in (-48, -33, -18, -3, 12, 27, 37):
        m.box(-10, y, 68.88, 6, 8, .42, glass("34495e"))
        if m.detail:
            for i in (-2, 0, 2):
                m.box(-10, y+i, 69.27, 6.05, .1, .09, RIM)
    for y in (-40, 29):
        m.box(2, y, 68.87, 10, 22, 1.22, "ebe6d7")
    m.box(5, 7, 68.88, 11, 18, 1.35, IRON)
    for y in (1, 5, 9, 13):
        m.column(5, y, 70.18, 1.88, .53, "bcb6a9", 10 if m.detail else 6, cap=IRON)
        if m.detail:
            m.column(5, y, 70.7, .48, .01, "cec8bb", 8)
    for y in (-48, -29, -10, 9, 28, 45):
        m.box(-20, y, 64.95, 3, 12, .44, "cbb9a0")
        m.box(17, y, 64.98, 2, 11, .65, glass("364b59"))
    for y in (-60, -44, -28):
        m.box(29.5, y, 20.98, 5, 14, .66, glass("34495e"))
    if m.detail:
        # Duct runs, louver banks and the central roof light.
        for wall in m.walls(plant):
            for i in range(5):
                wall.panel(wall.length/2, 65.5+i*.67, wall.length-.4, .25, IRON, .09)
        for y in (-40, 29):
            for side in (-1, 1):
                m.box(2+side*4.6, y, 70.05, .32, 21.8, .35, RIM)
            for j in (-7, 1, 7):
                m.box(2, y+j, 70.04, 2.1, 2.3, .51, "a59f95")
                m.box(2, y+j, 70.53, 1.45, 1.6, .12, IRON)
        for i in range(6):
            m.box(-4.7, -46+i*14, 68.86, 2.4, 13.9, .81, metal("a6a7a2"))
            m.box(-4.7, -45+i*14, 69.64, 2.55, .41, .24, "e3dbca")
        m.box(1, -10, 68.85, 8.7, 7, .6, RIM)
        m.box(1, -10, 69.42, 8.3, 6.3, .24, glass("91acaf"))
        for i in range(4):
            m.box(-2+2*i, -10, 69.62, .12, 6.4, .23, STONE)
        for j in range(7):
            m.box(-17.8, -49+j*15, 64.97, 1.1, 13, .62, "798645")
        for j in range(5):
            m.box(-11+j*6, 48, 64.97, 5.6, 2, .88, "869254")
        for y in (-60, -44, -28):
            for i in range(-3, 4):
                m.box(29.5, y+2*i, 21.6, 5.1, .12, .14, RIM)
