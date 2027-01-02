"""Tenth Avenue shop pair. x increases from the yard to the avenue."""
from art import brick, glass, metal, room_window

X, Y = 8.437, 6.2535
PLACE = dict(name="285–287 Tenth Avenue", at=[-74.00284073, 40.74996398],
             group="building", angle=-29.370219, view=[4, 0, 4, 20.38, 52, -98],
             frame=485, replace=[[0, 0, 2, 2]])

iron = metal("303237")
edge = metal("666565")
clay = brick("985443")
stone = "c3ad93"


def build(m):
    # Leave space for the deep jambs in front of the recessed shop glass.
    back = X - .24
    m.box(-.12, 0, 0, 2*X-.24, 2*Y, 8.2, brick("93594a"), top="a89e90")
    face = m.wall((back, 0), (back, 1))
    rear = m.wall((-X, 0), (-X, -1))

    def course(a, b, z, h, paint, depth=.24):
        face.box((a+b)/2, z, b-a, depth, h, paint, depth/2)

    for a, b in [(-Y,-5.88), (-1.53,-1.36), (-.15,.25), (5.98,Y)]:
        course(a, b, 0, 3.84, iron)
    course(-Y, Y, 3.84, .44, "a18a73")
    course(-Y, Y, 4.28, .62, clay)
    course(-Y, Y, 6.98, 1.22, clay)
    for a, b in [(-Y,-5.65), (-.52,.52), (5.65,Y)]:
        course(a, b, 4.9, 2.08, clay)
    course(-Y, Y, 4.13, .11, stone, .32)
    course(-Y, Y, 7.97, .12, "78463b", .29)
    if m.detail:
        course(-Y, Y, 3.77, .07, edge, .31)
        course(-Y, Y, 7.83, .07, "b66e52", .27)

    def glazing(wall, a, b, z, h, count, split, tint, doors=()):
        step = (b-a)/count
        wall.panel((a+b)/2, z, b-a, h, iron, .025)
        for i in range(count):
            s = a+(i+.5)*step
            pane = room_window(tint, *wall.pt(s, z+.2 if z > 4 else z))
            for low, high in [(.09,split-.04), (split+.04,h-.09)]:
                wall.panel(s, z+low, step-.105, high-low, pane, .055)
            if m.detail:
                wall.box(s, z+split-.028, step-.08, .085, .056, edge, .055)
                if i in doors:
                    wall.box(s, z+.09, step-.09, .09, .13, edge, .06)
                    wall.box(s+.31, z+.91, .045, .12, .47, "c8bc9d", .105)
                if i:
                    wall.box(s-step/2, z+.04, .078, .135, h-.08, iron, .075)

    glazing(face, -5.88, -1.53, 0, 3.84, 4, 2.58, "45616b", (0,))
    glazing(face, -1.36, -.15, 0, 3.84, 1, 2.58, "394853", (0,))
    glazing(face, .25, 5.98, 0, 3.84, 5, 2.58, "68818a", (1,2,4))
    for a, b in [(-5.65,-.52), (.52,5.65)]:
        glazing(face, a, b, 4.9, 2.08, 5, 1.33, "496270")
        course(a-.08, b+.08, 4.81, .09, stone, .34)
        if m.detail:
            course(a, b, 6.98, .18, "854435", .255)
            for j in (1, 3):
                face.box(a+j*1.026, 4.9, .12, .17, 2.08, iron, .12)
            for j in range(7):
                face.panel(a+.51, 5.14+j*.17, .88, .033, "b6aa99", .09)

    # Plain exposed flank and courtyard openings, including folding lights.
    glazing(rear, -5.84, -1.56, .05, 3.38, 6, 2.68, "526976", (2,))
    glazing(rear, 2.85, 4.27, .05, 2.85, 1, 2.24, "434852", (0,))
    for s in (-4.32,-1.93,2.18,4.53):
        glazing(rear, s-.68, s+.68, 5, 1.86, 2, .85, "455866")
        rear.box(s, 4.89, 1.54, .18, .11, stone, .035)
    side = m.wall((0,-Y),(1,-Y))
    for s in (-7.75, .1, 7.88):
        side.box(s, 0, .34, .09, 8.16, clay)
    if m.detail:
        for s in (-7.42, 7.51):
            side.box(s, .18, .095, .14, 8.08, edge, .07)
            for z in (.56,3.7,7.14):
                side.box(s, z, .18, .18, .06, iron, .08)

    # Split membrane, central upstand and perimeter flashing.
    for y, tint in [(-3.1,"bdb8ad"), (3.1,"dbd7c8")]:
        m.box(0, y, 8.2, 16.54, 6.04, .045, tint)
    for y in (-Y+.095, 0, Y-.095):
        h = .23 if y == 0 else .36
        m.box(0, y, 8.2, 2*X-.4, .19, h, "79655b", top="bbb1a3")
    for x in (-X+.1, X-.1):
        m.box(x, 0, 8.2, .2, 2*Y, .36, clay, top="c7bcac")
    if m.detail:
        for x in (-1.7, .63, 3.95, 5.2):
            m.box(x, -3.07, 8.245, .075, 5.93, .018, "968f84")
        m.box(-4.88, -3.12, 8.245, 5.7, 5.8, .024, "918480")

    for x, y in [(-6.84,1.46), (-5.58,1.46), (-6.84,3.09), (-4.1,-1.25)]:
        m.box(x, y, 8.2, 1.13, 1.22, .22, iron)
        m.box(x, y, 8.42, .98, 1.08, .84, "928f81", top="c9c6b4")
        m.column(x, y, 9.26, .36, .055, iron, 12 if m.detail else 8)
        m.column(x, y, 9.315, .085, .03, edge, 8)
        if m.detail:
            for i in range(6):
                m.box(x+.5, y, 8.53+i*.1, .04, .87, .048, iron)
    for x, y in [(-3.93,4.75), (-2.52,4.75), (6.84,-.62)]:
        m.column(x, y, 8.2, .16, .61, edge, 8)
        m.column(x, y, 8.81, .23, .1, "c1bcb1", 8)
