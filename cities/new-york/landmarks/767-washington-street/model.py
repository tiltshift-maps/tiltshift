"""Washington at West Twelfth, as documented before renovation."""
from art import brick, glass, metal, room_window, standing_seam

PLACE = dict(name="767 Washington Street", at=[-74.00798077, 40.73745111],
             group="building", angle=0, frame=320, view=[-3, 1, 6, 20.7, 61, 128],
             replace=[[0, 0, 2, 2]])

red = brick("a35641")
stone = "665951"
enamel = "f6edda"
iron = metal("393537")
steel = metal("b6b3a8")


def build(m):
    sw, se = (-9.53, -2.88), (9.35, -2.99)
    ne, nw = (9.39, 2.90), (-9.21, 3.01)
    a, b = (5.09, -2.965), (5.09, 2.925)
    front, side, back = m.wall(nw, sw), m.wall(b, nw), m.wall(a, b)
    wing = m.wall(ne, b)
    eave = 10.25
    m.prism([sw, a, b, nw], 0, eave, red, cap=False)
    m.prism([a, se, ne, b], 0, 3.8, brick("964839"), cap="726965")

    # Gable ends and two slates of pitched roof behind the white gutters.
    south = (-2.23, -2.922, 12.7)
    north = (-2.06, 2.968, 12.7)
    m.tri((*b, eave), (*nw, eave), north, red)
    m.tri((*sw, eave), (*a, eave), south, red)
    roof = standing_seam("655e5b")
    m.quad((*sw, eave), south, north, (*nw, eave), roof)
    m.quad(south, (*a, eave), (*b, eave), north, roof)
    for wall in (front, back):
        wall.box(2.94, 10.06, 5.89, .23, .19, enamel, .056)
        if m.detail:
            wall.box(2.94, 9.97, 5.85, .14, .09, stone, .055)
    for p, q in ((nw, north), (b, north)):
        m.beam((*p, 10.28), q, .085, stone, 6)
    m.box(.68, -2.38, 11.25, .88, .61, 1.55, red)
    m.box(.68, -2.38, 12.8, .98, .71, .14, stone)
    wing.box(2.15, 3.75, 4.3, .21, .15, stone)
    m.box(7.24, -2.81, 3.77, 4.19, .18, .26, red)
    m.box(9.25, -.02, 3.76, .19, 5.78, .24, red)

    def sash(wall, s, z, h, door=False):
        w = 1.02
        wall.box(s, z, w, .082, h, enamel, .018)
        wall.panel(s, z+.085, w-.14, h-.17,
                   room_window("415561", *wall.pt(s, z)), .081)
        wall.box(s, z+h, 1.22, .13, .205, stone, .025)
        wall.box(s, z-.106, 1.14, .21, .106, stone, .055)
        wall.panel(s, z+h/2-.03, .91, .06, enamel, .108)
        if m.detail:
            for dx in (-.15, .15):
                wall.panel(s+dx, z+.07, .029, h-.14, enamel, .121)
            for f in (.265, .735):
                wall.panel(s, z+f*h, .9, .028, enamel, .111)
        if door:
            wall.box(s, z-.14, 1.28, .38, .09, iron, .14)
            wall.box(s, z+.84, 1.22, .065, .06, iron, .28)
            for i in range(9):
                wall.box(s+(i-4)*.145, z-.062, .036, .045, .92, iron, .28)

    for z, h in ((4.18, 2.02), (7.72, 1.63)):
        for wall in (front, back):
            for s in (1.03, 2.95, 4.83):
                sash(wall, s, z, h)
        for s in (1.25, 7.15, 13.12):
            door = s == 7.15 and z > 7
            sash(side, s, z-.32 if door else z, h+.32 if door else h, door)
    sash(side, 7.15, 10.36, 1.6)

    # Fluted steel shopfront with a glazed left door and a missing fascia panel.
    front.box(2.94, 0, 5.84, .17, 3.05, steel, .055)
    front.box(1.91, 3.05, 3.82, .22, .79, metal("c1bdb3"), .055)
    front.panel(4.84, 3.07, 1.93, .73, "b49886", .035)
    for s in (1.03, 2.95, 4.83):
        front.panel(s, .3 if s < 2 else .77, 1.43,
                    2.61 if s < 2 else 2.14, glass("34434a"), .165)
        front.panel(s, 2.46, 1.48, .085, steel, .19)
        if m.detail:
            for dx in (-.705, .705):
                front.panel(s+dx, .27, .045, 2.67, iron, .21)
    front.box(1.03, 0, 1.56, .54, .21, "938679", .24)
    front.panel(1.42, .32, .105, 2.16, steel, .213)
    if m.detail:
        for c in (.16, 1.99, 3.89, 5.72):
            for i in range(-2, 3):
                front.box(c+i*.056, .025, .026, .068, 2.99, metal("938f85"), .15)
        front.box(1.28, .97, .041, .085, .47, steel, .196)

    # Twelfth Street residential entrance, paired service doors and rolled canopy.
    side.box(1.19, 0, 1.48, .23, 3.33, iron, .059)
    side.panel(1.19, .36, 1.12, 2.37, "493732", .2)
    side.panel(1.19, 2.81, 1.14, .32, glass("28353b"), .2)
    side.box(1.19, 3.3, 1.78, .44, .17, iron, .14)
    side.box(1.19, 0, 1.75, .93, .19, stone, .44)
    side.box(1.19, .19, 1.66, .65, .16, stone, .31)
    side.box(7.86, .08, 1.68, .135, 2.29, "5a3f35", .035)
    for s in (7.48, 8.24):
        side.panel(s, .42, .64, 1.78, glass("33454b"), .13)
    side.box(8.08, 3.22, 11.78, .22, .16, metal("34394a"), .086)
    for s in (2.32, 6.15, 10.02, 13.84):
        side.box(s, 2.68, .069, .115, .54, stone, .08)
    for s in (.78, 3.55):
        wing.box(s, 1.04, 1.24, .092, 1.62, metal("514847"), .023)
    wing.box(2.14, 0, 1.05, .125, 2.71, iron, .041)
    if m.detail:
        for i in range(6):
            wing.panel(.78, 1.67+i*.075, .54, .036, steel, .09)
        for s in (.17, 14.16):
            side.box(s, 3.58, .105, .142, 6.69, enamel, .05)
        side.box(7.16, 3.51, 14.09, .135, .092, enamel, .049)
        for s in (.87, 1.51):
            for z in (.56, 1.62):
                side.panel(s, z, .42, .9, iron, .23)
