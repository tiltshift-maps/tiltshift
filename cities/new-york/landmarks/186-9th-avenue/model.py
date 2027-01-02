"""186 Ninth Avenue. Local X runs downtown and Y into the block."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="186 Ninth Avenue", at=[-74.00182314, 40.74539454],
             angle=-118.899, group="building", view=[0, -5.8, 7.9, 20.65, 63, 106],
             detail=85, replace=[[0, 0, 1.4, 1.4]])

FRONT = -7.69
BAYS = (-2.56, 0, 2.56)
IRON = metal("444344")
SILL = "c5a88e"


def sashes(m, wall, rear=False):
    for i, (z, h) in enumerate(((4.72, 2.19), (7.95, 2.02), (11.02, 1.84))):
        for j, x in enumerate(BAYS):
            s = 4.02+x
            w = 1.06 if rear else 1.25
            panes = room_window(("435965", "58717b", "3f505b")[(i+j*2)%3],
                                *wall.pt(s, z))
            wall.panel(s, z-.065, w+.16, h+.14, "493c37", .025)
            wall.panel(s, z, w, h, panes, .05)
            wall.box(s, z-.115, w+.29, .21, .115, SILL, .085)
            wall.panel(s, z+h*.5-.035, w, .07, "ab9686", .094)
            if not m.detail:
                continue
            for sign in (-1, 1):
                wall.box(s+sign*(w/2+.027), z, .056, .085, h, IRON, .065)
                if not rear:
                    wall.panel(s+sign*w/6, z, .028, h, "ab9987", .075)
            if not rear:
                for k in (1, 3):
                    wall.panel(s, z+h*k/4, w, .03, "ab9987", .075)
                wall.box(s, z+h+.055, w+.21, .115, .095, "a0826c", .04)
                wall.box(s, z-.17, w+.13, .105, .055, "806450", .045)


def shop(m, wall):
    slate = "58616c"
    trim = "848995"
    wall.panel(4.02, .04, 7.82, 3.94, slate, .032)
    # Independent apartment vestibule, paired display lights and center door.
    for j, (s, w) in enumerate(((.93, 1.26), (2.84, 2.16), (4.59, 1.06), (6.4, 2.26))):
        door = j in (0, 2)
        base = .52 if door else .86
        paint = room_window("46616b", *wall.pt(s, base)) if j else glass("273437")
        wall.panel(s, base, w, 2.86-base, paint, .065)
        wall.panel(s, 3, w, .65, glass("65747a"), .065)
        wall.box(s, 2.88, w+.1, .14, .115, trim, .092)
        if door:
            wall.box(s, .04, w+.09, .32, .085, "88817d", .14)
        if not m.detail:
            continue
        if door:
            wall.box(s+.37, .98, .044, .085, .34, metal("ce9c61"), .155)
            wall.panel(s, .19, w-.16, .24, "3f4750", .07)
        else:
            wall.panel(s, .14, w-.14, .53, "444d57", .075)
            wall.panel(s, .19, w-.24, .43, slate, .102)
            wall.box(s, .765, w+.08, .16, .09, trim, .11)
            wall.box(s, 3, .065, .12, .65, slate, .10)
    for s in (.21, 1.66, 3.98, 5.2, 7.69):
        wall.box(s, .05, .17, .18, 3.73, "414854", .085)
        if m.detail:
            wall.box(s, .14, .09, .06, 3.26, trim, .19)
            wall.box(s, 3.5, .245, .265, .17, slate, .12)
    for z, d, h, color in ((3.7, .23, .32, slate), (4.02, .34, .10, IRON),
                            (4.12, .41, .085, "919295")):
        wall.box(4.02, z, 7.99, d, h, color, d/2-.01)


def crown(m, wall):
    bronze = metal("57473e")
    for z, depth, height, color in (
            (13.33, .14, .085, "917360"), (13.415, .22, .115, "bda38a"),
            (13.53, .135, .54, bronze), (14.07, .44, .105, "877365"),
            (14.175, .53, .105, bronze), (14.28, .61, .115, "a48d7a"),
            (14.395, .66, .185, bronze)):
        wall.box(4.02, z, 8.03, depth, height, color, depth/2-.015)
    for s in (.22, 2.74, 5.3, 7.82):
        wall.box(s, 13.31, .215, .32, .77, bronze, .17)
        wall.box(s, 13.84, .31, .49, .23, "907862", .245)
        if m.detail:
            wall.box(s, 13.55, .14, .40, .29, "ae9479", .21)
            wall.box(s, 13.21, .265, .23, .15, "8d7461", .11)
    if m.detail:
        for i in range(30):
            wall.box(.35+i*.253, 13.93, .115, .215, .14, "b69a7c", .18)


def roof(m):
    lead = metal("838284")
    m.box(0, 3.95, 14.235, 7.66, 7.04, .025, "574f50")
    for x in (-3.92, 3.92):
        m.box(x, 0, 14.235, .185, 15.36, .345, "80685e", top=lead)
    m.box(0, 7.575, 14.235, 7.66, .215, .345, lead)
    m.box(0, -7.28, 14.235, 7.66, .82, .345, "d5c9b2")
    m.box(-.48, -.65, 14.24, 1.8, 1.46, .32, lead)
    m.box(-.48, -.65, 14.56, 1.54, 1.23, .08, glass("47484a"))
    for x, y, r in ((1.15, -.38, .24), (1.64, .33, .16), (-2.8, 5.71, .17)):
        m.column(x, y, 14.24, r, .67, lead, 8)
        m.column(x, y, 14.91, r+.06, .12, "cbc6b9", 8)
    if m.detail:
        for x in (-.78, -.18):
            m.box(x, -.65, 14.64, .05, 1.29, .045, lead)
        for x in (-2.6, -1.3, 0, 1.3, 2.6):
            m.box(x, -3.38, 14.24, .034, 6.53, .026, "97918a")


def build(m):
    ring = [(-4.024, -7.692), (4.024, -7.682), (4.024, 7.692), (-4.015, 7.687)]
    m.prism(ring, 0, 14.24, brick("916758"), cap="86807d")
    front = m.wall((-4.02, FRONT), (4.02, FRONT))
    front.panel(4.02, 0, 8.04, 14.24, ashlar("ab8977"), .012)
    shop(m, front)
    sashes(m, front)
    crown(m, front)
    back = m.wall((4.02, 7.69), (-4.02, 7.69))
    sashes(m, back, True)
    back.panel(1.55, .1, 1.22, 2.64, IRON)
    for s in (4.02, 6.58):
        back.panel(s, 1.38, 1.1, 1.36, glass("485762"))
    roof(m)
