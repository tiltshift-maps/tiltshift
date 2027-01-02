"""Five-storey Chelsea walk-up. Local +Y faces West 23rd."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="356 West 23rd Street", group="building",
             at=[-74.00081235, 40.74600928], angle=-28.30434,
             view=[0, 7, 9.3, 20.6, 62, -163],
             replace=[[0, 0, 2, 2]])

F, R = 11.484, -7.02
iron = metal("283039")
cap = metal("44464a")
cream = "efe4c9"
sand = "bda581"
trim = "d6c19e"
roof = "e1ddd2"


def build(m):
    b = m.box
    fine = m.detail
    # Full-width garden storey, then the short upper block.
    b(0, 0, 0, 7.66, 2*F, 3.3, brick("995c47"), top="98745a")
    b(0, (F+R)/2, 3.3, 7.66, F-R, 14.4, brick("ae7963"), top=roof)
    b(0, F-.025, 0, 7.65, .09, 3.11, ashlar("e1cfaf"))
    b(0, F-.025, 3.11, 7.65, .09, 13.54, "d5be98")
    b(0, F+.10, 3.02, 7.64, .26, .16, sand)
    b(0, F+.16, 3.18, 7.64, .36, .12, cream)
    if fine:
        for i in range(1, 9):
            b(0, F+.029, i*.34, 7.63, .026, .028, sand)

    def railing(x, y, z, width, height, count):
        for dz in (.12, height):
            b(x, y, z+dz, width, .055, .055, iron)
        for j in range(count+1):
            u = x+width*(j/count-.5)
            b(u, y, z, .08, .08, height+.14, iron)
            if fine and j:
                for k in range(1, 7):
                    b(u-k*width/count/7, y, z+.15, .025, .03, height-.15, iron)

    def hood(x, z):
        # Shallow segmental eyebrow with stepped drip mould.
        n = 8 if fine else 4
        for i in range(n):
            u = 2*i/n-1
            v = u+2/n
            a, c = z-.18*u*u, z-.18*v*v
            for rise, depth, h, color in [(0, .17, .16, trim)] + (
                    [(.16, .24, .07, cream)] if fine else []):
                def pt(t, y, level):
                    return x+.79*t, F+y, level+rise
                p, q = pt(u, depth, a), pt(v, depth, c)
                r, s = pt(u, depth, a+h), pt(v, depth, c+h)
                m.quad(q, p, r, s, color)
                m.quad(r, pt(u, 0, a+h), pt(v, 0, c+h), s, color)
                m.quad(p, q, pt(v, 0, c), pt(u, 0, a), sand)
                if not i:
                    m.quad(p, pt(u, 0, a), pt(u, 0, a+h), r, color)
                if i == n-1:
                    m.quad(q, s, pt(v, 0, c+h), pt(v, 0, c), color)

    bays = (-2.29, 0, 2.29)
    for floor, (z, h) in enumerate(((.55, 1.56), (4, 2.49), (8, 2.30),
                                     (11.72, 1.98), (14.97, 1.24))):
        for j, x in enumerate(bays):
            if floor == 0 and not j:
                continue
            pane = room_window(("354651", "596872", "485966")[j], x, F, z)
            w = 1.32 if not floor else 1.09
            b(x, F+.05, z, w+.14, .09, h+.08, "655749")
            b(x, F+.10, z+.04, w, .055, h, pane)
            b(x, F+.13, z-.10, w+.28, .30, .13, trim)
            b(x, F+.139, z+h*.53, w+.04, .035, .065, cream)
            if floor:
                hood(x, z+h+.24)
            if fine:
                for side in (-1, 1):
                    b(x+side*w/2, F+.14, z+.03, .063, .07, h+.01, cream)
                    b(x+side*w/6, F+.13, z+.04, .027, .025, h, cream)
                for k in (1, 3):
                    b(x, F+.131, z+h*k/4, w, .024, .028, cream)
                if not floor:
                    for k in range(-5, 6):
                        b(x+k*.12, F+.185, z, .034, .04, h+.12, iron)
                    b(x, F+.18, z+h+.08, 1.49, .07, .05, iron)
            if (floor, j) in ((1, 0), (2, 0), (3, 0), (4, 0), (4, 2)):
                b(x, F+.06, z-.47, .69, .13, .33, "554e44")
                if fine:
                    for k in range(-2, 3):
                        b(x+k*.12, F+.13, z-.47, .038, .042, .33, trim)

    # West jamb entrance, deep stone surround and black glazed gate.
    door = -2.39
    b(door, F+.06, 0, 1.76, .16, 2.62, iron)
    for s in (-1, 1):
        b(door+s*.39, F+.153, .48, .66, .05, 1.94, glass("39444a"))
        x = door+s*.995
        b(x, F+.12, 0, .28, .32, 2.63, trim)
        b(x, F+.17, 2.42, .39, .46, .21, cream)
        if fine:
            b(x, F+.30, 1.87, .15, .16, .30, "f2dfb5")
            b(x, F+.31, 2.17, .19, .21, .09, iron)
            for k in range(4):
                b(door+s*(.14+k*.16), F+.19, .45, .035, .05, 1.99, iron)
    b(door, F+.18, 2.63, 2.42, .42, .27, sand)
    b(door, F+.26, 2.90, 2.6, .57, .12, cream)
    railing(.12, F+1.64, 0, 7.29, 1.08, 4)
    for x in (-3.525, 3.765):
        b(x, F+.84, 1.08, .056, 1.62, .06, iron)
        b(x, F+.86, 0, .07, .07, 1.08, iron)
    b(1.17, F+.91, 0, 4.64, .83, .36, "847867")
    for i in range(8):
        b(-.85+i*.575, F+.93, .36, .57, .69, .42+.06*(i%3), "586546")

    # Bracketed black cornice and thin iron crest.
    for z, h, depth, color in [(16.62,.14,.21,cap), (16.76,.62,.15,iron),
                               (17.38,.17,.47,cap), (17.55,.15,.57,iron)]:
        b(0, F+depth/2-.04, z, 7.65, depth+.08, h, color)
    for i in range(10):
        x = -3.51+i*.78
        b(x, F+.23, 16.83, .17, .29, .55, cap)
        if fine:
            b(x, F+.27, 17.19, .24, .38, .17, "595854")
            b(x, F+.35, 16.92, .11, .10, .19, iron)
    railing(0, F-.09, 17.7, 7.48, .82, 4)

    for side in (-1, 1):
        b(side*3.74, (F+R)/2, 17.7, .17, F-R, .23, trim, top=roof)
        b(side*3.73, -9.25, 3.3, .18, 4.46, .58, brick("955a43"), top=cream)
    b(0, -11.38, 3.3, 7.25, .2, .58, brick("955a43"), top=cream)
    railing(0, -11.38, 3.88, 7.17, .58, 5)
    for i, z in enumerate((.46, 3.4, 7.86, 11.47, 14.83)):
        y = R if i else -F
        for x in bays:
            h = 2.65 if i == 1 else 1.73
            b(x, y-.043, z, 1.22, .12, h, room_window("52616a", x, y, z))
            b(x, y-.09, z-.09, 1.37, .25, .11, cream)
            if fine:
                b(x, y-.11, z+h*.62, 1.24, .055, .063, cream)
                for s in (-1, 1):
                    b(x+s*.605, y-.09, z, .07, .1, h, cream)

    # Crosswise stair enclosure against the west party wall.
    b(-1.73, 3.67, 17.7, 4.2, 2.4, 2.38, "c6bbab")
    b(-1.73, 3.67, 20.08, 4.2, 2.49, .12, roof)
    b(.38, 3.64, 17.7, .09, .91, 2.03, cap)
    b(-2.12, 7.74, 17.7, 2.04, 1.53, .23, "938a7d")
    b(-2.12, 7.74, 17.93, 1.82, 1.31, .1, glass("536368"))
    if fine:
        for x in (-2.57, -2.12, -1.67):
            b(x, 7.74, 18.03, .055, 1.32, .045, cream)
    for x, y in [(-2.55, -1.45), (1.68, -4.6)]:
        b(x, y, 17.7, 1.12, 1.02, .57, "a49f94", top="c4c0b6")
        m.column(x, y, 18.27, .38, .07, cap, 12)
        if fine:
            for i in range(4):
                b(x, y-.52, 17.81+i*.1, .87, .05, .04, cap)
    for y in (-4.8, -.8, 6.4):
        b(3.37, y, 17.7, .54, .93, .72, "a77a64")
        for t in (-.21,.21):
            m.column(3.37, y+t, 18.42, .127, .49, iron, 8)
