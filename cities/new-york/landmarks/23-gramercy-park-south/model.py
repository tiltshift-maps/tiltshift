"""Park front, English basement and hooked garden wing."""
from art import brick, metal, glass, room_window

PLACE = dict(name="23 Gramercy Park South", at=[-73.98581996, 40.73729966],
             angle=-28.57, group="building", replace=[[0, 0, 2, 2]],
             view=[.92, 8, 10.1, 20.45, 64, -162])

red = brick("aa503b")
garden = brick("955946")
chalk = "fff2d8"
cream = "e4d6bb"
stone = "ad9480"
iron = metal("30343b")
lead = metal("646970")


def sash(m, wall, s, z, w, h, hood=False, dark=False):
    frame = iron if dark else chalk
    wall.panel(s, z-.08, w+.18, h+.16, frame, .055)
    wall.panel(s, z, w, h, room_window("456071", *wall.pt(s, z)), .09)
    wall.panel(s, z+h*.5-.04, w, .08, frame, .12)
    if m.detail:
        for t in (-1, 1):
            wall.panel(s+t*w/6, z, .032, h, frame, .14)
            if h > 1.3:
                wall.panel(s, z+h*(.5+t*.25), w, .032, frame, .12)
    wall.box(s, z-.15, w+.33, .22, .13, stone, .09)
    if hood:
        wall.box(s, z+h+.08, w+.38, .24, .26, stone, .1)
        wall.box(s, z+h+.34, w+.6, .35, .105, "c7ad93", .16)
    elif not dark:
        wall.box(s, z+h+.08, w+.32, .19, .12, stone, .08)


