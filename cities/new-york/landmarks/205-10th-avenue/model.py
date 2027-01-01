"""The northern of the two brick walk-ups on Tenth at West 22nd."""
from art import brick, glass, metal, room_window

PLACE = dict(name="205 Tenth Avenue", at=[-74.00481399, 40.7473031],
             angle=-28.4221, group="building", replace=[[0, 0, 3, 3]],
             view=[7, 0, 9, 20.44, 49, -91])

FRONT = 11.5235
BACK = -6.99
HALF = 3.92
IRON = metal("34333a")
STONE = "89685b"
RIM = metal("624639")
RED = brick("b46048")
ROOF = "48484f"


def sash(m, wall, s, z, i, j, street):
    w = 1.01 if street else .91
    h = 2.02 if i < 3 else 1.87
    color = ("527083", "415968", "648399", "3e505c", "587582")[(i*3+j) % 5]
    pane = room_window(color, *wall.pt(s, z+.10, .044))
    wall.panel(s, z, w+.13, h+.12, IRON, .022)
    wall.panel(s, z+.06, w, h, pane, .044)
    wall.box(s, z-.08, w+.26, .26, .105, STONE, .11)
    if street:
        wall.box(s, z+h+.12, w+.45, .18, .28, STONE, .08)
    if not m.detail:
        return
    wall.box(s, z+h*.51, w+.04, .065, .069, IRON, .076)
    if street:
        for sign in (-1, 1):
            p = s+sign*(w/2+.145)
            wall.box(p, z+h-.19, .16, .16, .32, STONE, .07)
            m.column(*wall.xy(p, .181), z+h+.218, .048, .065, RIM, 8)
        wall.panel(s, z+h+.11, w+.08, .055, "553b32", .174)
    if (i, j) in ((0, 3), (2, 0), (1, 3)) and street:
        wall.box(s, z+.065, .66, .46, .39, metal("c5beb0"), .24)
        wall.panel(s, z+.11, .55, .29, "454850", .481)
        for k in range(4):
            wall.panel(s, z+.137+k*.066, .55, .018, "999a99", .502)
    elif (i+2*j) % 5 == 0 and pane.kind == 66:
        wall.panel(s, z+h-.43, w-.02, .49, "acaaa1", .062)


def shops(m, wall):
    wall.panel(3.92, 0, 7.84, 3.75, "382f30", .015)
    # Narrow shop, common entrance, folding restaurant front
    for c, w, n, trim in ((1.65, 3.04, 3, metal("585052")),
                          (3.83, 1.14, 1, IRON), (6.08, 3.14, 3, metal("39404a"))):
        wall.box(c, .03, w, .13, 3.16, trim, .095)
        step = w/n
        for k in range(n):
            s = c-w/2+(k+.5)*step
            wall.panel(s, .34, step-.13, 2.02, glass("354956"), .18)
            wall.panel(s, 2.58, step-.14, .37, glass("536879"), .18)
            if m.detail:
                wall.panel(s, .4, step-.21, .13, "65707a", .2)
                if n == 1 or k == 0 or c > 5:
                    wall.box(s+step*.33, .92, .037, .073, .36, metal("bb9066"), .215)
        wall.box(c, 0, w, .42, .075, "95887d", .21)
    wall.box(3.92, 3.18, 7.84, .19, .53, "d0beab", .092)
    wall.box(1.65, 3.14, 3.25, .25, .6, metal("544341"), .15)
    for s in (.085, 3.21, 4.45, 7.75):
        wall.box(s, .08, .16, .28, 3.1, RIM, .144)
        if m.detail:
            for z in (.1, 2.99):
                wall.box(s, z, .24, .32, .13, IRON, .16)
    wall.box(6.67, 3.34, 1.93, .52, .09, "8e8173", .26)
    if m.detail:
        for k in range(9):
            wall.box(4.72+k*.35, 3.07, .049, .095, .062, "efd3a3", .249)


def build(m):
    # Local X runs out to the avenue. The tall block stops at the light court.
    m.box(0, 0, 0, FRONT*2, HALF*2, 4.9, brick("825145"), top=ROOF)
    m.box((FRONT+BACK)/2, 0, 4.9, FRONT-BACK, HALF*2, 12.47,
          brick("945446"), top=ROOF, bottom=False)
    front = m.wall((FRONT, -HALF), (FRONT, HALF))
    rear = m.wall((BACK, HALF), (BACK, -HALF))
    shops(m, front)
    front.panel(HALF, 3.71, 7.84, 13.09, RED, .009)
    for i, z in enumerate((4.43, 7.57, 10.71, 13.85)):
        for j, s in enumerate((.99, 2.89, 4.95, 6.85)):
            sash(m, front, s, z, i, j, True)
            sash(m, rear, s, max(z, 5.11), i, j, False)
        if m.detail:
            for s, width in ((.14, .28), (1.94, .58), (3.92, .74),
                             (5.9, .58), (7.7, .28)):
                front.box(s, z+1.65, width, .075, .16, STONE, .052)
    # Pressed-metal cornice with recessed frieze, projecting lips and consoles
    for z, d, h, paint in ((16.19, .23, .12, RIM), (16.31, .18, .6, "674235"),
                           (16.91, .39, .15, RIM), (17.06, .54, .16, "8b6250"),
                           (17.22, .64, .15, RIM)):
        front.box(HALF, z, 7.84, d, h, paint, d/2)
    for s in (.16, 1.94, 3.92, 5.9, 7.68):
        front.box(s, 16.1, .17, .35, .81, RIM, .19)
        if m.detail:
            front.box(s, 16.67, .235, .49, .23, "815748", .25)
            front.box(s, 16.04, .21, .25, .16, "805646", .13)
    if m.detail:
        for k in range(32):
            front.box(.165+.242*k, 16.81, .104, .14, .1, "aa7b59", .244)
    for y in (-3.83, 3.83):
        m.box((BACK+FRONT)/2, y, 17.37, FRONT-BACK, .18, .2, "655552", top="91877a")
        m.box((-FRONT+BACK)/2, y, 4.9, FRONT+BACK, .18, .18, "645551")
    for x in (BACK+.09, FRONT-.09):
        m.box(x, 0, 17.37, .18, 7.48, .2, "685653", top="91877a")
    m.box(2.32, .12, 17.37, 2.25, 1.55, .83, "514e50")
    m.box(2.32, .12, 18.2, 2.41, 1.71, .1, metal("737176"))
    for x, y, z in ((-.25, .12, 17.37), (-9.24, 0, 4.9)):
        m.box(x, y, z, 1.35, 1.13, .19, IRON)
        m.box(x, y, z+.19, 1.2, 1, .08, glass("83929a"))
        if m.detail:
            for dx in (-.3, 0, .3):
                m.box(x+dx, y, z+.27, .035, 1, .04, IRON)
    for x, y in ((-4.93, -3.38), (-4.24, -3.38), (6.6, 3.44)):
        m.column(x, y, 17.37, .16, .55, metal("988a80"), 8)
        m.column(x, y, 17.92, .235, .12, metal("c0b5a6"), 8)
