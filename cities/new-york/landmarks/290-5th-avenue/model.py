"""290 Fifth Avenue. Local X runs uptown, Y into the block."""
from art import brick, metal, glass, room_window

front = -19.04
plan = [(-3.80, front), (3.79, front), (3.79, 17.67),
        (2.62, 19.38), (-1.90, 19.38), (-3.80, 17.67)]

PLACE = dict(name="290 Fifth Avenue", at=[-73.98655017, 40.74635305],
             angle=61.306, group="building", detail=52,
             view=[0, -18.8, 14.6, 20.76, 34, -64], frame=360,
             replace=[[0, 0, 2, 2]],
             buildingCut=[[(-2.53, 18.80), (-.50, 18.80),
                           (-.50, 19.37), (-1.90, 19.37)]])

iron = metal("463b39")
bronze = metal("685750")
dark = "2e2929"
ivory = "e8d8be"
buff = "c4ad92"
shadow = "917964"


def avenue(m):
    face = m.wall((0, front), (3.79, front))

    def ledge(x, z, width, depth, height, paint):
        face.box(x, z, width, depth, height, paint, depth / 2)

    # Stone shop surround and separate left-hand office door.
    ledge(0, 0, 6.18, .06, 4.49, dark)
    for sign in (-1, 1):
        ledge(sign*3.44, 0, .70, .14, 4.49, "baa991")
        ledge(sign*3.44, 0, .72, .19, .30, bronze)
    ledge(0, 4.49, 7.58, .14, 1.02, "baa991")
    ledge(0, 5.51, 7.58, .28, .16, buff)
    ledge(0, 5.67, 7.58, .35, .20, ivory)
    for x, width in [(-2.18, 1.47), (-.74, 1.05), (.48, 1.05), (2.03, 1.74)]:
        face.panel(x, .18, width, 2.52, room_window("384849", x, front, .18), .09)
        face.panel(x, 2.83, width, .71, glass("536062"), .09)
        if m.detail:
            face.panel(x, .18, width, .21, bronze, .12)
            if x < 1:
                ledge(x+width*.37, 1, .058, .18, .61, buff)
    ledge(.86, 3.65, 4.44, .32, .72, "231f20")
    if m.detail:
        for x in [-1.36, 1.12]:
            ledge(x, .04, .12, .17, 3.58, iron)
        for x in [-3.44, 3.44]:
            ledge(x, 5, .18, .30, .21, bronze)
            face.panel(x, 5.04, .12, .12, ivory, .32)

    # A continuous dark metal screen with wide central lights.
    ledge(0, 5.87, 6.10, .055, 15.59, dark)
    for i in range(5):
        z = 5.87 + 3.23*i
        for x, width in [(-2.30, 1.19), (0, 2.64), (2.30, 1.19)]:
            tint = ("617076", "788589", "56666f")[(i+int(x)) % 3]
            face.panel(x, z+.12, width, 2.33, room_window(tint, x, front, z+.12), .08)
            ledge(x, z+1.89, width, .127, .092, iron)
            if m.detail:
                for edge in (-1, 1):
                    ledge(x+edge*(width/2+.032), z+.12, .064, .117, 2.33, bronze)
        for x in (-1.51, 1.51):
            ledge(x, z, .24, .20, 2.55, iron)
            if m.detail:
                ledge(x, z+.13, .13, .228, 2.20, bronze)
                ledge(x, z+2.33, .34, .25, .12, bronze)
                ledge(x, z, .32, .26, .13, iron)
        ledge(0, z+2.55, 6.10, .24, .12, bronze)
        if i < 4:
            ledge(0, z+2.67, 6.10, .14, .43, iron)
            ledge(0, z+3.10, 6.10, .27, .13, bronze)
            if m.detail:
                for dz in (2.73, 2.98):
                    ledge(0, z+dz, 6.02, .167, .045, bronze)

    # Pier borders of square relief tiles, carried across the lintel.
    for s in (-1, 1):
        ledge(s*3.42, 5.87, .74, .16, 15.59, ivory)
        ledge(s*3.40, 5.96, .34, .184, 15.46, shadow)
        if m.detail:
            for j in range(46):
                z = 5.99+j*.335
                face.panel(s*3.40, z, .292, .292, ivory, .207)
                face.panel(s*3.40, z+.077, .138, .138, buff, .229)
            for x in (3.12, 3.68):
                ledge(s*x, 5.87, .075, .22, 15.59, buff)
    ledge(0, 21.46, 7.58, .168, 1.35, ivory)
    ledge(0, 21.52, 7.14, .20, .34, shadow)
    if m.detail:
        for j in range(21):
            face.panel((j-10)*.336, 21.55, .289, .279, ivory, .23)
    for j in range(7):
        x = (j-3)*.986
        ledge(x, 22.025, .77, .218, .635, buff)
        ledge(x, 22.09, .56, .27, .51, ivory)
        if m.detail:
            ledge(x, 22.19, .31, .316, .31, shadow)
            ledge(x, 22.25, .19, .37, .19, ivory)
            for dx in (-.411, .411):
                ledge(x+dx, 21.96, .09, .28, .79, ivory)
    ledge(0, 22.81, 7.58, .29, .32, metal("595560"))
    ledge(0, 23.13, 7.58, .36, .06, metal("88848a"))


def build(m):
    m.prism(plan, 0, 23.19, brick("967262"), cap="908c86")
    avenue(m)
    # Service windows face the south light court and clipped rear end.
    for a, b, centers in [(plan[5], plan[0], (2, 5, 8, 11, 14, 17, 20)),
                          (plan[3], plan[4], (1.15, 3.36))]:
        wall = m.wall(a, b)
        for i in range(5):
            z = 6.32+3.23*i
            for x in centers:
                wall.panel(x, z, 1.18, 2.07, dark, .03)
                wall.panel(x, z+.1, .98, 1.87, room_window("506069", *wall.pt(x, z)), .056)
                if m.detail:
                    wall.panel(x, z+1, 1, .083, bronze, .084)
                    wall.box(x, z-.094, 1.31, .17, .094, buff, .085)

    # Low flashing, central service housing, rooflight and mechanical curbs.
    for wall in m.walls(plan):
        wall.box(wall.length/2, 23.19, wall.length, .15, .21, "b6aca0", -.075)
    m.box(1.93, 1.45, 23.19, 2.76, 6.31, 1.82, brick("916b59"))
    m.box(1.93, 1.45, 25.01, 2.91, 6.48, .16, "b6afa5")
    m.box(1.98, 7.2, 23.19, 1.94, 4.55, .36, bronze)
    m.box(1.98, 7.2, 23.55, 1.81, 4.4, .11, glass("627478"))
    if m.detail:
        for i in range(5):
            m.box(1.98, 5.5+i*.85, 23.66, 1.84, .065, .075, buff)
    for x, y in [(-.37, -8), (-.37, -5.9), (1.84, -15.4)]:
        m.box(x, y, 23.19, 1.61, 1.72, .24, iron)
        m.box(x, y, 23.43, 1.42, 1.56, .69, metal("aaa69b"))
        m.column(x, y, 24.12, .53, .075, dark, 12)
        if m.detail:
            m.column(x, y, 24.195, .17, .05, bronze, 8)
