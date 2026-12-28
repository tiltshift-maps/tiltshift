"""Western house of the 458–460 pair. Local north faces West 23rd."""
from math import cos, sin, pi
from art import brick, glass, leaf, metal, room_window, warm

PLACE = dict(name="460 West 23rd Street", at=[-74.003760269931, 40.747279276229],
             angle=-29.06255, group="building", replace=[[0, 0, 2, 3]],
             # Only the CityGML overrun within 460. Follow the slight party-wall skew.
             buildingCut=[[(-3.1568, -8.597), (-2.5768, -8.597067),
                           (-2.57489, 7.862933), (-3.15489, 7.863)]],
             frame=320, view=[0, 6.6, 11.3, 20.65, 55, -132], detail=72)

PLAN = [(-3.15785, -8.59881), (3.15585, -8.59881),
        (3.15785, 8.59881), (-3.15586, 8.59881)]
IRON = metal("292b30")
TRIM = "d09a7d"
SASH = "37292a"


def opening(m, wall, s, floor, front):
    z, h = [(.78, 1.63), (4.32, 2.92), (9.1, 2.38),
            (12.81, 2.13), (16.27, 1.57)][floor]
    w = (1.04, 1.19, 1.12, 1.08, 1.02)[floor]
    paint = room_window("425364", *wall.pt(s, z))
    rise = .13 if front and floor != 1 else 0

    def sash(width, bottom, top, color, out):
        wall.panel(s, bottom, width, top-bottom, color, out)
        if rise:
            for j in range(6):
                def edge(i):
                    return wall.pt(s+width*(i/6-.5), top+rise*(1-(i/3-1)**2), out)
                m.tri(wall.pt(s, top, out), edge(j+1), edge(j), color)

    sash(w+.16, z-.08, z+h+.085, SASH, .028)
    sash(w, z, z+h, paint, .055)
    wall.panel(s, z+h*.49, w, .065, SASH, .082)
    wall.box(s, z-.17, w+.38, .26, .13, TRIM if front else "bca991", .08)
    if m.detail:
        for k in (-1, 1):
            wall.box(s+k*w*.46, z-.31, .15, .19, .15, "a56c58", .055)
        wall.panel(s, z, .035, h+rise, SASH, .085)
        for t in (.245, .745):
            wall.panel(s, z+h*t, w, .033, SASH, .085)
        if front and floor and abs(s-5.2) < .1:
            wall.panel(s, z-.72, .85, .44, "57403b")
            for i in range(5):
                wall.panel(s, z-.68+i*.08, .81, .034, "9a7260", .07)


def entry(m, wall):
    s = wall.length/2-2.04
    wall.panel(s, 0, 1.46, 3.07, "261e1c")
    wall.panel(s, .06, 1.15, 2.32, "52342d", .067)
    wall.panel(s, 2.48, 1.2, .45, glass("51494a"), .066)
    for i in range(18):
        def oval(j):
            a = j*pi/9
            return wall.pt(s+.27*cos(a), 1.46+.7*sin(a), .1)
        m.tri(wall.pt(s, 1.46, .1), oval(i), oval(i+1), glass("243340"))
    for k in (-1, 1):
        wall.box(s+k*.88, 2.62, .12, .24, .21, IRON, .1)
        m.ellipsoid(*wall.xy(s+k*.88, .21), 2.56, .125, .125, .14,
                    warm("ffe1ae"), 8, 4)
        wall.panel(s+k*.25, .19, .41, .43, "382726", .092)
    wall.box(s+.45, .96, .065, .085, .25, metal("c4975a"), .1)
    # The path runs between two iron fences in the planted forecourt.
    m.box(2.04, 10.54, 0, 1.94, 3.9, .09, "a58b80")
    m.box(-1.03, 10.54, 0, 4.16, 3.9, .22, "715548")
    for i in range(6):
        m.ellipsoid(-2.68+i*.65, 11.73, .69, .46, .56, .59+.08*(i%3),
                    leaf(("496040", "61784a")[i%2]), 8, 4)
    for a, b in [((-3.08, 12.46), (1.04, 12.46)),
                 ((1.04, 12.46), (1.04, 8.61)), ((3.06, 8.61), (3.06, 12.46))]:
        fence = m.wall(a, b)
        for z in (.23, 1.18):
            fence.box(fence.length/2, z, fence.length, .066, .065, IRON)
        if m.detail:
            # Paired pickets joined by round iron heads.
            for j in range(10):
                center = (j+.5)*fence.length/10
                for i in range(6):
                    def point(k):
                        return fence.pt(center+fence.length/20*cos(k*pi/6), .94+.19*sin(k*pi/6))
                    m.beam(point(i), point(i+1), .021, IRON)
        n = 20 if m.detail else 6
        for i in range(n+1):
            fence.box(fence.length*i/n, .08, .06, .06, 1.18, IRON)


def roof(m):
    for k in (-1, 1):
        m.box(k*3.05, 0, 19.46, .19, 17.18, .32, "745247")
        m.box(0, k*8.49, 19.46, 5.91, .2, .32, "90776c")
    for x, y, w, d in [(-1.58, 5.26, 1.78, 1.38), (-1.32, -5.58, 1.95, 1.22)]:
        m.box(x, y, 19.46, w, d, .38, "92867c")
        m.box(x, y, 19.84, w-.18, d-.18, .07, glass("475766"))
        if m.detail:
            for i in (-1, 0, 1):
                m.box(x+i*.43, y, 19.91, .047, d-.15, .05, IRON)
    m.box(-1.62, -.7, 19.46, .93, .84, .86, brick("a36049"))
    for x in (-1.84, -1.4):
        m.column(x, -.7, 20.32, .17, .28, "be8165", 8, cap="423735")
    m.box(.58, 4.36, 19.46, 1.18, 1.27, .67, metal("999895"))
    m.column(.58, 4.36, 20.13, .41, .08, IRON, 10)
    for x, y in [(2.27, 2.6), (.22, -2.16), (-2.42, -3.76), (1.91, -6.52)]:
        m.column(x, y, 19.46, .135, .55, IRON, 8)


def build(m):
    m.prism(PLAN, 0, 19.46, brick("886455"), cap="504f54")
    front, back = m.wall(PLAN[2], PLAN[3]), m.wall(PLAN[0], PLAN[1])
    front.panel(front.length/2, 0, 6.314, 3.1, "a96a52", .012)
    front.panel(front.length/2, 3.1, 6.314, 15.41, "be826a", .012)
    back.panel(back.length/2, 0, 6.314, 19.45, brick("bc927a"), .012)
    front.box(3.157, 3.08, 6.31, .21, .15, TRIM, .055)
    for wall in (front, back):
        for floor in range(5):
            for bay in (-1, 0, 1):
                if wall is front and not floor and bay == -1:
                    continue
                opening(m, wall, wall.length/2+bay*2.04, floor, wall is front)
    entry(m, front)
    for z, d, h, color in [(18.46, .22, .19, "443736"), (18.65, .16, .66, "51403b"),
                           (19.31, .54, .16, "302d2d"), (19.47, .68, .18, "4a4140"),
                           (19.65, .76, .13, "75635a")]:
        front.box(3.157, z, 6.31, d, h, color, d*.5)
    if m.detail:
        for s in (.24, 1.99, 2.29, 4.03, 4.33, 6.07):
            front.box(s, 18.53, .19, .32, .78, "322c2a", .3)
            front.box(s, 19.02, .23, .22, .29, "68534b", .49)
        for i in range(27):
            front.box(.16+i*.23, 19.21, .107, .15, .1, "907465", .235)
    roof(m)
