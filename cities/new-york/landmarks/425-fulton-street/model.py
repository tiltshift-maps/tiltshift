"""Fulton to Willoughby, Brooklyn block 150 lot 10."""
from art import brick, metal, glass, window

PLACE = dict(name="425 Fulton Street", at=[-73.98798709, 40.69202143],
             group="building", replace=[[0, 0, 3, 3]],
             view=[-3.05, -16.3, 4.7, 20.45, 61, 13], frame=345)

# East side meets the four vertices of the rendered party wall at 427.
PLAN = [(-6.928, -16.014), (.16645, -19.54), (3.74645, -6.65),
        (4.27645, -4.72), (5.28645, 17.99), (-2.505, 18.335),
        (-3.433, -2.542)]
IRON = metal("302e32")
CAP = metal("615856")
BUFF = brick("a1826c")


def build(m):
    front = m.wall(*PLAN[:2])
    back = m.wall(*PLAN[4:6])
    # Deep door well between the two shallow display cases.
    recess = [(s, d) for s, d in [
        (.72, 0), (.72, -.16), (3.53, -.16), (3.53, -.62),
        (5.71, -.62), (5.71, -.16), (7.26, -.16), (7.26, 0)]]
    lower = PLAN[:1] + [front.xy(s, d) for s, d in recess] + PLAN[1:]
    m.prism(lower, -2, 3.57, brick("876950"), cap=False)
    m.prism(PLAN, 3.57, 8.4, BUFF, cap="e6e2d6", bottom=True)

    def lights(wall, edges, sill, head, depth, occupied, colors):
        # One occupancy choice per opening, shared across transoms and LODs.
        for i, (a, b) in enumerate(zip(edges, edges[1:])):
            size = b-a-.09
            assert size > 0 and head-sill > .1
            x = (a+b)/2
            paint = (window if i in occupied else glass)(colors[i % len(colors)])
            wall.box(x, sill, size, .09, head-sill, paint, depth+.025)
            if m.detail and sill < 1:
                wall.box(x, .28, size+.01, .1, .115, CAP, depth+.08)
                wall.box(x, 1.03, size, .065, .042, IRON, depth+.091)
        for x in edges:
            wall.box(x, sill-.03, .09, .145, head-sill+.06, IRON, depth+.035)
        for z in [sill-.08, head]:
            wall.box((edges[0]+edges[-1])/2, z, edges[-1]-edges[0]+.1,
                     .18, .08, IRON, depth+.03)

    low = ["40505a", "53717c", "33454d", "475962"]
    high = ["97afb7", "aac0c5", "829da9", "91acbc"]
    lights(front, [.78, 2.08, 3.47], .19, 2.29, -.16, {1}, low)
    lights(front, [3.59, 4.62, 5.65], .15, 2.29, -.62, set(), low)
    lights(front, [5.77, 7.2], .19, 2.29, -.16, set(), low)
    lights(front, [.78, 2.08, 3.53, 5.71, 7.2], 2.46, 3.48, -.16, {1}, low)
    front.box(4.62, 2.3, 2.18, .55, .08, IRON, -.355)
    front.box(4, 3.54, 6.88, .63, .21, IRON, .19)
    lights(front, [.74, 2.36, 3.98, 5.6, 7.22], 5.25, 6.88, 0, {2}, high)
    front.box(3.98, 5.12, 6.69, .23, .08, CAP, .07)
    if m.detail:
        front.box(4, 3.71, 6.95, .69, .055, CAP, .21)
        for x, depth in [(1.8, -.16), (4.47, -.62), (4.77, -.62)]:
            front.box(x, .94, .048, .12, .54, metal("c1b49b"), depth+.12)
        for i in range(43):
            front.box(.725+i*.155, 6.97, .139, .06, .205,
                      ["96765c", "b09175", "aa896e"][i % 3], .014)

    # The Willoughby elevation has a pale blind apron and tall dark glazing.
    back.box(3.89, .05, 7.77, .15, 8.42, "d5c3aa", .055)
    back.box(3.89, 3.76, 7.68, .23, .13, CAP, .1)
    lights(back, [.51, 2.2, 3.89, 5.58, 7.27], 4.03, 6.64, .12, {0}, low)
    lights(back, [.61, 1.79, 2.97], .21, 2.74, .12, set(), low)
    back.box(5.24, .23, 3.9, .12, 2.69, metal("847973"), .16)
    if m.detail:
        for j in range(13):
            back.box(5.24, .36+j*.2, 3.84, .09, .038, CAP, .21)
        back.box(3.89, 5.92, 6.84, .14, .069, IRON, .2)

    for wall, height, color in [(front, 9.96, BUFF), (back, 9.41, "d5c3aa")]:
        x = wall.length/2
        wall.box(x, 8.4, wall.length, .31, height-8.4, color, -.155)
        wall.box(x, height, wall.length, .47, .09, CAP, -.115)
        wall.box(x, height-.36, wall.length-.06, .46, .13, "c5ad93", -.045)
        if m.detail:
            wall.box(x, height-.43, wall.length-.1, .52, .07, IRON, -.05)
    for i in (1, 2, 3, 5, 6):
        side = m.wall(PLAN[i], PLAN[(i+1) % len(PLAN)])
        side.box(side.length/2, 8.4, side.length-.07, .17, .27, "95867a", -.095)

    # White membrane, two plant clusters and a taller west access housing.
    m.box(-.55, 7.25, 8.4, 3.42, 3.26, 2.05, brick("958574"))
    m.box(-.55, 7.25, 10.45, 3.59, 3.43, .14, metal("aaa9a3"))
    m.box(.22, 5.61, 8.41, 1.02, .1, 1.86, CAP)
    for x, y, angle, length in [(-1.68, -10.7, -.26, 3.79), (2.99, 10.55, -.044, 2.95)]:
        m.box(x, y, 8.4, length+.28, 2, .24, CAP, angle)
        m.box(x, y, 8.64, length, 1.77, 1.16, metal("afa99d"), angle)
        if m.detail:
            from math import cos, sin
            for dx in (-.7, .7):
                a, b = x+dx*cos(angle), y+dx*sin(angle)
                m.column(a, b, 9.8, .55, .045, IRON, 12)
                m.column(a, b, 9.845, .14, .045, CAP, 8)
                for k in range(4):
                    m.box(a, b, 9.843, 1.09, .037, .03, "817f78", angle+k*.7854)
    for x, y in [(1, 15.88), (-1.22, 2.85), (.68, -.75), (-1.4, -5.25)]:
        m.column(x, y, 8.4, .21, .55, CAP, 8)
        m.column(x, y, 8.95, .29, .09, "bcb7ab", 8)
