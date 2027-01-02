"""Flemister House. Local x runs along West 22nd toward Tenth Avenue."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window, standing_seam

PLACE = dict(name="Flemister House", at=[-74.00589583, 40.74780628],
             angle=-28.94, group="building", view=[0, -10, 11, 19.65, 49, 17],
             frame=365, replace=[[0, 0, 2, 2]])

RED = brick("ae5942")
BACK = brick("95614e")
ARCH = brick("cb7755")
STONE = "dbbfa0"
IRON = metal("354f4b")
SAGE = metal("547773")
SHADOW = "4b302a"
ROOF = "c4bfb3"
ZINC = standing_seam("8c9c8b")
A, B = (-11.329, -15.373), (11.709, -15.382)


def build(m):
    # Low rear return, intermediate court and L-shaped residential floors.
    m.prism([A, B, (11.724, 14.599), (-4.922, 14.605),
             (-4.92, 17.235), (-11.313, 17.238)], 0, 5.5, RED, ROOF)
    m.prism([A, B, (11.722, 10), (-11.316, 10.01)], 5.5, 8.5, RED, "ac9780")
    m.prism([A, B, (11.722, 10), (-3.89, 10.006), (-3.9, -3.84),
             (-11.323, -3.83)], 8.5, 19.6, RED, ROOF)
    street = m.wall(A, B)
    base(m, street)
    # A wider pier separates the entry pair and the windows over the hall.
    bays = (1.17, 3.29, 6.08, 8.18, 10.28, 12.38, 14.48, 17.25, 19.38, 21.51)
    for floor in range(4):
        for i, s in enumerate(bays):
            sash(m, street, s, 5.75 + 3.57*floor, i, floor)
    for z, d, h, color in [(4.68, .2, .12, ARCH), (4.87, .28, .12, ARCH),
                           (5.06, .42, .17, STONE), (19.03, .26, .15, ARCH),
                           (19.28, .39, .17, SHADOW), (19.45, .56, .2, STONE)]:
        street.box(11.52, z, 23, d, h, color)
    if m.detail:
        for j in range(52):
            street.box(.3 + .44*j, 19.14, .24, .31, .14, ARCH)
    for a, b, count, first in [((11.722, 10), (-3.89, 10.006), 7, 0),
                               ((-3.89, 10.006), (-3.9, -3.84), 6, 1),
                               ((-3.9, -3.84), (-11.323, -3.83), 3, 1)]:
        wall = m.wall(a, b)
        for f in range(first, 4):
            for i in range(count):
                s = (i+.5)*wall.length/count
                z = 5.9+3.57*f
                pane = room_window("52656a", *wall.pt(s, z))
                wall.panel(s, z, 1.35, 2.3, SHADOW, .044)
                wall.panel(s, z+.1, 1.14, 2.09, pane, .083)
                if m.detail:
                    wall.box(s, z-.08, 1.51, .31, .12, STONE)
                    wall.panel(s, z+1.12, 1.16, .08, IRON, .123)
    roof(m)


def sash(m, w, s, z, i, f):
    pane = room_window(("526771", "455963", "64777a")[(i+f*2)%3], *w.pt(s, z))
    w.panel(s, z, 1.36, 2.36, SHADOW, .04)
    w.panel(s, z+.1, 1.15, 2.15, pane, .087)
    w.panel(s, z+1.15, 1.18, .095, IRON, .13)
    w.box(s, z-.105, 1.58, .39, .13, STONE)
    n = 8 if m.detail else 4
    # Segmental hood with squared spring blocks and a dark lunette.
    def edge(j, r):
        t = 2*j/n-1
        return w.pt(s+r*t, z+2.31+.24*(1-t*t)+(r-.68)*.94, .11)
    for j in range(n):
        a, b = edge(j, .68), edge(j+1, .68)
        m.quad(a, b, edge(j+1, .88), edge(j, .88), ARCH)
        m.tri(w.pt(s, z+2.27, .11), b, a, SHADOW)
    if m.detail:
        for sign in (-1, 1):
            w.box(s+sign*.79, z+2.24, .28, .26, .105, ARCH)
            w.panel(s+sign*.613, z+.06, .076, 2.22, IRON, .12)
    if (i+f*3)%7 in (0, 3):
        w.box(s+.08, z+.04, .81, .52, .46, metal("d4d0bc"), .18)
        w.panel(s+.08, z+.1, .66, .32, "52585a", .46)
        if m.detail:
            for j in range(3):
                w.panel(s+.08, z+.14+.09*j, .67, .029, "b4b9af", .49)


def base(m, w):
    # Recess shadow, narrow sidelights, dark metal door and tall transom.
    w.panel(2, .02, 2.48, 4.55, IRON, .04)
    for s, width in [(1.13, .44), (2, 1.1), (2.87, .44)]:
        w.panel(s, .22 if s == 2 else 1, width, 2.22 if s == 2 else 1.44,
                glass("776f5e"), .092)
    w.panel(2, 2.65, 2.23, 1.76, glass("526466"), .09)
    for center, span, count, raised in [(5.13, 2.6, 3, False), (11.15, 8.05, 6, True),
                                        (18.2, 4.65, 4, False), (21.81, 1.55, 1, False)]:
        low = 1.7 if raised else .04
        w.panel(center, low, span, 4.54-low, SAGE, .045)
        for i in range(count):
            step = span/count
            s = center-span/2+step*(i+.5)
            pane = room_window("4d686a", *w.pt(s, 2))
            sill = 1.88 if raised else 1.15
            w.panel(s, sill, step-.15, 4.34-sill, pane, .1)
            if raised:
                w.panel(s, .27, step-.24, .77, glass("354548"), .056)
            if m.detail:
                w.panel(s, 3.44, step-.13, .093, IRON, .14)
                if not raised:
                    w.panel(s, .18, step-.19, .78, "68817b", .085)
                else:
                    w.box(s-step/2, 1.09, .13, .29, 3.42, IRON)
        if raised:
            w.box(center, 1.08, span+.18, .38, .21, STONE)
            w.box(center, 1.65, span+.18, .34, .12, STONE)
    # Canvas barrel hood, closed at the street end.
    canvas = "20524a"
    n = 14 if m.detail else 8
    def arc(j, out):
        return w.pt(2+1.65*cos(pi*j/n), 2.91+.93*sin(pi*j/n), out)
    for j in range(n):
        m.quad(arc(j, 0), arc(j, 2.25), arc(j+1, 2.25), arc(j+1, 0), canvas)
        m.tri(w.pt(2, 2.91, 2.25), arc(j, 2.25), arc(j+1, 2.25), canvas)
    w.box(2, 2.69, 3.3, 2.25, .22, canvas, 1.125)
    if m.detail:
        for s in (.35, 3.65):
            m.beam(w.pt(s, 2.89, 2.12), w.pt(s, 4.44), .027, IRON)
        for s in (1, 3):
            m.beam(w.pt(s, 4.53), w.pt(s, 4.53, .55), .044, IRON)
            m.column(*w.pt(s, 4.39, .55), .16, .16, IRON, 8)


def roof(m):
    m.prism([(-11.32, -11.74), (-3.8, -11.74), (-3.8, -4.66),
             (-6.16, -4.66), (-6.16, -7.16), (-11.32, -7.16)],
            19.6, 22.9, BACK, ROOF)
    # Raised east roofs with a seamed ridge running back from the cross wing.
    m.prism([(1.06, -8.26), (6, -8.26), (6, -13.31), (11.71, -13.31),
             (11.71, .4), (6.3, .4), (6.3, 1.02), (1.06, 1.02)],
            19.6, 23.17, BACK, ROOF)
    for sign in (-1, 1):
        x = 3.68+sign*2.62
        m.quad((x, -8.26, 23.17), (x, 1.02, 23.17),
               (3.68, 1.02, 24.1), (3.68, -8.26, 24.1), ZINC)
    for y in (-8.26, 1.02):
        m.tri((1.06, y, 23.17), (6.3, y, 23.17), (3.68, y, 24.1), BACK)
    for x, y, z in [(-2, -10, 19.6), (9, -11, 23.17)]:
        m.box(x, y, z, 3.05, 3.05, .62, BACK)
        m.prism([(x-1.54, y-1.54), (x+1.54, y-1.54), (x+1.54, y+1.54), (x-1.54, y+1.54)],
                z+.62, z+1.67, ZINC, roof=[(x-.14, y-.14), (x+.14, y-.14),
                                           (x+.14, y+.14), (x-.14, y+.14)])
    m.box(2.76, -9.98, 19.6, 6.48, 1.56, 2.18, SAGE, top=glass("91aba9"))
    if m.detail:
        for i in range(10):
            m.box(-.39+.69*i, -9.98, 21.77, .069, 1.6, .07, IRON)
    for x, y, z in [(-8, -9, 22.9), (8, -3, 23.17), (9.6, -3, 23.17),
                    (4, 6, 19.6), (7, 6, 19.6), (2, 12, 5.5)]:
        m.box(x, y, z, 1.23, 1.58, .78, metal("a7a699"))
        if m.detail:
            m.column(x, y, z+.78, .46, .12, IRON, 10)
            for i in range(4):
                m.box(x, y-.45+.3*i, z+.89, .91, .045, .04, "b1b8b5")
    for x, y, width, depth in [(.19, -15.24, 22.99, .24), (-7.64, -3.98, 7.3, .24),
                               (-3.75, 2.97, .24, 13.8), (3.93, 9.86, 15.5, .24)]:
        m.box(x, y, 19.6, width, depth, .48, RED, top=STONE)
