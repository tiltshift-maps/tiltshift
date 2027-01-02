"""Greene Street. Local +Y goes back from the iron front toward Mercer."""
from art import brick, glass, metal, room_window

L, R = -3.854, 3.861
F = -14.242
BACK = [(-3.86, 11.684), (3.854, 11.72)]
PLACE = dict(name="100 Greene Street", at=[-73.99969163, 40.72424375],
             group="building", angle=-122.702596, frame=335, view=[0, -14.6, 15.2, 20.32, 32, 110],
             replace=[[0, 0, 3, 4]])

cream = "f4ead5"
iron = metal("ded9c7")
shade = "b2a58f"
rail = metal("d6d1c1")
sash = "e1d9c9"
slate = "615f60"


def build(m):
    b = m.box
    fine = m.detail
    # The shop and upper sash sit behind the line of the end pilasters.
    m.prism([(L, F), (R, F), BACK[1], BACK[0]], 0, 24.4, brick("a67862"), cap="ada59c")
    m.prism([*BACK, (3.854, 14.243), (-3.861, 14.24)], 0, 6.6,
            brick("966c57"), cap="777570")
    rear = m.wall(BACK[1], BACK[0])
    for z in (7.1, 11.83, 16.26, 20.48):
        for s in (1.24, 3.85, 6.46):
            rear.panel(s, z, 1.69, 2.83, room_window("52616a", *rear.pt(s, z)), .04)
            rear.box(s, z-.14, 1.96, .23, .14, shade)
            if fine:
                rear.box(s, z+2.84, 1.98, .14, .23, "825b49")
                rear.panel(s, z+1.39, 1.7, .09, slate, .085)
                rear.panel(s, z, .07, 2.83, slate, .12)

    # Weathered terrace, offset access roof with two returns and rear machinery.
    m.prism([(-3.82, -3.95), (-1.53, -3.95), (-1.53, -5.29), (2.62, -5.29),
             (2.62, 3.49), (-1.4, 3.49), (-1.4, 3.04), (-2.57, 3.04),
             (-2.57, 3.35), (-3.82, 3.35)], 24.4, 25.9, "856e60", cap="c9b398")
    for x in (-3.755, 3.75):
        b(x, -1.3, 24.4, .17, 25.96, .38, "967769")
    b(0, 11.59, 24.4, 7.28, .16, .32, shade)
    b(-.47, -9.6, 24.4, 5.93, 7.95, .11, "bda387")
    if fine:
        for i in range(19):
            b(-.47, -13.28+i*.4, 24.51, 5.91, .031, .026, "a58e78")
    b(-.4, -.92, 25.9, 1.45, 4.15, .06, slate)
    b(.73, -2.52, 25.9, .81, .95, .06, slate)
    for x, y in ((-2.6, 6), (-2.6, 7.92), (1.9, 9.4), (.32, 9.4)):
        b(x, y, 24.4, 1.24, 1.48, .78, "8b8781")
        b(x, y, 25.18, 1.34, 1.59, .11, "d3ccc0")
        if fine:
            m.column(x, y, 25.29, .43, .09, slate, 10)
            for j in range(4):
                b(x, y-.75, 24.54+j*.14, 1, .055, .064, "55575a")
    m.column(-1.75, -10, 24.51, .24, .58, slate, 8)

    def front(x, z, width, height, depth, paint):
        b(x, F-depth/2+.018, z, width, depth, height, paint)

    # Pale castings over a recessed ochre backing. Two pairs of doors and display.
    front(0, 0, 7.704, 24.38, .07, "c7b89f")
    bays = (-2.4, 0, 2.4)
    for i, x in enumerate(bays):
        if i < 2:
            front(x, 0, 1.97, 4.7, .15, cream)
            for j in (-1, 1):
                front(x+j*.46, .92, .73, 2.1, .204, glass("435360"))
                if fine:
                    front(x+j*.46, .17, .72, .61, .21, iron)
                    front(x+j*.14, 1.03, .05, .52, .27, metal("ae8354"))
            if fine:
                for j in range(4):
                    front(x+(j-1.5)*.45, 3.27, .38, 1.28, .2, glass("55636a"))
            else:
                front(x, 3.27, 1.76, 1.28, .2, glass("55636a"))
            if fine:
                front(x, 3.86, 1.83, .07, .25, cream)
        else:
            front(x, .6, 1.95, 4.03, .17, glass("697b81"))
            front(x, .44, 2.06, .17, .35, cream)
            front(x, .06, 1.91, .34, .23, iron)
    for x in (-3.59, 3.59):
        front(x, 0, .52, 24.39, .31, cream)
        if fine:
            for i in range(19):
                front(x, .34+i*1.21, .37, .89, .347, iron)
    for x in (-1.2, 1.2):
        m.column(x, F-.14, .6, .214, 3.93, iron, 12 if fine else 6)
        front(x, 0, .51, .63, .43, cream)
        front(x, 4.5, .59, .31, .49, cream)
    front(0, 4.77, 7.69, .82, .39, cream)
    front(0, 5.59, 7.7, .2, .62, iron)

    levels = (5.79, 10.67, 15.31, 19.7, 23.45)
    for k, (z, end) in enumerate(zip(levels, levels[1:])):
        h = end-z-.99
        for x in bays:
            pane = room_window("536873", x, F, z+.24)
            front(x, z+.24, 1.89, h, .16, pane)
            front(x, z+.24+h*.51, 1.92, .093, .226, sash)
            if fine:
                front(x, z+.24, .069, h, .25, sash)
                for side in (-1, 1):
                    front(x+side*.952, z+.21, .084, h+.09, .238, cream)
            # Shallow rounded shoulders below the projecting hood.
            t = z+.24+h
            front(x, t+.08, 1.55, .145, .34, cream)
            for sign in (-1, 1):
                if fine:
                    for j in range(3):
                        front(x+sign*(.824+j*.093), t+.022-j*j*.061,
                              .099, .17, .34, cream)
                else:
                    front(x+sign*.91, t-.12, .265, .27, .32, cream)
        for x in (-1.2, 1.2):
            front(x, z, .5, .49, .41, cream)
            m.column(x, F-.19, z+.47, .185, h-.33, iron, 12 if fine else 6, upper=.15)
            front(x, t-.17, .57, .395, .445, cream)
            if fine:
                for level in (z+.5, t-.29):
                    m.column(x, F-.19, level, .23, .115, cream, 10)
        front(0, end-.495, 7.69, .32, .35, iron)
        front(0, end-.175, 7.71, .175, .565, cream)
        if fine:
            front(0, end-.56, 7.65, .067, .44, shade)

    front(0, 23.45, 7.68, .73, .43, iron)
    for j in range(13):
        front((j-6)*.59, 23.6, .225, .58, .74, cream)
    front(0, 24.18, 7.71, .21, .9, cream)
    front(0, 24.39, 7.71, .27, 1, iron)
    if fine:
        for j in range(29):
            front((j-14)*.26, 5.34, .134, .25, .53, iron)

    # Shared escape ends at the boundary with 98. Only the heads of flights
    # and the foot of the street ladder belong to this half.
    for k, z in enumerate(levels[:-1]):
        b(1.65, F-.92, z+.02, 4.38, 1.49, .13, rail)
        b(1.65, F-1.62, z+1.12, 4.38, .083, .088, rail)
        b(-.49, F-.94, z+1.12, .08, 1.37, .088, rail)
        count = 23 if fine else 5
        for j in range(count+1):
            b(-.49+4.28*j/count, F-1.62, z+.15, .044, .045, .97, rail)
        for j in (range(4) if fine else (0, 3)):
            b(-.49, F-.37-j*.32, z+.15, .05, .06, .97, rail)
        if k:
            for y in (F-.82, F-1.48):
                for rise in (0, .9):
                    m.beam((2.57, y, z+.105+rise), (3.82, y, z-1.86+rise), .047, rail, 4)
                for j in range(4):
                    b(2.57+j*.403, y, z+.105-j*.634, .05, .05, .9, rail)
            if fine:
                for j in range(1, 7):
                    b(2.57+j*.19, F-1.15, z+.08-j*.299, .21, .68, .057, rail)
    for x in (3.14, 3.76):
        b(x, F-1.72, 4.33, .057, .16, 2.66, rail)
    for j in range(8):
        b(3.45, F-1.75, 4.45+j*.34, .62, .05, .044, rail)
