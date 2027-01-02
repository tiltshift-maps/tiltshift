"""Former Eugene Doherty Rubber Works. Local +X points out to Kent."""
from art import brick, metal, room_window, standing_seam

PLACE = dict(name="110 Kent Avenue · Former Eugene Doherty Rubber Works",
             at=[-73.96147672, 40.72090308], angle=-39.176,
             group="building", replace=[[0, 0, 4, 4]],
             view=[3, 0, 6, 19.65, 62, -80])

X, Y = 14.975, 7.465
TURN, INSET = 3.28, -3.6
RED = brick("af624b")
RUST = brick("934836")
IRON = metal("403937")
STONE = "ad9580"
ROOF = "b8b5a9"


def arch_band(m, wall, s, z, width, rise, height, paint):
    n = 8 if m.detail else 4

    def edge(i, h):
        t = 2*i/n-1
        return wall.pt(s+t*width/2, z+rise*(1-t*t)+h, .122)

    for j in range(n):
        m.quad(edge(j, 0), edge(j+1, 0), edge(j+1, height), edge(j, height), paint)


def opening(m, wall, s, z, width, h, entrance=False):
    assert width > .3 and h > .5
    tall = h > 2.5
    paint = room_window("49606a" if tall else "536d7b", *wall.pt(s, z))
    wall.panel(s, z, width, h, IRON, .04)
    wall.panel(s, z+.09, width-.15, h-.18, paint, .075)
    wall.panel(s, z+h*.54, width-.14, .085, IRON, .109)
    if tall:
        wall.panel(s, z+h*.31, width-.14, .08, IRON, .11)
    if m.detail:
        for sign in (-1, 1):
            wall.box(s+sign*(width/2+.045), z, .09, .17, h, RUST, .06)
        wall.box(s, z-.105, width+.19, .27, .115, STONE, .085)
        if entrance:
            wall.box(s+.31, z+1.01, .05, .14, .34, "c19966", .15)
    else:
        wall.panel(s, z-.105, width+.19, .115, STONE, .13)
    if m.detail or wall.a[0] == wall.b[0]:
        arch_band(m, wall, s, z+h-.05, width+.31, .105, .17, RUST)
    else:
        wall.panel(s, z+h, width+.25, .14, RUST, .115)


def kent(m, wall):
    for i in range(7):
        s = Y+(i-3)*2.01
        if i not in (2, 3):
            opening(m, wall, s, .20, 1.03, 3.16, i == 0)
        opening(m, wall, s, 5, .96, 1.91)
        if i != 3:
            opening(m, wall, s, 8.47, .96, 1.91)
    arch_band(m, wall, Y, 10.13, 2.22, .17, .34, IRON)

    # Four leaves under a single flat brick header.
    mid = Y-1.005
    wall.box(mid, .04, 3.57, .13, 3.19, metal("553d34"), .025)
    for i in range(4):
        s = mid+(i-1.5)*.86
        tint = room_window("41545a", *wall.pt(s, .14))
        for j in range(3):
            wall.panel(s, .15+j*1.02, .75, .91, tint, .121)
    wall.box(mid, 3.23, 4.15, .23, .41, brick("bc7155"), .053)
    wall.box(Y-6.03, 0, 1.67, .84, .11, "99897c", .39)
    wall.box(Y-6.03, .11, 1.38, .54, .09, STONE, .24)
    wall.box(Y, 11.32, 2*Y, .18, .115, RUST, .06)
    wall.box(Y, 11.92, 2*Y, .33, .21, RUST, .09)
    for i in range(13):
        wall.box(.24+i*(2*Y-.48)/12, 11.435, .18, .255, .485, RED, .081)
    if m.detail:
        for i in range(58):
            wall.box(.17+i*.256, 11.80, .135, .175, .12, "b3654b", .084)
        for s in (Y-3.02, Y+3.02):
            for z in (4.08, 7.53):
                m.beam(wall.pt(s, z), wall.pt(s, z, .16), .125, IRON, 10)


