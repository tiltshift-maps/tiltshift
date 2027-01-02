"""146 Tenth Avenue. Local X runs inland along West 19th."""
from art import brick, metal, glass, room_window, rectangle

PLACE = dict(name="146 Tenth Avenue", at=[-74.00562372, 40.74522819],
             angle=-28.987, group="building", replace=[[0, 0, 4, 3]],
             frame=320, view=[-5, -1, 8, 20.37, 53, 109])

iron = metal("302f34")
slate = "27282c"
stone = "c4b5a6"
trim = "e5ddd1"
copper = metal("895951")
lip = "b68976"
roof = "d6d1c6"


def windows(m, wall, centers, avenue=False):
    for j in range(4):
        z = 4.04 + 2.91*j
        for i, s in enumerate(centers):
            pane = room_window(("526976", "637987", "465969")[(i+j*2)%3],
                               *wall.pt(s, z))
            w = .96 if avenue else .85
            wall.panel(s, z, w, 1.85, slate, .018)
            wall.panel(s, z+.06, w-.13, 1.71, pane, .045)
            if m.detail:
                wall.panel(s, z+.89, w-.06, .065, "a89c91", .071)
                wall.box(s, z-.095, w+.16, .21, .11, stone, .055)
                if avenue:
                    wall.box(s, z+1.84, w+.21, .14, .23, stone, .035)
                    wall.panel(s, z+2.04, w+.26, .065, trim, .13)
                if (j, i) in ((1, 0), (3, 2), (0, 3)):
                    wall.box(s, z+.01, .59, .38, .35, "afa99d", .16)
                    wall.panel(s, z+.07, .51, .21, metal("656365"), .37)


def escape(m, front):
    # Offset stair flights rise toward the north. Bottom drop ladder at left.
    for j in range(4):
        z = 3.83 + 2.91*j
        start = 1.93 if j else .32
        end = 6.19
        mid = (start+end)/2
        front.box(mid, z-.105, end-start, 1.03, .105, iron, .51)
        for h in (.13, .98):
            front.box(mid, z+h, end-start, .055, .055, iron, 1)
        for s in (start, end):
            front.box(s, z+.98, .055, 1, .055, iron, .5)
            if m.detail:
                for k in range(1, 5):
                    front.box(s, z, .028, .028, 1, iron, .2*k)
                m.beam(front.pt(s, z-.76), front.pt(s, z-.08, .97), .038, iron, 4)
        n = (28 if j else 38) if m.detail else 9
        for k in range(n+1):
            front.box(start+(end-start)*k/n, z, .035, .035, 1, iron, 1)
        if j:
            for d in (.22, .81):
                m.beam(front.pt(5.6, z-2.91, d), front.pt(3.13, z, d), .065, iron, 4)
            if m.detail:
                for k in range(1, 14):
                    front.box(5.6-2.47*k/14, z-2.91+2.91*k/14,
                              .21, .65, .045, iron, .51)
    for s in (.43, .95):
        front.box(s, 2.54, .055, .055, 5.19, iron, 1.09)
    if m.detail:
        for k in range(17):
            front.box(.69, 2.6+k*.31, .52, .04, .035, iron, 1.09)


def cornice(m, front):
    for z, d, h, paint in ((15.07, .21, .13, lip), (15.2, .15, .77, copper),
                           (15.85, .46, .11, lip), (15.96, .56, .14, copper),
                           (16.10, .63, .09, lip)):
        front.box(4.152, z, 8.304, d, h, paint, d/2)
    for i in range(10):
        s = .19+.88*i
        front.box(s, 15.21, .14, .36, .64, copper, .24)
        if m.detail:
            front.box(s, 15.59, .24, .41, .23, lip, .31)
            front.box(s, 15.68, .18, .44, .11, copper, .33)
            front.box(s, 14.94, .16, .18, .14, copper, .09)
            if i < 9:
                front.box(s+.44, 15.35, .18, .10, .18, "593b37", .18)
                front.box(s+.44, 15.39, .10, .08, .10, lip, .25)


