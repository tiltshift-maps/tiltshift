"""Kent at North 7th. Local +Y runs back from Kent, +X toward 121."""
from art import brick, glass, metal, room_window

PLACE = dict(name="119 Kent Avenue", at=[-73.96163074, 40.72011915],
             angle=-129.24406, group="building", replace=[[0, 0, 2, 2]],
             view=[0, -4.5, 7, 20.32, 43, 161])

IRON = metal("313439")
EDGE = metal("535761")
SAGE = "b8c7ba"
CREAM = "f5e9da"
RED = brick("b96548")
SILL = "d9c1a6"
W, F, B, R = 3.631, -11.529, .77, 11.528


def build(m):
    box = m.box
    # Continuous ground floor, chalk over a salmon dado with a thin ochre line.
    for z, h, paint in [(0, .19, "605453"), (.19, 1.29, "dbab96"),
                        (1.48, .08, "d59d50"), (1.56, 2.18, CREAM)]:
        box(0, 0, z, 2*W, R-F, h, paint, top=False, bottom=False)
    mid = (F+B)/2
    box(0, mid, 3.74, 2*W, B-F, 9.43, RED, top="e7e5dd", bottom=False)
    box(0, (R+B)/2, 3.74, 2*W, R-B, 1.32, "d4cabe", top="55545a", bottom=False)
    front = m.wall((-W, F), (W, F))
    side = m.wall((-W, B), (-W, F))
    back = m.wall((W, B), (-W, B))
    wing = m.wall((-W, R), (-W, B))

    # Cornice returns only over the exposed streets.
    for wall in (front, side):
        for z, d, h, color in [(3.61, .15, .23, IRON), (3.84, .22, .09, EDGE),
                               (12.64, .17, .51, EDGE), (13.15, .31, .16, IRON),
                               (13.31, .38, .15, EDGE)]:
            wall.box(wall.length/2, z, wall.length, d, h, color, d/2)
        if m.detail:
            wall.box(wall.length/2, 12.58, wall.length, .195, .06, IRON, .0975)
            wall.box(wall.length/2, 13.4, wall.length, .045, .06, "858889", .4025)
    for z, d, h, paint in [(3.61,.15,.23,IRON),(3.84,.22,.09,EDGE),
                           (12.64,.17,.51,EDGE),(13.15,.31,.16,IRON),(13.31,.38,.15,EDGE)]:
        box(-W-d/2, F-d/2, z, d, d, h, paint)

    def arch(wall, s, base, width, crown, frame, door=False):
        pane = room_window("475861", *wall.pt(s, base + (1.1 if base > 4 else 0)))
        n = 10 if m.detail else 5
        wall.arch(s, base, width, crown-base, IRON, .028, n)
        wall.arch(s, base+.04, width-.09, crown-base-.095, frame, .051, n)
        wall.arch(s, base+.11, width-.22, crown-base-.235, pane, .08, n)
        spring = crown-width/2
        wall.panel(s, spring-.05, width-.12, .085, frame, .105)
        if m.detail:
            wall.box(s, base-.07, width+.1, .22, .08, SILL)
            if door or width > 1:
                wall.panel(s, base+.08, .055, spring-base-.13, frame, .11)
            if door:
                wall.panel(s, base+.05, width-.14, .22, frame, .116)
                wall.box(s+.12, 1, .035, .08, .39, IRON, .135)

    for i, s in enumerate((1.19, 2.92, 4.65)):
        arch(front, s, .1 if not i else .86, 1.34, 3.24, SAGE, not i)
    for s in (2.05, 6.24, 10.46):
        arch(side, s, .86, 1.34, 3.24, SAGE)
    for wall, sockets in ((front, (.31, 2.06, 3.79, 5.52)), (side, (.84, 4.14, 8.35, 11.95))):
        if m.detail:
            for s in sockets:
                wall.box(s, 2.57, .08, .31, .14, IRON, .115)
                wall.box(s, 2.3, .17, .17, .3, "ffda97", .21)
                wall.box(s, 2.6, .23, .23, .06, EDGE, .21)
    front.panel(6.48, .05, 1.46, 3.56, IRON)
    front.panel(6.48, .21, 1.12, 3.16, glass("3d454a"), .064)
    front.panel(6.48, 2.36, 1.2, .12, EDGE, .095)
    if m.detail:
        front.box(6.09, .94, .045, .13, .61, SILL, .111)
        front.box(6.48, 0, 1.5, .48, .14, "999089")

    def sash(wall, s, z, w, h, cols):
        wall.panel(s, z, w, h, IRON, .045)
        wall.panel(s, z+.085, w-.17, h-.17,
                   room_window("69808b", *wall.pt(s, z+.95)), .075)
        wall.box(s, z-.065, w+.09, .2, .07, SILL)
        if m.detail:
            for k in range(1, cols):
                wall.panel(s+w*(k/cols-.5), z+.06, .054, h-.12, IRON, .101)
            for dy in ([.56, 1.35] if cols == 3 else [h*.55]):
                wall.panel(s, z+dy, w-.09, .06, IRON, .12)

    front.box(1.39, 3.93, 2.78, .076, 8.71, EDGE)
    for level in range(3):
        z = 4.29 + 2.89*level
        sash(front, 1.39, z, 2.22, 1.94, 3)
        for s in (5.12, 5.95, 6.78):
            arch(front, s, z, .625, z+1.92, IRON)
        sash(side, 11.05, z, 1.68, 1.94, 2)
        for s in (2.01, 5.43):
            sash(side, s, z, 1.1, 1.94, 2)
        for s in (1.26, 3.58, 5.92):
            sash(back, s, max(z, 5.19), 1.23, z+1.92-max(z, 5.19), 2)
        # Projecting iron escape on North 7th.
        deck = z-.24
        side.box(5.43, deck, 2.91, 1.01, .12, IRON, .49)
        side.box(5.43, deck+.99, 2.91, .065, .065, IRON, .955)
        count = 16 if m.detail else 6
        for k in range(count+1):
            side.box(4.01+2.84*k/count, deck+.1, .036, .05, .91, IRON, .955)
        for s in (4.01, 6.85):
            side.box(s, deck+.99, .058, .955, .065, IRON, .4775)
            if m.detail:
                m.beam(side.pt(s, deck-.57), side.pt(s, deck+.02, .86), .037, IRON, 4)
        if level < 2:
            for d in (.28, .76):
                m.beam(side.pt(4.32, deck+.1, d), side.pt(6.52, deck+2.91, d), .05, IRON, 4)
            for i in range(1, 11 if m.detail else 6):
                t = i/(11 if m.detail else 6)
                side.box(4.32+2.2*t, deck+.07+2.81*t, .21, .53, .055, IRON, .52)
    for s in (4.06, 4.59):
        side.box(s, 2.88, .047, .055, 1.22, IRON, .943)
    for z in (2.99, 3.29, 3.59, 3.89):
        side.box(4.325, z, .53, .05, .045, IRON, .943)

    for s in (1.46, 3.61, 5.76):
        sash(wing, s, .92, 1.03, 2.04, 2)
    wing.panel(8.55, .09, 1.42, 2.98, EDGE)
    wing.panel(8.55, .27, 1.19, 2.61, glass("586769"), .074)
    wing.box(5.379, 4.82, R-B, .24, .13, "9e9587")
    # Low roof enclosure and white upper membrane with stair housing.
    for x in (-3.54, 3.54):
        box(x, (B+R)/2, 5.06, .18, R-B, .24, "aaa39b")
    box(0, R-.1, 5.06, 6.9, .2, .24, "aaa39b")
    box(0, B-.1, 13.17, 7.24, .2, .29, "c9c6bd")
    box(3.52, mid+.18, 13.17, .22, B-F-.56, .29, "c9c6bd")
    box(2.18, -5.85, 13.17, 2.23, 3.46, 1.93, "b7afa2", top="eeeee6")
    box(2.18, -5.85, 15.1, 2.39, 3.62, .13, "deded7")
    box(2.18, -4.075, 13.17, .93, .13, 1.76, EDGE)
    for i in range(5):
        x = -2.75+i*1.35
        box(x, -.17, 13.17, .93, .83, .53, "a7a8a4", top="d2d3cf")
        if m.detail:
            m.column(x, -.17, 13.7, .29, .045, EDGE, 10)
            m.column(x, -.17, 13.745, .105, .035, "9da2a2", 8)
    for x,y in ((-2.61, 3.16), (-2.61, 4.49), (1.18, 9.76)):
        box(x,y,5.06,.81,.93,.46,"959696",top="c3c2bf")
    if m.detail:
        for x in (-2.8,-1.93,-1.06,-.19,.68):
            box(x, -5.95, 13.17, .033, 10.28, .028, "cfcec8")
