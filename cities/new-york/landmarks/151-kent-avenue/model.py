"""Kent frontage runs along local +X from North Fourth to North Fifth."""
from art import brick, glass, metal, room_window

PLACE = dict(name="151 Kent Avenue", at=[-73.9629943, 40.71880845],
             angle=50.7428, group="building", view=[0, 0, 7, 19.13, 49, 171],
             detail=62, replace=[[0, 0, 4, 4]])

IRON = "353436"
COPING = "877465"
SILL = "786255"
RED = brick("883e34")
CLAY = brick("aa7053")


def outline(extra=0):
    a, b = 30.56365+extra, 14.00075+extra
    return [(-a-.0042, -b), (a-.0042, -b), (a+.0042, b), (-a+.0042, b)]


def escape(m, wall, center):
    # The flights move diagonally across the brickwork, with half landings.
    def bar(x, z, d, u, h, e, r=.038):
        m.wire(wall.pt(center+x, z, d), wall.pt(center+u, h, e), r, IRON)

    for i, z in enumerate([3.24, 5.72, 8.2, 10.68]):
        x = 5.7-3.8*i
        wall.box(center+x, z-.14, 3.84, 1.13, .14, IRON, .55)
        for j in range(5):
            p = x-1.9+.95*j
            bar(p, z, 1.08, p, z+1, 1.08)
            if j in (0, 4):
                bar(p, z+1, 0, p, z+1, 1.08)
                bar(p, z-.98, 0, p, z-.12, 1.05, .055)
        bar(x-1.9, z+1, 1.08, x+1.9, z+1, 1.08)
        if m.detail:
            bar(x-1.9, z+.47, 1.08, x+1.9, z+.47, 1.08)
        if i == 3:
            break
        for d in (.18, 1.03):
            bar(x-.18, z, d, x-3.62, z+2.48, d, .077)
            bar(x-.18, z+1, d, x-3.62, z+3.48, d)
            for t in (0, .5, 1):
                p, h = x-.18-3.44*t, z+2.48*t
                bar(p, h, d, p, h+1, d)
        for j in range(10):
            bar(x-.18-.344*j, z+.248*j, .18, x-.18-.344*j, z+.248*j, 1.03, .067)
    for p in (-6.3, -5.6):
        bar(p, 10.68, .85, p, 16.91, .85)
        bar(p, 16.91, .85, p, 16.91, -.34)
        bar(p, 16.91, -.34, p, 15.71, -.34)
    for j in range(15):
        bar(-6.3, 11+.38*j, .85, -5.6, 11+.38*j, .85)


def portal(m, wall, s, main):
    wall.arch(s, .12, 2.72, 4.44, "52372e", .045)
    wall.arch(s, .16, 2.46, 4.26, "afa599" if main else "564c47", .075)
    wall.panel(s, .26, 1.54, 2.79, IRON, .11)
    wall.panel(s, .27, 1.28, 2.62, metal("646760"), .14)
    wall.panel(s, 1.67, .46, .47, glass("22282c"), .18)
    wall.box(s, 3.04, 1.85, .69, .31, metal("897665"), .33)
    wall.box(s, 0, 2.08, .72, .27, "938579", .35)
    if m.detail:
        wall.box(s, 3.29, 1.93, .78, .09, "afa58f", .37)
        wall.panel(s-.47, 1.24, .06, .42, "d0ba95", .2)
        for x in (s-.94, s+.94):
            m.wire(wall.pt(x, 1.16), wall.pt(x, 1.16, .67), .04, IRON)
            m.wire(wall.pt(x, .26, .67), wall.pt(x, 1.16, .67), .04, IRON)


