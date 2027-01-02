"""Thirteen East Sixteenth, looking up the paired arcades from the south."""
from math import cos, sin, pi
from art import brick, circle, glass, metal, room_window

PLACE = dict(name="13 East 16th Street", at=[-73.99155809, 40.73710801],
             group="building", angle=-28.9053, replace=[[0, 0, 1.6, 1.6]],
             view=[0, -12.8, 13.4, 20.12, 28, 37], frame=320)

F = -13.07
W = 3.7265
stone = "eedabd"
buff = brick("d5b992")
sage = metal("91b5a4")
pine = metal("43635c")
ink = "293537"
steel = metal("626366")


def build(m):
    m.box(0, 0, 0, 2*W, -2*F, 28.9, brick("a4785d"), top="726d68")
    front = m.wall((0, F), (W, F))
    rear = m.wall((0, -F), (-W, -F))

    def relief(x, z, w, h, depth, color):
        assert min(w, h, depth) > 0
        m.box(x, F-depth/2, z, w, depth, h, color)

    def sash(wall, x, z, w, h, parts, frame, tint, split=True):
        assert min(w/parts, h) > .24
        wall.panel(x, z, w, h, frame, .055)
        # Sample each paired loft as one room, just under its meeting rail.
        sample = z + .4*h if parts == 2 else z
        day = room_window(tint, *wall.pt(x, sample))
        if parts == 2:
            relief(x, z, .143, h, .147, pine)
        for j in range(parts):
            s = x + w*((j+.5)/parts-.5)
            wall.panel(s, z+.09, w/parts-.115, h-.18, day, .087)
            if split and m.detail:
                wall.panel(s, z+h*.53, w/parts-.14, .075, frame, .116)
        if m.detail:
            wall.box(x, z-.115, w+.12, .22, .115, stone, .106)

    # Soffit and two separate entrances in the blue shop surround.
    navy = metal("293e65")
    front.panel(0, 0, 5.9, 4.45, navy, .035)
    for x, w, color in [(-2.03, 1.53, "485861"), (.23, 2.65, "425465"),
                        (2.21, 1.05, "394c59")]:
        front.panel(x, .22, w, 2.45, room_window(color, x, F, .22), .07)
        if m.detail:
            relief(x, .05, w, .17, .12, navy)
    front.panel(-2.03, 2.78, 1.53, 1.0, glass("ad9672"), .08)
    front.panel(.82, 2.78, 3.85, 1.0, glass("647c99"), .08)
    for x, width in [(-1.19, .2), (-2.86, .12), (2.86, .12)]:
        relief(x, 0, width, 3.84, .23, navy)
    relief(0, 3.84, 5.9, .6, .22, navy)
    if m.detail:
        for x in [-2.14, 1.62]:
            relief(x, 0, .09, 2.72, .15, navy)
            relief(x+.12, 1, .05, .48, .18, stone)
        for z in [3.78, 4.44]:
            relief(0, z, 5.94, .06, .285, ink)
    for x in [-3.33, 3.33]:
        relief(x, 0, .785, 8.55, .16, stone)
        if m.detail:
            for j in range(11):
                relief(x, .46+j*.735, .77, .11, .226, "d3bea1")
    front.panel(0, 4.51, 5.88, 3.97, pine, .04)
    for x, w in [(-2.19, 1.29), (0, 2.72), (2.19, 1.29)]:
        sash(front, x, 4.57, w, 2.94, 1, sage, "52676e", False)
    for x in [-1.46, 1.46]:
        relief(x, 4.53, .17, 3, .17, sage)
    relief(0, 7.53, 5.88, .67, .152, sage)
    relief(0, 8.2, 7.43, .35, .25, stone)

    # Continuous masonry piers and modeled archivolts around the two fan heads.
    front.panel(0, 8.55, 7.45, 20.27, buff, .026)
    for x in [-1.62, 1.62]:
        for z in [8.63, 12.08]:
            sash(front, x, z, 2.69, 2.49, 2, pine, "4c6168")
        for z in [11.12, 14.57]:
            relief(x, z, 2.68, .86, .137, sage)
            if m.detail:
                front.panel(x, z+.1, 2.5, .66, pine, .16)
                for i in range(5):
                    cx = x+(i-2)*.48
                    m.quad(*[front.pt(cx+dx, z+.43+dz, .19) for dx, dz in
                             [(-.225, 0), (0, -.28), (.225, 0), (0, .28)]], sage)
        spring = 16.67
        front.arch(x, 15.49, 2.68, 2.52, pine, .06, 18)
        front.arch(x, 15.55, 2.48, 2.36,
                   room_window("587078", x, F, 15.55), .09, 18)
        relief(x, 15.45, .143, 2.48, .15, pine)
        front.panel(x, spring-.05, 2.55, .1, pine, .124)
        n = 24 if m.detail else 12
        for j in range(n):
            def point(k, r, out):
                a = pi*k/n
                return front.pt(x+r*cos(a), spring+r*sin(a), out)
            for ri, ro, d, paint in [(1.34, 1.44, .194, stone),
                                      (1.44, 1.59, .16, "c39d75" if j%2 else "dbc29b")]:
                m.quad(point(j, ri, d), point(j, ro, d),
                       point(j+1, ro, d), point(j+1, ri, d), paint)
                m.quad(point(j, ri, .045), point(j, ri, d),
                       point(j+1, ri, d), point(j+1, ri, .045), paint)
                if m.detail:
                    m.quad(point(j, ro, d), point(j, ro, .03),
                           point(j+1, ro, .03), point(j+1, ro, d), paint)
        relief(x, 17.98, .29, .46, .245, stone)
        sash(front, x, 18.76, 2.66, 2.43, 3, sage, "536d79")
    for x, w in [(-3.35, .735), (0, .55), (3.35, .735)]:
        relief(x, 8.55, w, 8.02, .149, buff)
        relief(x, 16.57, w+.015, .18, .235, stone)
    for x in [-2.34, 0, 2.34]:
        for z in [21.99, 25.18]:
            sash(front, x, z, 1.67, 2.26, 1, ink, "50626a")
        relief(x, 24.25, 1.96, .372, .139, stone)
        relief(x, 24.21, .265, .53, .19, "c6a684")
    for z, h, d, paint in [(18.45, .21, .19, stone), (21.25, .28, .2, stone),
                            (21.53, .23, .43, pine), (21.76, .11, .48, sage),
                            (27.55, .22, .18, stone), (27.77, .57, .26, buff),
                            (28.34, .21, .45, pine), (28.55, .22, .55, sage),
                            (28.77, .13, .69, pine)]:
        relief(0, z, 7.44, h, d, paint)
    if m.detail:
        for i in range(19):
            relief((i-9)*.389, 28.03, .195, .31, .41, stone)
        for x in [-3.39, -1.67, 0, 1.67, 3.39]:
            relief(x, 21.07, .22, .46, .345, pine)
    for i in range(8):
        for x in [-2.34, 0, 2.34]:
            sash(rear, x, 1.2+3.43*i, 1.44, 2.32, 1, ink, "495662")
    roof(m)


