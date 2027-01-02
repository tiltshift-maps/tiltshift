"""The Odeon, looking along the joined West Broadway loft fronts."""
from art import ashlar, brick, glass, metal, rectangle, room_window

PLACE = dict(name="The Odeon · 145–147 West Broadway", group="building",
             at=[-74.0078319, 40.71691893], angle=-120.87,
             view=[0, -4, 11, 19.9, 36, 103], frame=345, detail=65,
             replace=[[0, 0, 2, 2]])

iron = metal("333337")
tin = metal("c2c5c1")
chalk = "eae6dc"
clay = brick("965142")
stone = "753f35"
sash = "382f30"
front = -7.915
corner = -9.425
joint = -1.18


def opening(w, x, z, width, h, arch=False, divided=False):
    fine = w.model.detail
    paint = room_window("415465", *w.pt(x, z))
    if arch:
        w.arch(x, z, width, h, sash, .04, 10 if fine else 6)
        w.arch(x, z+.11, width-.24, h-.23, paint, .065, 10 if fine else 6)
    else:
        w.panel(x, z, width, h, sash, .04)
        w.panel(x, z+.11, width-.24, h-.23, paint, .065)
    if fine:
        w.panel(x, z+(.55 if arch else .68)*h, width-.1, .085, sash, .09)
        if divided:
            w.panel(x, z+.06, .09, h-.12, sash, .1)


def italianate(w, length, count):
    fine = w.model.detail
    for z, h in [(5.48, 2.98), (9.47, 2.78), (13.27, 2.57), (16.82, 2.12)]:
        for i in range(count):
            x = (i+.5)*length/count
            opening(w, x, z, 1.48, h)
            w.box(x, z-.13, 1.76, .25, .13, tin, .085)
            t = z+h
            w.model.tri(w.pt(x-.93, t, .105), w.pt(x+.93, t, .105),
                        w.pt(x, t+.32, .105), chalk)
            if fine:
                w.box(x, t, 1.75, .22, .09, tin, .075)
                for sign in (-1, 1):
                    w.box(x+sign*.59, z-.28, .13, .18, .15, chalk, .08)
                    w.model.beam(w.pt(x, t+.32, .13), w.pt(x+sign*.96, t+.055, .13),
                                 .055, tin, 4)
    w.box(length/2, 19.93, length, .57, .29, tin, .19)
    w.box(length/2, 20.22, length, .73, .16, chalk, .25)
    if fine:
        for i in range(count+1):
            for dx in (-.15, .15):
                x = .32+i*(length-.64)/count+dx
                w.box(x, 19.41, .16, .39, .52, chalk, .16)
        for x in (.23, length-.23):
            for i in range(31):
                w.box(x, 5.12+i*.46, .43, .135, .39, chalk, .04)


def escape(w, x, width, levels, stairs):
    fine = w.model.detail
    for j, z in enumerate(levels):
        w.box(x, z-.105, width, 1.07, .105, iron, .515)
        w.box(x, z+.93, width, .07, .07, iron, 1.01)
        n = int(width/.21) if fine else 4
        for i in range(n+1):
            w.box(x+(width-.08)*(i/n-.5), z, .045, .05, .93, iron, 1.01)
        for sign in (-1, 1):
            w.box(x+sign*(width/2-.04), z+.93, .06, 1, .07, iron, .5)
        if stairs and j:
            a, b = x-1.47, x+1.47
            low = levels[j-1]
            for out in (.24, .83):
                w.model.beam(w.pt(a, low, out), w.pt(b, z, out), .075, iron, 4)
            if fine:
                for k in range(1, 16):
                    w.box(a+(b-a)*k/16, low+(z-low)*k/16, .21, .64, .05, iron, .535)


def romanesque(w):
    for i, (z, h) in enumerate([(5.58, 2.82), (9.43, 2.8), (13.26, 2.76),
                                (17.04, 2.67), (20.73, 2.15)]):
        w.box(5.27, z-.18, 10.54, .26, .16, stone, .08)
        for x in (1.24, 3.91, 6.82, 9.34):
            small = x == 1.24 and i < 4
            if small:
                w.panel(x, z, 1.15, h-1.29, brick("854738"), .03)
            if i == 3 and 2 < x < 9:
                for dx in (-.62, .62):
                    opening(w, x+dx, z, 1.07, h, True)
            else:
                broad = 2 < x < 9
                opening(w, x, z+h-1.29 if small else z, 2.24 if broad else 1.12,
                        1.29 if small else h, i in (2, 3), broad)
        if w.model.detail:
            for x in (.19, 2.33, 5.35, 8.31, 10.32):
                w.box(x, z, .27, .14, h+.56, clay, .035)
            for x in (3.91, 6.82):
                if i < 3:
                    for dx in range(-3, 4):
                        w.box(x+dx*.265, z+h+.18, .21, .17, .21, "b76b51", .04)
    w.box(5.30, 23.48, 10.6, .51, .32, stone, .18)
    w.box(5.30, 23.8, 10.6, .36, .48, clay, -.18)
    for x in (1.25, 9.32):
        w.box(x, 24.28, 2.3, .38, .32, clay, -.18)
        for out in (.015, -.37):
            w.model.tri(w.pt(x-1, 24.6, out), w.pt(x+1, 24.6, out),
                        w.pt(x, 25.33, out), clay)
        for sign in (-1, 1):
            w.model.quad(w.pt(x, 25.33, -.37), w.pt(x, 25.33, .015),
                         w.pt(x+sign, 24.6, .015), w.pt(x+sign, 24.6, -.37), stone)
        w.box(x, 25.21, .19, .22, .31, stone, -.18)
    escape(w, 7.48, 4.25, [5.36, 9.21, 13.04, 16.82, 20.51], True)