def sash(m, wall, s, floor, seed, broad):
    z = (1.03, 6.19, 11.16)[floor]
    w = 2.31 if broad else 1.32
    h = (3.47, 2.98, 2.88)[floor]
    color = ("394043", "4e5253", "40494c", "565350")[seed % 4]
    pane = room_window(color, *wall.pt(s, z))
    spring = z+h-w/2
    wall.arch(s, z, w, h, "47342d" if floor else "382c2a", .048,
              n=9 if m.detail else 4)
    wall.panel(s, z+.1, w-.18, spring-z-.17, pane, .085)
    if m.detail:
        # Opaque curved transom above a double-hung sash.
        wall.arch(s, spring, w-.17, (w-.17)/2+.035,
                  ("746357", "5c534d", "857367")[seed % 3], .09, n=7)
        wall.panel(s, spring-.09, w-.06, .09, IRON, .125)
        wall.panel(s, (spring+z)/2, w-.14, .075, IRON, .13)
        wall.box(s, z-.105, w+.21, .26, .14, SILL if floor else "673e33", .115)
        if not floor:
            for j in range(-3, 4):
                x = s+j*w/8
                m.wire(wall.pt(x, z, .17), wall.pt(x, spring, .17), .021, IRON)
        if seed % 7 == 3:
            wall.box(s+.12, z+.04, .81, .55, .5, "b9b2a2", .27)
            wall.panel(s+.12, z+.1, .67, .37, "625e57", .56)


def build(m):
    ring = outline()
    m.prism(ring, -.18, 3.69, RED, cap=False)
    m.prism(ring, 3.69, 15.71, CLAY, cap="b4afa6")
    # Patches of dark roofing at opposite ends of the light membrane.
    for x, y, w, d in [(21.7, 0, 15.6, 26.9), (-23, 6, 13.7, 15),
                       (-25, -11, 9.7, 4.8)]:
        m.box(x, y, 15.71, w, d, .035, "615c5b", bottom=False)
    for side, wall in enumerate(m.walls(ring)):
        length = wall.length
        wall.box(length/2, 15.71, length, .36, .39, CLAY, -.16)
        wall.box(length/2, 16.1, length+.16, .51, .12, COPING, -.16)
        wall.box(length/2, 15.42, length+.19, .2, .19, brick("8b553e"), .08)
        if m.detail:
            wall.box(length/2, 15.04, length+.12, .14, .11, CLAY, .06)
            for j in range(int(length/.48)):
                wall.box(.24+j*.48, 15.17, .23, .13, .24, "925941", .055)
            m.wire(wall.pt(.21, 0, .08), wall.pt(.21, 15.45, .08), .082, "8d8880")
        count = 16 if side % 2 == 0 else 6
        for j in range(count):
            s = length*(j+.5)/count
            for floor in range(3):
                if not floor and (side, j) in [(1, 4), (2, 2), (3, 2), (0, 9)]:
                    portal(m, wall, s, side in (1, 2))
                else:
                    sash(m, wall, s, floor, j*11+side*19+floor*13,
                         not floor and j % 3 == (2 if side == 2 else 0))
        if side == 2:
            escape(m, wall, length/2)
        elif side == 3:
            # Compact cross-street escape with stacked landings.
            s = length*.59
            for z in (5.72, 10.68):
                wall.box(s, z-.13, 5.6, 1.1, .13, IRON, .54)
                for j in range(7):
                    x = s-2.76+.92*j
                    m.wire(wall.pt(x, z, 1), wall.pt(x, z+1, 1), .04, IRON)
                m.wire(wall.pt(s-2.76, z+1, 1), wall.pt(s+2.76, z+1, 1), .04, IRON)
            for d in (.2, .98):
                m.wire(wall.pt(s+2, 5.72, d), wall.pt(s-2, 10.68, d), .085, IRON)
            for j in range(14):
                x, h = s+2-j*.286, 5.72+j*.354
                m.wire(wall.pt(x, h, .2), wall.pt(x, h, .98), .068, IRON)

    for x, y in [(-9, 8), (-7, -3), (1, 6), (9, 4), (17, -2), (21, 9)]:
        m.column(x, y, 15.71, .17, .46, "796f64", 6)
        m.column(x, y, 16.17, .28, .13, "d6cfc1", 6)
    for x in (-16, -11, -2, 2, 9, 14, 19, 23):
        m.column(x, 13.25, 15.71, .067, .9, IRON, 5)
        m.beam((x, 13.25, 16.54), (x-.18, 13.34, 16.66), .11,
               "b6ad99", 9 if m.detail else 6, .35)
