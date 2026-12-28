"""113 Christopher, frontage along local X."""
from art import brick, glass, metal, room_window

PLACE = dict(name="113 Christopher Street", group="building",
             at=[-74.005344, 40.73340569], angle=12.113566,
             replace=[[0, 0, 1, 1]],
             # East survey wall drifts inward by 15 mm towards the garden.
             buildingCut=[[(3.79, -4), (3.837, -4), (3.837, 10.944), (3.79, 10.944)]],
             view=[0, -9, 9.6, 20.48, 51, -28])

W, D = 7.677, 10.945
iron = metal("26262a")
trim = metal("424147")
shop = "28272a"
rose = "b47d70"


def build(m):
    # Step back only the three doors under the shop beam.
    a = W / 2
    m.box(0, .28, 0, W, D*2-.56, 3.6, brick("936554"), top=False)
    m.box(0, 0, 3.6, W, D*2, 14.057, brick("ac7869"), top="c5c4bc")
    f = m.wall((-a, -D), (a, -D))
    rear = m.wall((a, D), (-a, D))
    f.panel(a, 3.6, W, 13.9, "ba887e")
    storefront(m, f)
    for level in range(4):
        z = 4.26 + level * 3.19
        for i, x in enumerate((.96, 2.91, 4.77, 6.72)):
            sash(m, f, x, z, True, i+level)
            sash(m, rear, x, z-.08, False, i+level)
        escape(m, f, z-.16, level)
    for x in (.96, 2.91, 4.77, 6.72):
        sash(m, rear, x, .91, False, 0)
    crown(m, f)
    roof(m)


def sash(m, wall, x, z, front, index):
    h = 1.98 if front else 1.81
    tint = ("43505b", "51606b", "37444b")[index % 3]
    pane = room_window(tint, *wall.pt(x, z+.3))
    wall.panel(x, z-.05, 1.09, h+.11, "382e30", .065)
    wall.panel(x, z+.045, .91, h-.09, pane, .095)
    wall.panel(x, z+h*.48, .98, .064, iron, .123)
    if front or m.detail:
        wall.box(x, z-.115, 1.25, .24, .111, rose, .082)
        wall.box(x, z+h+.05, 1.23, .18, .16, rose, .06)
    if m.detail:
        for j in (-.49, .49):
            wall.box(x+j, z, .063, .07, h, trim, .098)
        if front:
            wall.box(x, z+h+.21, 1.34, .26, .066, "c69481", .09)
            wall.panel(x, z+h+.005, 1.1, .047, "674641", .112)


def storefront(m, f):
    a = W/2
    f.box(a, 0, W, .66, .23, "94887c", -.23)
    for side in (-1, 1):
        x = a+side*2.73
        f.box(x, .23, W/2-1.62, .59, 3.28, shop, -.265)
        f.panel(x, .95, 1.946, 2.28, glass("584843" if side < 0 else "514347"), .07)
        f.box(x, .88, 2.04, .18, .081, trim, .08)
        if m.detail:
            for j in (-.5, .5):
                f.panel(x+j, .36, .84, .39, trim, .066)
                f.panel(x+j, .41, .75, .29, shop, .092)
            f.box(x, 1, 1.85, .057, .055, "bd9e74", .094)
        # Side returns into the doorway.
        f.box(a+side*1.57, .23, .12, .61, 3.19, shop, -.255)
        f.box(a+side*.585, .23, .136, .59, 3.19, trim, -.268)
        if m.detail:
            for z in (.24, .49, 3.13, 3.24):
                f.box(a+side*.585, z, .197, .64, .094, iron, -.25)
    for j in (-1, 0, 1):
        x = a+j*1.08
        f.box(x, .23, .974, .12, 3.2, shop, -.51)
        f.panel(x, .64, .762, 1.96, glass("3a3837"), -.419)
        f.panel(x, 2.81, .76, .49, "826650" if not j else "787469", -.41)
        if m.detail:
            f.box(x+.32, 1.16, .04, .11, .39, metal("caa673"), -.34)
            f.box(x, 2.7, .97, .18, .088, trim, -.39)
    f.box(a, 3.38, W, .78, .44, shop, -.17)
    f.box(a, 3.82, W, .38, .105, trim, .16)
    f.box(a-1.94, 3.27, 3.73, .56, .23, "c1bdb1", .29)
    if m.detail:
        f.box(a, 3.59, W, .32, .07, trim, .105)