def restaurant(m, w, side):
    for wall, length in [(w, 18.74), (side, 11.7)]:
        center = length/2 if wall is w else 16.195-length/2
        wall.box(center, 3.53, length, .4, 1.14, iron, .14)
        for z in (3.41, 4.67):
            wall.box(center, z, length, .56, .17, tin, .2)
    for i, x in enumerate((1.28, 3.58, 5.63, 7.73, 10.05, 12.37, 14.69, 17.39)):
        door = i in (2, 7)
        z = .1 if door else .64
        width = 1.67 if i == 2 else 2.12
        w.panel(x, z, width, 3.4-z, room_window("544847", *w.pt(x, z)), .045)
        if door:
            for dx in (-1, 1):
                w.box(x+dx*width/2, 0, .11, .25, 3.4, iron, .07)
            w.box(x, 0, width, .36, .1, tin, .12)
        else:
            w.panel(x, .08, width, .56, iron)
        if m.detail:
            w.box(x, 2.78, width, .13, .095, iron, .05)
            w.box(x, z, .075, .16, 3.35-z, iron, .055)
    side.panel(15.335, .19, 1.62, 3.19, glass("514745"))
    for x in (4.07, 8.49):
        side.panel(16.195-x, .58, 3.96, 2.8, "d6cdc1")
    side.panel(2.275, .12, 1.57, 2.99, iron)
    stripes = 66 if m.detail else 22
    for i in range(stripes):
        a, b = .15+15.9*i/stripes, .15+15.9*(i+1)/stripes
        color = "eee8da" if i%2 else "b6b4aa"
        m.quad(w.pt(a, 3.46, .25), w.pt(a, 2.92, 1.48),
               w.pt(b, 2.92, 1.48), w.pt(b, 3.46, .25), color)
        w.panel((a+b)/2, 2.71, b-a, .21, color, 1.48)


def rooftops(m):
    for i in range(9):
        m.box(-9.1+i*.94, -7.75, 20.5, .05, .05, .82, iron)
    m.box(-5.34, -7.75, 21.32, 7.58, .07, .07, iron)
    m.box(-2.74, -3.35, 20.5, 3.12, 6.16, 2.2, metal("575958"))
    for i in range(5):
        m.wall((-4.3, 0), (-4.3, -7)).panel(.94+i*1.14, 20.74, 1, 1.61, glass("334551"))
    m.box(7.71, 5.08, 23.8, 3.4, 6.14, 2.8, brick("926754"), top="cec6b9")
    m.box(7.65, 5.18, 26.6, 1.57, 3.24, .19, metal("797978"))
    m.box(8.91, -3.7, 23.8, .28, 8.12, .55, clay)
    for x, z in [(-9.23, 20.5), (-5.35, 20.5), (4.06, 23.8)]:
        if x == -9.23:
            m.box(x, .15, z, .26, 16, .42, tin)
        else:
            m.box(x, 8.05, z, 7.72 if x < 0 else 3.77, .25, .42, tin)
    for x, y, z in [(-6, 4, 20.5), (-4.5, 4, 20.5), (1, 7, 23.8), (2.5, 7, 23.8)]:
        m.box(x, y, z, 1.17, 1.32, .83, metal("94918b"))
        m.column(x, y, z+.83, .43, .08, iron, 8)
    m.box(7.35, -.78, 23.8, 2.45, 3.33, .24, tin)
    lower = rectangle(7.35, -.78, 2.45, 3.33)
    upper = rectangle(7.35, -.78, .48, 1.41)
    m.sides(lower, 24.04, upper, 24.76, glass("48525a"))
    m.box(7.35, -.78, 24.76, .56, 1.49, .12, iron)
    if m.detail:
        for a, b in zip(lower, upper):
            m.beam((*a, 24.04), (*b, 24.76), .045, iron, 4)


def build(m):
    m.prism([(corner, front), (joint, front), (joint, 8.32), (-7.7, 8.32),
             (-7.7, 8.28), (corner, 8.28)], 0, 20.5, ashlar("dedbd2"), cap="686766")
    m.prism([(joint, front), (9.41, front), (9.425, 8.32), (joint, 8.32)],
            0, 23.8, clay, cap="dbd0bc")
    west = m.wall((corner, front), (joint, front))
    north = m.wall((corner, 8.28), (corner, front))
    italianate(west, 8.245, 3)
    italianate(north, 16.195, 6)
    escape(north, 1.34, 2.64, [5.4, 9.39, 13.19, 16.74], False)
    romanesque(m.wall((joint, front), (9.41, front)))
    restaurant(m, west, north)
    rooftops(m)
