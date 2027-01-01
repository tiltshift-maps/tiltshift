"""Five Over Ten, residential entry on West 27th, gallery on Tenth."""
from art import brick, glass, metal, room_window

PLACE = dict(name="Five Over Ten Condominium", group="building",
             at=[-74.0025606, 40.75044577], angle=-28.548,
             replace=[[0, 0, 2, 2]], view=[0, 0, 11, 19.85, 59, -4])

IRON = metal("353638")
STONE = "c49e80"
SASH = "332e2e"
ROOF = "ded8ca"


def build(m):
    # Local x runs along 27th towards Tenth. One straight shared back wall.
    plan = [(-13.958, -3.723), (13.956, -3.723),
            (13.958, 3.723), (-13.956, 3.723)]
    street, ave, back, west = m.walls(plan)
    m.prism(plan, 0, 4.28, "e4dfd4", cap=False)
    m.prism(plan, 4.28, 21.95, brick("a56c56"), cap=ROOF)
    back.panel(13.95, 17.7, 27.9, 4.25, brick("825344"))
    for wall, length in [(street, 27.91), (ave, 7.44), (west, 7.44)]:
        for z, h, color in [(0, .27, "898884"), (4.19, .15, "b5a694"),
                            (7.52, .16, "884d3d"), (7.68, .10, STONE),
                            (17.73, .19, "905442"), (17.92, .1, STONE),
                            (21.29, .12, "874a3e")]:
            wall.box(length/2, z, length, .14, h, color, .035)
        if m.detail:
            for i in range(int(length/.32)):
                wall.panel(.16+i*.32, 7.36, .14, .16, "6c453a", .07)

    def opening(wall, s, z, width, height, arch=False):
        pane = room_window("52707c", *wall.pt(s, z))
        wall.panel(s, z, width, height, SASH, .055)
        wall.panel(s, z+.09, width-.17, height-.18, pane, .09)
        if m.detail:
            wall.panel(s, z+height*.47, width-.09, .085, SASH, .13)
            wall.box(s, z-.08, width+.19, .21, .1, STONE, .055)
            if arch:
                for j in range(-2, 3):
                    wall.panel(s+j*width/5, z+height-.01, width/5, .21-.034*j*j,
                               "784233", .08)
            else:
                wall.panel(s, z+height, width+.1, .14, "be8d70", .07)

    for floor in range(5):
        z = 4.92+3.42*floor
        for i, s in enumerate([1.87, 5.13, 8.35, 11.46, 14.52, 17.61, 20.91, 25.38]):
            opening(street, s, z, 1.15, 2.23, floor == 4)
            if m.detail and (floor, i) in [(3, 1), (2, 5), (3, 7), (4, 1), (2, 2)]:
                street.box(s, z+.05, .9, .52, .46, "b6afa0", .32)
                street.panel(s, z+.13, .71, .28, "6a6860", .61)
        for s in [1.12, 2.88, 4.56, 6.32]:
            opening(ave, s, z, 1.06, 2.22, floor == 4)
        for s in [1.65, 3.72, 5.79]:
            opening(west, s, z, 1.25, 2.2)

        # Iron balconies and descending flights on the narrow avenue end.
        deck = z-.55
        ave.box(3.72, deck, 4.55, 1.17, .13, IRON, .62)
        ave.box(3.72, deck+1.03, 4.55, .08, .09, IRON, 1.17)
        for j in range(17 if m.detail else 5):
            ave.box(1.49+4.46*j/(16 if m.detail else 4), deck+.12,
                    .05, .06, .93, IRON, 1.17)
        for s in [1.5, 5.94]:
            ave.box(s, deck+1.03, .07, 1.14, .09, IRON, .61)
        if floor:
            for out in [.32, 1.03]:
                m.beam(ave.pt(2.28, deck-3.3, out), ave.pt(5.16, deck+.1, out), .085, IRON, 4)
            if m.detail:
                for j in range(13):
                    ave.box(2.36+j*.22, deck-3.23+j*.26, .26, .75, .066, IRON, .67)

    # Opaque gallery glazing, separate service grille and deep residential portal.
    ave.panel(3.72, .04, 6.97, 3.94, SASH, .06)
    for i, (x, w) in enumerate([(1, 1.11), (2.53, 1.78), (4.38, 1.78), (6.23, 1.78)]):
        ave.panel(x, .14, w, 3.68, glass("62808a" if not i else "afc2c1"), .11)
    street.box(13.55, .02, 2.42, .22, 3.84, "988e82", .08)
    street.panel(13.55, .04, 2.04, 3.53, SASH, .23)
    street.panel(13.55, .12, 1.46, 2.77, glass("39484c"), .27)
    street.box(13.55, 3.79, 2.67, .51, .15, STONE, .22)
    street.panel(17, .02, 1.64, 3.78, "b8b5aa", .07)
    if m.detail:
        for j in range(16):
            street.panel(17, .2+.22*j, 1.62, .055, "898783", .12)
        street.box(14.03, 1.14, .07, .14, .52, STONE, .31)
    for s in [1.8, 4.8, 7.65, 10.45]:
        opening(street, s, 1.18, 1.37, 2.33)

    # Pale membrane with roof hatches, west bulkhead, stacks and a perimeter rail.
    for wall in (street, ave, back, west):
        length = wall.length
        wall.box(length/2, 21.95, length, .22, .29, "965947", -.12)
        wall.box(length/2, 22.97, length, .065, .07, IRON, -.16)
        n = round(length/2.25)
        for j in range(n):
            wall.box(.16+j*(length-.32)/n, 22.24, .06, .06, .76, IRON, -.16)
    m.box(-12.1, 1.68, 21.95, 2.64, 2.53, 1.84, "b5a99a", top="777878")
    m.box(-12.1, 1.68, 23.79, 2.82, 2.71, .09, "ede6da")
    m.box(-12.1, 1.68, 23.88, 2.31, 2.2, .07, "565862")
    m.box(-12.1, .37, 21.96, 1.07, .12, 1.62, "665e54")
    for x in [-7.6, -4.1, -.3, 3.55, 7.27]:
        m.box(x, 2.02, 21.95, 1.72, 1.16, .33, "b5ad9d", top="faf3df")
    for x, y in [(-6.6, -2.48), (8.3, -1.34)]:
        m.box(x, y, 21.95, 2.23, 1.46, .69, "c5bfb1", top="fff9ed")
        if m.detail:
            m.box(x, y, 22.64, 1.83, 1.12, .08, "9faaa7")
    for x in [-3.35, 1.46, 6.08]:
        m.column(x, -.4, 21.95, .13, 1, IRON, 6)
