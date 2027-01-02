"""297 Livingston, looking up the lot from the southwest."""
from art import brick, glass, metal, room_window

PLACE = dict(name="297 Livingston Street", at=[-73.98169299, 40.68837882],
             angle=-26.96452, group="building", view=[0, -17, 4.45, 20.32, 58, 32],
             detail=46, replace=[[0, 0, 1.5, 1.5]])


def build(m):
    left, right = -3.236, 3.237
    front, step, back = -18.945, 5.67, 18.945
    buff = brick("cfb88f")
    stone, bone = "d5bf9e", "f4e4c6"
    iron, edge = metal("292e33"), metal("51595a")
    roof = "938e84"

    # One continuous lot wall below the step, with a lower service wing.
    m.prism([(left, front), (right, front), (right, back), (left, back)],
            0, 5.2, buff, cap=False)
    m.quad((left, step, 5.2), (right, step, 5.2),
           (right, back, 5.2), (left, back, 5.2), roof)
    m.prism([(left, front), (right, front), (right, step), (left, step)],
            5.2, 8.49, buff, cap=roof)

    # Distances out from the storefront. Each strip starts on its backing.
    def face(x, z, width, height, paint, start=0, end=.12):
        assert width > 0 and height > 0 and end > start
        m.box(x, front-(start+end)/2, z, width, end-start, height, paint)

    face(0, 0, 4.98, 7.15, iron, 0, .06)
    for s in (-1, 1):
        face(s*2.86, 0, .74, 7.31, stone, 0, .2)
        face(s*2.54, .18, .12, 6.94, bone, .2, .28)
        if m.detail:
            face(s*2.89, .18, .44, 6.94, "c4a97f", .2, .235)
            face(s*2.89, .28, .32, 6.66, "e5cea9", .235, .26)
            face(s*2.86, 0, .74, .18, edge, .2, .31)
            face(s*2.86, 7.12, .75, .19, bone, .2, .32)

    for i in range(5):
        x = (i-2)*.96
        pane = room_window(("516169", "485560", "617179")[i%3], x, front, 4.5)
        face(x, 4.5, .865, 2.42, pane, .06, .091)
        if m.detail:
            face(x, 6.47, .89, .065, iron, .091, .134)
            face(x, 4.46, .9, .04, edge, .06, .15)
            face(x+.456, 4.49, .045, 2.51, edge, .06, .14)
        # Right-hand entrance separated from the shop glazing.
        door = i == 4
        sill = .08 if door else .36
        face(x, sill, .84, 2.74-sill, glass("35464b") if door else
             room_window("527078", x, front, sill), .06, .10)
        if m.detail:
            face(x, 2.27, .86, .08, edge, .1, .15)
            face(x, .01, .86, sill-.01, edge, .06, .13)
            if door:
                face(x-.29, .84, .045, .53, metal("ccb380"), .1, .19)
    face(0, 4.35, 4.96, .1, edge, .06, .16)
    face(-.82, 3.27, 3.09, .94, "823f49", .06, .16)
    face(-.82, 3.33, 2.97, .82, "eee8df", .16, .19)
    # Folded green fabric, end cheeks and hanging valance.
    a, b = front-.06, front-1.04
    for x in (-2.46, 2.46):
        m.quad((x,a,3.18), (x,b,2.79), (x,b,2.6), (x,a,2.6), "326a54")
    m.quad((-2.46,b,2.79), (2.46,b,2.79), (2.46,a,3.18), (-2.46,a,3.18), "49896b")
    face(0, 2.6, 4.92, .19, "296449", 1, 1.04)
    if m.detail:
        face(0, 2.59, 4.92, .04, "80aa82", 1.04, 1.08)
        face(-2.78, 3.6, .065, .065, iron, .26, 1.05)
        face(-2.78, 3.05, .09, .55, bone, .49, 1.04)

    # Recessed frieze and stepped crown.
    face(0, 7.15, 4.98, .16, bone, 0, .22)
    face(0, 7.31, 6.46, 1.18, stone, 0, .16)
    face(0, 8.49, 6.46, .51, buff, -.25, .16)
    face(0, 8.69, 6.47, .19, bone, .16, .43)
    if m.detail:
        face(0, 7.31, 6.46, .11, bone, .16, .28)
        face(0, 8.47, 6.46, .12, bone, .16, .29)
        for i in range(-14, 15):
            face(i*.22, 8.59, .11, .1, "e4d1b5", .16, .34)
        for x in (-2.9, 2.9):
            face(x, 7.42, .46, 1.05, bone, .16, .25)

    for z, lo, hi in [(8.49, front+.25, step), (5.2, step, back)]:
        for x in (-3.14, 3.14):
            m.box(x, (lo+hi)/2, z, .18, hi-lo, .26, stone)
        m.box(0, hi-.09, z, 6.10, .18, .26, stone)
    # Small mechanical cluster and plumbing vents. No tank visible.
    for x,y,z in [(1.7,-3,8.49), (.25,-2.7,8.49), (-1.9,12,5.2)]:
        m.box(x,y,z,1.08,1.44,.15,edge)
        m.box(x,y,z+.15,.92,1.28,.52,metal("b8b7ab"))
        m.column(x,y,z+.67,.38,.06 if m.detail else .10,iron,12 if m.detail else 6)
        if m.detail:
            m.column(x,y,z+.73,.13,.04,edge,8)
            for j in range(4):
                m.box(x,y-.66,z+.22+j*.1,.77,.04,.04,iron)
    if m.detail:
        for x,y in [(-2,-15),(-2,-12),(2.5,-5),(2.5,1)]:
            m.column(x,y,8.49,.105,.38,edge,8)
            m.column(x,y,8.87,.16,.08,iron,8)
    m.box(0, back+.035, 0, 2.5,.07,3.1,iron)
    if m.detail:
        for i in range(12):
            m.box(0,back+.09,.17+i*.24,2.27,.04,.19,edge)
