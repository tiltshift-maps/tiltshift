"""Gramercy's Block Beautiful, south side. Positive y faces 19th."""
from art import brick, glass, metal, room_window

PLACE = dict(name="142 East 19th Street", group="building",
             at=[-73.98554983, 40.73645437], angle=-28.58748,
             frame=320, view=[0, 7, 8.6, 20.48, 52, -139], replace=[[0, 0, 1, 1]])

F = 8.507
W = 7.065
iron = metal("302d2c")
ebony = "302625"
clay = "cd8466"
edge = "ad664f"
sand = "d89a78"


def build(m):
    box = m.box
    box(0, 0, 0, W, F*2, 14.8, brick("956459"), top="645957")
    front = m.wall((W/2, F), (-W/2, F))
    front.panel(W/2, 0, W, 14.8, clay, .024)

    def opening(x, sign, z, w, h, columns, rows):
        y = sign*F
        assert w > .25 and h > .35
        box(x, y+sign*.046, z, w, .116, h, ebony)
        pane = room_window("516371" if sign > 0 else "687986", x, y, z)
        box(x, y+sign*.115, z+.09, w-.16, .04, h-.18, pane)
        if m.detail:
            for i in range(1, columns):
                box(x+w*(i/columns-.5), y+sign*.14, z+.06,
                    .055 if i*2 == columns else .028, .05, h-.12, iron)
            for j in range(1, rows):
                box(x, y+sign*.142, z+h*j/rows, w-.1, .034,
                    .074 if j*2 == rows else .03, iron)
        box(x, y+sign*.09, z-.09, w+.12, .23, .09, edge if sign > 0 else "b99780")

    # Short garden lights, then tall paired leaves and more compact upper sash.
    for x in (-2.22, 0, 2.22):
        opening(x, 1, 3.03, 1.14, 2.97, 4, 6)
        opening(x, 1, 7.26, 1.09, 2.25, 4, 4)
        opening(x, 1, 10.99, 1.09, 2.1, 4, 4)
        for z, h in ((.68, 1.67), (3.55, 2.55), (7.42, 2.15), (11, 2.03)):
            opening(x, -1, z, 1.34, h, 2, 2)
        if x < 0:
            continue
        w = 1.14 if x else .72
        opening(x, 1, .6, w, 1.77, 4, 4)
        if m.detail:
            for i in range(-2, 3):
                box(x+i*w/6, F+.18, .52, .03, .048, 1.88, iron)
            for z in (.55, 2.32):
                box(x, F+.14, z, w+.08, .15, .05, iron)

        # Each balcony has its own shallow iron tray and two side returns.
        box(x, F+.33, 2.83, 1.66, .73, .13, iron)
        n = 10 if m.detail else 4
        for i in range(n+1):
            box(x-.79+1.58*i/n, F+.66, 2.94, .04, .04, 1.08, iron)
        box(x, F+.66, 3.95, 1.65, .074, .068, iron)
        for s in (-1, 1):
            u = x+s*.79
            box(u, F+.35, 3.95, .065, .68, .068, iron)
            for v in (.15, .4):
                box(u, F+v, 2.95, .04, .04, 1.03, iron)
            m.beam((x+s*.57, F, 2.43), (x+s*.57, F+.58, 2.87), .043, iron)

    # Low dark entrance with pilasters and an unbroken segmental crown.
    x = -2.22
    box(x, F+.08, .09, 1.44, .18, 2.43, ebony)
    box(x, F+.32, 0, 1.66, .7, .13, "91867b")
    for s in (-1, 1):
        box(x+s*.69, F+.16, .1, .16, .27, 2.29, iron)
        box(x+s*.69, F+.19, 2.28, .23, .31, .14, ebony)
        if m.detail:
            for z in (.27, 1.22):
                box(x+s*.258, F+.18, z, .44, .05, .78, "513932")
                box(x+s*.258, F+.21, z+.06, .33, .03, .66, "392a27")
    box(x, F+.18, 2.1, 1.05, .04, .22, glass("61594b"))
    box(x, F+.21, 2.41, 1.79, .48, .1, iron)

    def arch(t, y):
        return x+.88*t, F+y, 2.49+.32*(1-t*t)

    for i in range(10):
        a, b = i/5-1, (i+1)/5-1
        m.quad(arch(a, .4), arch(b, .4), arch(b, 0), arch(a, 0), ebony)
        m.quad(arch(a, .4), arch(b, .4), (x+.88*b, F+.4, 2.48),
               (x+.88*a, F+.4, 2.48), ebony)
        if m.detail:
            m.beam(arch(a, .4), arch(b, .4), .048, iron)

    for z, depth, h, paint in ((13.33, .19, .13, edge), (13.46, .27, .41, ebony),
                                (13.87, .46, .22, iron), (14.09, .62, .12, "534442")):
        box(0, F+depth*.43, z, W, depth, h, paint)
    if m.detail:
        for i in range(16):
            box((i-7.5)*.44, F+.31, 13.54, .133, .2, .33, "57443b")
        for i in range(1, 24):
            z = .57*i
            front.panel(W/2, z, W, .024, "bb7559", .042)

    # Deck and west stair enclosure with a long glazed roof strip.
    box(0, 0, 14.8, 6.66, 16.6, .07, "836f60")
    for s in (-1, 1):
        box(s*3.43, 0, 14.8, .2, 17, .44, "8f776b")
        box(0, s*8.4, 14.8, 6.66, .21, .44, "887970")
    box(-2.29, .48, 14.84, 2.46, 5.54, 2.7, "bcb6aa")
    box(-2.29, .48, 17.54, 2.48, 5.64, .11, "dbd7c9")
    box(-2.6, .48, 17.65, 1.52, 5.24, .025, glass("435862"))
    box(-1.8, .48, 17.65, .08, 5.32, .05, metal("889596"))
    box(-1.03, 1.87, 14.87, .11, 1, 2.26, iron)
    box(-.96, 1.87, 15.3, .04, .85, 1.65, glass("53626a"))
    if m.detail:
        for i in range(1, 8):
            box(-2.6, .48+(i-4)*.65, 17.65, 1.58, .048, .05, metal("889596"))
        for i in range(29):
            y = (i-14)*.55
            x = 1.1 if -2.3 < y < 3.3 else 0
            box(x, y, 14.86, 6.5-2*x, .024, .03, "716052")
