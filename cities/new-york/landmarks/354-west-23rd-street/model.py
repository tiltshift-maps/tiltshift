"""The square-headed half of the limestone pair on West 23rd."""
from art import brick, glass, metal, room_window

PLACE = dict(name="354 West 23rd Street", group="building",
             at=[-74.00072508, 40.74598772], angle=-28.30488,
             replace=[[0, 0, 2, 2]],
             view=[.11, 7.6, 9, 20.92, 62, 199])

W, E, F = -3.795, 4.015, 10.097
buff, trim, shade = "d4ae87", "e6c59e", "a77c59"
iron, bronze = metal("353337"), metal("62544b")
roof, coping = "716c69", "aea49a"
bays = (-2.52, .11, 2.74)


def build(m):
    b = m.box
    # Low return across the garden, longer on the west half.
    rear = [(W, -11.248), (-.184, -11.248), (-.184, -8.991),
            (E, -8.991), (E, -6.85), (W, -6.85)]
    b(.11, (F-6.85)/2, 0, 7.81, F+6.85, 16.7, buff, top=roof)
    m.prism(rear, 0, 10.8, brick("a37960"), cap="928881")
    b(-1.68, 2.02, 16.7, 4.23, 2.67, 2.7, brick("95725f"), top="88827f")
    for x in (-3.7, 3.92):
        b(x, 1.56, 16.7, .18, 16.76, .35, coping)
    b(.11, -6.74, 16.7, 7.42, .2, .31, coping)
    b(.11, 9.89, 16.7, 7.42, .4, .85, buff, top=coping)
    # Roof hatch, small service vents, and bulkhead door.
    b(-1.66, .668, 16.7, 1, .06, 2.13, bronze)
    b(1.65, -2.65, 16.7, 1.14, 1.76, .28, coping)
    b(1.65, -2.65, 16.98, .94, 1.56, .1, glass("52606a"))
    for y in (4.8, 5.55):
        m.column(-3.25, y, 16.7, .18, .78, bronze, 8)
        m.column(-3.25, y, 17.48, .24, .09, coping, 8)

    def front(x, z, width, h, depth, paint, start=-.01):
        b(x, F+start+depth/2, z, width, depth, h, paint)

    # Ashlar basement and low entrance on viewer's right.
    front(.11, 0, 7.8, 2.94, .09, "c3a382")
    front(.11, 2.94, 7.81, .15, .2, trim)
    if m.detail:
        for i in range(1, 8):
            front(.11, i*.37, 7.78, .023, .025, shade, .075)
    for x in bays[1:]:
        front(x, .34, 1.42, 1.87, .09, iron, .07)
        front(x, .41, 1.24, 1.72, .05, room_window("485054", x, F, .41), .15)
        front(x, .23, 1.65, .11, .27, trim)
        if m.detail:
            for i in range(-3, 4):
                front(x+i*.17, .39, .033, 1.77, .06, iron, .19)
            for i in range(-2, 3):
                front(x+i*.322, 2.21, .302, .41-.042*abs(i), .08, trim, .076)
    door = bays[0]
    front(door, .12, 1.57, 2.66, .1, iron, .07)
    front(door, .54, .91, 1.73, .06, glass("51504b"), .16)
    front(door, 0, 1.93, .18, .63, coping)
    for side in (-1, 1):
        x = door+side*.87
        front(x, .18, .26, 2.55, .34, trim)
        front(x, 2.6, .32, .35, .45, shade)
        if m.detail:
            front(x, 2.8, .37, .15, .51, trim, .01)
            front(x, 2, .16, .28, .14, bronze, .32)
            front(x, 2.055, .11, .17, .06, "f5dfaf", .45)
            front(door+side*.31, .54, .034, 1.73, .04, iron, .21)
    front(door, 2.95, 2.08, .23, .52, shade, .02)
    front(door, 3.18, 2.28, .14, .6, trim)

    for floor, (z, h) in enumerate(((3.79, 2.42), (7.5, 2.05), (11, 1.8), (14.1, 1.18))):
        for j, x in enumerate(bays):
            head = z+h
            front(x, z-.06, 1.27, h+.12, .065, shade)
            front(x, z, 1.15, h, .055, room_window("52616a", x, F, z), .045)
            front(x, z-.16, 1.51, .14, .25, trim)
            front(x, head+.06, 1.47, .15, .19, shade)
            front(x, head+.21, 1.69, .105, .29, trim)
            if m.detail:
                for side in (-1, 1):
                    front(x+side*.555, z, .056, h, .06, "f4e7cc", .09)
                    front(x+side*.48, z-.35, .16, .19, .18, shade)
                front(x, z+h*.47, 1.08, .065, .062, "efe2c9", .098)
                if floor < 2:
                    front(x, head+.155, .29, .185, .12, trim, .19)
                    front(x, z, .036, h, .05, "deceb4", .103)
                if (floor, j) in ((2, 0), (2, 2), (3, 1)):
                    front(x, z-.49, .74, .32, .18, bronze, .02)
                    for k in range(3):
                        front(x, z-.44+.09*k, .67, .03, .04, coping, .19)

    # Paired corbels between the bays and heavy black projecting crown.
    for z, h, d, paint in ((16.19, .16, .21, bronze), (16.35, .62, .24, iron),
                           (16.97, .16, .52, bronze), (17.13, .25, .67, iron),
                           (17.38, .12, .75, bronze)):
        front(.11, z, 7.8, h, d, paint)
    for x in (-3.55, -1.53, -.88, 1.1, 1.75, 3.77):
        front(x, 16.3, .23, .67, .33, bronze, .18)
        if m.detail:
            front(x, 16.74, .32, .23, .23, iron, .375)
            front(x, 16.44, .14, .14, .065, trim, .50)

    for z in (.59, 3.8, 7.45, 11.16, 14.18):
        for j, x in enumerate(bays):
            y = -6.85 if z > 10 else (-11.248 if j == 0 else -8.991)
            h = 1.62 if z > 13 else 1.96
            b(x, y-.04, z, 1.16, .1, h, room_window("465359", x, y, z))
            b(x, y-.08, z-.12, 1.36, .2, .12, coping)
            if m.detail:
                b(x, y-.1, z+h*.5, 1.17, .064, .07, trim)

    # Shallow fenced front area, with a separate gate on the entrance axis.
    for z in (.22, .88, 1.12):
        b(.11, 11.82, z, 7.7, .07, .065, iron)
    for x in (-3.66, -1.46, 1.16, 3.88):
        b(x, 11.82, 0, .12, .13, 1.32, iron)
        b(x, 11.82, 1.32, .17, .17, .08, bronze)
    count = 46 if m.detail else 20
    for i in range(count):
        b(-3.62+(i+.5)*7.46/count, 11.82, .16, .036, .04, 1.09, iron)
    b(1.16, 11.03, 0, 5.12, 1.14, .38, bronze)
    for i in range(8):
        b(-1.045+i*.63, 11.03, .38, .62, .94, .49+(i%3)*.095,
          ("536343", "64734a", "465a3e")[i%3])
