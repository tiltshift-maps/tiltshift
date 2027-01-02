"""Old Fulton Street. Local +Y runs back toward Water Street."""
from art import brick, glass, metal, room_window

front = -10.009
split = 5.716
back = 10.0086

# The west and east sides lean very slightly to the left.
def edges(y):
    shift = (y-front)*.0005316
    return (-3.31813-shift, y), (3.32877-shift, y)


a, b = edges(front)
c, d = edges(split)
e, f = edges(back)
PLACE = dict(name="7 Old Fulton Street", group="building",
             at=[-73.99382891, 40.70300244], angle=-36.54482,
             view=[0, -6, 7, 20.65, 58, 54],
             replace=[[0, 0, 2, 2]])

stone = "ddcfb5"
iron = metal("393d39")
wood = "885037"
brass = metal("ba9159")


def sash(m, wall, x, z, h, street):
    w = 1.08 if street else .95
    frame = "e7dfcc" if street else "a59884"
    pane = room_window("405465", *wall.pt(x, z))
    wall.panel(x, z, w, h, "44352f", .025)
    wall.panel(x, z+.04, w-.08, h-.08, frame, .05)
    wall.panel(x, z+.11, w-.22, h-.22, pane, .08)
    wall.box(x, z-.105, w+.18, .23, .12, stone, .085)
    wall.box(x, z+h, w+.21, .165, .205, stone, .055)
    if m.detail:
        wall.panel(x, z+h*.49, w-.14, .061, frame, .107)
        wall.panel(x, z+.09, .035, h-.18, frame, .12)
        if street:
            for s in (-1, 1):
                wall.panel(x, z+h*(.5+s*.215), w-.2, .032, frame, .107)
            wall.box(x, z+h+.195, w+.29, .21, .055, "eee1cc", .075)


def shop(m, wall):
    mid = wall.length/2
    wall.panel(mid, .12, 6.17, 3.21, wood, .03)
    wall.box(mid, 0, 6.22, .55, .155, "b3846b", .245)
    for x in (.19, wall.length-.19):
        wall.box(x, .02, .36, .26, 3.25, stone, .105)
    for x in (mid-1.02, mid+1.02):
        m.column(*wall.xy(x, .155), .15, .108, 3.04, "643f31", 10)
        for z, r, h in ((.15, .152, .21), (2.94, .135, .12), (3.06, .17, .14)):
            m.column(*wall.xy(x, .155), z, r, h, "a77a54", 10)
        if m.detail:
            for dx in (-.06, 0, .06):
                wall.box(x+dx, .36, .023, .06, 2.58, "ad7852", .236)
    for x in (mid-2, mid, mid+2):
        wall.panel(x, 2.64, 1.77, .42, glass("384650"), .075)
        wall.box(x, 2.52, 1.8, .16, .105, "a56841", .077)
    for x, w in ((mid-2, 1.75), (mid-.46, .86), (mid+.46, .86), (mid+2, 1.75)):
        door = abs(x-mid) < 1
        wall.panel(x, .18, w, 2.33, "643728", .065)
        wall.panel(x, .22, w-.06, 2.25, "a46440", .09)
        pane = glass("304149") if door else room_window("304149", *wall.pt(x, .84))
        wall.panel(x, .84, w-.2, 1.51, pane, .12)
        if m.detail:
            wall.panel(x, .31, w-.24, .39, "603928", .13)
            wall.panel(x, .37, w-.34, .27, wood, .16)
            if door:
                wall.box(x+(.33 if x<mid else -.33), 1, .041, .115, .33, brass, .16)
                wall.panel(x, .2, w-.06, .094, brass, .125)
    wall.box(mid, 3.18, 6.61, .395, .46, stone, .17)
    wall.box(mid, 3.64, 6.635, .5, .105, "f2e6cf", .22)
    if m.detail:
        for x in (.57, 2.58, 4.08, 6.08):
            wall.box(x, 2.69, .045, .45, .052, iron, .21)
            m.column(*wall.xy(x, .41), 2.55, .145, .16, iron, 10, upper=.044)
            m.column(*wall.xy(x, .41), 2.52, .075, .03, "f1d498", 8)


def build(m):
    red = brick("a85440")
    m.prism([a, b, (3.32407, -1.23623), d, c], 0, 13.55, red, cap="827872")
    m.prism([c, d, f, e], 0, 3.9, brick("906052"), cap="615e5b")
    street = m.wall(a, b)
    shop(m, street)
    for face, main in ((street, True), (m.wall(d, c), False)):
        for z, h in ((4.22, 2.08), (7.47, 1.91), (10.55, 1.66)):
            for x in (1.18, 3.33, 5.48):
                sash(m, face, x, z, h, main)

    # Stepped sheet metal crown with contrasting bracket ends.
    for z, projection, h, color in (
        (12.84, .16, .1, iron), (12.94, .12, .43, "514f47"),
        (13.37, .37, .15, iron), (13.52, .46, .12, "69685d"),
        (13.64, .49, .075, iron)):
        street.box(3.325, z, 6.625, projection+.08, h, color, (projection-.08)/2)
    for i in range(13):
        x = .22+i*.517
        street.box(x, 13.01, .121, .28, .36, "c4b89f", .204)
        if m.detail:
            street.box(x, 13.26, .185, .345, .105, stone, .215)
            street.box(x, 12.98, .16, .22, .083, "948572", .16)
    for x in (-3.205, 3.205):
        m.box(x, -2.12, 13.55, .19, 15.64, .26, "76625b", top="b1a99d")
        m.box(x, 7.86, 3.9, .18, 4.28, .22, "746865")
    m.box(0, 5.61, 13.55, 6.2, .19, .25, "877970")
    # Small weathered roof structures, exhaust and condenser cluster.
    m.box(-.55, 2.94, 13.55, 2.48, 3.48, .58, "72635a")
    m.box(-.55, 2.94, 14.13, 2.62, 3.61, .11, "baab94")
    for x, y in ((-1.98, -3.2), (2.14, -4.4), (2.14, -2.86), (-.53, 7.66)):
        z = 3.9 if y > split else 13.55
        m.box(x, y, z, 1.18, 1.28, .16, "514d48")
        m.box(x, y, z+.16, 1.06, 1.16, .61, "bcb8a7")
        m.column(x, y, z+.77, .392, .06, iron, 12)
        if m.detail:
            m.column(x, y, z+.83, .11, .025, "9c9b92", 8)
            for i in range(5):
                m.box(x, y-.58, z+.24+i*.09, .85, .05, .036, "666660")
    for y in (-6.45, .64):
        m.box(-2.67, y, 13.55, .7, .96, .97, red)
        m.box(-2.67, y, 14.52, .79, 1.05, .1, stone)
        m.column(-2.67, y, 14.62, .18, .29, metal("6c6660"), 10)