def shop(m, front, side):
    for wall, span in ((front, 8.304), (side, 21.59)):
        wall.box(span/2, 2.88, span, .18, .68, slate, .07)
        wall.box(span/2, 3.56, span, .32, .12, iron, .13)
        wall.box(span/2, .02, span, .14, .26, iron, .06)
    for s, w, paint in ((1.61, 2.08, "786e62"), (4.34, 2.28, "948373"),
                        (6.94, 1.55, "544d48")):
        front.panel(s, .36, w, 2.51, glass(paint), .05)
        for edge in (s-w/2, s+w/2):
            front.box(edge, .27, .16, .23, 2.61, iron, .09)
        front.box(s, .3, .09, .16, 2.58, iron, .05)
        if m.detail:
            front.box(s, .29, w, .24, .1, iron, .11)
            if s > 6:
                for x in (s-.12, s+.12):
                    front.box(x, 1, .032, .08, .64, "c0ad90", .17)
    front.box(6.94, .04, 1.76, .48, .22, stone, .23)
    side.panel(.54, .34, .73, 2.5, glass("887765"), .05)
    for s in (3.48, 6.41, 15.85, 18.55):
        side.panel(s, .93, .82, 1.76, glass("434046"), .045)
        side.box(s, .84, .98, .15, .1, iron, .05)
    # Raised residential portal and short stoop.
    side.box(10.82, .56, 2.28, .27, 2.91, "484245", .11)
    side.panel(10.82, .61, 1.82, 2.59, slate, .27)
    side.panel(10.82, 2.79, 1.56, .32, glass("847969"), .30)
    for s in (10.41, 11.23):
        side.panel(s, 1.12, .71, 1.52, glass("565660"), .31)
    for k in range(4):
        side.box(10.82, k*.15, 2.34, 1.46-k*.28, .15, "91877e", .73-k*.14)
    for s in (9.69, 11.95):
        for d, z in ((.32, .6), (1.38, .15)):
            side.box(s, z, .055, .055, .85, iron, d)
        m.beam(side.pt(s, 1.45, .32), side.pt(s, 1, 1.38), .04, iron, 4)


def build(m):
    ring = rectangle(0, 0, 21.59, 8.304)
    side, back, shared, front = m.walls(ring)
    m.prism(ring, 0, 3.62, brick("29282c"), cap=False)
    m.prism(ring, 3.62, 16.1, brick("ceccca"), cap=roof)
    shop(m, front, side)
    windows(m, front, [1.04, 3.11, 5.18, 7.25], True)
    windows(m, side, [3.48, 6.41, 8.57, 10.82, 13.05, 15.85, 18.55])
    windows(m, back, [1.34, 3.22, 5.08, 6.96])
    escape(m, front)
    cornice(m, front)
    for wall in (side, back, shared, front):
        wall.box(wall.length/2, 16.1, wall.length, .18, .24, "a6998c", -.09)
    # Raised, dark, hipped central roof light.
    m.box(-.2, 0, 16.1, 2.58, 2.12, .43, "89756a")
    m.prism(rectangle(-.2, 0, 2.72, 2.26), 16.53, 17.29, glass("554c4c"),
            roof=rectangle(-.2, 0, 2.3, .16), cap=iron)
    for x, y in ((-8.26, -3.71), (-6.71, 3.71), (6.85, -3.71)):
        m.box(x, y, 16.1, 1.43, .62, .79, brick("927565"))
        m.box(x, y, 16.89, 1.52, .72, .12, stone)
        if m.detail:
            for off in (-.37, .37):
                m.column(x+off, y, 17.01, .17, .18, iron, 8)
    if m.detail:
        for x in (-5, -3.9, 2.8, 8.1):
            m.column(x, 1.42, 16.1, .13, .36, metal("837974"), 8)
        for i in range(1, 15):
            m.box(-10.77+i*1.44, 0, 16.1, .035, 7.94, .025, "bcb7af")