def build(m):
    # CityGML outer edges in the street frame, registered to both shared walls.
    a, b = (-3.14, 9.71), (5.03, 9.74)
    c, d = (-3.19, 3.77), (-3.16, -6.74)
    e = (5.04, -6.76)
    body = [d, e, (5.04, -.64), b, a, c]
    wing = [(-3.136, -14.49), (1.14, -14.5), (1.12, -9.11),
            (-.67, -9.09), (-.64, -6.746), d]
    m.prism(body, 0, 2.84, "ac9b89", cap=False)
    m.prism(body, 2.84, 19.9, red, "737373")
    m.prism(wing, 0, 15.4, garden, "88837e")
    m.prism([(-3.16, -5.12), (-.56, -5.11), (-.56, 3.78), c],
            19.9, 22.1, garden, "989690")
    # Recessed terrace, low coping, flue and mechanical cluster.
    for x in (-2.95, 4.83):
        m.box(x, 1.48, 19.9, .23, 16.2, .27, stone)
    m.box(.95, -6.57, 19.9, 7.5, .21, .27, stone)
    m.box(-1.88, -.67, 21.93, 2.65, 8.94, .17, lead)
    m.box(2.34, 6.42, 19.9, 4.6, 5.8, .06, "947f69")
    m.box(4.34, -.95, 19.9, .72, 1.04, 1.67, garden)
    m.box(4.34, -.95, 21.57, .88, 1.2, .16, stone)
    for x in (.6, 2.18):
        m.box(x, -4.77, 19.9, 1.29, 1.58, .87, "b2aea3")
        m.column(x, -4.77, 20.77, .45, .08, iron, 10)
    m.box(-1, -11.93, 15.4, 2.32, 2.65, .23, lead, top=glass("59707b"))
    if m.detail:
        for x in (-1.57, -1, -.43):
            m.box(x, -11.93, 15.63, .065, 2.65, .06, cream)
        for i in range(4):
            m.box(4.32, 4.5+i*1.24, 19.96, .47, 1.04, .54, "566742")
        m.wall((-.56, -5.11), (-.56, 3.78)).panel(7, 19.91, 1, 1.88, iron)

    rear = m.wall(d, e)
    end = m.wall(*wing[:2])
    side = m.wall(*wing[1:3])
    for z in (1, 3.92, 8.42, 12.51, 16.5):
        for s in (3.79, 6.62):
            sash(m, rear, s, z, 1.4, 1.86, dark=True)
        if z < 15:
            for s in (1.11, 3.14):
                sash(m, end, s, z, 1.24, 1.98, dark=True)
            sash(m, side, 2.56, z, 1.13, 1.82, dark=True)

    front = m.wall(b, a)
    def trim(s, z, w, h, projection, paint=chalk):
        front.box(s, z, w, projection+.02, h, paint, projection/2)

    for z in (.63, 1.35, 2.06, 2.76):
        front.panel(4.08, z, 8.15, .045, "796e64")
    for s in (1.43, 4.03):
        sash(m, front, s, .61, 1.21, 1.42, dark=True)
        if m.detail:
            for j in range(-3, 4):
                front.panel(s+j*.17, .58, .045, 1.48, iron, .18)
    for s in (1.42, 4.02, 6.62):
        for z, h in ((8.77, 2.28), (12.87, 1.95), (16.56, 1.04)):
            sash(m, front, s, z, 1.08, h, z < 16)
    # Wide triplet under the continuous parlor entablature.
    for s in (1.38, 2.66, 3.94):
        sash(m, front, s, 4.12, 1.09, 2.72)
    trim(2.69, 3.8, 5.38, .19, .21, cream)
    trim(2.69, 7.05, 5.38, .56, .15, cream)
    trim(2.69, 7.61, 5.38, .17, .3)
    trim(2.69, 6.94, 5.38, .12, .24)
    for z, h, p, w in ((18.58,.54,.13,7.44), (19.12,.17,.28,7.68),
                       (19.29,.31,.4,7.86), (19.60,.18,.58,8.05),
                       (19.78,.12,.66,8.13)):
        trim(4.08, z, w, h, p, cream if z == 19.29 else chalk)
    if m.detail:
        for j in range(30):
            trim(.46+j*.25, 19.34, .12, .21, .48)

    door = 6.62
    trim(door, 2.44, 2.55, 4.98, .19, cream)
    trim(door, 2.48, 1.16, 3.42, .23)
    for z, h in ((2.8,.79), (3.86,1.76)):
        trim(door, z, .91, h, .27, cream)
        trim(door, z+.07, .78, h-.14, .3)
    trim(door, 6.11, 1.76, .75, .25, glass("293949"))
    for t in (-1, 1):
        trim(door+t*.46, 6.11, .045, .75, .3)
        trim(door+t*1.14, 2.45, .34, 4.99, .43)
        trim(door+t*1.14, 2.45, .42, .32, .5, cream)
        trim(door+t*1.14, 7.04, .45, .24, .51, cream)
    trim(door, 5.9, 1.94, .21, .35)
    trim(door, 7.38, 2.85, .28, .56)
    trim(door, 7.66, 3.02, .13, .64)
    apex = front.pt(door, 8.27, .53)
    corners = [front.pt(door+t*1.49, 7.79, .53) for t in (-1, 1)]
    m.tri(*corners, apex, cream)
    for corner in corners:
        m.beam(corner, apex, .092, chalk, 6)
        m.quad(corner, apex, (apex[0], apex[1]-.54, apex[2]),
               (corner[0], corner[1]-.54, corner[2]), lead)

    front.box(door, 0, 2.65, 1.13, 2.45, stone, .555)
    for j in range(12):
        h = (12-j)*2.45/13
        front.box(door, 0, 2.65, .245, h, "998371", 1.24+.24*j)
        if m.detail:
            front.box(door, h-.06, 2.71, .27, .06, cream, 1.25+.24*j)
    for s in (door-1.29, door+1.29):
        m.beam(front.pt(s, 3.36, .36), front.pt(s, 3.36, 1.12), .055, iron)
        m.beam(front.pt(s, 3.36, 1.12), front.pt(s, 1, 3.94), .055, iron)
        for j in range(13 if m.detail else 2):
            f = j/(12 if m.detail else 1)
            front.box(s, 2.23*(1-f), .06, .06, 1.11-.11*f, iron, 1.12+2.82*f)
        front.box(s, 0, .16, .16, 1.29, iron, 3.94)
    if m.detail:
        for j in range(28):
            front.box(.14+j*.18, 0, .045, .045, 1.29, iron, 3.94)
        for z in (.21, 1.21):
            front.box(2.57, z, 5, .075, .07, iron, 3.94)