def escape(m, f, z, level):
    def bar(x, out, base, width, depth, height):
        f.box(x, z+base, width, depth, height, iron, out)

    for out in (.18, 1.12):
        bar(W/2, out, -.11, 3.74, .086, .132)
    if m.detail:
        for i in range(25):
            bar(2.04+i*.15, .65, -.05, .058, 1.06, .073)
    else:
        bar(W/2, .65, -.06, 3.7, 1, .064)
    bar(W/2, 1.12, .91, 3.74, .06, .062)
    for i in range(21 if m.detail else 6):
        bar(2.01+i*3.66/(20 if m.detail else 5), 1.12, 0, .038, .044, .93)
    for x in (2.01, 5.67):
        bar(x, .62, .91, .059, 1.05, .063)
        for out in ((.18, .4, .64, .88) if m.detail else (.18,)):
            bar(x, out, 0, .042, .043, .93)
        m.beam(f.pt(x, z-.74, .09), f.pt(x, z-.11, 1.03), .049, iron, 4)
    if level < 3:
        for out in (.34, .91):
            m.beam(f.pt(2.77, z, out), f.pt(4.91, z+3.19, out), .07, iron, 4)
        for i in range(1, 14):
            bar(2.77+2.14*i/14, .625, i*3.19/14, .194, .62, .057)
    if level == 0:
        for x in (4.43, 4.94):
            bar(x, 1.18, -1.23, .044, .05, 2.16)
        for i in range(8):
            bar(4.685, 1.18, -1.19+i*.28, .52, .046, .038)


def crown(m, f):
    for z, depth, h, tint in ((16.37,.25,.09,trim), (16.46,.19,.85,iron),
                              (17.31,.49,.16,trim), (17.47,.64,.19,iron),
                              (17.66,.72,.094,trim)):
        f.box(W/2, z, W, depth, h, tint, depth/2-.05)
    for x in (.16,.89,1.53,2.96,3.66,4.55,5.49,6.32,7.47):
        f.box(x, 16.49, .174, .32, .82, trim, .22)
        if m.detail:
            f.box(x, 16.44, .25, .37, .142, iron, .235)
            f.box(x, 17.04, .248, .49, .26, iron, .28)
            f.box(x, 17.18, .273, .53, .063, trim, .31)


def roof(m):
    z = 17.657
    for x in (-3.75, 3.75):
        m.box(x, 0, z, .172, D*2, .24, "958780")
    m.box(0, D-.09, z, 7.3, .18, .23, "a29386")
    m.box(0, .68, z, 1.82, 5.32, .24, "928f86")
    m.box(0, 2.17, z+.24, 1.69, 2.23, .49, metal("565557"))
    m.box(0, -.71, z+.24, 1.33, 2.24, .28, metal("a8a6a0"))
    for y in (-1.22, -.21):
        m.column(0, y, z+.52, .41, .09, iron, 12)
        if m.detail:
            m.column(0, y, z+.61, .12, .046, trim, 8)
    for x, y in ((-3.28,-.63), (3.25, .22)):
        m.box(x, y, z, .73, 1.85, .59, brick("947666"))
        m.box(x, y, z+.59, .84, 1.93, .1, "706661")
    if m.detail:
        for y in (-8.78, -8.16):
            m.box(0, y, z, 7.26, .063, .042, "afada8")
