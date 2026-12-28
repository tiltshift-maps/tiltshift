from art import brick, glass, metal, room_window

PLACE = dict(name="28 East 14th Street", group="building",
             at=[-73.99240354, 40.73520228], angle=-28.887142,
             replace=[[0, 0, 2, 2]], view=[0, 13.8, 11.9, 20.54, 32, -160])

# Photogrammetric perimeter in the pack frame. Street is local north.
PLAN = [(-3.8185, -13.6886), (3.8191, -13.6886), (3.8184, 1.399),
        (3.8179, 12.4532), (3.8179, 13.6883), (-3.8196, 13.6883),
        (-3.8194, 6.6573)]
IVORY, EDGE, SHADE = "e4d8c4", "fff1da", "b4a38d"
IRON = metal("343739")


def build(m):
    m.prism(PLAN, 0, 21.36, brick("a67961"), cap="a5a09a")
    front = m.wall((0, 13.6883), (-1, 13.6883))
    # Facade distances increase to the viewer's right.
    def trim(x, z, w, h, reach, color=IVORY):
        front.box(x, z, w, reach + .02, h, color, (reach - .02)/2)

    trim(0, 0, 7.62, 21.36, .06)
    # Separate stair entrance at left and wide dark retail surround.
    trim(-2.99, .04, 1.24, 4.24, .12, IRON)
    trim(.73, 0, 5.99, 4.53, .16, IRON)
    front.panel(-2.99, .22, .99, 3.49, glass("493f36"), .15)
    for i, x in enumerate((-1.44, -.12, .85, 2.47)):
        w = (1.45, .9, .9, 2.22)[i]
        front.panel(x, .14, w, 3.16, glass("314952"), .19)
        if m.detail:
            front.panel(x, 2.56, w, .09, IRON, .22)
            if i in (1, 2):
                front.panel(x + (.31 if i == 1 else -.31), .86, .045, .74, EDGE, .23)
    trim(.73, 3.36, 6.02, 1.12, .29, metal("27252a"))
    for x in (-3.71, -2.33, 3.71):
        trim(x, 0, .19, 4.58, .26)
    trim(0, 4.54, 7.6, .44, .25)

    # Stepped iron piers with recessed tablets and pendant relief.
    def pier(x, z, h, out):
        trim(x, z, .62, h, out)
        trim(x, z+h-.31, .69, .23, out+.06, EDGE)
        if m.detail:
            trim(x, z+.12, .68, .17, out+.05)
            front.panel(x, z+.56, .49, h-1.27, SHADE, out+.026)
            front.panel(x, z+.62, .4, h-1.39, "d5c7b2", out+.054)
            for j, width in enumerate((.34, .25, .16, .09)):
                trim(x, z+h-1.03-j*.24, width, .17, out+.12, EDGE)

    for level, (z, h, shoulder, half) in enumerate((
            (5.04, 3.37, 3.14, 1.76), (9.09, 2.94, 2.34, 1.25),
            (12.78, 2.94, 2.34, 1.25))):
        for sign in (-1, 1):
            pier(sign*3.46, z, h, .41)
            if level:
                pier(sign*2.72, z, h, .23)
        # Three planes, four lights across. Keep one occupancy choice
        # through all sash divisions of a vertical stack.
        joints = [(-shoulder, .11), (-half, .54), (0, .54),
                  (half, .54), (shoulder, .11)]
        for i, ((a, d), (b, e)) in enumerate(zip(joints, joints[1:])):
            bay = m.wall(front.xy(a, d), front.xy(b, e))
            mid = bay.length/2
            tint = room_window(("647d8c", "475b6b", "556d7e")[(i+level)%3],
                               *bay.pt(mid, z))
            bay.panel(mid, z, bay.length, h, tint, 0)
            for t in (.33, .66):
                bay.panel(mid, z+h*t, bay.length, .071, IVORY, .04)
            trim(a, z, .13, h, d+.07, EDGE)
            if m.detail:
                for t in (.1, h-.21):
                    trim(a, z+t, .18, .12, d+.11)
        trim(shoulder, z, .13, h, .18, EDGE)
        trim(0, z-.12, 7.61, .12, .64, EDGE)
        trim(0, z+h, 7.61, .61, .56)
        trim(0, z+h+.02, 7.62, .11, .65, EDGE)
        if m.detail:
            front.panel(0, z+h+.22, 6.72, .045, SHADE, .59)

    # Flat upper pair flanking a relief panel, under a three-panel attic.
    for sign in (-1, 1):
        x = sign*1.62
        trim(x, 16.51, 1.75, 2.94, .16, SHADE)
        front.panel(x, 16.6, 1.49, 2.73, room_window("516579", *front.pt(x, 16.6)), .2)
        for t in (17.49, 18.39):
            front.panel(x, t, 1.5, .08, IVORY, .24)
        for u in (.76, 2.48, 3.33):
            trim(sign*u, 16.47, .21, 3.1, .3, EDGE)
            trim(sign*u, 19.18, .33, .23, .34)
        trim(x, 19.42, 1.98, .15, .36, EDGE)
    pier(0, 16.48, 3.12, .24)
    m.beam(front.pt(0, 18.39, .31), front.pt(0, 18.39, .44), .39, SHADE, 12)
    m.beam(front.pt(0, 18.39, .43), front.pt(0, 18.39, .48), .29, EDGE, 12)
    for z, h, reach, color in ((19.62, .34, .33, IVORY), (19.96, .23, .53, EDGE),
                               (20.19, .86, .32, SHADE), (21.05, .17, .49, IVORY),
                               (21.22, .14, .62, EDGE)):
        trim(0, z, 7.63, h, reach, color)
    for x in (-2.49, 0, 2.49):
        front.panel(x, 20.32, 2.29, .62, IVORY, .36)
    for x in (-3.72, -1.24, 1.24, 3.72):
        trim(x, 20.2, .15, .84, .46, EDGE)

    rear = m.wall((0, -13.6886), (1, -13.6886))
    for z in (5.51, 9.55, 13.24, 16.99):
        for x in (-2.55, -.93, .93, 2.55):
            rear.panel(x, z, 1.09, 2.03, room_window("485966", *rear.pt(x, z)))
            if m.detail:
                rear.panel(x, z+.96, 1.09, .074, IRON, .08)
                rear.box(x, z-.11, 1.27, .24, .12, SHADE, .06)

    # Weathered membrane, low transverse upstands and a service cluster.
    for x in (-3.7, 3.7):
        m.box(x, 0, 21.36, .21, 27.37, .42, "8c7769", top="d0c4af")
    for y in (-13.56, 13.55):
        m.box(0, y, 21.36, 7.18, .22, .42, IVORY)
    for y in (11.25, 3.1, -5.75):
        m.box(.06, y, 21.36, 6.91, .28, .23, "605957")
    m.box(.12, -8.94, 21.36, 6.64, 5.8, .12, "c7c3b9")
    m.box(-.53, 1.58, 21.36, 3.66, 2.24, .56, "817b73", top="c8c5bc")
    for y in (-1.32, .21, 1.74):
        m.box(2.53, y, 21.36, 1.26, 1.35, .82, "766e67", top="c3bdae")
        m.column(2.53, y, 22.18, .46, .09, IRON, 10)
        if m.detail:
            m.column(2.53, y, 22.27, .14, .04, "aaa59c", 8)
    m.box(2.76, -11.96, 21.36, 1.41, 2.02, 1.64, brick("896353"), top="dad1c1")