def escape(m):
    # North 8th side, paired landings with open iron stair.
    for z in (4.68, 8.15):
        m.box(-2, Y+.62, z-.14, 5.4, 1.32, .14, IRON)
        m.box(-2, Y+1.2, z+.98, 5.34, .08, .08, IRON)
        n = 28 if m.detail else 6
        for i in range(n+1):
            m.box(-4.62+5.24*i/n, Y+1.2, z, .05, .06, .98, IRON)
        for x in (-4.62, .62):
            m.box(x, Y+.58, z+.98, .075, 1.16, .085, IRON)
            m.beam((x, Y, z-1), (x, Y+1.17, z-.12), .063, IRON, 4)
    for dy in (.23, .98):
        m.beam((-4, Y+dy, 4.65), (0, Y+dy, 8.1), .095, IRON, 4)
    if m.detail:
        for i in range(16):
            m.box(-3.9+.25*i, Y+.60, 4.72+i*.2156, .26, .82, .059, IRON)
    for x in (-4.32, -3.68):
        m.box(x, Y+.31, 8.15, .07, .08, 5, IRON)
        m.box(x, Y+.14, 11.55, .07, .36, .09, IRON)
    for i in range(15):
        m.box(-4, Y+.31, 8.42+.33*i, .61, .06, .06, IRON)


def rooftop(m):
    # Short raised perimeter and pale strip behind the Kent parapet.
    for y in (-Y+.092, Y-.092):
        start = TURN if y < 0 else -X
        m.box((X+start)/2, y, 11.8, X-start, .184, .33, RED)
    m.box(-X+.09, (Y+INSET)/2, 11.8, .18, Y-INSET-.368, .33, RED)
    m.box(X-.092, 0, 11.8, .184, 2*Y-.368, .33, RED)
    m.box(X-.034, 0, 12.13, .51, 2*Y+.14, .104, STONE)
    # Dark grid over the long wing, with shorter spans by the light well.
    steel = metal("494946")
    for i in range(9):
        x = -14.4+3.28*i
        start = -3.09 if i <= 2 or i >= 7 else .24
        m.box(x, (start+7.04)/2, 11.8, .14, 7.04-start, .68, steel)
        if i < 8:
            m.box(x+1.64, (start+7.04)/2, 12.21, 3.14, 7.04-start, .18,
                  standing_seam("817f79" if i%2 else "918d86"))
            for y in (start+.1, 3.44, 6.94):
                m.box(x+1.64, y, 12.39, 3.14, .13, .12, steel)
            if m.detail:
                for j in range(1, 8):
                    m.box(x+.41*j, (start+7.04)/2, 12.39, .041, 7.04-start, .046, steel)
    # Access core on the return, above the smaller service roof.
    m.box(5.12, -5.48, 11.8, 2.96, 2.88, 2.4, brick("96604c"))
    m.box(5.12, -5.48, 14.2, 3.18, 3.09, .18, ROOF)
    m.box(5.12, -5.48, 14.38, 1.37, 1.21, .39, metal("ddd8cd"))
    m.box(7.84, -6.12, 11.8, 1.86, 1.14, .82, metal("747a77"))
    if m.detail:
        for i in range(6):
            m.box(7.13+.28*i, -6.12, 12.62, .13, 1, .05, ROOF)
        m.wall((6.6, -4.04), (3.64, -4.04)).panel(1.4, 11.8, 1, 2.1, IRON)
    m.box(-8.8, -6.99, 6.4, 12.15, .18, .28, STONE)


def build(m):
    main = [(TURN, -Y), (X, -Y), (X, Y), (-X, Y), (-X, INSET), (TURN, INSET)]
    m.prism(main, 0, 11.8, RED, ROOF)
    m.prism([(-X, -Y), (TURN, -Y), (TURN, INSET), (-X, INSET)],
            0, 6.4, brick("a35945"), "d4c7ae")
    kent(m, m.wall(main[1], main[2]))
    north = m.wall(main[2], main[3])
    rear = m.wall(main[3], main[4])
    south = m.wall(main[0], main[1])
    low = m.wall((-X, -Y), (TURN, -Y))
    for wall, count in ((north, 12), (rear, 5), (south, 5), (low, 7)):
        for i in range(count):
            s = (i+.5)*wall.length/count
            if wall != north or i not in (0, 10):
                opening(m, wall, s, .86, 1.17, 2.38)
            if wall != low:
                for z in (5, 8.47):
                    opening(m, wall, s, z, 1.08, 1.91)
    inset = m.wall(main[4], main[5])
    for i in range(7):
        opening(m, inset, 1.4+2.56*i, 8.47, 1.08, 1.91)
    escape(m)
    rooftop(m)