def roof(m):
    # Registered L-shaped west bulkhead and the glazed roof room.
    m.prism([(-3.72, -10.53), (-2.04, -10.53), (-2.04, -6.87),
             (-1.06, -6.87), (-1.06, -3.88), (-3.72, -3.88)],
            28.9, 31.6, brick("935c46"), cap="99928a")
    m.box(0, 3.56, 28.9, 4.74, 4.4, 2.3, metal("55585a"), top="757678")
    m.box(0, 9.17, 28.9, 7.08, 6.82, .12, "896e58")
    m.box(0, 12.94, 28.9, 7.43, .24, .73, "a38e75")
    for x in [-3.62, 3.62]:
        m.box(x, 4.45, 28.9, .19, 16.74, .46, "b39b83")
    m.box(0, -1.42, 28.9, 2.94, 2.72, .28, metal("464748"), top=glass("77929f"))
    if m.detail:
        for x in [-.75, 0, .75]:
            m.box(x, -1.42, 29.18, .065, 2.71, .065, steel)
        for i in range(11):
            m.box(0, 5.99+i*.62, 29.02, 7, .042, .02, "624d41")
    room = m.wall((0, 5.76), (-1, 5.76))
    for i in range(4):
        room.panel((i-1.5)*1.12, 29.13, 1.035, 1.88, glass("7094a4"), .039)
    # Tank platform with diagonal ties beneath the timber drum.
    x, y = 1.44, 10.43
    for a in (-1, 1):
        for b in (-1, 1):
            m.box(x+a, y+b, 29.02, .16, .16, 2.43, steel)
            m.beam((x+a, y+b, 29.12), (x-a, y+b, 31.35), .047, steel)
        m.box(x+a, y, 31.45, .26, 2.77, .22, steel)
    n = 20 if m.detail else 12
    m.cap(circle(x, y, 1.59, n, 0)[::-1], 31.67, "56473b")
    m.column(x, y, 31.67, 1.59, 3.48, "908073", n)
    for z in [31.67, 32.07, 32.69, 33.58, 34.39, 35.05]:
        m.column(x, y, z, 1.62, .085, steel, n, cap=False)
    m.column(x, y, 35.15, 1.66, .29, "594d43", n, upper=.12)
