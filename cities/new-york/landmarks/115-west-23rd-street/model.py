"""West 23rd loft, with the street at negative local Y."""
from art import circle, brick, metal, glass, room_window

PLACE = dict(name="Piano Building · 115–117 West 23rd Street",
             group="building", at=[-73.99327236, 40.74340171], angle=-28.98,
             replace=[[0, 0, 3, 3]], view=[0, -10, 11, 19.83, 53, 19])

X, Y = 7.573, 13.646
BUFF = brick("c89c70")
CAP = "e2c7a0"
IRON = metal("403d3c")
ZINC = metal("878985")


def build(m):
    m.box(0, 0, 0, 2*X, 2*Y, 20.7, brick("985c49"), top="c9c4b6", bottom=False)
    front = m.wall((0, -Y), (X, -Y))
    rear = m.wall((0, Y), (-X, Y))
    front.panel(0, 0, 15.14, 20.7, BUFF, .03)
    # A shallow stepped attic with a central tablet and two end piers.
    for x, w, h in [(0, 5.2, 1.46), (-4.925, 4.65, .61), (4.925, 4.65, .61),
                    (-7.41, .32, 1.02), (7.41, .32, 1.02)]:
        m.box(x, -Y+.145, 20.7, w, .35, h, BUFF, top=False)
        m.box(x, -Y+.145, 20.7+h, w, .44, .11, CAP)
    for sign in (-1, 1):
        m.box(sign*7.46, .1, 20.7, .22, 26.75, .4, brick("a96851"), top=CAP)
    m.box(0, Y-.12, 20.7, 14.7, .24, .4, BUFF, top=CAP)
    if m.detail:
        front.box(0, 20.03, 15.1, .22, .13, CAP, .08)
        for x in (-2.34, 2.34):
            front.box(x, 20.2, .125, .17, 1.75, "b18a64", .09)
        front.panel(0, 20.43, 4.48, 1.38, "bd9067", .075)

    for floor, z in enumerate((6.28, 9.95, 13.62, 17.29)):
        for center in (-3.57, 3.57):
            front.panel(center, z-.09, 6.33, 2.63, IRON, .067)
            front.box(center, z-.17, 6.42, .29, .12, CAP, .12)
            for pair in (-1, 0, 1):
                x = center + pair*2.07
                shade = ("597484", "425965", "789098")[(floor+pair+int(center>0)) % 3]
                pane = room_window(shade, *front.pt(x, z))
                front.panel(x, z, 1.98, 2.42, pane, .1)
                front.panel(x, z, .079, 2.42, IRON, .136)
                if m.detail:
                    for side in (-1, 1):
                        s = x + side*.52
                        if (round(s*10)+floor*3) % 5 == 0:
                            front.panel(s, z+1.82, .91, .58, "aba79b", .128)
            front.panel(center, z+1.16, 6.28, .087, IRON, .16)
            if m.detail:
                front.box(center, z+2.48, 6.38, .2, .09, "735749", .09)
        for x in (-5.65, -3.55, -1.45, 1.45, 3.55, 5.65):
            rear.panel(x, z, 1.54, 2.43, IRON)
            rear.panel(x, z+.075, 1.38, 2.27, room_window("536a71", *rear.pt(x, z)), .078)
            if m.detail:
                rear.panel(x, z+1.22, 1.45, .1, IRON, .12)
                rear.box(x, z-.12, 1.7, .23, .12, "bda78f", .09)
    if m.detail:
        for x, z in [(-5.12, 13.62), (-.98, 13.62), (5.12, 13.62),
                     (-2.05, 9.95), (3.05, 9.95), (6.15, 9.95), (.98, 6.28)]:
            front.box(x, z, .85, .55, .47, "cecac1", .24)
            for i in range(4):
                front.panel(x, z+.09+i*.088, .69, .044, IRON, .54)
    shops(m, front)
    roof(m)


def shops(m, f):
    f.box(0, 5.58, 15.06, .36, .2, CAP, .15)
    for x in (-7.22, -1.15, 1.15, 7.22):
        f.box(x, 0, .46, .34, 5.58, "d0b593", .14)
        if m.detail:
            f.box(x, 0, .55, .43, .47, "887666", .19)
    for x, w, n in [(-4.18, 5.62, 4), (0, 1.84, 2), (4.18, 5.62, 4)]:
        f.panel(x, 0, w, 5.56, IRON, .082)
        for i in range(n):
            s = x + w*((i+.5)/n-.5)
            door = x == 0 or i == (3 if x < 0 else 0)
            z = .13 if door else .42
            f.panel(s, z, w/n-.11, 2.64-z, room_window("344956", *f.pt(s, z)), .13)
            f.panel(s, 3.62, w/n-.11, 1.79, glass("5b7078"), .13)
            if m.detail:
                f.panel(s, 4.55, w/n-.1, .075, IRON, .18)
                if door:
                    f.box(s+.28, .86, .055, .17, .69, "cab796", .21)
        if x:
            color = "434444" if x < 0 else "a63637"
            f.box(x, 2.72, w+.15, 1.32, .28, color, .6)
            f.box(x, 3, w+.15, .37, .49, color, .16)
        else:
            f.box(0, 2.94, 2.03, .56, .2, ZINC, .24)


def roof(m):
    # CityGML steps translated together to register with the main rectangle.
    bulk = [(.205, 4.91), (-3.516, 4.92), (-3.498, -4.143), (-.141, -4.141),
            (-.143, -6.072), (2.121, -6.032), (2.166, -3.792), (2.81, -3.793),
            (2.807, -1.08), (1.885, -1.091), (1.872, 3.189), (.221, 3.204)]
    m.prism(bulk, 20.7, 24.9, "ac9380", cap="dfdacf")
    for x, y in [(-4.65, -7.2), (.76, -8.23), (4.74, -8), (4.67, 4.98)]:
        m.box(x, y, 20.7, 2.02, 3.02, .36, ZINC, top=glass("465158"))
        if m.detail:
            for dy in (-1, -.5, 0, .5, 1):
                m.box(x, y+dy, 21.06, 2, .055, .06, ZINC)
    for y in (6.9, 8.65):
        m.box(.5, y, 20.7, 2.48, 1.39, .87, "a9a79c", top="d8d7ca")
        if m.detail:
            for x in (-.09, 1.09):
                m.column(x, y, 21.57, .47, .09, IRON)
    # Plinth and cradle under the stave tank beside the stair.
    x, y = -5.25, -1.42
    m.box(x, y, 20.7, 2.92, 2.92, .38, "847468")
    for dx in (-.93, .93):
        for dy in (-.93, .93):
            m.box(x+dx, y+dy, 21.08, .21, .21, 1.27, IRON)
    m.box(x, y, 22.35, 2.96, 2.96, .24, IRON)
    n = 24 if m.detail else 12
    m.cap(circle(x, y, 1.56, n, 0)[::-1], 22.59, IRON)
    m.column(x, y, 22.59, 1.56, 3.52, "86593f", n, cap=False)
    m.column(x, y, 26.11, 1.64, .64, "c29772", n, upper=.08)
    for z in (22.61, 23.59, 24.64, 25.98):
        m.column(x, y, z, 1.59, .085, IRON, n)
