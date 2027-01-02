"""Bow-front Greek Revival house. Local x runs toward Fifth Avenue."""
from art import brick, glass, metal, room_window, warm

PLACE = dict(name="9 West 16th Street", at=[-73.99356365, 40.73793991],
             angle=-29.09179, group="building", replace=[[0, 0, 2, 2]],
             frame=348, view=[1.95, -6.3, 8.2, 20.9, 37, 55])

red = brick("b45d47")
back = brick("946255")
iron = metal("292d32")
stone = "644638"
cream = "f2e5cf"
roof = "dedbd0"
front, east, rear = -10.318, 5.516, 7.928


def west(y):
    # East edge of tile command 269 up to the rear jog.
    return -4.286 + .021 * (y + 12.693) / 24.901


def build(m):
    bow = [(west(front), front), (-3.98, -10.63), (-3.45, -11.04),
           (-1.75, -11.59), (-1.13, -11.65), (-.51, -11.59),
           (1.19, -11.04), (1.72, -10.63), (2.02, front)]
    face = bow + [(east, front)]
    plan = face + [(east, 5.3), (west(5.3), 5.3)]
    m.prism(plan, 0, 3.13, "846151", cap=False)
    m.prism(plan, 3.13, 15.45, red, cap=roof)

    def ribbon(path, z, height, inset, reach, paint):
        ring = [(x, y-reach) for x, y in path]
        ring += [(x, y+inset) for x, y in reversed(path)]
        m.prism(ring, z, z+height, paint, bottom=True)

    ribbon(face, 15.12, .33, .05, .18, iron)
    ribbon(face, 15.45, .35, .24, .41, iron)
    if m.detail:
        ribbon(face, 15.71, .06, -.37, .49, "535353")
        ribbon(face, 15.02, .10, .02, .14, iron)
        for wall in m.walls(face)[1:-1]:
            n = max(1, round(wall.length/.51))
            for i in range(n):
                wall.box((i+.5)*wall.length/n, 14.87, .13, .27, .58, iron, .16)

    def sash(wall, x, z, w, h, broad=False, base=False):
        assert w > .25 and h > .25
        pane = room_window("476071", *wall.pt(x, z+.70))
        wall.panel(x, z, w, h, cream if not base else iron, .035)
        wall.panel(x, z+.08, w-.16, h-.16, pane, .067)
        wall.box(x, z-.11, w+.18, .23, .11, iron, .08)
        wall.box(x, z+h, w+.18, .19, .19, iron, .07)
        if broad:
            for side in (-1, 1):
                wall.panel(x+side*w*.355, z+.08, .23*w, h-.16, "ded7c7", .092)
                if m.detail:
                    for i in range(1, 10):
                        wall.panel(x+side*w*.355, z+.08+i*(h-.16)/10, .21*w, .026, "ad9e8b", .11)
        wall.panel(x, z+h*.55, w-.12, .065, cream, .12)
        if m.detail:
            wall.box(x, z+h+.19, w+.29, .27, .075, "493b35", .09)
            for side in (-1, 1):
                wall.panel(x+side*w*(.09 if broad else .15), z+.08, .036, h-.16, cream, .103)
            for f in (.27, .77):
                wall.panel(x, z+h*f, w*.48 if broad else w-.16, .035, cream, .106)
            if base:
                for i in range(-3, 4):
                    wall.box(x+i*.155, z, .04, .045, h, iron, .14)

    for j in (2, 5):
        wall = m.wall(bow[j], bow[j+1])
        for z, h in ((.59, 1.92), (3.35, 3.06), (8.03, 2.39), (12.19, 1.94)):
            sash(wall, wall.length/2, z, 1.27, h, base=z < 1)

    right = m.wall(*face[-2:])
    for z, h in ((4.16, 2.3), (8.03, 2.39), (12.19, 1.94)):
        sash(right, 1.66, z, 2.14, h, broad=True)
    for x in (.4, 2.92):
        right.box(x, 4, .32, .21, 2.58, stone, .095)
        if m.detail:
            for dx in (-.09, 0, .09):
                right.panel(x+dx, 4.13, .04, 2.3, "906e55", .22)
    right.box(1.66, 6.58, 3.02, .37, .2, stone, .13)

    # Ground entry shifts left of the tripartite openings.
    portal = m.wall((1.3, front), (east, front))
    portal.box(2.08, 0, 4.16, .64, 3.85, stone, .30)
    portal.box(2.08, 3.85, 4.23, .88, .15, "745442", .35)
    for i in range(4):
        x = .16 + i*1.28
        portal.box(x, 0, .26, .28, 2.86, "775545", .71)
        portal.box(x, 2.86, .35, .34, .13, "916f58", .74)
        portal.box(x, 3.45, .17, .35, .40, stone, .72)
        if i < 3:
            portal.panel(x+.64, .03, 1.02, 2.83, iron, .64)
            portal.panel(x+.64, .22, .87, 2.45, glass("303639"), .67)
            if m.detail:
                for k in range(-2, 3):
                    portal.panel(x+.64+.15*k, .22, .04, 2.45, "67564a", .70)
                portal.panel(x+.64, .74, .87, .09, iron, .72)
    portal.box(.80, 3.35, .16, .18, .25, warm("ffca80"), .69)

    # Follow the bow with ironwork and returned ends.
    ribbon(bow[:-1], 3.13, .17, .04, .87, iron)
    def fence(path, z, h):
        for a, b in zip(path, path[1:]):
            wall = m.wall(a, b)
            n = max(1, round(wall.length/(.18 if m.detail else .51)))
            for i in range(n+1):
                if i == n and b != path[-1]:
                    continue
                m.box(*wall.xy(i*wall.length/n), z, .048, .048, h, iron)
            for level in (.11, h-.06):
                wall.box(wall.length/2, z+level, wall.length, .075, .06, iron)
            if m.detail:
                for i in range(0, n-1, 2):
                    x = (i+1)*wall.length/n
                    for s in (-1, 1):
                        m.wire(wall.pt(x, z+.5*h), wall.pt(x+s*wall.length/n, z+.15), .019, iron)
                        m.wire(wall.pt(x, z+.5*h), wall.pt(x+s*wall.length/n, z+h-.1), .019, iron)
    fence([(-4.23, front+.01)] + [(max(-4.23,x), y-.8) for x,y in bow[:-1]] + [(1.72, front-.59)], 3.30, .92)
    fence([(-4.21, -11), (-4.21, -13.12), (1.18, -13.12), (1.18, -11.09)], 0, 1.08)

    # Set-back upper dwelling, twin rear terraces and two-storey ell.
    m.prism([(west(-8.96), -8.96), (east, -8.96), (east, 5.3),
             (west(5.3), 5.3)], 15.45, 18.9, "c7bba8", cap=roof)
    for l, r, h in [(west(5.3), 1.43, 12.8), (1.43, east, 14.7)]:
        end = west(rear) if l < 0 else l
        m.prism([(l, 5.3), (r, 5.3), (r, rear), (end, rear)], 0, h, back, cap="a49989")
    m.prism([(west(rear), rear), (-1.347, rear), (-1.347, 13.865),
             (-4.278, 13.865), (-4.278, 13.131), (-4.265, 12.208)],
            0, 7.9, back, cap=roof)
    for a,b,levels,count in [
            ((east, rear), (1.43, rear), [1,4.6,8.4,11.9], 2),
            ((1.43, rear), (west(rear), rear), [8.5], 3),
            ((-1.347, 13.865), (-4.278, 13.865), [1,4.6], 2),
            ((-1.347, rear), (-1.347, 13.865), [1,4.6], 3),
            ((east, 5.3), (west(5.3), 5.3), [16.04], 4),
            ((west(-8.96), -8.96), (east, -8.96), [16.04], 4)]:
        wall = m.wall(a,b)
        for z in levels:
            for i in range(count):
                x = wall.length*(i+.5)/count
                w = min(1.46, wall.length/count-.48)
                assert w > .2
                wall.panel(x, z, w, 1.81, room_window("4c6570", *wall.pt(x,z)))
                if m.detail:
                    wall.box(x, z-.1, w+.17, .2, .1, cream, .06)
                    wall.panel(x, z+.91, w, .058, cream, .071)
                    wall.panel(x, z, .052, 1.81, cream, .086)
    for x,y,w,d in [(-2.5,-3,2.6,5.8),(2.94,2,2.4,4.5)]:
        m.box(x, y, 18.9, w, d, .035, "eeeade")
    for x in (-2.65,-1.36,.02):
        m.box(x, -6.59, 18.9, .95, 1.28, .27, metal("857f74"))
        m.box(x, -6.59, 19.17, .79, 1.13, .07, glass("647479"))
        if m.detail:
            m.box(x, -6.59, 19.24, .05, 1.13, .04, iron)
    m.box(3.88, -5.84, 18.9, 1.85, 2.4, .48, metal("918b7c"))
    for y in (-6.35,-5.33):
        m.column(3.88, y, 19.38, .43, .12, iron, 12)
        m.column(3.88, y, 19.5, .18, .04, "b9b4a6", 8)
