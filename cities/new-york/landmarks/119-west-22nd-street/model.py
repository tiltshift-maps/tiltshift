"""West 22nd Street lofts. Local -Y faces the street."""
from math import cos, sin, pi
from art import brick, metal, glass, room_window, ashlar, warm

W, F = 5.985, 14.097
PLACE = dict(name="119 West 22nd Street", group="building",
             at=[-73.99403139, 40.74279252], angle=-28.99,
             view=[0, -14, 19, 20.30, 29, 17], frame=320,
             replace=[[0, 0, 2, 2]])

ivory = brick("f5f1e6")
limestone = "d4bfae"
cream = "efe7d7"
shadow = "8c7d74"
iron = metal("465052")
sash = metal("d7d8cd")


def build(m):
    # Registered planes. Keep the high front room flush with the east wall.
    def block(x1, x2, a, b, z, h, paint, roof):
        assert x2 > x1 and b > a and h > z
        m.box((x1+x2)/2, (a+b)/2, z, x2-x1, b-a, h-z, paint,
              top=roof, bottom=False)

    block(-W, W, -F, F, 0, 23.8, ivory, "b3aca1")
    block(-W, W, -F, 6.4, 23.8, 28.3, ivory, "d9d5c8")
    block(-.56, W, -F, -10.63, 28.3, 31.1, ivory, "c7c4ba")
    block(1.27, W, 6.4, 11.23, 23.8, 30.7, brick("ddd9ce"), "cecabe")

    # Glazed roof monitor on a curb, divided by standing ribs.
    m.box(-.42, -.7, 28.3, 2.95, 9.4, .32, iron, top=glass("66858e"))
    for i in range(10):
        m.box(-.42, -5.3+i*1.02, 28.62, 2.95, .085, .065, sash)
    for x in (-1.86, 1.02):
        m.box(x, -.7, 28.62, .07, 9.4, .085, cream)
    for side in (-1, 1):
        m.box(side*(W-.1), -2.12, 28.3, .2, 16.96, .31, cream)
    m.box(-3.27, -12.37, 28.3, 5.1, 3.11, .1, "a68870")
    m.box(-3.27, -13.97, 28.3, 5.43, .25, .92, cream)
    m.box(-5.85, -12.25, 28.3, .26, 3.18, .88, cream)
    m.box(-.59, -12.27, 28.4, .08, 1.82, 2.14, glass("455760"))
    for x in (-4.62, -3.5):
        m.box(x, -9.7, 28.3, .92, 1.3, .69, metal("959690"))
        m.column(x, -9.7, 28.99, .35, .08, iron, 10)
    m.box(3.62, 10.16, 30.7, 1.47, .94, .28, metal("868983"))
    m.box(-1.9, 13.98, 23.8, 8, .23, .38, cream)
    # Rear loft lights and terrace doors, inferred from the section.
    for floor in range(5):
        for x in (-4.32, -1.44, 1.44, 4.32):
            z = 1.32 + 4.56*floor
            m.box(x, F+.03, z, 1.96, .06, 2.66, room_window("536673", x, F, z))
            if m.detail:
                m.box(x, F+.09, z, .07, .06, 2.66, sash)
                m.box(x, F+.08, z-.12, 2.14, .16, .12, limestone)
    for x in (-4.55, -2.24, .07):
        m.box(x, 6.44, 23.82, 1.94, .08, 3.25, room_window("50616a", x, 6.4, 23.82))
        m.box(x, 6.52, 23.82, .085, .08, 3.25, sash)

    def slab(x, z, w, h, paint, out=.12, start=0):
        assert w > 0 and h > 0 and out > start
        m.box(x, -F-(out+start)/2, z, w, out-start, h, paint)

    def panel(x, z, w, h, paint, out):
        assert w > 0 and h > 0
        y = -F-out
        m.quad((x-w/2,y,z), (x+w/2,y,z), (x+w/2,y,z+h), (x-w/2,y,z+h), paint)

    def arc(x, z, inner, outer, paint, out, count=12, joints=False, rotation=0):
        assert outer > inner >= 0
        def point(r, a):
            return (x+r*cos(a+rotation), -F-out, z+r*sin(a+rotation))
        gap = .006 if joints and m.detail else 0
        for i in range(count):
            a, b = i*pi/count+gap, (i+1)*pi/count-gap
            if inner:
                m.quad(point(inner,a), point(outer,a), point(outer,b), point(inner,b), paint)
            else:
                m.tri(point(0,a), point(outer,a), point(outer,b), paint)

    # Rusticated base with a framed west entry and a smaller centre door.
    slab(0, 0, 11.96, 3.05, ashlar("c7b6a7"), .075)
    for x, w, h in [(-3.78, 1.92, 2.86), (.24, 1.44, 2.48)]:
        panel(x, 0, w, h, "382f2c", .11)
        panel(x, .13, w-.26, h-.28, "54403a" if x < 0 else glass("344047"), .14)
        slab(x, .1, .064, h-.18, iron, .18, .11)
        if m.detail:
            for s in (-1, 1):
                for k in range(3):
                    panel(x+s*w*.22, .29+k*.7, w*.31, .54, "392f2b" if x < 0 else iron, .16)
                slab(x+s*.12, 1.04, .05, .33, limestone, .23, .14)
    for x in (-4.84, -2.72):
        slab(x, 0, .2, 2.86, limestone, .24, .075)
    slab(-3.78, 2.86, 2.32, .35, limestone, .27, .075)
    slab(-3.78, 3.21, 2.49, .14, cream, .42)
    for x, w in [(-5.45, 1), (1.68, 8.56)]:
        slab(x, 2.89, w, .16, cream, .22, .075)
    # Monumental round-headed industrial sash and segmented stone surround.
    light = room_window("374e5b", 0, -F, 3.08)
    panel(0, 3.08, 3.53, 5.95, light, .065)
    arc(0, 9.6, 0, 1.77, light, .065, 16)
    arc(0, 9.6, 1.77, 2.7, shadow, .09, 13)
    arc(0, 9.6, 1.91, 2.7, limestone, .18, 13, True)
    arc(0, 9.6, 1.75, 1.86, cream, .21, 16)
    arc(0, 9.6, .83, .91, sash, .13)
    for i in (1, 2, 3):
        a = i*pi/4
        r = 0 if i == 2 else .86
        m.beam((r*cos(a), -F-.12, 9.6+r*sin(a)),
               (1.77*cos(a), -F-.12, 9.6+1.77*sin(a)), .04, sash, 5)
    for x in (-.88, 0, .88):
        panel(x, 3.08, .075, 5.95, sash, .12)
    for i in range(1, 4):
        panel(0, 3.08+i*1.49, 3.53, .074, sash, .15)
    slab(0, 9.03, 3.82, .57, limestone, .18)
    slab(0, 9.43, 3.84, .1, cream, .25, .18)
    for side in (-1, 1):
        x = side*2.305
        slab(side*1.835, 3.08, .15, 5.95, cream, .15)
        slab(x, 3.05, .79, 6.55, shadow, .11)
        n = 11 if m.detail else 1
        for i in range(n):
            panel(x, 3.05+i*6.55/n, .79, 6.55/n-.025, limestone, .18)
        slab(x, 5.21, .46, .26, iron, .61, .18)
        panel(x, 5.22, .36, .08, warm("ffe1af"), .64)
        for i in range(36 if m.detail else 0):
            w = .68 if i%2 else .44
            slab(side*(5.95-w/2), 3.39+i*.67, w, .57,
                 limestone if i<15 else cream, .105)

    def light_bay(x, z, w, h, rounded):
        r = w/2 if rounded else 0
        tint = room_window("455767", x, -F, z)
        panel(x, z, w, h-r, tint, .055)
        if rounded:
            arc(x, z+h-r, 0, r, tint, .055, 8)
        slab(x, z-.104, w+.18, .104, cream, .16)
        panel(x, z+h*.46, w, .07, sash, .11)
        if m.detail:
            n = 3 if w>1 else 2
            for i in range(1, n):
                panel(x+w*(i/n-.5), z, .045, h-.06, sash, .085)
            panel(x, z+h*.74, w-.05, .04, sash, .116)

    for s in (-1, 1):
        for z, h in [(8.28, 1.79), (14.85, 1.65), (19.36, 1.65), (24.72, 1.28)]:
            light_bay(s*4.04, z, .55 if z<24 else .42, h, True)
    for z in (14.55, 19.06):
        for x in (-1.36, 0, 1.36):
            light_bay(x, z, 1.18 if x==0 else .78, 2.74, False)
    for x in (-1.18, 0, 1.18):
        light_bay(x, 24.1, .83, 2.44, True)
    for s in (-1, 1):
        slab(s*2.14, 14.41, .14, 7.78, cream, .08)
    slab(0, 22.19, 4.42, .13, cream, .09)
    for direction in (0, pi):
        arc(0, 22.91, 0, .4, limestone, .11, 12, rotation=direction)
    if m.detail:
        for x in (-1.36, 0, 1.36):
            panel(x, 17.72, 1.13 if x==0 else .77, .89, "dcd7cb", .04)
            panel(x, 17.79, .98 if x==0 else .62, .75, cream, .07)
        for i in range(18):
            arc(-4.93+i*.58, 13.06, .21, .29, limestone, .102, 7)
    for z, n in [(13.65, 76), (23.39, 26)]:
        slab(0, z, 11.93, .17, limestone, .18)
        slab(0, z+.17, 11.93, .27, shadow, .15)
        slab(0, z+.44, 11.95, .23, cream, .42)
        if m.detail:
            for i in range(n):
                slab((i-(n-1)/2)*11.82/n, z+.17, 6/n, .27, cream, .31, .15)
    slab(0, 27.79, 11.96, .17, cream, .21)
