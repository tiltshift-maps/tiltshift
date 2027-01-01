"""Corndiac Building. Local +x runs back from Fifth Avenue."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="139 Fifth Avenue", group="building",
             at=[-73.99039159, 40.73976665], angle=-29.469915,
             replace=[[0, 0, 3, 3]], view=[-20.45, -.2, 17.2, 20.62, 36, 118])

# Keep the CityGML street wall and court. The north jamb returns to the
# photogrammetric line shared with 141, ending at its lower rear corner.
PLAN = [(-20.324, 4.894), (-20.280, -5.347), (13.783, -5.409),
        (13.819, -7.759), (19.191, -7.738), (21.486, -7.733),
        (21.499, 3.042), (9.211, 3.062), (9.174, 4.908),
        (3.75, 4.905), (3.75, 5.625), (-20.85, 5.625), (-20.85, 4.894)]
IRON = metal("393439")
TRIM = metal("595252")
STONE = ashlar("e5d7bc")
SAND = brick("d4ab78")


def build(m):
    # The lower return meets the low building on 20th at its surveyed edge.
    lower = PLAN[:3] + [(13.808, -7.002), (20.945, -7.031),
                       (20.946, -7.734)] + PLAN[5:]
    body = brick("aa8066")
    m.prism(lower, 0, 10.4, body, cap=False)
    m.prism(PLAN, 10.4, 26.9, body, cap="948e88")
    facade = m.wall(*PLAN[:2])
    c = facade.length / 2

    def ledge(z, depth, height, paint, width=10.22):
        facade.box(c, z, width, depth, height, paint, depth/2)

    def teeth(z, count, depth, height, paint):
        for i in range(count):
            facade.box(c-5+(i+.5)*10/count, z, min(.29, 4/count),
                       depth, height, paint, depth/2+.05)

    # Broad central shop and two sidelights, with the office door at right.
    facade.panel(c, 0, 10.24, 9.68, STONE, .035)
    for z, h in [(.16, 4.15), (5.62, 3.15)]:
        for j, (s, w) in enumerate([(-2.95, 1.48), (0, 3.94), (2.95, 1.48)]):
            x = c+s
            facade.panel(x, z, w+.13, h+.12, "86745f", .08)
            pane = room_window("446275", *facade.pt(x, z))
            facade.panel(x, z+.06, w, h, pane, .13)
            if m.detail:
                facade.panel(x, z+h-.87, w, .095, STONE, .18)
                if j == 1:
                    facade.panel(x, z, .065, h, STONE, .18)
                    if z < 1:
                        for dx in (-1, 1):
                            facade.panel(x+dx, z, .08, h-.87, STONE, .18)
                        facade.panel(x, 2.72, w, .12, STONE, .18)
                elif z > 1 or j == 0:
                    facade.panel(x, z+h-1.85, w, .075, STONE, .18)
                else:
                    facade.panel(x, .18, 1.23, 2.91, IRON, .18)
                    facade.panel(x, .35, 1.04, 2.58, pane, .23)
                    facade.box(x-.39, 1, .05, .1, .61, "c69c61", .31)
    for dx in (-2.09, 2.09):
        for z, h in [(0, 4.48), (5.5, 3.42)]:
            x = c+dx
            m.column(*facade.xy(x, .19), z, .16, h, STONE, 10)
            facade.box(x, z+h-.29, .46, .44, .29, STONE, .21)
            facade.box(x, z, .39, .43, .36, STONE, .21)
    for z in (4.45, 5.32, 8.94, 9.78):
        ledge(z, .48 if z > 9 else .32, .16, IRON)
        if m.detail:
            teeth(z-.13, 43, .21, .13, TRIM)
    if m.detail:
        for dx in (-4.34, 4.34):
            facade.box(c+dx, 2.22, .18, .27, .62, IRON, .24)
            facade.box(c+dx, 2.36, .2, .21, .34, "e1c390", .32)

    facade.panel(c, 9.94, 10.24, 15.79, SAND, .04)
    for side in (-1, 1):
        facade.panel(c+side*4.87, 9.94, .49, 15.7, brick("ae835e"), .09)
        if m.detail:
            for i in range(31):
                facade.panel(c+side*4.55, 10.02+i*.5, .17, .23, "b78b64", .09)
    for level, z in enumerate((10.15, 14.01, 17.86, 21.73)):
        for j in range(4):
            x = c+(j-1.5)*2.22
            pane = room_window(("445965", "536871", "39505f")[(j+level)%3],
                               *facade.pt(x, z))
            if level == 3:
                for width, paint, out in [(1.69, "af8055", .09), (1.52, "efd09b", .14),
                                          (1.29, IRON, .19), (1.06, pane, .24)]:
                    facade.arch(x, z, width, 2.21+width/2, paint, out)
            else:
                facade.panel(x, z, 1.24, 2.74, IRON, .105)
                facade.panel(x, z+.08, 1.04, 2.55, pane, .16)
                if m.detail:
                    facade.box(x, z+2.74, 1.41, .19, .21, brick("bf9266"), .13)
            facade.box(x, z-.085, 1.45, .35, .095, STONE, .18)
            if m.detail:
                for dy in (1.14, 2.19):
                    facade.panel(x, z+dy, 1.14, .089, IRON, .29)
        if level:
            ledge(z-.17, .12, .075, "efd4ac")

    ledge(13.8, 1.02, .18, IRON, 5.46)
    facade.box(c, 13.96, 5.46, .1, .69, TRIM, .96)
    facade.box(c, 14.65, 5.54, .17, .08, IRON, .96)
    for side in (-1, 1):
        facade.box(c+side*2.68, 13.97, .1, .89, .74, IRON, .5)
    if m.detail:
        for i in range(6):
            facade.box(c+(i-2.5)*1.04, 13.61, .11, .81, .19, TRIM, .41)
            facade.panel(c+(i-2.5)*.89, 14.06, .8, .49, IRON, 1.04)
    ledge(25.37, .28, .2, TRIM)
    ledge(25.57, .21, .89, IRON)
    teeth(25.7, 13, .76, .75, TRIM)
    ledge(26.45, 1, .23, IRON)
    ledge(26.68, 1.09, .22, TRIM)
    if m.detail:
        teeth(25.16, 48, .23, .2, TRIM)
        ledge(26.77, 1.14, .06, metal("96877b"))

    # Blind party walls. Small rear court has borrowed light above the low roof.
    court = m.wall(PLAN[4], PLAN[5])
    back = m.wall(PLAN[5], PLAN[6])
    for z in (10.99, 14.85, 18.70, 22.57):
        for wall, count in ((court, 1), (back, 4)):
            for i in range(count):
                x = (i+.5)*wall.length/count
                wall.panel(x, z, 1.13, 2.1, room_window("42525a", *wall.pt(x, z)), .06)
                if m.detail:
                    wall.panel(x, z+1, 1.14, .09, IRON, .12)
                    wall.box(x, z-.1, 1.32, .22, .1, "bea693", .1)

    m.prism([PLAN[2], PLAN[3], PLAN[4], (19.168, -4.521), (13.795, -4.541)],
            26.9, 29.7, brick("927568"), cap="c6beb1")
    for i in (1, 5, 6, 7, 8, 9, 10):
        wall = m.wall(PLAN[i], PLAN[(i+1)%len(PLAN)])
        wall.box(wall.length/2, 26.9, wall.length, .18, .33, "c1b5a6", -.1)
    for x, y in ((7.4, -.7), (10.35, -.7), (17, .94)):
        m.box(x, y, 26.9, 2.35, 1.95, .82, metal("989b98"), top="c8c7bf")
        if m.detail:
            m.column(x, y, 27.72, .69, .08, IRON, 14)
            for k in range(5):
                m.box(x, y+(k-2)*.22, 27.8, 1.1, .058, .05, "adaaa3")
